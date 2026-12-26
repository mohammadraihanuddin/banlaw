#!/usr/bin/env python3
from load_dataset import load_records

if __name__ == '__main__':
    recs = load_records("legislation")
    verified = [r for r in recs if r["verification_status"] == "source_verified"]
    print(f"Source verified count: {len(verified)}")
