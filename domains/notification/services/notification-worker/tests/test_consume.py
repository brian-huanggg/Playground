import io
import json
import unittest
from pathlib import Path

from notification_worker.adapters.stream import consume

EXAMPLE = Path(__file__).parents[5] / "contracts/events/order/order-placed.v1.example.json"


class ConsumeTest(unittest.TestCase):
    def test_accepts_contract_example(self):
        out = io.StringIO()
        self.assertEqual(consume([EXAMPLE.read_text()], out), 0)
        self.assertEqual(out.getvalue(), "to=c-1 Order o-123 received: 12.00 TWD\n")

    def test_rejects_bad_events_and_continues(self):
        good = EXAMPLE.read_text()
        incomplete = json.dumps({"type": "order.placed.v1"})
        out = io.StringIO()
        with self.assertLogs("notification-worker"):
            self.assertEqual(consume(["nope", incomplete, good], out), 2)
        self.assertIn("o-123", out.getvalue())

    def test_rejects_values_outside_the_contract(self):
        example = json.loads(EXAMPLE.read_text())
        bad = [
            json.dumps(example | change)
            for change in ({"amountCents": -5}, {"customerId": ""}, {"currency": "twd"})
        ]
        bad += ["9" * 5000, "[" * 100_000]
        out = io.StringIO()
        with self.assertLogs("notification-worker"):
            self.assertEqual(consume(bad, out), len(bad))
        self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
