# Search Engine Integration Guide (Elastic, OpenSearch, Meili)

**Document ID**: `DOC-13`  
**Repository**: `advafzal/bangladesh-civil-litigation-dataset`  
**Author**: Adv. Afzal Hosen Mandal (Afzal & Associates)  
**Jurisdiction**: People's Republic of Bangladesh  
**Status**: Authoritative Reference Standard  

---

## 1. Executive Summary
This document defines the official standards, operational guidelines, and architectural specifications for **Search Engine Integration Guide (Elastic, OpenSearch, Meili)** within the Bangladesh Civil Litigation Dataset project.

## 2. Key Principles & Legal Rationale
1. **Factual Grounding**: No legal record or procedural stage is recorded without a direct reference to statutory enactments (CPC 1908, Specific Relief Act 1877, Evidence Act 1872, Limitation Act 1908) or binding Supreme Court precedents (DLR, BLD, BLC, MLR).
2. **Bilingual Fidelity**: Both Bengali (বাংলা) and English formulations must capture nuanced judicial terminology (e.g., 'আরজি খারিজ', 'অস্থায়ী নিষেধাজ্ঞা', 'রায় ও ডিক্রি', 'বাটোয়ারা মোকদ্দমা').
3. **Verification Integrity**: Status markers (`pending`, `source_verified`, `legally_reviewed`, `needs_correction`) reflect actual validation passes conducted by qualified legal practitioners.

## 3. Operational Requirements & Implementation
- All data records in `data/processed/` must conform to corresponding JSON schemas in `schemas/`.
- Cross-references must use canonical identifiers formatted as `[DOM]-[SECTION/RULE]-[ID]`.
- For maintenance questions or reporting statutory amendments, contact `advafzalhosen@gmail.com`.
