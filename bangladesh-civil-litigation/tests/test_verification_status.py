import unittest
import json
from pathlib import Path

class TestVerificationStatus(unittest.TestCase):
    def test_status_allowed(self):
        allowed = {"pending", "source_verified", "legally_reviewed", "needs_correction", "unknown"}
        root = Path(__file__).resolve().parent.parent
        for p in (root / "data/processed").glob("**/*.jsonl"):
            with open(p, "r", encoding="utf-8") as f:
                for line in f:
                    rec = json.loads(line)
                    self.assertIn(rec["verification_status"], allowed)

if __name__ == '__main__':
    unittest.main()
