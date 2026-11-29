---
name: coding-standards
description: General coding rules: naming, structure, errors, comments and scope of a change. Use when writing or changing code in any language.
---

# coding-standards

Builds on: nothing

- Match the surrounding code's style, naming and structure before introducing a new one.
- Organise by feature, not by technical layer. Keep functions small and single-purpose.
- Prefer immutable data. Pass dependencies in explicitly; avoid hidden global state.
- Model expected outcomes as values; use exceptions for the unexpected. Never swallow an error: handle it, add context and rethrow, or let it propagate.
- Comment why, not what. Delete dead code instead of commenting it out.
- Change only what the task needs; put unrelated clean-up in its own change.
