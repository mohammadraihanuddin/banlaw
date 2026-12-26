#!/usr/bin/env python3
import zipfile
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIP_OUT = Path("/bangladesh-civil-litigation-dataset.zip")

def package():
    print(f"[*] Packaging {ROOT} into {ZIP_OUT}...")
    with zipfile.ZipFile(ZIP_OUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in ROOT.rglob("*"):
            if "node_modules" not in p.parts and not p.name.endswith(".pyc") and not p.name.startswith(".git"):
                arcname = str(p.relative_to(ROOT.parent))
                zf.write(p, arcname)
    size_mb = ZIP_OUT.stat().st_size / (1024 * 1024)
    print(f"[SUCCESS] Archive generated: {ZIP_OUT} ({size_mb:.2f} MB)")

if __name__ == '__main__':
    package()
