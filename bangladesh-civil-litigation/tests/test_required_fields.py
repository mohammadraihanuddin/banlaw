import unittest
import json
from pathlib import Path

class TestRequiredFields(unittest.TestCase):
    def test_required_fields_present(self):
        root = Path(__file__).resolve().parent.parent
        for p in (root / "data/processed").glob("**/*.jsonl"):
            with open(p, "r", encoding="utf-8") as f:
                for line in f:
                    rec = json.loads(line)
                    self.assertIn("record_id", rec)
                    self.assertIn("domain_code", rec)
                    self.assertIn("title", rec)
                    self.assertIn("verification_status", rec)

if __name__ == '__main__':
    unittest.main()
