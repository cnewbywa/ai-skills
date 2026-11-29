---
name: web-testing
description: Vitest, MSW, Playwright and axe conventions for web tests. Use when writing or changing tests of web code or user journeys.
---

# web-testing

Builds on: core:testing-principles, typescript

- Vitest for unit and component tests; mock the network with MSW, not by stubbing your own modules.
- Query by role and label; use `data-testid` only where those cannot work.
- Playwright: web-first assertions, no fixed waits, each test creates its own data; tag the smoke set `@smoke`.
- Run axe on key screens and treat violations as failures.
