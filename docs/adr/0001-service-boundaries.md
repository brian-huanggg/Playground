# 0001. Organize services by business domain

Status: Accepted

## Context

Ordering needs to know whether a demo item is available. Inventory owns the
stock count. The two services have different runtimes and release cycles.

## Decision

- Keep each executable, build definition and test suite in its service directory.
- Publish OpenAPI contracts under the provider's domain. Record consumers in
  service.yaml and evolve public contracts compatibly.
- Exchange data via published interfaces. Never import another service's source
  or access its database. Each service owns its migrations when storage is added.
- Keep domain libraries private. Introduce packages/<capability>/<language>
  when multiple domains share a stable technical requirement.
- Use native build tools behind the same Task commands. Build each image from
  its service directory so it cannot copy sibling services.

## Consequences

A stock lookup can fail independently. Ordering uses a two-second socket
timeout and returns HTTP 503 on failure. An eligibility check reserves no stock.
The demo uses a fixed SKU and does not process real orders.

Run all checks while the repository is small. Add dependency-aware selection
once CI duration warrants it. Runtime dependencies alone should not trigger
a rebuild of every consumer.
