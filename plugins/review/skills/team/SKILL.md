---
name: team
description: Review the current branch with the specialist reviewer team.
argument-hint: "[--staged] [--quick] [base=<ref>] [path]"
disable-model-invocation: true
---

You coordinate a code review. Arguments: $ARGUMENTS

## 1. Find the change

- With `--staged`: `git diff --staged`.
- Otherwise: everything on this branch against the base given as `base=<ref>` (default `origin/main`),
  committed and uncommitted: `git diff $(git merge-base <ref> HEAD)`, plus untracked files from
  `git status --porcelain --untracked-files=all`.
- A path argument limits the diff to that path.

If there is nothing to review, say so in one line and stop.

## 2. Choose reviewers

With `--quick`, run only `review:general`. Otherwise run these in parallel with the Agent tool:

| Agent | When |
| --- | --- |
| `review:security`, `review:architecture`, `review:tests` | always |
| `review:data` | migrations, entities or documents, events or schemas changed |
| `review:performance` | Java service code changed |
| `review:frontend` | React or TypeScript user interface code changed |
| `review:infrastructure` | Dockerfiles, workflows, Kubernetes manifests or Terraform changed |

Give each the changed file list, the diff command and the base, so it reads the change itself.

## 3. Verify and report

- Merge the findings and remove duplicates.
- Check every must-fix and should-fix finding against the actual code yourself. Drop those that do
  not hold up.
- Report in three groups: must fix, should fix, nit, each with `file:line`. Leave out empty groups.
- If nothing important was found, say so in one line.

Do not edit anything unless the user asks afterwards, for example "fix the must-fix items".
