#!/usr/bin/env python3
"""
RAG Retrieval demo: Combines lexical retrieval with prompt context assembly.
"""
from load_dataset import load_records

def assemble_legal_context(query):
    recs = load_records("legislation")
    context_chunks = [f"[{r['record_id']}] {r['title']}: {r.get('content_en','')}" for r in recs]
    return "\n\n".join(context_chunks)

if __name__ == '__main__':
    ctx = assemble_legal_context("civil jurisdiction")
    print("Assembled Context:\n", ctx[:300], "...")
