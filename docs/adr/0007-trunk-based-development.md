# 0007. Trunk-based development

Status: Accepted

## Decision

- `main` is the only long-lived branch. Pull requests are short-lived and squash-merged.
- Pull request titles follow Conventional Commits because they become commits on `main`.
- Lefthook checks secrets, commit messages and branch names locally. CI repeats the
  checks, and a ruleset requires them.

## Consequences

- `main` must stay releasable; unfinished behavior goes behind a feature flag.
