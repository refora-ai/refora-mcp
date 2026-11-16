---
name: refora-weekly-report
description: Write a weekly AI visibility report for a brand from Refora data, covering visibility per AI model, week-over-week change, competitor ranking, share of voice and the sources AI cites. Use when the user asks for a weekly report, status update, digest or "how did we do this week" in AI search. Requires the Refora MCP server.
---

# Weekly AI visibility report

Produce a one-page report a marketing lead can read in two minutes: what changed in AI answers this week, why it matters, and what to do next.

## Before you start

- You need the Refora MCP server connected (`https://mcp.refora.ai/mcp`).
- Every tool is read-only. Nothing in this workflow changes the account.

## Steps

1. **Pick the workspace.** Call `list_workspaces`. If there is more than one and the user named none, ask which brand. Refer to workspaces by name, never by id.
   - `data_source` is `own_tracking`: continue.
   - `data_source` is `market_data`: the brand's own prompts are not tracked yet. Run `get_market_ai_presence` instead, label every number as market data, and stop after a short summary.
   - `data_source` is `none`: tell the user there is nothing to report yet, and call `get_account` for how to set up tracking.

2. **Headline numbers.** Call `get_visibility_score` with `days=7`. This gives this week's visibility, the change in percentage points against the 7 days before, and one row per AI model.
   - Refora re-runs prompts on a schedule, often weekly. If the overall visibility is `null` or a model has very few answers, call it again with `days=28` and say in the report that you used a four-week window.

3. **Trend.** Call `get_visibility_trend` with `days=56` and `resolution="week"` for the last eight weeks. A week with a `null` value had no answers; show it as "no data", not as a dip.

4. **Competitors.** Call `get_competitor_comparison` with the same window as step 2 and `competitor_limit=5`. Note the brand's rank and the brand directly above it.

5. **Share of voice.** Call `get_share_of_voice` with the same window. Look for brands the models name that the user does not track yet; a new name near the top is worth flagging.
   - Only visibility comes with a change built in. To show movement in rank or share of voice, call steps 4 and 5 again with `start_date` and `end_date` set to the previous window; otherwise leave the change cell as "—".

6. **Sources.** Call `get_citation_sources` with the same window, `domain_limit=5` and `url_limit=5`. Note the share of citations that go to the brand's own site and the top third-party domains.

7. **One example answer (optional).** Call `get_ai_answers` with `brand_mentioned=false`, `limit=3` and the same window. Quote one short passage from an answer that recommends others but not the brand. Quote at most two sentences.

8. **Write the report** with the template below. Keep it under 400 words.

## Reading the numbers

- **Visibility** is the share of AI answers that mention the brand. **Share of voice** is the brand's share of all brand mentions. They answer different questions; never compare one with the other.
- A change is in **percentage points** (pp): 40% to 46% is +6 pp, not +15%.
- **`null` means there was nothing to measure** (no answers in the window, or no brand set up). Write "no data". Never write 0%.
- Per-model rows carry the number of answers. With fewer than about 10 answers, say so next to the number instead of drawing conclusions from it.
- A `market_data` block is a different measurement from an external index. Never mix it with the workspace's own numbers without labelling it.

## Output template

```markdown
# AI visibility: {Brand}, week of {date}

**Headline:** {one sentence: the most important change and its likely cause}

| Metric | This week | Change |
| --- | --- | --- |
| Visibility (all models) | {x}% | {±y} pp |
| Rank among tracked brands | #{n} of {m} | {up/down/same, or —} |
| Share of voice | {x}% | {±y} pp, or — |

## By AI model

| Model | Visibility | Answers | Change |
| --- | --- | --- | --- |
| ChatGPT | {x}% | {n} | {±y} pp |
| ... | | | |

Weakest model: {model} ({x}%).

## Last eight weeks

{week: value, ...; "no data" for empty weeks; one sentence on the direction}

## Competitors

{who leads, who moved, any new brand AI started naming}

## Sources AI cites

{own-site share; top three third-party domains; anything new}

## Next steps

1. {action tied to a finding above}
2. {action}
3. {action}

*Window: {start}–{end}. Visibility is the share of AI answers that mention {Brand}. "No data" means nothing to measure, not zero.*
```
