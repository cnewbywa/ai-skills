---
name: node-lts
description: Node LTS and pnpm project conventions. Use when editing package.json, scripts, dependencies or Node tooling.
---

# node-lts

Builds on: typescript

- The current Node LTS line and ES modules. pnpm, pinned through `packageManager`, with a committed lockfile.
- Install with `--frozen-lockfile` in CI.
- Dependency build scripts stay blocked unless explicitly allowed, with a reason, in `pnpm-workspace.yaml`.
- Prefer the platform's APIs to a dependency.
