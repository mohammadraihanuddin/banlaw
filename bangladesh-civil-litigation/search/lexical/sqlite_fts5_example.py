#!/usr/bin/env python3
import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).parent / "civil_litigation_fts.db"

def init_fts5_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''
        CREATE VIRTUAL TABLE IF NOT EXISTS legal_records_fts USING fts5(
            record_id,
            domain_code,
            title,
            title_bn,
            content,
            citation,
            tokenize='porter unicode61'
        )
    ''')
    conn.commit()
    return conn

def search_fts(query_str, limit=10):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    sql = "SELECT record_id, domain_code, title, title_bn, rank FROM legal_records_fts WHERE legal_records_fts MATCH ? ORDER BY rank LIMIT ?"
    cur.execute(sql, (query_str, limit))
    return cur.fetchall()

if __name__ == "__main__":
    print(f"Initialized SQLite FTS5 database at {DB_PATH}")
