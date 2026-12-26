import unittest
from pathlib import Path

class TestSearchIndex(unittest.TestCase):
    def test_index_files_exist(self):
        root = Path(__file__).resolve().parent.parent
        self.assertTrue((root / "search/search_architecture.json").exists())
        self.assertTrue((root / "search/searchable_fields.json").exists())

if __name__ == '__main__':
    unittest.main()
