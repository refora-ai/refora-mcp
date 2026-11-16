---
name: refora-outreach-list
description: Build a prioritised outreach list of third-party web pages that AI models cite in a brand's category, such as best-of lists, comparison pages, reviews and articles, where competitors are present and the brand is not. Uses Refora citation data. Use when the user asks which sites to pitch, where to get listed, which pages AI trusts in their space, or for a digital PR or link-building list for AI search. Requires the Refora MCP server.
---

# Citation-source outreach list

AI assistants recommend brands that the pages they cite recommend. This workflow finds those pages and ranks them by how much getting included would move the brand's visibility.

## Steps

1. **Pick the workspace.** Call `list_workspaces`. Note the brand's name and domain. Use names, not ids.

2. **Find the competitors.** Call `get_competitor_comparison` with `days=30`. Take the top three competitors by visibility.

3. **Pages cited around each competitor.** For each competitor, call `get_citation_sources` with `brand_name` set to the competitor, `owner="other"`, `days=30`, `url_limit=50` and `domain_limit=20`. These are third-party pages cited in answers that mention that competitor.

4. **Pages cited around the brand.** Call `get_citation_sources` with `brand_name` set to the brand, `owner="other"` and the same window and limits.

5. **The gap list.** Keep the URLs from step 3 that do not appear in step 4. A page cited next to two or three competitors but never next to the brand is a strong target.

6. **Add the gap prompts' sources.** Call `get_competitor_visibility_gap` for the top competitor with `days=30` and `prompt_limit=20`. Mark any URL from step 5 that is also cited on those prompts; those pages sit exactly where the brand loses.

7. **Focus on pages that list brands.** Call `get_citation_sources` with `owner="other"`, `page_type=["listicle", "comparison"]` and `url_limit=50`. Best-of lists and comparison pages are the easiest asks: they already name several brands.

8. **Score and write the list** with the template below. Score each page:
   - **Reach:** citations and the number of AI models citing it (`citations_by_model`).
   - **Gap:** how many competitors it is cited next to, and whether it appears on gap prompts.
   - **Ease:** best-of list or comparison page (easier) versus editorial article (harder).

   Keep the top 15 to 25 pages.

## Reading the numbers

- Counts read as "N citations in M runs" (`per_model` gives the runs). Prefer pages cited by several models over a page cited many times by one.
- A URL is a page: tracking tags and `#fragments` are already removed, so each page is one row.
- `brand_name` filters answers that mention the brand. It does not tell you whether the page itself mentions the brand. Open each page before contacting anyone.
- A page with `page_type` `null` is not classified yet; it is still a valid target.
- For forums and community sites, recommend genuine participation, never posting as a customer or hiding the affiliation.

## Output template

```markdown
# Outreach list: {Brand}, from AI citations, last 30 days

**How to read this:** each page is cited by AI models in answers that mention {competitors} but not in answers that mention {Brand}.

| # | Page | Type | Cited by | Citations | Cited next to | On gap prompts | Ask |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [{title or path}]({url}) | best-of list | ChatGPT, Perplexity | 14 in 9 runs | {Competitor A}, {Competitor B} | yes | Get added to the list |
| 2 | ... | comparison | ... | ... | ... | ... | Ask for a column / row |

## By domain

{domains with several pages on the list, and one line on the relationship to pursue}

## Notes

- Verify each page is current and does not already include {Brand}.
- {anything unusual: a page cited by one model only, a forum thread, a page about a different market}

*Source: Refora citation data, {start}–{end}. Pages on {Brand}'s own and competitors' sites are excluded.*
```
