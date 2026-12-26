#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def validate_schemas():
    schema_dir = ROOT / "schemas"
    schemas = list(schema_dir.glob("*.json"))
    print(f"[*] Validating {len(schemas)} JSON schemas...")
    for s in schemas:
        with open(s, "r", encoding="utf-8") as f:
            data = json.load(f)
            assert "$schema" in data or "type" in data
    print("[SUCCESS] All schemas parsed successfully.")

if __name__ == '__main__':
    validate_schemas()
