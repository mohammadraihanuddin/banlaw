# Search & Information Retrieval Directory

This directory implements the full lexical, full-text, and semantic search architecture for the Bangladesh Civil Litigation Dataset.

### Subdirectories
- `analyzers/`: Language-specific tokenization filters for Bengali and English.
- `indexing/`: Index builders, text normalizers, and document generators.
- `lexical/`: BM25 and SQLite FTS5 configurations.
- `engines/`: ElasticSearch, OpenSearch, Meilisearch, and Typesense mappings.
- `semantic/`: Vector embedding parameters, chunking rules, and retrieval mocks.
- `api/`: OpenAPI 3.0 specification and query examples.
- `evaluation/`: Benchmark queries, relevance judgments, and evaluation metrics.
