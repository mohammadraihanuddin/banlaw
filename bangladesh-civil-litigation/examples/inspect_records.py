#!/usr/bin/env python3
from load_dataset import load_records

if __name__ == '__main__':
    recs = load_records("case_law")
    print("Sample Case Law:")
    print(recs[0])
