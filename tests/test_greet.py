import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sandbox.greet import greet  # noqa: E402


class GreetTests(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertEqual(greet("Marcus"), "Hello, Marcus!")

    def test_strips_whitespace(self):
        self.assertEqual(greet("  team "), "Hello, team!")

    def test_rejects_blank(self):
        with self.assertRaises(ValueError):
            greet("   ")


if __name__ == "__main__":
    unittest.main()
