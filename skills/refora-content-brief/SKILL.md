---
name: refora-content-brief
description: Write a content brief for a page meant to be cited and recommended in AI answers, based on Refora data about prompts where a brand is weak. Reads which pages AI cites for those prompts, what the answers actually say and which page formats win, then specifies the format, outline, facts to cover, sources and structured data. Use when the user asks what content to create for AI search, for a brief to close a citation gap, or how to get recommended for a set of questions. Requires the Refora MCP server.
---

# Content brief from citation gaps

Specify one page that answers the questions where the brand is missing from AI answers, modelled on what AI already cites for those questions.

## Steps

1. **Pick the workspace.** Call `list_workspaces`. Use names, not ids.

2. **Choose the target prompts.** Use the prompts the user gives. Otherwise:
   - Call `get_competitor_comparison` with `days=30`, then `get_competitor_visibility_gap` for the leading competitor with `prompt_limit=10`.
   - Pick two to five prompts that ask the same underlying question. One page should answer them all; if they need different pages, write one brief per group.

3. **What AI cites for them.** For each target prompt, call `get_prompt_performance` with its `prompt_text`. Collect the cited URLs and per-model visibility.

4. **What AI cites for the topic.** If the prompts share a topic, call `get_top_cited_urls_for_topic` with `topic` and `url_limit=20`. If you do not know the topic name, call it with your best guess: an unknown topic returns the list of topics that exist. Note which `page_type` dominates (comparison, listicle, how_to_guide, article). That is the format to match.

5. **What the answers say.** For the main prompt, call `get_ai_answers` with `prompt_text` and `limit=5`. Note the criteria the answers use, the facts they repeat, the brands they name and how they structure the answer. Do not copy their wording.

6. **Improve or create.** Call `get_citation_sources` with `owner="own"`. If a page on the brand's site is already cited for related prompts, brief an update to that page instead of a new one.

7. **Write the brief** with the template below.

## Rules for the brief

- Match the dominant cited format. If AI cites comparison pages for these prompts, a blog essay will not compete.
- Every factual claim in the outline must have a source to support it: a cited URL, the brand's own documentation, or data the brand owns.
- Keep Refora's numbers in the "Why this page" section. They are for the team, not for the page's readers.
- Answer the question in the first paragraph. Models quote passages that make sense on their own.

## Reading the numbers

- Visibility is the share of AI answers that mention the brand; `null` means nothing to measure, never 0%.
- Citation counts read as "N citations in M runs". A page cited by several models is a stronger model to follow than one cited often by a single model.

## Output template

```markdown
# Content brief: {working title}

## Why this page

{Brand} appears in {x}% of AI answers to these prompts; {Competitor} appears in {y}%. AI cites {page type} pages for them, mainly {domains}. Source: Refora, {start}–{end}.

## Target prompts

- "{prompt 1}"
- "{prompt 2}"

## Page

- **Format:** {comparison page / best-of list / how-to guide / product page}
- **Update or new:** {URL to update, or proposed slug}
- **Reader and intent:** {who asks these prompts and what they need to decide}
- **Angle:** {what only {Brand} can say credibly}

## Outline

1. **H1:** {title that states the answer}
2. **Opening answer (40–60 words):** {the direct answer}
3. **H2:** {section} — covers {criterion the answers use}; source: {URL}
4. **H2:** {comparison table: rows, columns}
5. **H2:** {FAQ: questions taken from the prompts}

## Must cover

- {fact or criterion the answers repeat, with its source}

## Sources to cite

- {URL}: {what it supports}

## Structured data and technical

- JSON-LD: {Article / Product / FAQPage / HowTo}
- {internal links to and from the page}

## Success measure

Visibility on the target prompts in Refora, compared before and four weeks after publishing.
```
