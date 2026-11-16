---
name: refora-page-audit
description: Audit a web page for AI-search readiness with Refora's audit_page tool and turn the result into a prioritised fix list covering AI crawler access in robots.txt, structured data, headings, meta tags, trust signals, llms.txt, the sitemap and a Wikidata entry. Use when the user asks whether a page or site is ready for AI search, why ChatGPT or other assistants might not cite it, or for a GEO or AEO check of a URL. Works for any public page; a Refora workspace is optional.
---

# Page audit to fix list

Turn one `audit_page` result into a short list of fixes, ordered by impact and effort, that a web team can act on.

## Steps

1. **Get the URL.** Ask for it if the user has not given one. A bare domain such as `example.com` audits the homepage.

2. **Run the audit.** Call `audit_page` with `url`. It returns a 0–100 score, an A–F grade, a score per category, the main issues and the raw signals. It works without a Refora workspace.

3. **Read the result in this order:**
   1. **Crawler access.** `signals.ai_crawlers` gives the robots.txt rule for each AI crawler. A blocked crawler is the only issue that can make a page invisible to an assistant on its own. Some crawlers fetch pages for AI search and live answers (for example ChatGPT-User and PerplexityBot); others collect training data (for example GPTBot, Google-Extended, CCBot and Bytespider). Report each one and let the owner decide: blocking training crawlers can be a deliberate choice. For a crawler the audit does not list, such as OAI-SearchBot, check robots.txt by hand.
   2. **Content structure.** One H1, headings in order, answer-first paragraphs that make sense on their own.
   3. **Structured data.** JSON-LD for the organisation and the page type (Product, Article, FAQPage, HowTo and so on).
   4. **Meta and trust signals.** Title, description, canonical, Open Graph; author, about page, contact details.
   5. **Entity presence.** A Wikidata entry helps models connect the brand to facts about it.
   6. **llms.txt and the sitemap.** Low priority. llms.txt is optional and not all assistants read it.

4. **Benchmark (optional).** If the user names competitors, audit one competitor page of the same kind and note where it scores higher.

5. **Connect to real citations (optional).** If the user has a Refora workspace, call `list_workspaces`, then `get_citation_sources` with `owner="own"` to see whether this page is already cited. A page that is never cited and scores well needs better content or links, not technical fixes.

6. **Write the fix list** with the template below. Give each fix:
   - **Priority:** P1 blocks AI access or understanding; P2 improves how the page is read; P3 is polish.
   - **Effort:** S (minutes, config), M (hours, template change), L (days, content work).

   Lead with P1 fixes and S effort within each priority.

## Reading the result

- The score measures the page's readiness to be read and cited. It does not measure how often AI assistants actually mention the brand; that needs a Refora workspace.
- Do not promise that a fix will lead to citations. Say what it removes or improves.
- Re-run the audit after the fixes ship to confirm them.

## Output template

```markdown
# AI-search audit: {url}

**Score:** {score}/100 (grade {grade}) · audited {date}

| Category | Score | Status |
| --- | --- | --- |
| AI crawler access | {x}/{max} | {good / needs work / missing} |
| ... | | |

## Fix list

| Priority | Fix | Why it matters | How | Effort |
| --- | --- | --- | --- | --- |
| P1 | {e.g. allow ChatGPT-User in robots.txt} | {ChatGPT cannot fetch the page to answer} | {the exact robots.txt lines} | S |
| P2 | ... | ... | ... | M |

## Already in good shape

- {signal}
- {signal}

## Next

Re-run the audit after the P1 fixes ship. {If a workspace exists: track whether this page starts to be cited.}
```
