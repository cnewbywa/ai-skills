# ai-skills

Part of a technology test project.

Claude Code plugin marketplace with the project's skills and review agents.

See the [project overview](https://github.com/cnewbywa/.github) and the [plans](https://github.com/cnewbywa/platform-plans/blob/main/docs/plans/README.md).

## Plugins

| Plugin | Layer | Contents |
| --- | --- | --- |
| `core` | base | coding, security, testing, Git, API, event and MCP design |
| `java` | language | Java 25, JUnit 6, native images, Maven |
| `typescript` | language | TypeScript, Node, web testing, Vite |
| `review` | | reviewer agents and their coordinator |

Framework, technology and application plugins are added when their code arrives.

## Use

A repository enables plugins in `.claude/settings.json` from the `platform-skills` marketplace.

```bash
task review
```

Reviews the current branch, committed and uncommitted, against the default branch.
`task review -- --staged`, `-- --quick` (one reviewer) or `-- <path>` narrow it.

## Check

```bash
task test
```

## Licence

[Apache License 2.0](LICENSE)
