# Refora MCP server

[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Refora-0098FF)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522refora%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.refora.ai%252Fmcp%2522%257D)
[![Install in VS Code Insiders](https://img.shields.io/badge/VS_Code_Insiders-Install_Refora-24bfa5)](https://vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522refora%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.refora.ai%252Fmcp%2522%257D)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-ai.refora%2Frefora-2F4BFF)](https://registry.modelcontextprotocol.io/v0.1/servers?search=ai.refora)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![CI](https://github.com/refora-ai/refora-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/refora-ai/refora-mcp/actions/workflows/ci.yml)

Connect Claude, ChatGPT, GitHub Copilot, Cursor, Codex or any other MCP client to [Refora](https://refora.ai), and ask how visible your brand is in AI answers, which competitors AI recommends instead, and which sources it cites.

```text
https://mcp.refora.ai/mcp
```

This repository holds everything you need to use the hosted server: setup for each client, a [tool reference](docs/tools.md), ready-made [skills](skills/README.md) for common workflows, [examples](examples/README.md), and the server's [MCP Registry entry](server.json). The server itself is a hosted service; its source is not part of this repository.

## What Refora is

Refora measures how often AI assistants mention a brand when buyers ask about its category. For each brand, Refora asks a fixed set of questions (prompts) to ChatGPT, Perplexity, Gemini, Claude, Mistral, Google AI Overviews and Google AI Mode on a schedule, and records which brands each answer mentions and which sources it cites. The result is a measurable view of AI search: visibility, share of voice, competitors, cited sources and sentiment, per AI model and over time.

## What your assistant can do with it

| Ask | What you get |
| --- | --- |
| "How visible are we in AI answers this month, and which model mentions us least?" | Visibility overall and per AI model, with the change from the previous period |
| "Which competitors does AI mention more than us, and on which questions?" | A competitor ranking and the prompts where each one wins |
| "Which websites do ChatGPT and Perplexity cite about our category?" | The domains and pages AI cites, by model, page type and site owner |
| "What did ChatGPT actually say when asked for the best tool in our category?" | The answers themselves, with the brands they mention and the URLs they cite |
| "How do AI assistants describe us: positive, neutral or negative?" | Sentiment per model, with short excerpts |
| "Is example.com ready for AI search?" | A 0–100 readiness score for any public page, with the issues to fix |

The server has 20 read-only tools; see the [tool reference](docs/tools.md).

## Server details

| | |
| --- | --- |
| Endpoint | `https://mcp.refora.ai/mcp` |
| Transport | Streamable HTTP |
| Authentication | OAuth 2.1 with PKCE, scope `mcp:read` |
| Registry name | `ai.refora/refora` in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=ai.refora) |
| Access | Read-only, scoped to one Refora organization |
| Documentation | [refora.ai/docs/mcp](https://refora.ai/docs/mcp) |

## Connect

You need a Refora account. If you don't have one, you can create a free account during sign-in. When you connect, you choose which Refora organization the connection may read.

### Claude (claude.ai, Claude Desktop and mobile)

1. Open **Customize → Connectors** (**Settings → Connectors** links there) and choose **Add → Add custom connector**.
2. Name: `Refora`. MCP server URL: `https://mcp.refora.ai/mcp`. Choose **Continue**, keep the detected sign-in options and choose **Add**.
3. Choose **Connect**, sign in to Refora, pick the organization and choose **Allow**.
4. In a chat, open the tools menu, make sure Refora is on, and ask a question.

On Claude Team and Enterprise, an Owner adds the connector once under **Organization settings → Connectors**; each member then connects with their own Refora account.

### Claude Code

```sh
claude mcp add --transport http refora https://mcp.refora.ai/mcp
claude mcp login refora
```

### ChatGPT

1. In ChatGPT on the web, open **Plugins** in the sidebar and choose **Add → Add custom MCP server**.
2. Name: `Refora`. Server URL: `https://mcp.refora.ai/mcp`. Keep **Authentication** on **OAuth**, tick **I understand and want to continue**, and choose **Create as a plugin**.
3. Choose **Connect Refora**, sign in to Refora, pick the organization and choose **Allow**.
4. Open Refora under **Plugins** and choose **Try in chat**.

On ChatGPT Business and Enterprise, an admin may need to allow the app for your workspace first.

### VS Code and GitHub Copilot

Click **[Install in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522refora%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.refora.ai%252Fmcp%2522%257D)** (or [VS Code Insiders](https://vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522refora%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fmcp.refora.ai%252Fmcp%2522%257D)), then sign in when VS Code asks. Refora's tools are then available to GitHub Copilot in agent mode.

To share the server with everyone who opens a project, add `.vscode/mcp.json` to it (this repository has [one](.vscode/mcp.json)):

```json
{
  "servers": {
    "refora": {
      "type": "http",
      "url": "https://mcp.refora.ai/mcp"
    }
  }
}
```

### Cursor

Add Refora to `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "refora": {
      "url": "https://mcp.refora.ai/mcp"
    }
  }
}
```

Cursor asks you to sign in the first time it uses the server. If it doesn't, open the MCP servers list in Cursor's settings and connect Refora there.

### Codex

```sh
codex mcp add refora --url https://mcp.refora.ai/mcp
codex mcp login refora
```

Or add it to `~/.codex/config.toml`, then run `codex mcp login refora`:

```toml
[mcp_servers.refora]
url = "https://mcp.refora.ai/mcp"
```

The Codex CLI, IDE extension and ChatGPT desktop app share this configuration.

### Microsoft Copilot Studio

Coming soon: Refora as a connector in the Copilot Studio tool catalog. The connector definition is in [`connectors/power-platform/`](connectors/power-platform/README.md).

### Other MCP clients

Add a remote MCP server with the URL `https://mcp.refora.ai/mcp` and the Streamable HTTP transport, and sign in when asked. Clients that support the MCP authorization spec discover everything else from the server.

## Sign-in and permissions

- **OAuth 2.1 with PKCE (S256).** Your client opens Refora's sign-in page; you sign in to Refora and approve the connection. There is no API key to copy.
- **One scope: `mcp:read`.** It lets the client read the workspaces of the one organization you picked. It cannot change anything.
- **New to Refora?** You can create a free account during sign-in.
- **Client registration** is automatic: the server supports Client ID Metadata Documents and Dynamic Client Registration. The authorization server's metadata is at `https://api.refora.ai/.well-known/oauth-authorization-server`.
- **Disconnect** at any time by removing the connector in your client. Changing your Refora password ends every connection your account approved, and a person removed from an organization loses access at once.

## Data and privacy

Every tool is read-only, and each connection is scoped to one Refora organization: an assistant can read that organization's data and nothing else, and can never change it. When you ask a question, Refora sends the assistant only the data needed to answer; your assistant's provider then processes it under its own terms. See Refora's [privacy policy](https://refora.ai/privacy).

## Skills

Agent Skills turn the tools into repeatable workflows. Each one tells your assistant which tools to call in what order, how to read the numbers, and how to format the result.

| Skill | What it produces |
| --- | --- |
| [`refora-weekly-report`](skills/refora-weekly-report/SKILL.md) | A one-page weekly AI visibility report |
| [`refora-competitor-gap`](skills/refora-competitor-gap/SKILL.md) | Where and why competitors win in AI answers, with actions |
| [`refora-outreach-list`](skills/refora-outreach-list/SKILL.md) | A ranked list of third-party pages to get included on |
| [`refora-page-audit`](skills/refora-page-audit/SKILL.md) | A prioritised fix list for one page's AI-search readiness |
| [`refora-content-brief`](skills/refora-content-brief/SKILL.md) | A content brief for prompts where the brand is missing |

Install them in Claude Code, GitHub Copilot or Codex by copying the folders; see [skills/README.md](skills/README.md).

## Reading the numbers

- **Visibility** is the share of AI answers that mention a brand. **Share of voice** is a brand's share of all brand mentions. They answer different questions.
- **`null` means there was nothing to measure** in the window: no answers yet, or no brand set up. It is never 0%.
- Results cover the **last 30 days** by default, up to 90. A change compares the window with the window of the same length just before it, in percentage points.
- Refora runs its prompts on a schedule, so a window shorter than a week can be empty.
- A workspace whose own prompts are not tracked yet returns **market data** from an external index of AI answers instead. It is a different measurement and is labelled as such.

## Repository contents

```text
.
├── server.json                  MCP Registry entry (ai.refora/refora)
├── docs/tools.md                Tool reference, generated from the live server
├── skills/                      Agent Skills for common workflows
├── examples/                    Example prompts and sample outputs (invented data)
├── connectors/power-platform/   Microsoft Copilot Studio connector definition
├── scripts/
│   ├── gen_tools_doc.py         Regenerates docs/tools.md from tools/list
│   ├── check_skills.py          Validates skill front matter
│   └── validate_server_json.py  Validates server.json against the registry schema
└── .vscode/mcp.json, .cursor/mcp.json   Project configuration for VS Code and Cursor
```

## Support and security

- Questions and help: [support@refora.ai](mailto:support@refora.ai)
- Bugs and suggestions for this repository: open an issue.
- Security: see [SECURITY.md](SECURITY.md).

## License

The contents of this repository are released under the [MIT License](LICENSE). The Refora service is governed by Refora's [terms](https://refora.ai/terms).
