"""Turns ordering events into customer notifications."""

from dataclasses import dataclass

REQUIRED = {"orderId": str, "customerId": str, "amountCents": int, "currency": str}


class InvalidEvent(ValueError):
    pass


@dataclass(frozen=True)
class Notification:
    customer_id: str
    message: str


def from_order_placed(event: object) -> Notification:
    # Unknown fields are ignored, so producers can add optional ones.
    if not isinstance(event, dict) or event.get("type") != "order.placed.v1":
        raise InvalidEvent("not an order.placed.v1 event")
    for name, kind in REQUIRED.items():
        if type(event.get(name)) is not kind:
            raise InvalidEvent(f"{name} is missing or not {kind.__name__}")
    amount = f"{event['amountCents'] // 100}.{event['amountCents'] % 100:02d}"
    return Notification(
        customer_id=event["customerId"],
        message=f"Order {event['orderId']} received: {amount} {event['currency']}",
    )
