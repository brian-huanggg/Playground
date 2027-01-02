#!/usr/bin/env python3
"""Check the dependency and naming rules of ADR 0002.

Run from the workspace root with `bazel` on PATH.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

import yaml
from graphql import parse
from jsonschema import Draft202012Validator
from openapi_spec_validator import validate

SCHEMA = Draft202012Validator(json.loads(Path(__file__).with_name("context.schema.json").read_text()))
ROOTS = ("contracts", "domains", "apps", "platform", "libs", "tools")
SNAKE_CASE = re.compile(r"[a-z][a-z0-9_]*")


def has_packages(directory):
    return any(Path(directory).rglob("BUILD.bazel")) or any(Path(directory).rglob("BUILD"))


def forbidden_deps(source, forbidden):
    """Targets in `forbidden` that anything under `source` depends on."""
    expression = f"deps(//{source}/...) intersect ({forbidden})"
    result = subprocess.run(
        ["bazel", "query", expression], check=True, stdout=subprocess.PIPE, text=True
    )
    return result.stdout.split()


def naming_errors():
    for root in ROOTS:
        for directory in Path(root).rglob("*"):
            if directory.is_dir() and directory.name != "__pycache__":
                if not SNAKE_CASE.fullmatch(directory.name):
                    yield f"{directory}: directory name is not snake_case"


def directories(pattern):
    return sorted(p for p in Path().glob(pattern) if p.is_dir() and p.name != "__pycache__")


def metadata_errors():
    owners = Path(".github/CODEOWNERS").read_text().splitlines()
    for context in directories("domains/*/*"):
        path = context / "context.yaml"
        try:
            data = yaml.safe_load(path.read_text())
        except (OSError, yaml.YAMLError) as error:
            yield f"{path}: {error}"
            continue
        errors = list(SCHEMA.iter_errors(data))
        if errors:
            for error in errors:
                yield f"{path} {error.json_path}: {error.message}"
            continue
        if (data["domain"], data["name"]) != context.parts[1:]:
            yield f"{path}: domain/name must match directory"
        names = [w["name"] for w in data["workloads"]]
        actual = directories(f"{context}/workloads/*")
        if sorted(names) != [p.name for p in actual]:
            yield f"{path}: workloads must match workload directories exactly"
        for root in (context, Path("contracts", *context.parts[1:])):
            if root.exists() and f"/{root}/ @{data['owner']}" not in owners:
                yield f"{root}: missing owner entry in CODEOWNERS"
    for contract in directories("contracts/*/*"):
        if not Path("domains", *contract.parts[1:]).is_dir():
            yield f"{contract}: missing owning context"


def dependency_rules():
    roots = {root for root in ROOTS if has_packages(root)}
    for root, pattern in (("domains", "domains/*/*"), ("apps", "apps/*")):
        for unit in directories(pattern):
            if has_packages(unit):
                yield str(unit), f"//{root}/... except //{unit}/..."
    for source, blocked in {
        "domains": {"apps"},
        "apps": {"domains"},
        "platform": {"domains", "apps"},
        "libs": {"domains", "apps", "platform", "contracts"},
        "contracts": {"domains", "apps", "platform", "libs"},
    }.items():
        if source in roots and blocked & roots:
            yield source, " union ".join(f"//{r}/..." for r in sorted(blocked & roots))


def main():
    errors = [*naming_errors(), *metadata_errors()]
    if errors:
        sys.exit("\n".join(errors))
    for path in Path("contracts").rglob("*.graphql"):
        parse(path.read_text())
    for path in Path("contracts").glob("*/*/openapi/**/*.json"):
        validate(json.loads(path.read_text()))
    for source, forbidden in dependency_rules():
        found = forbidden_deps(source, forbidden)
        if found:
            errors.append(f"//{source}/... must not depend on: {', '.join(found)}")
    if errors:
        sys.exit("\n".join(errors))
    print("Architecture checks passed")


if __name__ == "__main__":
    main()
