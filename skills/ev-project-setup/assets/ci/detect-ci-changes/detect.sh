#!/usr/bin/env bash
set -eu

if [[ ! "$BASE_SHA" =~ ^([a-f0-9]{40}|[a-f0-9]{64})$ ]]; then
  printf 'Expected the pull request base commit SHA.\n' >&2
  exit 2
fi

paths=()
while IFS= read -r path; do
  if [[ -n "$path" ]]; then
    paths+=("$path")
  fi
done <<< "$WATCH_PATHS"

if (( ${#paths[@]} == 0 )); then
  printf 'CI change detection requires at least one path.\n' >&2
  exit 2
fi

# Disabling rename detection exposes moves out of a watched directory as deletions.
if git --literal-pathspecs diff --quiet --no-ext-diff --no-renames "$BASE_SHA" HEAD -- "${paths[@]}"; then
  printf 'affected=false\n' >> "$GITHUB_OUTPUT"
else
  status=$?
  if [[ "$status" != 1 ]]; then
    exit "$status"
  fi
  printf 'affected=true\n' >> "$GITHUB_OUTPUT"
fi
