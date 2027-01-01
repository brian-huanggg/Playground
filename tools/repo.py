"""Shared knowledge of the repository layout."""

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVICE_GLOBS = ("apps/*/service.toml", "domains/*/services/*/service.toml")


def services(root: Path = ROOT) -> dict[str, list[str]]:
    """Map each service directory to its declared dependencies."""
    return {
        path.parent.relative_to(root).as_posix(): tomllib.loads(path.read_text()).get("depends_on", [])
        for pattern in SERVICE_GLOBS
        for path in sorted(root.glob(pattern))
    }
