# 0006. Contract types

Status: Accepted

## Context

Internal services, first-party clients and external partners need different interfaces.

## Decision

| Contract | Used for | Location |
|---|---|---|
| Protobuf | gRPC between services and Kafka events | `contracts/<domain>/<context>/protobuf/<package>/v<N>/` |
| GraphQL SDL | Web, iOS and Android clients | `contracts/<domain>/<context>/graphql/` |
| OpenAPI | REST for external partners | `contracts/<domain>/<context>/openapi/v<N>/` |

## Consequences

- Bazel compiles the Protobuf contracts, and `buf` checks their style and breaking changes.
- CI parses GraphQL syntax and validates OpenAPI JSON documents. Federation composition and compatibility checks for these protocols remain future work.
