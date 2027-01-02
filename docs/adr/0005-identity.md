# 0005. Keycloak as identity provider

Status: Proposed

## Context

All products need a common sign-in.

## Decision

- Keycloak is the identity provider, with one realm and one client per app.
- The router validates JWTs.

## Consequences

- Services still enforce authorization for their own resources.
- Mutual TLS between services is deferred.
