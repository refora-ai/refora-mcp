---
name: refora-competitor-gap
description: Analyse why competitors are mentioned more often than a brand in AI answers, using Refora data. Finds the prompts where each leading competitor wins, the AI models that favour it, the sources AI cites there and how the answers frame it, then turns that into a ranked action list. Use when the user asks why a competitor beats them in ChatGPT, Gemini or other AI answers, where they lose, or how to close the gap. Requires the Refora MCP server.
---

# Competitor gap analysis

Explain where and why competitors win in AI answers, with evidence, and end with actions ranked by expected impact.

## Steps

1. **Pick the workspace.** Call `list_workspaces` and confirm the brand with the user if there is more than one. Use names, not ids.

2. **Find who leads.** Call `get_competitor_comparison` with `days=30` and `competitor_limit=10`. Keep the competitors ranked above the brand. If the user named a competitor, use that one. If the brand leads everyone, say so and analyse the closest competitor instead.

3. **Find the gaps.** For each of the top one to three competitors, call `get_competitor_visibility_gap` with `competitor_name` exactly as step 2 listed it, `days=30`, `prompt_limit=10` and `min_gap_percent=10`. Each result is a prompt where the competitor appears in at least 10 percentage points more answers, with the models that favour it and the URLs AI cites there (the brand's own pages are left out).
   - If nothing comes back, lower `min_gap_percent` to 5 before concluding there is no gap.

4. **Go deep on the biggest gaps.** For the two or three prompts with the largest gap:
   - Call `get_prompt_performance` with `prompt_text` set to the prompt's text as returned. Note per-model visibility and the cited URLs.
   - Call `get_ai_answers` with the same `prompt_text`, `brand_name` set to the competitor and `limit=3`. Read how the answers introduce the competitor: the criteria, claims and sources they lean on.

5. **Compare framing (optional).** Call `get_sentiment_breakdown` for the brand and with `brand_name` set to the competitor. Report a difference only if it is large and both sides have enough answers.

6. **Find the pattern.** Across all gaps, group the cited URLs by domain and by kind of page (comparison, best-of list, review, documentation, forum). The domains that recur across several gap prompts are the strongest levers.

7. **Write the analysis** with the template below.

## Reading the numbers

- A **gap** is in percentage points of answers: the competitor appears in 62% of answers, the brand in 20%, so the gap is 42 pp.
- Visibility is the share of AI answers that mention a brand. `null` means nothing to measure; never report it as 0%.
- A gap seen in one model only is a model-specific problem (often that model's sources). A gap in every model is a category-level problem.
- Small samples mislead. Show the number of answers next to any per-model figure under about 10.
- Explanations are hypotheses. Tie each one to a cited URL or a quoted answer, and say so when the evidence is thin.

## Output template

```markdown
# Competitor gap: {Brand} vs {Competitor}, last 30 days

**Summary:** {two sentences: where the brand loses, and the single biggest reason}

| | Visibility | Rank |
| --- | --- | --- |
| {Competitor} | {x}% | #{n} |
| {Brand} | {y}% | #{m} |

## Where {Competitor} wins

| Prompt | {Competitor} | {Brand} | Gap | Models favouring {Competitor} |
| --- | --- | --- | --- | --- |
| "{prompt text}" | {x}% | {y}% | {z} pp | {models} |

## Why: what the answers rely on

- **Sources:** {domains that recur across gap prompts, and what kind of pages they are}
- **Framing:** {how answers describe the competitor; one short quote with the model named}
- **Missing for {Brand}:** {what the cited pages and answers say that the brand's content does not}

## Actions, highest impact first

1. {action} — closes the gap on {n} prompts; evidence: {source or quote}
2. {action}
3. {action}

*Visibility is the share of AI answers that mention a brand. Gaps are in percentage points. Window: {start}–{end}.*
```
