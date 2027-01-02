# Releasing

release-please versions each registered component from the
[Conventional Commits](https://www.conventionalcommits.org) that change files under
its path, and opens a release pull request. Merging it creates the tag and GitHub
release. Keep a pull request to one component. Changes only under `contracts/` or
`libs/` do not release a component.

Register a new bounded context in `release-please-config.json`.

## Setup (administrators, once)

Create a GitHub App with read and write access to Contents, Issues and Pull
requests, and install it on this repository. Save its client ID as the Actions
variable `RELEASE_APP_CLIENT_ID` and a private key as the Actions secret
`RELEASE_APP_PRIVATE_KEY`. The release workflow is skipped until then.
