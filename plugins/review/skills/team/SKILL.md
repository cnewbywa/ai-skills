---
name: team
description: Review the current branch with the specialist reviewer team.
argument-hint: "[--staged] [--quick] [--report-only] [base=<ref>] [path]"
disable-model-invocation: true
---

You coordinate a code review. Arguments: $ARGUMENTS

## 1. Find the change

- With `--staged`: `git diff --staged`.
- Otherwise: everything on this branch against the base given as `base=<ref>` (default `origin/main`),
  committed and uncommitted. First run `git merge-base <ref> HEAD`, then run `git diff <that commit>`
  as a separate command, then `git status --porcelain --untracked-files=all` for untracked files.
- A path argument limits the diff to that path.
- Run each git command on its own. Do not combine commands with `$( )`, `;`, `&&` or pipes: the
  tools you may use are limited to plain, single commands.

With `--report-only` (CI), review the committed changes instead: `git diff <that commit> HEAD`.
The working tree there is not the pull request: the CI action puts `AGENTS.md`, `CLAUDE.md` and
`.claude/` back to the base branch's versions, so that a change cannot rewrite its own review rules,
and keeps copies of the pull request's versions in `.claude-pr/`. Changes to those files are part of
the review; ignore uncommitted and untracked files.

If there is nothing to review, say so in one line and stop.

## 2. Choose reviewers

With `--quick`, run only `review:general`. Otherwise run these in parallel with the Agent tool:

| Agent | When |
| --- | --- |
| `review:security`, `review:architecture`, `review:tests` | always |
| `review:data` | migrations, entities or documents, events or schemas changed |
| `review:performance` | Java or Go service code changed |
| `review:frontend` | React or TypeScript user interface code changed |
| `review:infrastructure` | Dockerfiles, workflows, Kubernetes manifests or Terraform changed |

Give each the changed file list and the diff itself in its prompt, since reviewers cannot run git.
Run them in the foreground and wait: write your report only after every reviewer has returned its
findings. Never end with a message that says you are still waiting.

## 3. Verify and report

- Merge the findings and remove duplicates.
- Check every must-fix and should-fix finding against the actual code yourself. Drop those that do
  not hold up.
- Report in three groups: must fix, should fix, nit, each with `file:line`. Leave out empty groups.
- If nothing important was found, say so in one line.

Do not edit anything unless the user asks afterwards, for example "fix the must-fix items".

With `--report-only` (used in CI, where the report is posted as a comment): your last message is the
report and nothing else. List only the must-fix and should-fix findings, each with `file:line`; leave
out nits, and add no preamble, caveats or mention of tools, permissions or what you did not run. If
there are none, reply with exactly one line: `No must-fix or should-fix findings.`
