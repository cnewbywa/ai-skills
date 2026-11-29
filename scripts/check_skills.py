#!/usr/bin/env python3
"""Checks skill and agent frontmatter, "Builds on" references and framework neutrality."""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Layers 1 and 2 may not name a framework.
NEUTRAL = {"core", "java", "typescript"}
FRAMEWORKS = re.compile(r"\b(Micronaut|Spring|Quarkus|React|Angular|Vue|Svelte)\b", re.IGNORECASE)


def frontmatter(path: pathlib.Path) -> dict[str, str]:
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.DOTALL)
    if not match:
        return {}
    pairs = (line.split(":", 1) for line in match.group(1).splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}


def main() -> int:
    errors: list[str] = []
    skills = sorted(ROOT.glob("plugins/*/skills/*/SKILL.md"))
    names: dict[str, str] = {}  # skill name -> plugin
    for path in skills:
        plugin, folder = path.parts[-4], path.parts[-2]
        if folder in names:
            errors.append(f"{path}: skill name '{folder}' is also used in {names[folder]}")
        names[folder] = plugin

    for path in skills + sorted(ROOT.glob("plugins/*/agents/*.md")):
        meta = frontmatter(path)
        expected = path.parent.name if path.name == "SKILL.md" else path.stem
        if meta.get("name") != expected:
            errors.append(f"{path}: name must be '{expected}'")
        if not meta.get("description"):
            errors.append(f"{path}: description is missing")

    for path in skills:
        plugin = path.parts[-4]
        if plugin not in NEUTRAL:
            continue
        text = path.read_text()
        if found := FRAMEWORKS.search(text):
            errors.append(f"{path}: framework-neutral skill names '{found.group(0)}'")
        builds_on = re.search(r"^Builds on: (.+)$", text, re.MULTILINE)
        if not builds_on:
            errors.append(f"{path}: 'Builds on:' line is missing")
            continue
        for reference in (r.strip() for r in builds_on.group(1).split(",")):
            if reference == "nothing":
                continue
            target = reference.split(":")[-1]
            wanted = reference.split(":")[0] if ":" in reference else plugin
            if names.get(target) != wanted:
                errors.append(f"{path}: 'Builds on' reference '{reference}' does not resolve")

    for error in errors:
        print(error.replace(f"{ROOT}/", ""), file=sys.stderr)
    print(f"{len(skills)} skills checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
