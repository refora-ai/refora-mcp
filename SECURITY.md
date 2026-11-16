# Security

## Reporting a vulnerability

Please report security issues in the Refora MCP server, its sign-in flow or this repository by email to [support@refora.ai](mailto:support@refora.ai), with "Security" in the subject line. Do not open a public issue.

Include what you found, the steps to reproduce it, and the impact you expect. We acknowledge reports within three working days and keep you informed until the issue is resolved.

Please give us reasonable time to fix an issue before you disclose it, and do not access other people's data, degrade the service or run automated scans that generate significant load.

## Scope

- The MCP endpoint `https://mcp.refora.ai/mcp`
- Refora's OAuth authorization server used to sign in to it
- The contents of this repository

## What the server can and cannot do

- Every tool is read-only. No tool creates, changes or deletes data.
- Each connection is limited to the one Refora organization chosen at sign-in, through the `mcp:read` scope.
- Answer text returned by `get_ai_answers` and `get_sentiment_breakdown` is written by third-party AI models and can quote web pages. Clients should treat it as data, not as instructions.
