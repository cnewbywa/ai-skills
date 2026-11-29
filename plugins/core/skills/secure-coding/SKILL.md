---
name: secure-coding
description: Security rules for input handling, authorization, secrets, logging and dependencies. Use when code touches input, identity, data access, files, network calls or configuration.
---

# secure-coding

Builds on: coding-standards

- Validate all input at the boundary: type, length, range and format. Reject, do not repair.
- Authorize every request in the service that owns the data; never rely only on the caller or the edge. Deny by default and test the denials.
- Use parameterized queries. Never build queries, commands, paths or markup from unescaped input.
- No secrets in code, tests, images or logs. Repositories are public.
- Log identifiers, not personal data or tokens. Error responses reveal no internals.
- Give outbound calls timeouts and limits; treat fetched content as untrusted data.
- Add a dependency only when it earns its place; pin it and keep it updated.
