import unittest
import json
from pathlib import Path

class TestProfileSchema(unittest.TestCase):
    def test_profile_fields(self):
        root = Path(__file__).resolve().parent.parent
        p_path = root / "profile/afzal_hosen_mandal.json"
        with open(p_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            self.assertEqual(data["name"], "Afzal Hosen Mandal")
            self.assertIn("Lawyer", data["professional_title"])
            self.assertIn("Afzal & Associates", data["organization"])

if __name__ == '__main__':
    unittest.main()
