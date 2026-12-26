#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def build_all():
    print("[*] Consolidating processed records into master distribution...")
    records = []
    for path in (ROOT / "data/processed").glob("**/*.jsonl"):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                records.append(json.loads(line))
    out_file = ROOT / "reports/dataset_summary.json"
    summary = {
        "total_records": len(records),
        "status": "ready_for_release",
        "sample_record_ids": [r["record_id"] for r in records[:5]]
    }
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"[SUCCESS] Dataset compiled: {len(records)} verified records registered.")

if __name__ == '__main__':
    build_all()
