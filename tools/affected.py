"""Print, as JSON, the services affected by the changes since a git revision.

A change inside a service, or inside something it depends_on, selects it.
A change to shared build files, or an unknown base, selects everything.
"""

import json
import subprocess
import sys

from repo import ROOT, services

GLOBAL = ("Makefile", "go.work", "mise.toml", "package.json", "package-lock.json", "tools/", ".github/")


def affected(changed: list[str], graph: dict[str, list[str]]) -> list[str]:
    if any(f == g or (g.endswith("/") and f.startswith(g)) for f in changed for g in GLOBAL):
        return sorted(graph)
    return sorted(
        service
        for service, depends_on in graph.items()
        if any(f.startswith(f"{d}/") for f in changed for d in [service, *depends_on])
    )


def main(base: str) -> None:
    diff = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", f"{base}...HEAD"],
        cwd=ROOT, capture_output=True, text=True,
    )
    graph = services()
    result = affected(diff.stdout.splitlines(), graph) if diff.returncode == 0 else sorted(graph)
    print(json.dumps(result))


if __name__ == "__main__":
    main(sys.argv[1])
