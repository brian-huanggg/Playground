"""Validate service identity, ownership and contract references."""

from pathlib import Path

import yaml
from jsonschema import Draft202012Validator


def load(path):
    return yaml.safe_load(path.read_text())


def validate():
    providers = {}
    consumers = set()
    for path in Path("domains").glob("*/services/*/service.yaml"):
        service = load(path)
        domain = path.parents[2]
        owner = load(domain / "domain.yaml")
        if not owner["owner"] or owner["name"] != domain.name:
            raise ValueError(f"Invalid domain metadata in {domain}")
        if service["domain"] != domain.name or service["name"] != path.parent.name:
            raise ValueError(f"Service identity mismatch in {path}")
        consumers.update(service["consumes"])
        for name in service["provides"]:
            if name in providers:
                raise ValueError(f"Duplicate provider for {name}")
            spec = load(domain / "contracts/openapi" / f"{name}.yaml")
            for route in spec["paths"].values():
                for response in route["get"]["responses"].values():
                    schema = response["content"]["application/json"]["schema"]
                    Draft202012Validator.check_schema(schema)
            providers[name] = service["name"]
    missing = consumers.difference(providers)
    if missing or not providers:
        raise ValueError(f"Check contract providers. Unresolved contracts: {missing}")
    print(f"Validated {len(providers)} contracts")


if __name__ == "__main__":
    validate()
