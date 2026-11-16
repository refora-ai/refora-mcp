# Sample: page audit to fix list

> Prompt: "Audit our pricing page for AI search and prioritise the fixes."
> Skill: `refora-page-audit`. All data is invented.

---

## AI-search audit: `https://acme.example/pricing`

**Score:** 50/100 (grade C) · audited 16 November 2026

| Category | Score | Status |
| --- | --- | --- |
| Content structure | 12/20 | needs work |
| Structured data | 0/15 | missing |
| AI crawler access | 9/15 | needs work |
| Content freshness | 10/10 | good |
| llms.txt | 0/5 | missing |
| Entity presence (Wikidata) | 0/10 | missing |
| Trust signals (E-E-A-T) | 6/10 | needs work |
| Meta tags | 9/10 | good |
| Links and social profiles | 4/5 | good |

### Fix list

| Priority | Fix | Why it matters | How | Effort |
| --- | --- | --- | --- | --- |
| P1 | Allow ChatGPT-User and PerplexityBot in robots.txt | Both are blocked, so ChatGPT and Perplexity cannot fetch the page to answer | Remove `Disallow: /` from their `User-agent` groups | S |
| P1 | Add Product and Offer JSON-LD | Models cannot read plan names and prices reliably from the table | One JSON-LD block per plan in the page template | M |
| P2 | Put a one-sentence answer above the pricing table | Models quote passages that stand on their own | "Acme CRM costs from $12 per user per month, billed annually." | S |
| P2 | Fix the heading order | The page jumps from H1 to H4 | Use H2 for each plan | S |
| P3 | Create a Wikidata entry for Acme CRM | Helps models tie the brand to facts about it | Follow Wikidata's notability guidelines | M |
| P3 | Add /llms.txt | Optional; some assistants read it | A short index of key pages | S |

### Already in good shape

- Updated this month: a strong freshness signal.
- Title, description and canonical tags are complete.

### Next

Re-run the audit after the P1 fixes ship, then watch in Refora whether ChatGPT and Perplexity start citing the page.
