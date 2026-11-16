# Skills

Five [Agent Skills](https://agentskills.io) that turn Refora's MCP tools into repeatable workflows. Each skill is a folder with a `SKILL.md`: the steps, which tools to call in what order, how to read the numbers, and an output template.

| Skill | What it produces | Main tools |
| --- | --- | --- |
| [`refora-weekly-report`](refora-weekly-report/SKILL.md) | A one-page weekly AI visibility report | `get_visibility_score`, `get_visibility_trend`, `get_competitor_comparison` |
| [`refora-competitor-gap`](refora-competitor-gap/SKILL.md) | Where and why competitors win in AI answers, with actions | `get_competitor_visibility_gap`, `get_prompt_performance`, `get_ai_answers` |
| [`refora-outreach-list`](refora-outreach-list/SKILL.md) | A ranked list of third-party pages to get included on | `get_citation_sources`, `get_competitor_visibility_gap` |
| [`refora-page-audit`](refora-page-audit/SKILL.md) | A prioritised fix list for one page's AI-search readiness | `audit_page` |
| [`refora-content-brief`](refora-content-brief/SKILL.md) | A content brief for prompts where the brand is missing | `get_top_cited_urls_for_topic`, `get_ai_answers` |

All skills except `refora-page-audit` need the Refora MCP server connected; see [Connect](../README.md#connect). `refora-page-audit` works on any public page.

## Install

Copy the skill folders you want into the folder your assistant reads skills from.

| Assistant | Personal (all projects) | One project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| GitHub Copilot in VS Code | `~/.copilot/skills/` | `.github/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` |

For example, to install all five for Claude Code on macOS or Linux:

```sh
git clone https://github.com/refora-ai/refora-mcp.git
cp -R refora-mcp/skills/refora-* ~/.claude/skills/
```

In the Claude apps, zip one skill folder and upload it where Claude's settings let you add skills.

Your assistant picks a skill when your request matches its description. You can also ask for one by name, for example "Use the refora-weekly-report skill for our main brand."

## Writing a skill

Each `SKILL.md` starts with YAML front matter holding `name` (lowercase letters, digits and hyphens, the same as the folder name, at most 64 characters) and `description` (what the skill does and when to use it, at most 1,024 characters). CI checks both. See [CONTRIBUTING.md](../CONTRIBUTING.md).
