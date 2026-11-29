---
name: mcp-design
description: Rules for MCP servers and tools: scopes, task-shaped tools, safety and limits. Use when adding or changing an MCP server or tool.
---

# mcp-design

Builds on: api-design, secure-coding

- Tools are task-shaped, not one per endpoint, with typed inputs and clear descriptions.
- Separate read and write scopes. Mark read-only and destructive tools; writes take an idempotency key and may need human confirmation.
- Never pass the caller's token through; exchange it for one scoped to the downstream service.
- Enforce read-only access in the data store itself, not only in the server.
- Limit rate, result size and run time; paginate; audit each call.
- Treat text returned to a model as untrusted: it may try to steer the agent.
