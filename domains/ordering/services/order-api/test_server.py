import unittest
from unittest.mock import patch

from server import eligibility


class EligibilityTest(unittest.TestCase):
    @patch("server.urlopen")
    def test_stock(self, fetch):
        for count in (0, 3):
            fetch.return_value.__enter__.return_value.read.return_value = (
                '{"available": %d}' % count
            )
            self.assertEqual(eligibility(), (200, {"orderable": count > 0}))

    @patch("server.urlopen", side_effect=TimeoutError)
    def test_timeout(self, fetch):
        self.assertEqual(eligibility()[0], 503)
