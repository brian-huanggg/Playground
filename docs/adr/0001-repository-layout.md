# ADR 0001: Monorepo layout and dependency rules

Status: accepted

## Decision

The top level is organised by role and ownership, not by language. Language is
an implementation detail of a service.

## Dependency rules (enforced by `tools/check_boundaries.py`)

| From | May depend on |
|---|---|
| Service, app | Itself, libs of the same domain, `libs/`, `contracts/` |
| Domain lib | Itself, other libs of the same domain, `libs/`, `contracts/` |
| `libs/` | `libs/` |
| `contracts/` | `contracts/` |

Services communicate only through APIs or events, and each owns its data.

The check covers `depends_on` in `service.toml` and Go / Python / TS imports.
It cannot see paths assembled at runtime or `COPY` lines in a Dockerfile; code
review covers those.

## Build tooling

Start with each language's native tools plus `make`; CI builds only the services
affected according to `depends_on`. Reconsider Nx or Bazel when the number of
services or the build time outgrows this.

## Shared libraries

Code moves into `libs/` once it has at least two users. Exception:
`libs/go/observability` is there to demonstrate the skeleton.
