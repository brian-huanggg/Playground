# Playground

A polyglot microservices monorepo organized by business domain. The Python
order API calls the Go inventory API to check whether a demo item is in stock.

## Quick start

With Docker Compose v2, run these commands from the repository root.

```sh
docker compose up --build -d
curl --retry 10 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/v1/eligibility/demo
docker compose down
```

The expected response is `{"orderable": true}`. The demo uses fixed data.
It does not reserve inventory, persist orders or require external credentials.

| Service | Runtime | Local endpoint | Contract |
| --- | --- | --- | --- |
| [Inventory](domains/inventory/services/inventory-api) | Go | GET :8081/v1/stock/demo | [Stock](domains/inventory/contracts/openapi/inventory-api.v1.yaml) |
| [Ordering](domains/ordering/services/order-api) | Python | GET :8080/v1/eligibility/demo | [Eligibility](domains/ordering/contracts/openapi/order-api.v1.yaml) |

Both services expose `GET /healthz` for liveness.

## Development

Use an activated [mise](https://mise.jdx.dev/) shell and Docker Compose v2.

```sh
mise trust
mise install
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
task verify
task up
task e2e
docker compose pause inventory-api
python3 tests/e2e/check.py --offline
docker compose unpause inventory-api
task down
```

The offline check expects HTTP 503. To run without Docker, start
`task inventory:run` and `task order:run` in separate terminals on free ports.
Each service also supports `task build`, `task lint`, `task test`, `task run`
and `task verify` from its own directory.

## Repository layout

- `domains/<domain>/services/<service>` contains independently built services.
- `domains/<domain>/contracts/openapi` holds provider-owned API definitions.
- `tools/validate.py` checks service metadata, contract references and response schemas.
- `tests/e2e` exercises both services over HTTP.
- [Service boundaries](docs/adr/0001-service-boundaries.md) explains ownership and dependency rules.

## Language convention

Use English for names, comments, documentation, tests, configuration descriptions,
logs, errors, commit messages and pull requests.
