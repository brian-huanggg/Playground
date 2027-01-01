# Playground

A skeleton for a polyglot (Go / Python / TypeScript) microservice monorepo.

## Layout

| Directory | Contents |
|---|---|
| `contracts/` | Contracts between services (OpenAPI, event JSON Schema) |
| `domains/<domain>/services/` | Services of each business domain |
| `domains/<domain>/libs/` | Libraries shared within a domain (create when needed) |
| `apps/` | User-facing apps and BFFs |
| `libs/<language>/` | Libraries shared across domains |
| `platform/` | Infrastructure (Terraform, K8s) |
| `tools/` | Dependency boundary check, affected-service calculation |
| `docs/` | ADRs, runbooks |

## Usage

Requires Go, Node, Python (versions in `mise.toml`) and `make`.

```bash
make setup   # install dependencies
make check   # boundary check, then lint / test / build everything
make demo    # place one order; the event is piped to the notification worker
```

A single service: `make -C domains/ordering/services/order-api test`

## Adding a service

1. Create it in `domains/<domain>/services/<name>/` (BFFs and frontends go in `apps/`).
2. Add a `service.toml` declaring `name`, `owner`, `tier` and `depends_on`.
3. Add a `Makefile` with `build`, `test`, `lint` and `run` targets.
4. For a Go service, register its module: `go work use ./<service-path>`.

CI discovers services through `service.toml`, so the pipeline needs no change.
The dependency rules are in
[ADR 0001](docs/adr/0001-repository-layout.md).

## Not included yet

A message broker, a database (hence no `migrations/`), real deployment
configuration, Protobuf/gRPC and cross-service e2e tests. Orders exist only in
logs and events, and stdout stands in for the broker.
