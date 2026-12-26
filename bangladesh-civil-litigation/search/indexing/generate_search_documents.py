#!/usr/bin/env python3
import json
from pathlib import Path

def generate_docs():
    data_dir = Path("/bangladesh-civil-litigation-dataset/data/processed")
    docs = []
    for p in data_dir.glob("**/*.jsonl"):
        with open(p, "r", encoding="utf-8") as f:
            for line in f:
                rec = json.loads(line)
                docs.append({
                    "id": rec.get("record_id"),
                    "title": rec.get("title", ""),
                    "title_bn": rec.get("title_bn", ""),
                    "content": rec.get("content_en", "") or rec.get("ratio_decidendi", "") or rec.get("definition_en", ""),
                    "domain_code": rec.get("domain_code", "")
                })
    return docs

if __name__ == "__main__":
    docs = generate_docs()
    print(f"Generated {len(docs)} search index documents.")
