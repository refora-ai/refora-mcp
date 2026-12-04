#!/usr/bin/env python3
"""Regenerate docs/tools.md from the Refora MCP server's own tool list.

The reference is built from a live ``initialize`` + ``tools/list`` call, so it
describes exactly what the server serves. Run it after the server changes, or
with ``--check`` to fail when the committed file no longer matches.

    python scripts/gen_tools_doc.py                  # write docs/tools.md
    python scripts/gen_tools_doc.py --check          # exit 1 if it is out of date
    python scripts/gen_tools_doc.py --url https://mcp.refora.ai/mcp --out -

Listing tools needs no sign-in on mcp.refora.ai. If a server asks for one, put
an OAuth access token in the environment variable named by ``--token-env``
(default ``REFORA_MCP_TOKEN``). The token is never accepted on the command
line, so it stays out of shell history and CI logs.

Standard library only; Python 3.10 or newer.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Iterable

DEFAULT_URL = "https://mcp.refora.ai/mcp"
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "docs" / "tools.md"
PROTOCOL_VERSION = "2025-06-18"
USER_AGENT = "refora-mcp-docs/1.0 (+https://github.com/refora-ai/refora-mcp)"
TIMEOUT_SECONDS = 30

# Sections of the reference, in reading order. A tool the server adds later
# that is not listed here still appears, under "Other tools".
SECTIONS: list[tuple[str, list[str]]] = [
    ("Start here", ["list_workspaces", "get_account"]),
    ("Visibility", ["get_visibility_score", "get_visibility_trend", "get_share_of_voice"]),
    ("Competitors", ["get_competitor_comparison", "get_competitor_visibility_gap"]),
    ("Citations", ["get_citation_sources", "get_top_cited_urls_for_topic", "get_top_cited_domains"]),
    ("Prompts and answers", ["list_prompts", "get_prompt_performance", "get_ai_answers", "get_sentiment_breakdown"]),
    ("Actions", ["list_actions", "get_action"]),
    ("Market data", ["get_market_ai_presence"]),
    ("SEO and Web add-ons", ["get_seo_rankings", "get_site_audit"]),
    ("Page audit", ["audit_page"]),
]

# One line per tool for the contents table. A tool without an entry here gets
# the first sentence of the server's description.
SUMMARIES: dict[str, str] = {
    "list_workspaces": "The workspaces in the organization you connected. Start here.",
    "get_account": "What your plan includes, and whether each workspace has its own tracking or market data.",
    "get_visibility_score": "The share of AI answers that mention your brand, overall and per AI model, with the change from the previous period.",
    "get_visibility_trend": "Your visibility over time, by day, week or month.",
    "get_share_of_voice": "Your share of all brand mentions in AI answers, and which brands hold the rest.",
    "get_competitor_comparison": "Your tracked competitors ranked by visibility, with your brand among them.",
    "get_competitor_visibility_gap": "The prompts where a competitor is mentioned more often than you, and the sources AI cites there.",
    "get_citation_sources": "The domains and pages AI models cite in answers to your prompts, filterable by model, page type and site owner.",
    "get_top_cited_urls_for_topic": "The most-cited pages for one topic.",
    "get_top_cited_domains": "The most-cited domains across all workspaces in the organization.",
    "list_prompts": "Every prompt in a workspace with its results in one call, and whether you are winning, competitive or losing on it.",
    "get_prompt_performance": "One prompt in depth: visibility over time, per-model results and cited sources.",
    "get_ai_answers": "The answers themselves, a page at a time, with the brands each mentions and the URLs it cites.",
    "get_sentiment_breakdown": "How AI models describe a brand, with short example excerpts.",
    "get_market_ai_presence": "A market snapshot from an external index of AI answers, for a workspace without its own tracking yet.",
    "list_actions": "Refora's recommended actions, ranked as on the Actions page, each with the evidence it rests on.",
    "get_action": "One recommended action in full: finding, steps, evidence, and its content brief or article draft.",
    "get_seo_rankings": "Where your site ranks in Google for its tracked keywords (SEO add-on).",
    "get_site_audit": "The latest technical audit of your website, with the issues to fix (Web add-on).",
    "audit_page": "A 0–100 AI-search readiness score for any public web page, with the issues to fix.",
}

# Example questions for this reference, the same as the server's own. They
# are listed here so the page never shows a real brand name, whatever the
# server's descriptions say. A tool without an entry here gets the example
# from the server's description.
EXAMPLES: dict[str, str] = {
    "list_workspaces": "What workspaces do I have set up in Refora?",
    "get_account": "What does my Refora plan include?",
    "get_visibility_score": "How visible is our brand in AI answers right now, and which model mentions us least?",
    "get_visibility_trend": "How has our AI visibility changed over the last 30 days?",
    "get_share_of_voice": "Which brands does AI mention most when people ask about our category?",
    "get_competitor_comparison": "How do we rank against the competitors we track?",
    "get_competitor_visibility_gap": "On which questions does our biggest competitor beat us, and which sources does AI cite there?",
    "get_citation_sources": "Which comparison pages do ChatGPT and Google AI Overviews cite for our prompts?",
    "get_top_cited_urls_for_topic": "What sources does AI cite for our EVALUATION prompts?",
    "get_top_cited_domains": "Which domains are cited most across all our brands?",
    "list_prompts": "Which of our prompts are we losing to competitors in ChatGPT?",
    "get_prompt_performance": "How are we doing on the prompt about enterprise CRM?",
    "get_ai_answers": "What did Perplexity say when asked for the best CRM?",
    "get_sentiment_breakdown": "How does ChatGPT describe our brand: positively or negatively?",
    "get_market_ai_presence": "Does ChatGPT recommend us, before we have set up our own tracking?",
    "list_actions": "What are the three most important things we should do to show up in more AI answers?",
    "get_action": "Show me the brief for our top recommended action.",
    "get_seo_rankings": "Which of our keywords are on page one in Google?",
    "get_site_audit": "What are the most important fixes on our website?",
    "audit_page": "Is example.com ready for AI search?",
}

_EXAMPLE_PARAGRAPH = re.compile(r"^Example( question)?:", re.IGNORECASE)


class MCPError(RuntimeError):
    """The server could not be reached or answered with an error."""


# ---------------------------------------------------------------------------
# The MCP client: just enough Streamable HTTP for initialize and tools/list
# ---------------------------------------------------------------------------


class Client:
    def __init__(self, url: str, token: str | None) -> None:
        self.url = url
        self.token = token
        self.session_id: str | None = None
        self._next_id = 1

    def _post(self, payload: dict[str, Any]) -> tuple[dict[str, str], bytes]:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": PROTOCOL_VERSION,
            "User-Agent": USER_AGENT,
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        request = urllib.request.Request(
            self.url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                return {k.lower(): v for k, v in response.headers.items()}, response.read()
        except urllib.error.HTTPError as e:
            if e.code == 401:
                raise MCPError(
                    f"{self.url} asks for sign-in (HTTP 401). Put an access token in the "
                    "environment variable named by --token-env and run again."
                ) from None
            raise MCPError(f"{self.url} answered HTTP {e.code}.") from None
        except urllib.error.URLError as e:
            raise MCPError(f"Could not reach {self.url}: {e.reason}") from None

    def request(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        request_id = self._next_id
        self._next_id += 1
        headers, body = self._post(
            {"jsonrpc": "2.0", "id": request_id, "method": method, "params": params or {}}
        )
        if headers.get("mcp-session-id"):
            self.session_id = headers["mcp-session-id"]
        for message in _messages(headers.get("content-type", ""), body):
            if message.get("id") != request_id:
                continue
            if "error" in message:
                error = message["error"]
                raise MCPError(f"{method} failed: {error.get('message', error)}")
            return message.get("result", {})
        raise MCPError(f"{method}: no response in the server's reply.")

    def notify(self, method: str) -> None:
        self._post({"jsonrpc": "2.0", "method": method})


def _messages(content_type: str, body: bytes) -> Iterable[dict[str, Any]]:
    """JSON-RPC messages from a JSON body or a text/event-stream body."""
    text = body.decode("utf-8")
    if "text/event-stream" in content_type:
        data: list[str] = []
        for line in text.splitlines() + [""]:
            if line.startswith("data:"):
                data.append(line[5:].lstrip())
            elif not line.strip() and data:
                yield from _as_list(json.loads("\n".join(data)))
                data = []
    elif text.strip():
        yield from _as_list(json.loads(text))


def _as_list(payload: Any) -> list[dict[str, Any]]:
    return payload if isinstance(payload, list) else [payload]


def fetch(url: str, token: str | None) -> tuple[str, list[dict[str, Any]]]:
    """The server's instructions and its full tool list."""
    client = Client(url, token)
    init = client.request(
        "initialize",
        {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {},
            "clientInfo": {"name": "refora-mcp-docs", "version": "1.0"},
        },
    )
    client.notify("notifications/initialized")
    tools: list[dict[str, Any]] = []
    cursor: str | None = None
    while True:
        result = client.request("tools/list", {"cursor": cursor} if cursor else {})
        tools.extend(result.get("tools", []))
        cursor = result.get("nextCursor")
        if not cursor:
            break
    return init.get("instructions", "") or "", tools


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------


