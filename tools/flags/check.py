#!/usr/bin/env python3
"""Check the flag definitions described in ADR 0008. Run from the repository root."""

import json
import sys
from datetime import date
from pathlib import Path

ROOTS = ("domains", "platform", "apps")
FILE_NAME = "flags.flagd.json"


def flag_errors(flag, today):
    if not isinstance(flag, dict):
        yield "definition must be an object"
        return
    if flag.get("state") not in ("ENABLED", "DISABLED"):
        yield "state must be ENABLED or DISABLED"
    variants = flag.get("variants")
    if not isinstance(variants, dict) or not variants:
        yield "variants must be a non-empty object"
    elif flag.get("defaultVariant") not in variants:
        yield "defaultVariant must name one of the variants"
    metadata = flag.get("metadata")
    if not isinstance(metadata, dict):
        metadata = {}
    if not metadata.get("owner"):
        yield "metadata.owner is required"
    try:
        expires = date.fromisoformat(metadata.get("expires", ""))
    except (TypeError, ValueError):
        yield "metadata.expires must be a YYYY-MM-DD date"
    else:
        if expires < today:
            yield f"expired on {expires}; remove the flag or justify a new date"


def errors(today):
    seen = {}
    for path in sorted(p for root in ROOTS for p in Path(root).rglob(FILE_NAME)):
        try:
            flags = json.loads(path.read_text())["flags"]
            items = flags.items()
        except (ValueError, KeyError, TypeError, AttributeError):
            yield f'{path}: expected JSON with a "flags" object'
            continue
        for key, flag in items:
            if key in seen:
                yield f"{path}: {key} is already defined in {seen[key]}"
            seen[key] = path
            for error in flag_errors(flag, today):
                yield f"{path}: {key}: {error}"


def main():
    found = list(errors(date.today()))
    if found:
        sys.exit("\n".join(found))
    print("Feature flag checks passed")


if __name__ == "__main__":
    main()
