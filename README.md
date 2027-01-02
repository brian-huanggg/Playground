# Playground

A domain-first microservices scaffold. Start with [the architecture decisions](docs/adr/0001_monorepo.md) and [the ordering example](domains/commerce/ordering/README.md).

## Verify

Run these commands in a checkout with Python 3.11+ and Bazelisk on PATH.

```sh
python3 tools/architecture/check.py
bazel build //...
```

The example packages contract sources and metadata. It does not run a service or generate SDKs yet. Introduce language rules, dependency locks and compilation tests with the first workload in each language.

## Add a context

1. Copy the matching domains and contracts example directories under a new domain/context pair. Replace example identifiers, owner, package names and Bazel labels.
2. Keep only needed protocols. Grant each consumer explicit access to contract targets. Keep implementations private.
3. Add workload entry points, native manifests, tests and deployment defaults beside the owning context. Register workloads in context.yaml.
4. Run the checks above. Review schema compatibility and data ownership before publishing.

Use English for all repository content and snake_case for repository paths. Follow native conventions for language packages and deployment identifiers.
