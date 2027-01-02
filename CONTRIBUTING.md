# Contributing

`main` is the only long-lived branch. Work on a short-lived branch, open a pull
request and squash-merge it. See [ADR 0007](docs/adr/0007-trunk-based-development.md).

## Set up hooks

Install [Lefthook](https://lefthook.dev) 2+ and
[Gitleaks](https://github.com/gitleaks/gitleaks) 8.30+, for example with
`brew install lefthook gitleaks`, then run once per clone:

```sh
lefthook install
```

Hooks give early feedback and can be bypassed; CI and the branch ruleset enforce
the rules.

## Names

- Branch: `<type>/<description>` in lowercase, e.g. `feat/order-cancel`.
  `agent/*`, `codex/*`, `dependabot/*` and `release-please--*` are also accepted.
- Pull request title and commits:
  [Conventional Commits](https://www.conventionalcommits.org),
  e.g. `feat(ordering): cancel an order`. At most 100 characters.
- Types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`,
  `ci`, `chore`, `revert`.

## Repository setup (administrators, once)

1. In Settings → Rules → Rulesets, choose "Import a ruleset" and select
   `.github/rulesets/main.json`.
2. Allow only squash merging and use the pull request title and description:

   ```sh
   gh api -X PATCH repos/brian-huanggg/playground -F allow_merge_commit=false -F allow_rebase_merge=false -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY
   ```

3. In Settings → Advanced Security, confirm secret push protection is enabled.
