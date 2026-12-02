#!/usr/bin/env bash
# On-demand AI review of the current branch: review.sh [--staged] [--quick] [path]
# Runs in the repository being reviewed. Interactive on a terminal, so you can
# follow up with "fix the must-fix items"; otherwise prints the report.
set -euo pipefail

plugins=$(cd "$(dirname "$0")/../plugins" && pwd)
# AI tools are optional: without Claude Code there is nothing to run, and that is not an error.
if ! command -v claude >/dev/null; then
  echo "task review needs Claude Code, which is not installed (optional: task setup -- --with-claude). Nothing was reviewed."
  exit 0
fi
root=$(git rev-parse --show-toplevel)

args=()
for arg in "$@"; do
  case $arg in
    --staged | --quick) args+=("$arg") ;;
    -*) echo "usage: task review -- [--staged] [--quick] [path]" >&2; exit 2 ;;
    *) args+=("$(realpath --relative-to="$root" "$arg")") ;;
  esac
done
base=$(git symbolic-ref --quiet --short refs/remotes/origin/HEAD || echo origin/main)

# The review team, plus the skill layers this repository enables.
load=(--plugin-dir "$plugins/review")
if [[ -f $root/.claude/settings.json ]]; then
  while IFS= read -r name; do
    [[ $name != review && -d $plugins/$name ]] && load+=(--plugin-dir "$plugins/$name")
  done < <(jq -r '.enabledPlugins // {} | to_entries[] | select(.value) | .key
                  | select(endswith("@platform-skills")) | split("@")[0]' "$root/.claude/settings.json")
fi

# Reading is pre-approved; anything that changes files still asks.
allow="Read,Grep,Glob,Agent,Bash(git diff:*),Bash(git status:*),Bash(git log:*),Bash(git merge-base:*),Bash(git show:*)"
prompt="/review:team ${args[*]-} base=$base"

cd "$root"
if [[ -t 0 && -t 1 ]]; then
  exec claude "${load[@]}" --allowedTools "$allow" -- "$prompt"
fi
exec claude "${load[@]}" --allowedTools "$allow" -p -- "$prompt"
