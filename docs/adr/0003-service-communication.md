# 0003. gRPC and Kafka with Protobuf contracts

Status: Accepted

## Context

Services are written in different languages and need both synchronous calls and asynchronous events.

## Decision

- Synchronous calls use gRPC.
- Asynchronous events use Kafka.
- Both are defined in `proto/acme/<product>/<domain>/v<N>/`.
- `buf` checks style and breaking changes. A breaking change needs a new version.

## Consequences

- Consumers must handle duplicate events, so every event carries an `event_id`.
