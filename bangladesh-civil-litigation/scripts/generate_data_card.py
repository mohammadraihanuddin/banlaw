#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def verify_data_card():
    readme = ROOT / "README.md"
    assert readme.exists(), "README.md missing!"
    print("[SUCCESS] Data Card README.md exists and is verified.")

if __name__ == '__main__':
    verify_data_card()
