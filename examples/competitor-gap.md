# Sample: competitor gap analysis

> Prompt: "Why does Northpeak beat us in AI answers, and what should we do about it?"
> Skill: `refora-competitor-gap`. All data is invented.

---

## Competitor gap: Acme CRM vs Northpeak, last 30 days

**Summary:** Northpeak wins on agency and invoicing questions. In every one of them, AI cites the same best-of list and a comparison page that describe Northpeak's built-in invoicing; nothing AI cites says Acme has it.

| | Visibility | Rank |
| --- | --- | --- |
| Northpeak | 47% | #1 |
| Acme CRM | 36% | #2 |

### Where Northpeak wins

| Prompt | Northpeak | Acme CRM | Gap | Models favouring Northpeak |
| --- | --- | --- | --- | --- |
| "best CRM for small agencies" | 75% | 25% | 50 pp | ChatGPT, Gemini |
| "CRM with built-in invoicing" | 63% | 19% | 44 pp | all five |
| "alternatives to spreadsheets for client tracking" | 58% | 33% | 25 pp | Perplexity |

### Why: what the answers rely on

- **Sources:** crm-reviews.example/best-crm-for-agencies (a best-of list) is cited on all three prompts. saas-guide.example/northpeak-vs-fieldstone (a comparison page) is cited on two. Neither mentions Acme.
- **Framing:** ChatGPT: "Northpeak is often recommended for agencies because it bundles invoicing with pipeline tracking."
- **Missing for Acme CRM:** Acme supports invoicing through an integration, but no page AI cites says so, and acme.example has no page about it.

### Actions, highest impact first

1. Publish an "Invoicing in Acme CRM" page that answers the question in its first paragraph. Closes the gap on 2 prompts; evidence: invoicing is a deciding criterion in 7 of the 9 answers read.
2. Ask crm-reviews.example to review Acme for its agencies list. Cited on all 3 gap prompts.
3. Offer saas-guide.example data for a three-way comparison. Cited on 2 gap prompts.

*Visibility is the share of AI answers that mention a brand. Gaps are in percentage points. Window: 17 October–16 November 2026.*
