#!/usr/bin/env python3
"""Validate server.json for the official MCP Registry.

1. Against the JSON Schema its ``$schema`` names (fetched from
   static.modelcontextprotocol.io).
2. With the registry's own validator, ``POST /v0.1/validate``, which also
   applies the registry's rules beyond the schema. No sign-in is needed, and
   nothing is published.

    pip install jsonschema
    python scripts/validate_server_json.py
    python scripts/validate_server_json.py --skip-registry   # schema only, offline after the fetch
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

try:
    import jsonschema
except ImportError:  # pragma: no cover - CI installs it
    sys.exit("validate_server_json.py needs jsonschema: pip install jsonschema")

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_VALIDATE = "https://registry.modelcontextprotocol.io/v0.1/validate"
USER_AGENT = "refora-mcp-ci/1.0 (+https://github.com/refora-ai/refora-mcp)"
TIMEOUT_SECONDS = 30


def _request(url: str, body: bytes | None = None) -> bytes:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=body, headers=headers, method="POST" if body else "GET")
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return response.read()


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate server.json for the MCP Registry.")
    parser.add_argument("path", nargs="?", default=str(ROOT / "server.json"))
    parser.add_argument("--skip-registry", action="store_true", help="only validate against the schema")
    args = parser.parse_args()

    raw = Path(args.path).read_bytes()
    server = json.loads(raw)
    schema_url = server.get("$schema")
    if not schema_url:
        print("server.json has no $schema.", file=sys.stderr)
        return 1

    schema = json.loads(_request(schema_url))
    validator = jsonschema.Draft7Validator if "draft-07" in schema.get("$schema", "") else jsonschema.Draft202012Validator
    errors = sorted(validator(schema).iter_errors(server), key=lambda e: list(e.path))
    if errors:
        for error in errors:
            where = "/".join(str(p) for p in error.path) or "(root)"
            print(f"schema: {where}: {error.message}")
        return 1
    print(f"schema: ok ({schema_url})")

    if args.skip_registry:
        return 0
    try:
        result = json.loads(_request(REGISTRY_VALIDATE, raw))
    except urllib.error.HTTPError as e:
        print(f"registry: HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:500]}")
        return 1
    except urllib.error.URLError as e:
        print(f"registry: could not reach {REGISTRY_VALIDATE}: {e.reason}", file=sys.stderr)
        return 1
    if not result.get("valid"):
        for issue in result.get("issues") or []:
            print(f"registry: {json.dumps(issue)}")
        return 1
    print("registry: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
