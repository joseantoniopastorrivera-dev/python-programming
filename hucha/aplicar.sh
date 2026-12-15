#!/usr/bin/env bash
# Move each staged exercise into its unit folder and commit it on its own.
# CI picks up every script in the *-ampliacion folders, so no list needs
# updating. Run from the repository root on a fresh branch from main, with
# this folder untracked (see README.md).
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
while IFS=$'\t' read -r p desc; do
  name=$(basename "$p" .py)
  scope=${p%%-*}
  cp "$H/$p" "$p"
  git add "$p"
  git commit -q -F - <<MSG
feat($scope): add $name exercise

Add a self-checking script that $desc.
It ends with asserts and the usual success line, so the exercises
workflow runs it on every pull request.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01VPbfqLLJp3dCA2NoFKxi6Y
MSG
  echo "committed $p"
done < "$H/meta.tsv"
