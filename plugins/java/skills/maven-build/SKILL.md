---
name: maven-build
description: Maven conventions: wrapper, parents, BOMs, enforcer rules and quality gates. Use when editing a pom.xml or the Java build.
---

# maven-build

Builds on: java25

- Use the repository's wrapper `./mvnw`, never a system Maven.
- Versions live in parents and BOMs; modules declare dependencies without versions.
- Do not weaken Enforcer, Error Prone, NullAway, formatting or coverage rules to make a build pass; fix the code, or change the rule on its own with a reason.
- Dependency convergence stays on. Banned dependencies stay banned.
- Java and XML only in builds: no Gradle or Kotlin in Maven projects.
