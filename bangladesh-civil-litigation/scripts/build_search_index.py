#!/usr/bin/env python3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT / "search/indexing"))
from build_search_index import build_fts

if __name__ == '__main__':
    build_fts()
