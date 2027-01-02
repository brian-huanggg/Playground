# 0006. Contract types

Status: Accepted

## Context

Internal services, first-party clients and external partners need different interfaces.

## Decision

| Contract | Used for | Location |
|---|---|---|
| Protobuf | gRPC between services and Kafka events | `proto/acme/<product>/<domain>/v<N>/` |
| GraphQL SDL | Web, iOS and Android clients | `graphql/acme/<product>/<domain>/` |
| OpenAPI | REST for external partners | `openapi/acme/<product>/<domain>/v<N>/` |

## Consequences

- Bazel compiles the Protobuf contracts, and `buf` checks their style and breaking changes.
- GraphQL and OpenAPI files are not validated in CI yet. Add checks with the first service that uses them.