def _clean(text: str) -> str:
    """Server prose, typeset for the page."""
    return text.replace(" -- ", " — ").strip()


def _cell(text: str) -> str:
    """Text that is safe inside a Markdown table cell."""
    return _clean(text).replace("|", "\\|").replace("\n", " ")


def _split_description(description: str) -> tuple[str, list[str], str | None]:
    """(summary, other paragraphs, the server's example question)."""
    paragraphs = [p.strip() for p in description.strip().split("\n\n") if p.strip()]
    example = None
    kept = []
    for paragraph in paragraphs:
        if _EXAMPLE_PARAGRAPH.match(paragraph):
            example = paragraph.split(":", 1)[1].strip().strip("'\"")
        else:
            kept.append(paragraph)
    summary = kept[0] if kept else ""
    return summary, kept[1:], example


def _literal(value: Any) -> str:
    return f"`{json.dumps(value)}`"


def _type(schema: dict[str, Any]) -> str:
    """A short, readable type for one JSON Schema."""
    options = schema.get("anyOf")
    if options:
        parts = [_type(option) for option in options if option.get("type") != "null"]
        # "one value or a list of them" reads better than two enums in a row.
        if len(parts) == 2 and parts[1] == f"list of {parts[0]}":
            return f"{parts[0]}, or a list"
        return " or ".join(parts)
    if "enum" in schema:
        return " \\| ".join(_literal(v) for v in schema["enum"])
    kind = schema.get("type", "any")
    if kind == "array":
        return f"list of {_type(schema.get('items', {}))}"
    low, high = schema.get("minimum"), schema.get("maximum")
    if low is not None and high is not None:
        return f"{kind} ({_number(low)}–{_number(high)})"
    if low is not None:
        return f"{kind} (≥ {_number(low)})"
    return kind


