# 0003. gRPC and Kafka with Protobuf contracts

Status: Proposed

## Context

Services are written in different languages and need both synchronous calls and asynchronous events.

## Decision

- Synchronous calls between services use gRPC. Clients never call gRPC directly (ADR 0004).
- Asynchronous events use Kafka.
- Both are defined in `contracts/<domain>/<context>/protobuf/<package>/v<N>/`.
- `buf` checks style and breaking changes. A breaking change needs a new version.

## Consequences

- Consumers must handle duplicate events, so every event carries an `event_id`.
