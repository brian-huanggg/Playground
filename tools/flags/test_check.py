import json
import unittest
from contextlib import chdir
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

import check

TODAY = date(2030, 1, 15)


def flag(**overrides):
    return {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": "off",
        "metadata": {"owner": "team", "expires": "2030-01-15"},
        **overrides,
    }


class FlagTests(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(TemporaryDirectory())
        self.enterContext(chdir(directory))

    def write(self, context, content):
        path = Path("domains", context, check.FILE_NAME)
        path.parent.mkdir(parents=True)
        path.write_text(content)

    def errors(self, definition):
        self.write("a", json.dumps({"flags": {"new-checkout": definition}}))
        return list(check.errors(TODAY))

    def test_valid(self):
        self.assertEqual(self.errors(flag()), [])

    def test_expired(self):
        found = self.errors(flag(metadata={"owner": "team", "expires": "2030-01-14"}))
        self.assertIn("expired", found[0])

    def test_missing_metadata(self):
        self.assertEqual(len(self.errors(flag(metadata={}))), 2)

    def test_unknown_default(self):
        self.assertIn("defaultVariant", self.errors(flag(defaultVariant="maybe"))[0])

    def test_duplicate_and_malformed(self):
        content = json.dumps({"flags": {"x": flag()}})
        self.write("a", content)
        self.write("b", content)
        self.write("c", "[]")
        found = list(check.errors(TODAY))
        self.assertIn("already defined", found[0])
        self.assertIn('"flags"', found[1])


if __name__ == "__main__":
    unittest.main()