def _number(value: float) -> str:
    return str(int(value)) if float(value).is_integer() else str(value)


def _default(schema: dict[str, Any]) -> str:
    if "default" not in schema or schema["default"] is None:
        return "—"
    return _literal(schema["default"])


def _parameters(tool: dict[str, Any]) -> list[str]:
    schema = tool.get("inputSchema") or {}
    properties: dict[str, Any] = schema.get("properties") or {}
    if not properties:
        return ["No parameters."]
    required = set(schema.get("required") or [])
    rows = [
        "| Parameter | Type | Required | Default | Description |",
        "| --- | --- | --- | --- | --- |",
    ]
    ordered = [n for n in properties if n in required] + [n for n in properties if n not in required]
    for name in ordered:
        prop = properties[name]
        rows.append(
            f"| `{name}` | {_type(prop)} | {'yes' if name in required else 'no'} | "
            f"{_default(prop)} | {_cell(prop.get('description', ''))} |"
        )
    return rows


def _no_sign_in(tool: dict[str, Any]) -> bool:
    """True when the tool may be called before the user signs in."""
    schemes = tool.get("securitySchemes") or (tool.get("_meta") or {}).get("securitySchemes") or []
    return any(s.get("type") == "noauth" for s in schemes if isinstance(s, dict))


def _anchor(name: str) -> str:
    return name.lower()


