---
name: junit6
description: JUnit 6 and AssertJ conventions for unit and integration tests. Use when writing or changing Java tests.
---

# junit6

Builds on: core:testing-principles, java25

- `@DisplayName` states the behaviour; group with `@Nested`; use parameterized tests for tables of cases.
- AssertJ assertions only.
- Unit tests first, then framework slice tests, then integration tests with Testcontainers.
- Unit tests end in `Test` (Surefire), integration tests in `IT` (Failsafe).
- Wait for asynchronous effects with Awaitility, never `Thread.sleep` as an assertion strategy.
