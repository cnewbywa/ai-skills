---
name: api-design
description: HTTP API rules: resources, errors, pagination, versioning, time and ids. Use when designing or changing an HTTP API or its OpenAPI description.
---

# api-design

Builds on: coding-standards, secure-coding

- Contract first: update the OpenAPI description with the code, and keep it the source for clients.
- Errors are RFC 9457 problem details with a stable code; clients translate, servers send no user-facing text.
- List endpoints use cursor pagination: `?limit=&after=` returning `items` and `nextCursor`.
- Ids are opaque, time-ordered UUIDs. Instants are ISO 8601 with offset, stored in UTC.
- Evolve compatibly: add optional fields; keep the old version until every consumer has moved.
- Make retried writes safe with an idempotency key.
