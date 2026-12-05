---
name: coding-standards
description: General coding rules: naming, structure, errors, comments, scope of a change and choosing versions. Use when writing or changing code in any language, or starting a project or adding a dependency.
---

# coding-standards

Builds on: nothing

- Match the surrounding code's style, naming and structure before introducing a new one.
- Organise by feature, not by technical layer. Keep functions small and single-purpose.
- Prefer immutable data. Pass dependencies in explicitly; avoid hidden global state.
- Model expected outcomes as values; use exceptions for the unexpected. Never swallow an error: handle it, add context and rethrow, or let it propagate.
- Comment why, not what. Delete dead code instead of commenting it out.
- Change only what the task needs; put unrelated clean-up in its own change.

## Choosing versions

When starting a new project or app, or adding a new dependency, unless told otherwise:

- Use the newest LTS line where the project has one (for example Java and Node), and the newest
  stable release where it has none (for example Go and most libraries). No previews, milestones or
  release candidates.
- Use the latest patch release of that line.
- Look the version up in the official release list or package registry. Do not rely on memory,
  which is out of date.
- Where the repository or its plans already pin a version or line, follow that, and say if a newer
  one exists. Upgrading existing code is its own change.

Components shared across an app or project (database engines, identity servers such as Keycloak,
message brokers, caches, search engines), unless told otherwise:

- One version everywhere. A service with its own database still runs the same engine version as
  the others.
- The same version in every place it runs: local containers, tests, Kubernetes and managed cloud
  services. Where a platform cannot offer it yet, say so and record the difference.
- A new service or module in an existing app takes the app's versions. Only a completely new app
  or project starts from the newest LTS or stable release.
- Upgrading a shared component moves all its users together, as its own change.
