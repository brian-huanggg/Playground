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

| Path | Responsibility |
|---|---|
| `apps/<product>/<client>` | Product entry points for commerce and logistics |
| `domains/<domain>/<context>` | Private implementation, workloads, data and deployment defaults |
| `contracts/<domain>/<context>` | Versioned interfaces owned by the matching context |
| `platform/` | Shared capabilities such as identity and routing |
| `libs/<language>/` | Reusable technical libraries without business rules |
| `infrastructure/environments/` | Environment configuration and deployment overrides |
| `tools/architecture/` | Context schema, dependency checks and regression tests |
| `tools/flags/` | Feature flag checks |
| `tools/git/` | Branch name and commit message checks |
| `docs/adr/` | [Dependency policy](docs/adr/0002-repository-layout.md) and design decisions |

See [CONTRIBUTING.md](CONTRIBUTING.md) for hooks, naming, feature flags and releases.

## Verify locally

Install Bazelisk as `bazel`, Buf 1.76.0 and Python 3.11+.
Run from the repository root in a virtual environment.

```sh
python3 -m pip install -r tools/architecture/requirements.txt
python3 -m unittest discover -s tools/architecture
python3 tools/architecture/check.py
buf lint
buf build
bazel build //...
```

CI also compares Protobuf against the PR base when it has a Buf module.
Bazel currently builds contract descriptors and file groups. The Python suite
runs separately. CI accepts Bazel's no-tests exit code until workload tests exist.

## Add a bounded context

1. Follow [Ordering](domains/commerce/ordering/README.md). Create a snake_case
   domain/context pair, a private BUILD.bazel and context.yaml.
2. Add explicit CODEOWNERS lines for the context and any matching contract
   directory. Use the same GitHub login or organization/team as the metadata.
3. Publish only required protocols. Register each protobuf module in buf.yaml,
   use its root as strip_import_prefix and grant consumers explicit visibility.
4. Register each workloads/<name> directory with name, type and language.
   Keep native tooling, tests and deployment defaults with the context.
5. Register the context in `release-please-config.json`.
6. Run the checks above. Review data ownership and compatibility for non-Proto APIs.
