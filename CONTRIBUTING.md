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

## Feature flags

Merge unfinished behavior behind a flag that defaults to off. Define it in the
owning directory's `flags.flagd.json` ([flagd format](https://flagd.dev/reference/flag-definitions/)):

```json
{
  "flags": {
    "ordering-cancel": {
      "state": "ENABLED",
      "variants": {"on": true, "off": false},
      "defaultVariant": "off",
      "metadata": {"owner": "brian-huanggg", "expires": "2027-06-30"}
    }
  }
}
```

Use `chore` or `refactor` for hidden work and `feat` for the pull request that
turns it on. Test both states. Remove the flag before it expires: an expired flag
fails CI. See [ADR 0008](docs/adr/0008-feature-flags.md).

## Releases

release-please versions each registered component from the commits that change
files under its path, and opens a release pull request. Merging it creates the tag
and GitHub release. Keep a pull request to one component. Changes only under
`contracts/` or `libs/` do not release a component.

Register a new bounded context in `release-please-config.json`.

## Repository setup (administrators, once)

1. In Settings → Rules → Rulesets, choose "Import a ruleset" and select
   `.github/rulesets/main.json`.
2. Allow only squash merging and use the pull request title and description:

   ```sh
   gh api -X PATCH repos/brian-huanggg/playground -F allow_merge_commit=false -F allow_rebase_merge=false -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY
   ```

3. In Settings → Advanced Security, confirm secret push protection is enabled.
4. Create a GitHub App with read and write access to Contents, Issues and Pull
   requests, and install it on this repository. Save its client ID as the Actions
   variable `RELEASE_APP_CLIENT_ID` and a private key as the Actions secret
   `RELEASE_APP_PRIVATE_KEY`. The release workflow is skipped until then.
