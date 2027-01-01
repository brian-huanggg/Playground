"""Check the live demo endpoints against their providers' OpenAPI schemas."""

import json
import sys
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

import yaml
from jsonschema import validate


def check(domain, name, expected, status="200"):
    root = Path("domains") / domain
    metadata = root / "services" / name / "service.yaml"
    port = yaml.safe_load(metadata.read_text())["port"]
    spec = root / "contracts/openapi" / f"{name}.v1.yaml"
    paths = yaml.safe_load(spec.read_text())["paths"]
    path, operation = next(iter(paths.items()))
    schema = operation["get"]["responses"][status]["content"]["application/json"]["schema"]
    for attempt in range(30):
        try:
            try:
                response = urlopen(f"http://127.0.0.1:{port}{path}", timeout=4)
            except HTTPError as error:
                response = error
            with response:
                if response.status != int(status):
                    raise OSError(f"Unexpected HTTP {response.status} for {name}")
                data = json.load(response)
            validate(data, schema)
            if data != expected:
                raise ValueError(f"Unexpected {name} response: {data}")
            print(name, status, data)
            return
        except OSError:
            if attempt == 29:
                raise
            time.sleep(1)


if "--offline" in sys.argv:
    check("ordering", "order-api", {"error": "Inventory unavailable"}, "503")
else:
    check("inventory", "inventory-api", {"available": 3})
    check("ordering", "order-api", {"orderable": True})
