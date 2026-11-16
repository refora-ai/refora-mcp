# Sample: content brief from citation gaps

> Prompt: "Write a content brief for the questions where we're missing from AI answers."
> Skill: `refora-content-brief`. All data is invented.

---

## Content brief: Invoicing in Acme CRM

### Why this page

Acme CRM appears in 19% of AI answers to invoicing questions; Northpeak appears in 63%. AI cites comparison pages and best-of lists for them, mainly crm-reviews.example and saas-guide.example. Source: Refora, 17 October–16 November 2026.

### Target prompts

- "CRM with built-in invoicing"
- "best CRM for small agencies"
- "can I send invoices from my CRM"

### Page

- **Format:** feature page with a comparison table. Comparison pages dominate the citations for these prompts.
- **Update or new:** new, `/features/invoicing`
- **Reader and intent:** owners of agencies with 5–50 staff, deciding whether one tool can replace a CRM plus an invoicing app.
- **Angle:** invoicing that starts from the deal, so nothing is typed twice.

### Outline

1. **H1:** Invoicing in Acme CRM: send invoices straight from a deal
2. **Opening answer (40–60 words):** Yes. Acme CRM creates an invoice from any won deal, with line items, tax and a payment link, and sends it through the accounting app you already use.
3. **H2:** How invoicing works: covers "built-in vs integration", the criterion the answers use most; source: Acme's own documentation
4. **H2:** Acme CRM, Northpeak and Fieldstone compared: rows for invoicing, payment links, accounting sync and price per user
5. **H2:** FAQ: one question per target prompt

### Must cover

- Which accounting apps it syncs with (named in 4 of the 5 answers read).
- Whether payment links are included or cost extra.

### Sources to cite

- Acme's invoicing documentation: feature facts.
- A public pricing page for each compared product: the comparison rows.

### Structured data and technical

- JSON-LD: SoftwareApplication with an Offer, and FAQPage for the FAQ
- Link from the pricing page and the agencies landing page

### Success measure

Visibility on the three target prompts in Refora, before and four weeks after publishing.
