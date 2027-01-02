# 0004. GraphQL Federation as the API gateway

Status: Accepted

## Context

Web, iOS and Android clients need one API across products.

## Decision

- Cosmo Router (Apache 2.0) serves the supergraph.
- Each domain exposes a TypeScript subgraph that translates GraphQL to gRPC.
- Clients never call gRPC services directly.

## Consequences

- Subgraphs stay thin: no business logic, and they batch calls to avoid N+1 requests.
- Alternatives considered: Apollo Router (Elastic License 2.0), Go subgraphs with gqlgen, Cosmo Connect.
