import unittest
import json
from pathlib import Path

class TestSocialLinkStatus(unittest.TestCase):
    def test_social_statuses(self):
        root = Path(__file__).resolve().parent.parent
        s_path = root / "profile/social_links.json"
        with open(s_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            for link in data["links"]:
                self.assertIn(link["verification_status"], ["found_in_search", "needs_direct_verification", "source_verified"])

if __name__ == '__main__':
    unittest.main()
