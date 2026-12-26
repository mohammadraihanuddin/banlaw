#!/usr/bin/env python3
from load_dataset import load_records

if __name__ == '__main__':
    recs = load_records("legislation")
    bilingual = [r for r in recs if r["language"] == "bilingual"]
    print(f"Bilingual records count: {len(bilingual)}")
