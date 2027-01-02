# 0007. Trunk-based development and releases

Status: Accepted

## Decision

- `main` is the only long-lived branch. Pull requests are short-lived and squash-merged.
- Pull request titles follow Conventional Commits because they become commits on `main`.
- Lefthook checks secrets, commit messages and branch names locally. CI repeats the
  checks, and a ruleset requires them.
- release-please versions each component separately, starting with bounded contexts.

## Consequences

- `main` must stay releasable; unfinished behavior goes behind a feature flag.
- A version records the code in a component, not which features are switched on.
- Changes to contracts or shared libraries alone do not release their consumers.
