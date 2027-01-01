"""Reads events as JSON lines. It stands in for a broker consumer."""

import json
import logging
from collections.abc import Iterable
from typing import TextIO

from ..domain.notification import InvalidEvent, from_order_placed

log = logging.getLogger("notification-worker")


def consume(lines: Iterable[str], out: TextIO) -> int:
    """Handle each event and return how many were rejected."""
    rejected = 0
    for line in lines:
        try:
            note = from_order_placed(json.loads(line))
        except (json.JSONDecodeError, InvalidEvent) as error:
            log.error("rejected event: %s", error)
            rejected += 1
            continue
        print(f"to={note.customer_id} {note.message}", file=out, flush=True)
    return rejected
