# 0001. Monorepo built with Bazel

Status: Accepted

## Context

The repository hosts several products written in five languages. It is a learning template that should behave like a real enterprise codebase. Developers use Linux or macOS.

## Decision

- One repository, built and tested with Bazel using Bzlmod only.
- Third-party versions are pinned per language.
- Windows is not supported.

## Consequences

- One build graph and one CI entry point for all languages.
- Higher setup cost than native toolchains; each extra language adds toolchain and library upkeep.
