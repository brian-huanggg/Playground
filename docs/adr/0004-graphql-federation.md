# 0004. GraphQL Federation as the API gateway

Status: Proposed

## Context

Web, iOS and Android clients need one API across products.

## Decision

- Cosmo Router (Apache 2.0) serves the supergraph.
- Each domain exposes a Go subgraph, built with gqlgen, that translates GraphQL to gRPC.
- Subgraph schemas live in `contracts/<domain>/<context>/graphql/`.
- Clients never call gRPC services directly.

## Consequences

- Subgraphs stay thin: no business logic, and they batch calls to avoid N+1 requests.
- Alternatives considered: Apollo Router (Elastic License 2.0), TypeScript subgraphs with Apollo Server, Cosmo Connect.
