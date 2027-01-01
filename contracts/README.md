# Contracts

The only thing services share with each other. No implementation lives here.

- `openapi/`: synchronous HTTP APIs.
- `events/`: asynchronous events. Each event ships with an `.example.json` that
  both producer and consumer tests read.

Compatibility: within a version, only optional fields may be added. Removing,
renaming or retyping a field requires a new version (`v2`).
