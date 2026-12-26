import unittest
import json
from pathlib import Path

class TestSchemaValidation(unittest.TestCase):
    def test_schemas_parse(self):
        root = Path(__file__).resolve().parent.parent
        schemas = list((root / "schemas").glob("*.json"))
        self.assertGreaterEqual(len(schemas), 10)
        for s in schemas:
            with open(s, "r", encoding="utf-8") as f:
                d = json.load(f)
                self.assertTrue("type" in d or "properties" in d or "$schema" in d)

if __name__ == '__main__':
    unittest.main()
