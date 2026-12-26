import unittest
import json
from pathlib import Path

class TestUniqueIDs(unittest.TestCase):
    def test_record_ids_unique(self):
        root = Path(__file__).resolve().parent.parent
        seen = set()
        for p in (root / "data/processed").glob("**/*.jsonl"):
            with open(p, "r", encoding="utf-8") as f:
                for line in f:
                    rec = json.loads(line)
                    rid = rec["record_id"]
                    self.assertNotIn(rid, seen, f"Duplicate ID: {rid}")
                    seen.add(rid)

if __name__ == '__main__':
    unittest.main()
