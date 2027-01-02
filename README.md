# Playground

A learning template that simulates an enterprise monorepo: several products, polyglot
microservices (Go, Java, Python, C++, TypeScript), Bazel, gRPC and GraphQL Federation.

All code, comments and documentation are written in English.

## Design principles

- Organize services by business domain with clear data ownership.
- Define interactions between services with API and event contracts.
- Keep each language's native tooling usable alongside Bazel, so every service can be
  built, tested and deployed on its own.

## Layout

| Path | Contents |
|---|---|
| `proto/` | Protobuf contracts, the source of truth between services |
| `platform/` | Capabilities shared by all products |
| `products/<product>/` | Services, subgraphs and client apps of one product |
| `libs/<language>/` | Shared libraries |
| `tools/` | Bazel macros, linters, code generators |
| `deploy/` | Deployment manifests |
| `docs/adr/` | Architecture decision records |

## Commands

Install [Bazelisk](https://github.com/bazelbuild/bazelisk) and [Buf](https://buf.build/docs/installation).

```bash
bazel build //...
```

```bash
buf lint
```

## Status

Skeleton only. No services are implemented yet.
