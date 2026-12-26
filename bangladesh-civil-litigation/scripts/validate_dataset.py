#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def validate():
    print("[*] Validating JSON & JSONL integrity across dataset...")
    errors = 0
    count = 0
    for p in (ROOT / "data/processed").glob("**/*.jsonl"):
        with open(p, "r", encoding="utf-8") as f:
            for idx, line in enumerate(f, 1):
                try:
                    data = json.loads(line)
                    assert "record_id" in data
                    assert "verification_status" in data
                    count += 1
                except Exception as e:
                    print(f"Error in {p}:{idx}: {e}")
                    errors += 1
    print(f"[RESULT] {count} records checked. Errors: {errors}")
    return errors == 0

if __name__ == '__main__':
    if not validate():
        sys.exit(1)
