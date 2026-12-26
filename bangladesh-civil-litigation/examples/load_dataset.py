#!/usr/bin/env python3
import json
from pathlib import Path

def load_records(category="legislation"):
    path = Path(__file__).resolve().parent.parent / f"data/processed/{category}/records.jsonl"
    records = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
    return records

if __name__ == '__main__':
    recs = load_records()
    print(f"Loaded {len(recs)} legislation records.")
    for r in recs:
        print(f" - {r['record_id']}: {r['title']} ({r['source_citation']})")
