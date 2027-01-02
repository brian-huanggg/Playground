#!/usr/bin/env python3
"""Check the dependency and naming rules of ADR 0002.

Run from the workspace root with `bazel` on PATH.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOTS = ("proto", "graphql", "openapi", "products", "platform", "libs", "tools")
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


def dependency_rules():
    """Yield (source directory, query matching targets it must not depend on)."""
    # A pattern without any package is a query error, so list only existing ones.
    products = "//products/..." if has_packages("products") else None
    platform = "//platform/..." if has_packages("platform") else None
    if products:
        for product in sorted(Path("products").iterdir()):
            if product.is_dir() and has_packages(product):
                yield product.as_posix(), f"{products} except //{product.as_posix()}/..."
        for source in ("platform", "libs", "proto"):
            if has_packages(source):
                yield source, products
    if platform:
        for source in ("libs", "proto"):
            if has_packages(source):
                yield source, platform


def main():
    errors = list(naming_errors())
    for source, forbidden in dependency_rules():
        found = forbidden_deps(source, forbidden)
        if found:
            errors.append(f"//{source}/... must not depend on: {', '.join(found)}")
    if errors:
        sys.exit("\n".join(errors))
    print("Architecture checks passed")


if __name__ == "__main__":
    main()
