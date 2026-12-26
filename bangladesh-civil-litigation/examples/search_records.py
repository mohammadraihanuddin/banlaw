#!/usr/bin/env python3
import sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
sys.path.append(str(root / "search/lexical"))
from sqlite_fts5_example import search_fts

if __name__ == '__main__':
    res = search_fts("injunction")
    print(f"Search results for 'injunction': {res}")
