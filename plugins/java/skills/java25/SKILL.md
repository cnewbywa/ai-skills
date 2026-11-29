---
name: java25
description: Java 25 idioms and restrictions: records, sealed types, virtual threads, nullness. Use when writing or reviewing Java.
---

# java25

Builds on: core:coding-standards

- Records for data (DTOs, events, configuration, values); validate in the compact constructor. Plain classes for services and behaviour-heavy types.
- Sealed interfaces with pattern-matching `switch` instead of inheritance and `instanceof` chains.
- Plain blocking code on virtual threads; no reactive types in application code. Never pool virtual threads; bound scarce resources with semaphores or pool sizes.
- `ScopedValue` rather than `ThreadLocal` for request context. `ReentrantLock` where a lock guards I/O.
- JSpecify nullness with `@NullMarked` packages. No Lombok. No preview features.
