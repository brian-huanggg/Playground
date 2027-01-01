# order-api

Run `task run` and request `GET /v1/eligibility/demo` on port 8080. Set `INVENTORY_URL` to override the default inventory origin at `http://127.0.0.1:8081`. The service returns HTTP 503 if the lookup fails.

Use `task verify` for local checks and `GET /healthz` for liveness.
