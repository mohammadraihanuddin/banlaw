import unittest
import json
from pathlib import Path

class TestCitationIntegrity(unittest.TestCase):
    def test_citations_non_empty(self):
        root = Path(__file__).resolve().parent.parent
        for p in (root / "data/processed").glob("**/*.jsonl"):
            with open(p, "r", encoding="utf-8") as f:
                for line in f:
                    rec = json.loads(line)
                    self.assertIn("source_citation", rec)
                    self.assertTrue(len(rec["source_citation"]) > 3)

if __name__ == '__main__':
    unittest.main()
