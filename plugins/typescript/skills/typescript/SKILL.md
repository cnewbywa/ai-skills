---
name: typescript
description: Strict TypeScript rules: types, narrowing, async and validation of external data. Use when writing or reviewing TypeScript.
---

# typescript

Builds on: core:coding-standards

- `strict` and `noUncheckedIndexedAccess` stay on. No `any`; use `unknown` and narrow.
- Validate data that crosses a boundary (network, storage, environment) at runtime; do not cast it into a type.
- Model variants as discriminated unions and handle every case.
- Prefer `readonly` data and pure functions. No floating promises.
- Generate API types from contracts rather than writing them by hand.