def render(instructions: str, tools: list[dict[str, Any]], *, source: str) -> str:
    by_name = {tool["name"]: tool for tool in tools}
    placed = {name for _, names in SECTIONS for name in names}
    sections = [(title, [n for n in names if n in by_name]) for title, names in SECTIONS]
    extra = [tool["name"] for tool in tools if tool["name"] not in placed]
    if extra:
        sections.append(("Other tools", extra))
    sections = [(title, names) for title, names in sections if names]

    out: list[str] = [
        "<!-- Generated by scripts/gen_tools_doc.py from the server's tools/list. Do not edit by hand. -->",
        "",
        "# Tool reference",
        "",
        f"The Refora MCP server at `{source}` has {len(tools)} tools. Every tool is read-only: "
        "nothing an assistant calls changes your Refora account.",
        "",
        "This page is generated from the server's own `tools/list` response by "
        "[`scripts/gen_tools_doc.py`](../scripts/gen_tools_doc.py). The descriptions below are the "
        "ones your assistant reads.",
        "",
        "## Contents",
        "",
        "| Tool | What it answers |",
        "| --- | --- |",
    ]
    for _, names in sections:
        for name in names:
            line = SUMMARIES.get(name)
            if line is None:
                summary, _, _ = _split_description(by_name[name].get("description", ""))
                line = re.split(r"(?<=\.)\s", _clean(summary), maxsplit=1)[0]
            out.append(f"| [`{name}`](#{_anchor(name)}) | {_cell(line)} |")
    out.append("")

    if instructions.strip():
        out += [
            "## How the server describes itself",
            "",
            "The server sends these instructions to every client when it connects:",
            "",
        ]
        previous = ""
        for line in _clean(instructions).splitlines():
            # A list inside the quote needs a blank quote line before it.
            if line.startswith("- ") and previous.strip() and not previous.startswith("- "):
                out.append(">")
            out.append(f"> {line}" if line.strip() else ">")
            previous = line
        out.append("")

    for title, names in sections:
        out += [f"## {title}", ""]
        for name in names:
            tool = by_name[name]
            summary, details, server_example = _split_description(tool.get("description", ""))
            notes = [f"**{_clean(tool.get('title') or name)}**"]
            annotations = tool.get("annotations") or {}
            if annotations.get("readOnlyHint"):
                notes.append("read-only")
            if annotations.get("openWorldHint"):
                notes.append("reads the public web")
            if _no_sign_in(tool):
                notes.append("works before sign-in")
            out += [f"### `{name}`", "", " · ".join(notes), "", _clean(summary), ""]
            for paragraph in details:
                out += [_clean(paragraph), ""]
            out += _parameters(tool)
            out.append("")
            example = EXAMPLES.get(name)
            if example is None and server_example:
                print(f"note: no example for {name} in EXAMPLES; using the server's.", file=sys.stderr)
                example = server_example
            if example:
                out += [f"**Example question:** “{example}”", ""]
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Command line
# ---------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--url", default=DEFAULT_URL, help=f"MCP endpoint (default {DEFAULT_URL})")
    parser.add_argument(
        "--token-env", default="REFORA_MCP_TOKEN", metavar="NAME",
        help="environment variable holding an access token, if the server requires one "
             "(default REFORA_MCP_TOKEN)",
    )
    parser.add_argument(
        "--from-json", type=Path, metavar="FILE",
        help="render from a saved tools/list result instead of calling the server",
    )
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="output file, or - for stdout")
    parser.add_argument("--check", action="store_true", help="exit 1 if the output file is out of date")
    args = parser.parse_args(argv)

    try:
        if args.from_json:
            saved = json.loads(args.from_json.read_text(encoding="utf-8"))
            instructions, tools = saved.get("instructions", ""), saved.get("tools", [])
        else:
            instructions, tools = fetch(args.url, os.environ.get(args.token_env) or None)
    except MCPError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if not tools:
        print("error: the server returned no tools.", file=sys.stderr)
        return 2

    text = render(instructions, tools, source=args.url)
    if args.out == "-":
        # UTF-8 whatever the console's code page, so the page's dashes survive.
        sys.stdout.buffer.write(text.encode("utf-8"))
        return 0
    out = Path(args.out)
    if args.check:
        current = out.read_text(encoding="utf-8") if out.exists() else ""
        if current != text:
            print(f"{out} is out of date. Run: python scripts/gen_tools_doc.py", file=sys.stderr)
            return 1
        print(f"{out} matches the server ({len(tools)} tools).")
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {out} ({len(tools)} tools).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
