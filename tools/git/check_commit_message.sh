#!/usr/bin/env bash
# Check Conventional Commits headers. Used by Lefthook and CI.
#
#   check_commit_message.sh <message-file>   check a commit message (commit-msg hook)
#   check_commit_message.sh --title <text>   check a pull request title
set -euo pipefail

types='feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert'
pattern="^($types)(\([a-z0-9][a-z0-9._/-]*\))?!?: [^ ].*$"
max_length=100

if [[ ${1-} == --title ]]; then
  header=${2-}
else
  header=$(grep -v '^#' "$1" | sed -n '/[^[:space:]]/{p;q;}')
  # Git generates these; they never reach main because pull requests are squashed.
  [[ $header =~ ^(Merge\ |fixup!\ |squash!\ |amend!\ ) ]] && exit 0
fi

if [[ ! $header =~ $pattern ]]; then
  echo "Not a Conventional Commit header: $header" >&2
  echo "Use <type>(<scope>)!: <description>; scope and ! are optional." >&2
  echo "Types: ${types//|/, }." >&2
  exit 1
fi
if ((${#header} > max_length)); then
  echo "Header is ${#header} characters; the limit is $max_length." >&2
  exit 1
fi
