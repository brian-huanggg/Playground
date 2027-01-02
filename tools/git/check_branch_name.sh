#!/usr/bin/env bash
# Check branch names. Used by Lefthook and CI.
#
#   check_branch_name.sh              check the current branch
#   check_branch_name.sh <name>       check the given branch
#   check_branch_name.sh --pre-push   check the refs Git passes to pre-push on stdin
set -euo pipefail

types='feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert'
pattern="^(main|($types|agent|codex)/[a-z0-9][a-z0-9._-]*|release-please--.+|dependabot/.+)$"

check() {
  if [[ ! $1 =~ $pattern ]]; then
    echo "Invalid branch name: $1" >&2
    echo "Use <type>/<description> in lowercase, e.g. feat/order-cancel." >&2
    echo "Types: ${types//|/, }." >&2
    return 1
  fi
}

case ${1-} in
  --pre-push)
    status=0
    while read -r _ local_sha remote_ref _; do
      # Skip tags and branch deletions (an all-zero local object name).
      [[ $remote_ref == refs/heads/* && ! $local_sha =~ ^0+$ ]] || continue
      branch=${remote_ref#refs/heads/}
      if [[ $branch == main ]]; then
        echo "Do not push to main. Open a pull request." >&2
        status=1
      else
        check "$branch" || status=1
      fi
    done
    exit "$status"
    ;;
  '')
    # A detached HEAD (rebase, bisect) has no branch name to check.
    branch=$(git symbolic-ref --quiet --short HEAD) || exit 0
    check "$branch"
    ;;
  *)
    check "$1"
    ;;
esac
