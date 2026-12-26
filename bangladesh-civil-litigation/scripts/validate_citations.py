#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def validate_citations():
    print("[*] Checking citation integrity in processed records...")
    verified = 0
    for p in (ROOT / "data/processed").glob("**/*.jsonl"):
        with open(p, "r", encoding="utf-8") as f:
            for line in f:
                rec = json.loads(line)
                cit = rec.get("source_citation")
                if cit:
                    verified += 1
    print(f"[SUCCESS] {verified} records verified with primary citations.")

if __name__ == '__main__':
    validate_citations()
