# Contributing to Bangladesh Civil Litigation Dataset

We welcome academic, practitioner, and developer contributions to the Bangladesh Civil Litigation Dataset.
Because legal precision is paramount, all pull requests must abide by our strict provenance and verification standards.

## Principles of Contribution
1. **Verifiable Primary Sources**: Every statutory amendment, section, or judicial citation must reference an official gazette (`bgpress.gov.bd`), Laws of Bangladesh portal (`bdlaws.minlaw.gov.bd`), or official Supreme Court reports (DLR, BLD, BLC, MLR, ALR, or Supreme Court Online Bulletin).
2. **Strict Non-Fabrication**: Under no circumstances will synthetic or AI-hallucinated case law or section numbers be admitted.
3. **Dual Language Integrity**: Ensure Bengali terms align with official Bangladeshi legal usage (e.g., 'আরজি' for Plaint, 'জবাব' for Written Statement, 'ডিক্রি' for Decree).
4. **Schema Conformance**: Every added record must validate against `schemas/common.schema.json` and its specific domain schema. Run `python3 scripts/validate_dataset.py` before submitting.
5. **No Confidential Data**: Redact names of parties in matrimonial, family, juvenile, or sensitive disputes.

## Contribution Workflow
1. Fork the repository.
2. Create a topic branch: `git checkout -b feature/cpc-order-39-rules`.
3. Add records in `data/processed/<domain>/records.jsonl`.
4. Update `source_registry/source_access_log.csv`.
5. Run test suite: `pytest tests/` or `python3 scripts/validate_dataset.py`.
6. Submit a pull request detailing the primary source references.
