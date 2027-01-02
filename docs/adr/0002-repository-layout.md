# 0002. Repository layout and dependency rules

Status: Accepted

## Context

Several products share platform capabilities and must evolve independently.

## Decision

- Top level: `proto/`, `graphql/`, `openapi/`, `platform/`, `products/<product>/`, `libs/<language>/`.
- `libs/<language>/<capability>/` holds technical code used across products, such as logging, auth or
  telemetry. It contains no business logic.
- Code shared only within one product lives in `products/<product>/libs/<language>/`.
- Directory names use `snake_case`, because hyphens are invalid in Python and Java packages.
- A product may depend on `libs/`, `proto/` and the public interfaces of `platform/`.
- A product never imports code from another product; they talk over gRPC or events.
- `platform/` never depends on a product.
- `libs/` and `proto/` never depend on a product or on `platform/`.
- Each service owns its data; databases are not shared.

## Consequences

- Bazel targets are private by default. A package must not widen `visibility` beyond its product, except for contracts in `proto/`, published `platform/` interfaces and shared targets in `libs/`, which may be visible to `platform/` and `products/`.
- CI runs `tools/architecture/check.py`, which checks directory names and the dependency paths between
  Bazel targets. Data ownership and imports outside the Bazel graph still need review.
- `CODEOWNERS` assigns review responsibility.
