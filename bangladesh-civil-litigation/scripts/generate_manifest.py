#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def generate_manifest():
    manifest = []
    for p in ROOT.rglob("*"):
        if p.is_file() and not p.name.startswith(".git") and "node_modules" not in p.parts:
            manifest.append(str(p.relative_to(ROOT)))
    manifest.sort()
    out = ROOT / "release/release_manifest.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"total_files": len(manifest), "files": manifest}, f, indent=2)
    print(f"[SUCCESS] Manifest generated: {len(manifest)} files cataloged.")

if __name__ == '__main__':
    generate_manifest()
