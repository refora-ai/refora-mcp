# Contributing

Thanks for helping improve the Refora MCP kit. This repository holds documentation, skills, examples and client configuration for the hosted Refora MCP server. The server's source is not here, so changes to tool behaviour go to [support@refora.ai](mailto:support@refora.ai) instead.

## What we welcome

- Fixes to setup steps for a client, or steps for a client we don't cover yet.
- New skills, or improvements to existing ones, that solve a real workflow with Refora's tools.
- Corrections to examples and documentation.

Open an issue first for anything larger than a small fix, so we can agree on the approach.

## Ground rules

- **No real customer data.** Examples use invented brands and domains ending in `.example`.
- **No secrets.** Never commit a token or key. Scripts read credentials from environment variables.
- **Don't edit `docs/tools.md` by hand.** It is generated: run `python scripts/gen_tools_doc.py`.
- **Plain, precise English.** Say what a number means; `null` is "no data", never 0%.

## Skills

A skill is a folder under `skills/` with a `SKILL.md` that starts with front matter:

```yaml
---
name: refora-example-skill
description: What the skill does and when to use it, in one or two sentences.
---
```

- `name`: lowercase letters, digits and hyphens, the same as the folder name, at most 64 characters. Prefix it with `refora-`.
- `description`: at most 1,024 characters. Say when the assistant should use the skill.
- The body lists the steps, which tools to call in what order, how to read the results, and an output template.

## Checks

CI runs on every pull request. To run the same checks locally:

```sh
pip install pyyaml jsonschema
npx markdownlint-cli2 "**/*.md"
python scripts/check_skills.py
python scripts/validate_server_json.py
python scripts/gen_tools_doc.py --check
```

Links are checked in CI with [lychee](https://github.com/lycheeverse/lychee).
