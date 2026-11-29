---
name: testing-principles
description: What to test and how: behaviour over implementation, negative cases, determinism. Use when writing or reviewing tests or deciding whether a change is tested.
---

# testing-principles

Builds on: coding-standards

- Every behaviour change comes with a test that fails without it.
- Test behaviour through public interfaces; do not assert on private structure.
- Cover the negative and edge cases, especially who must not be able to do something.
- Mock only at boundaries you do not own; prefer real dependencies in disposable containers.
- Tests are deterministic and independent: no fixed sleeps, no shared mutable data, no order dependence.
- Name a test after the behaviour it proves. Arrange, act, assert.
