# Example prompts

Ask in plain language. The assistant picks the tools; the tool names are listed so you know what to expect.

## How visible are we?

| Ask | Tools the assistant uses |
| --- | --- |
| "How visible is Acme CRM in AI answers this month, and which AI model mentions us least?" | `get_visibility_score` |
| "How has our visibility changed week by week over the last 90 days?" | `get_visibility_trend` |
| "Which brands does AI mention most when people ask about CRM software?" | `get_share_of_voice` |
| "How does ChatGPT describe Acme CRM: positively or negatively?" | `get_sentiment_breakdown` |

## How do we compare?

| Ask | Tools the assistant uses |
| --- | --- |
| "How do we rank against the competitors we track?" | `get_competitor_comparison` |
| "On which questions does Northpeak beat us, and what does AI cite for them?" | `get_competitor_visibility_gap` |
| "How are we doing on the prompt about CRM for small agencies?" | `get_prompt_performance` |

## What does AI read and cite?

| Ask | Tools the assistant uses |
| --- | --- |
| "Which comparison pages do ChatGPT and Google AI Overviews cite for our prompts?" | `get_citation_sources` |
| "What sources does AI cite for our EVALUATION prompts?" | `get_top_cited_urls_for_topic` |
| "Which domains are cited most across all our brands?" | `get_top_cited_domains` |

## What did the AI actually say?

| Ask | Tools the assistant uses |
| --- | --- |
| "Show me last month's ChatGPT answers that don't mention us." | `get_ai_answers` |
| "What did Perplexity say when asked for the best CRM for agencies? Show the whole answer." | `get_ai_answers` |

## Is our site ready for AI search?

| Ask | Tools the assistant uses |
| --- | --- |
| "Audit acme.example for AI search and give me a fix list." | `audit_page` |
| "Can ChatGPT and Claude crawl our pricing page?" | `audit_page` |

`audit_page` works for any public page, with or without a Refora workspace.

## Workflows (skills)

| Ask | Skill |
| --- | --- |
| "Write this week's AI visibility report for Acme CRM." | `refora-weekly-report` |
| "Why does Northpeak beat us in AI answers, and what should we do about it?" | `refora-competitor-gap` |
| "Which sites should we pitch to get recommended by AI?" | `refora-outreach-list` |
| "Audit our pricing page for AI search and prioritise the fixes." | `refora-page-audit` |
| "Write a content brief for the questions where we're missing from AI answers." | `refora-content-brief` |
