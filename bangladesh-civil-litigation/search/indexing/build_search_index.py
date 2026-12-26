#!/usr/bin/env python3
import sqlite3
import json
from pathlib import Path

def build_fts():
    db_path = Path("/bangladesh-civil-litigation-dataset/search/lexical/civil_litigation_fts.db")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS legal_records_fts")
    cur.execute('''
        CREATE VIRTUAL TABLE legal_records_fts USING fts5(
            record_id,
            domain_code,
            title,
            title_bn,
            content,
            citation
        )
    ''')
    data_dir = Path("/bangladesh-civil-litigation-dataset/data/processed")
    count = 0
    for p in data_dir.glob("**/*.jsonl"):
        with open(p, "r", encoding="utf-8") as f:
            for line in f:
                rec = json.loads(line)
                content = rec.get("content_en") or rec.get("ratio_decidendi") or rec.get("definition_en") or rec.get("issue_statement") or ""
                cur.execute('''
                    INSERT INTO legal_records_fts(record_id, domain_code, title, title_bn, content, citation)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    rec.get("record_id", ""),
                    rec.get("domain_code", ""),
                    rec.get("title", ""),
                    rec.get("title_bn", ""),
                    content,
                    rec.get("source_citation", "")
                ))
                count += 1
    conn.commit()
    conn.close()
    print(f"Indexed {count} records into SQLite FTS5 database at {db_path}")

if __name__ == "__main__":
    build_fts()
