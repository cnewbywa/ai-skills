#!/usr/bin/env bash
# Starts TypeScript 7's language server from the project's own typescript, so the
# editor and the build agree. Looks upwards from the working directory.
set -euo pipefail

dir=$PWD
while [[ ! -x $dir/node_modules/.bin/tsc ]]; do
  if [[ $dir == / ]]; then
    echo "no node_modules/.bin/tsc here or above; run pnpm install" >&2
    exit 1
  fi
  dir=$(dirname "$dir")
done
exec "$dir/node_modules/.bin/tsc" --lsp --stdio
