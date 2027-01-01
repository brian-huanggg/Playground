"""Fail when code or service.toml crosses a dependency boundary (ADR 0001)."""

import ast
import os
import re
import sys
from pathlib import Path

from repo import ROOT, services

GO_MODULE = "github.com/brian-huanggg/playground/"
SKIP = {"node_modules", "__pycache__", "bin"}
QUOTED = re.compile(r'"([^"\n]+)"')
GO_IMPORT = re.compile(r'^import\s*(?:\((.*?)^\)|(?:[\w.]+\s+)?("[^"]+"))', re.M | re.S)
# Strings are matched too, so that "//" inside one is not taken for a comment.
TS_STRING_OR_COMMENT = re.compile(
    r'''("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`)|//[^\n]*|/\*.*?\*/''', re.S
)
TS_IMPORT = re.compile(r'''(?:\bfrom|\bimport|\brequire)\s*\(?\s*["']([^"'\n]+)["']''')


def unit(path: str) -> tuple[str, str] | None:
    """Return (kind, directory) of the unit that owns a repository path."""
    p = path.split("/")
    if p[0] == "apps" and len(p) > 1:
        return "service", "/".join(p[:2])
    if p[0] == "domains" and len(p) > 3 and p[2] == "services":
        return "service", "/".join(p[:4])
    if p[0] == "domains" and len(p) > 2 and p[2] == "libs":
        return "domain-lib", "/".join(p[:4])
    if p[0] in ("libs", "contracts"):
        return p[0], p[0]
    return None


def allowed(source: str, target: str) -> bool:
    src, dst = unit(source), unit(target)
    if src is None or dst is None or src == dst:
        return True
    if src[0] in ("libs", "contracts"):
        return dst[0] == src[0]
    if dst[0] == "contracts":
        return True
    if dst[0] == "libs":
        return True
    if dst[0] == "domain-lib":
        # Only services and libs of the same domain.
        return source.startswith("domains/") and source.split("/")[1] == target.split("/")[1]
    return False


def python_packages(root: Path) -> dict[str, str]:
    """Map importable package names to their directories (src layout)."""
    return {
        init.parent.name: init.parent.relative_to(root).as_posix()
        for init in root.glob("**/src/*/__init__.py")
        if not SKIP.intersection(init.relative_to(root).parts)
    }


def npm_packages(root: Path) -> dict[str, str]:
    found = {}
    for manifest in root.glob("**/package.json"):
        if not SKIP.intersection(manifest.relative_to(root).parts) and manifest.parent != root:
            match = re.search(r'"name"\s*:\s*"([^"]+)"', manifest.read_text())
            if match:
                found[match[1]] = manifest.parent.relative_to(root).as_posix()
    return found


def imports(file: Path, rel: str, py: dict[str, str], npm: dict[str, str]):
    """Yield the repository paths that a source file imports."""
    text = file.read_text()
    if file.suffix == ".go":
        for match in GO_IMPORT.finditer(text):
            for name in QUOTED.findall(match[1] or match[2]):
                if name.startswith(GO_MODULE):
                    yield name.removeprefix(GO_MODULE)
    elif file.suffix == ".py":
        for node in ast.walk(ast.parse(text, filename=rel)):
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0:
                names = [node.module or ""]
            else:
                continue
            for name in names:
                if name.split(".")[0] in py:
                    yield py[name.split(".")[0]]
    else:
        code = TS_STRING_OR_COMMENT.sub(lambda m: m[1] or " ", text)
        for name in TS_IMPORT.findall(code):
            if name.startswith("."):
                yield os.path.normpath(f"{os.path.dirname(rel)}/{name}").replace(os.sep, "/")
            else:
                for package, directory in npm.items():
                    if name == package or name.startswith(package + "/"):
                        yield directory


def violations(root: Path = ROOT) -> list[str]:
    found = []
    for service, depends_on in services(root).items():
        for target in depends_on:
            if not (root / target).is_dir():
                found.append(f"{service}/service.toml: {target} does not exist")
            elif not allowed(service, target):
                found.append(f"{service}/service.toml: may not depend on {target}")
    py, npm = python_packages(root), npm_packages(root)
    for directory, subdirs, files in os.walk(root):
        subdirs[:] = [d for d in subdirs if d not in SKIP and not d.startswith(".")]
        for name in files:
            file = Path(directory, name)
            if file.suffix not in (".go", ".py", ".ts", ".tsx"):
                continue
            rel = file.relative_to(root).as_posix()
            for target in imports(file, rel, py, npm):
                if not allowed(rel, target):
                    found.append(f"{rel}: may not import {target}")
    return sorted(found)


if __name__ == "__main__":
    problems = violations()
    print("\n".join(problems) or "boundaries ok")
    sys.exit(1 if problems else 0)
