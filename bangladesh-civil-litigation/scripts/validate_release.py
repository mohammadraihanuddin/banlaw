#!/usr/bin/env python3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def validate_release():
    print("[*] Validating release assets...")
    required = ["README.md", "LICENSE", "CITATION.cff", "release/release_manifest.json"]
    for r in required:
        if not (ROOT / r).exists():
            print(f"[FAIL] Missing {r}")
            sys.exit(1)
    print("[SUCCESS] All release prerequisites validated.")

if __name__ == '__main__':
    validate_release()
