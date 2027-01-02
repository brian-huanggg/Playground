"""Run from the workspace root with Bazelisk available as bazel."""

import json
import re
import subprocess
from pathlib import Path


def query(expression):
    return subprocess.check_output(["bazel", "query", expression], text=True).splitlines()


def require(condition, message):
    if not condition:
        raise SystemExit(message)


for root in ("domains", "contracts", "apps", "libs", "platform"):
    for directory in Path(root).glob("*/*"):
        if directory.is_dir():
            for part in directory.parts:
                require(re.fullmatch("[a-z][a-z0-9_]*", part), f"Invalid name in {directory}")

for path in Path("contracts").rglob("*.json"):
    json.loads(path.read_text())

for context in Path("domains").glob("*/*"):
    if not context.is_dir():
        continue
    metadata = json.loads((context / "context.yaml").read_text())
    require(metadata["domain"] == context.parent.name, f"Domain mismatch in {context}")
    require(metadata["name"] == context.name, f"Name mismatch in {context}")
    require(metadata["owner"] and metadata["primary_language"], f"Missing ownership in {context}")
    require(isinstance(metadata["workloads"], list), f"Invalid workloads in {context}")
    forbidden = query(f"deps(//{context}/...) intersect (//domains/... except //{context}/...)")
    require(not forbidden, f"Cross-context dependencies in {context}: {forbidden}")

require(not query("deps(//contracts/...) intersect //domains/..."), "Contracts depend on implementations")
print("Architecture checks passed")
