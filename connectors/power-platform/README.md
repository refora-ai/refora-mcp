# Microsoft Copilot Studio connector

Refora's connector definition for Microsoft Power Platform, which makes the Refora MCP server available as a tool in Microsoft Copilot Studio agents. Refora is submitting it for the Copilot Studio tool catalog; until it is listed there, these files are a reference.

| File | Contents |
| --- | --- |
| [`apiDefinition.swagger.json`](apiDefinition.swagger.json) | The connector's one operation, `InvokeMCP`, marked with `x-ms-agentic-protocol: mcp-streamable-1.0`. Copilot Studio discovers the tools from the server at run time, so new Refora tools appear without a connector update. |
| [`apiProperties.json`](apiProperties.json) | Sign-in: OAuth 2.0 authorization code with PKCE against Refora's authorization server, scopes `mcp:read` and `offline_access`. |
| [`intro.md`](intro.md) | The connector's documentation page: prerequisites, tools, sign-in and known limitations. |
| [`icon.png`](icon.png) | The connector icon. |

The OAuth client ID is a placeholder (`[[REFORA_CLIENT_ID]]`). The catalog connector uses a client registered with Refora, and its secret is held by Microsoft, never in this repository.
