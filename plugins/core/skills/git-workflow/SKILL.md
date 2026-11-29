---
name: git-workflow
description: Branches, Conventional Commits, pull requests and signed history. Use when committing, branching or preparing a pull request.
---

# git-workflow

Builds on: nothing

- Short-lived branches; every change reaches the default branch through a pull request.
- Conventional Commits: `type(scope): summary`, types build, chore, ci, docs, feat, fix, perf, refactor, revert, style, test. Mark breaking changes with `!`.
- One logical change per commit and per pull request. Commits are signed; history is linear (squash merge).
- Never bypass hooks or checks. If a check is wrong, fix the check in its own change.
- A pull request says what changed, why, and how it was verified.
