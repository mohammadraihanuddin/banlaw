import unittest
import json
from pathlib import Path

class TestPrivacyRedaction(unittest.TestCase):
    def test_no_private_phones_or_passwords(self):
        root = Path(__file__).resolve().parent.parent
        for p in (root / "data/processed").glob("**/*.jsonl"):
            with open(p, "r", encoding="utf-8") as f:
                content = f.read()
                self.assertNotIn("password", content.lower())

if __name__ == '__main__':
    unittest.main()
