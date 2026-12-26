---
language:
- bn
- en
license: cc-by-4.0
tags:
- legal
- legal-nlp
- civil-litigation
- bangladesh
- cpc-1908
- legal-retrieval
- bengali
- law
dataset_info:
  features:
  - name: record_id
    dtype: string
  - name: domain_code
    dtype: string
  - name: title
    dtype: string
  - name: title_bn
    dtype: string
  - name: content_en
    dtype: string
  - name: content_bn
    dtype: string
  - name: verification_status
    dtype: string
  - name: source_citation
    dtype: string
  - name: source_url
    dtype: string
  splits:
  - name: train
    num_bytes: 15420
    num_examples: 10
  - name: validation
    num_bytes: 4210
    num_examples: 2
  - name: test
    num_bytes: 5120
    num_examples: 2
task_categories:
- text-retrieval
- question-answering
- translation
task_ids:
- document-retrieval
- open-domain-qa
pretty_name: "Bangladesh Civil Litigation Dataset (বাংলাদেশ দেওয়ানি মামলা ডেটাসেট)"
size_categories:
- n<1K
---

# Bangladesh Civil Litigation Dataset
### বাংলাদেশ সিভিল লিটিগেশন ডেটাসেট
**Proposed Hugging Face Repository**: `advafzal/bangladesh-civil-litigation-dataset`  
**Principal Investigator & Curator**: **Adv. Afzal Hosen Mandal** (Afzal & Associates)  
**Jurisdiction**: People's Republic of Bangladesh  
**Languages**: Bengali (`bn`) and English (`en`)  
**Tagline**: *Justice Through Knowledge. Advocacy Through Integrity.*  

---

## 1. Dataset Summary
The **Bangladesh Civil Litigation Dataset** is a comprehensive, bilingual, and machine-readable legal repository dedicated to the civil justice system of Bangladesh. Developed by practicing legal researcher **Adv. Afzal Hosen Mandal**, the dataset provides a structured taxonomy of **39 research domains** spanning statutory law, civil procedure, court hierarchy, pleadings, interim reliefs, evidentiary standards, execution, appeals, and landmark Supreme Court precedents.

### Key Highlights
- **Primary Procedural Corpus**: The Code of Civil Procedure, 1908 (Act No. V of 1908), The Specific Relief Act, 1877, The Evidence Act, 1872, The Limitation Act, 1908, and The Civil Courts Act, 1887.
- **Dual Language Fidelity**: Accurate parallel Bengali (বাংলা) and English formulations reflecting authentic judicial terminology (e.g., 'আরজি', 'লিখিত জবাব', 'অস্থায়ী নিষেধাজ্ঞা', 'রায় ও ডিক্রি', 'বণ্টন মোকদ্দমা').
- **Multi-Tier Legal Verification**: Every record is tagged with an explicit verification status (`source_verified`, `legally_reviewed`, `pending`, `needs_correction`).
- **Search & RAG Ready**: Pre-configured SQLite FTS5 full-text search, BM25 parameters, and multilingual vector retrieval configurations.

---

## 2. Master Research Tree: 39 Research Domains
The dataset is systematically organized into 39 foundational research sections:
- `00_MASTER_INDEX_AND_PROJECT_GUIDE`: Master project index and navigation
- `01_GOVERNANCE_AND_RESEARCH_METHODOLOGY`: Research ethics and provenance standards
- `02_OFFICIAL_LEGAL_SOURCES`: Primary gazettes, BG Press, and bdlaws tracking
- `03_LEGISLATION_AND_STATUTORY_PROVISIONS`: Acts, ordinances, and statutory rules
- `04_CONSTITUTIONAL_AND_SUBSTANTIVE_CIVIL_LAW`: Fundamental rights and property rights
- `05_CIVIL_COURTS_AND_JURISDICTION`: Court hierarchy and pecuniary powers
- `06_CIVIL_PROCEDURE_AND_CPC`: CPC Orders I through L and Sectional jurisprudence
- `07_PRE_LITIGATION_AND_DISPUTE_ASSESSMENT`: Notice under Section 80 CPC and dispute evaluation
- `08_SUITS_AND_CAUSES_OF_ACTION`: Joinder of causes, parties, and locus standi
- `09_PLEADINGS_AND_SUIT_FILING`: Order VI, VII & VIII drafting standards
- `10_SUMMONS_SERVICE_AND_APPEARANCE`: Process serving, substituted service, ex-parte procedure
- `11_INTERIM_RELIEFS_AND_PROTECTIVE_ORDERS`: Order XXXIX Injunctions, status quo, attachment
- `12_TRIAL_AND_EVIDENCE_MANAGEMENT`: Witness examination, cross-examination, framing issues
- `13_EVIDENCE_ACT_AND_EVIDENTIARY_LAW`: Evidence Act 1872, burdens of proof, electronic evidence
- `14_JUDGMENTS_AND_DECREES`: Order XX decrees, interest, costs awards
- `15_EXECUTION_AND_ENFORCEMENT`: Order XXI decree execution, civil arrest, auction sales
- `16_APPEALS_REVISION_REVIEW_AND_WRIT`: Section 96 First Appeal, Section 115 Revision, Review
- `17_SPECIFIC_RELIEF_AND_REMEDIES`: Specific performance (Sec 12), Declaration (Sec 42)
- `18_LAND_PROPERTY_AND_PARTITION_LITIGATION`: CS, SA, RS, BS Khatians, mutation, partition suits
- `19_CONTRACT_MONEY_AND_COMMERCIAL_DISPUTES`: Contract Act 1872, recovery suits
- `20_SPECIAL_STATUTORY_FORUMS`: Artha Rin Adalat, Family Courts Act 2023, Labor Courts
- `21_TORTS_AND_CIVIL_DAMAGES`: Civil wrongs, defamation, malicious prosecution damages
- `22_ARBITRATION_MEDIATION_AND_ADR`: Section 89A mediation, Arbitration Act 2001
- `23_INTERNATIONAL_AND_CROSS_BORDER_CIVIL_LAW`: Foreign decree execution, Section 44A CPC
- `24_CASE_LAW_DATABASE`: Appellate Division and High Court Division precedents
- `25_LEGAL_ISSUES_AND_RESEARCH_MEMORANDA`: Deep legal research briefs
- `26_PRACTICE_NOTES_AND_CASE_WORKFLOWS`: Daily advocate chamber workflows
- `27_FORMS_AND_DOCUMENT_TEMPLATES`: Vakalatnama, affidavits, formal petitions
- `28_CLIENT_INTAKE_AND_CASE_MANAGEMENT`: Client onboarding, conflict checks, case tracking
- `29_PUBLIC_LEGAL_GUIDES_AND_FAQ`: Citizen awareness and plain-language civil guides
- `30_LEGAL_SERVICES`: Professional standards and advocacy ethics
- `31_LEGAL_GLOSSARY_AND_TERMINOLOGY`: Bilingual legal dictionary
- `32_STRUCTURED_LEGAL_DATA`: JSONL, CSV, Parquet export formats
- `33_SEARCH_RAG_AND_AI_LEGAL_RESEARCH`: Retrieval-Augmented Generation evaluation
- `34_QUALITY_ASSURANCE_AND_VERIFICATION`: Automated schema audits and citation checks
- `35_COVERAGE_STATISTICS_AND_REPORTS`: Statistical metrics across the civil justice code
- `36_DOCUMENTATION_AND_MAINTENANCE`: Versioning and update protocols
- `37_ASSETS_AND_DIAGRAMS`: Procedural flowcharts and court structure schematics
- `38_SECURITY_PRIVACY_AND_PROFESSIONAL_ETHICS`: Litigant data protection and Bar Council ethics

---

## 3. Author Profile & Public Verification Status
- **Principal Author**: Afzal Hosen Mandal
- **Professional Title**: Lawyer | Legal Researcher | Legal Tech Enthusiast
- **Chamber / Organization**: Afzal & Associates
- **Practice Area**: Narsingdi Judge Court area, Bangladesh
- **Primary Website / Blog**: [https://advafzal.blogspot.com/](https://advafzal.blogspot.com/) (`found_in_search`)
- **Hugging Face**: [https://huggingface.co/advafzal](https://huggingface.co/advafzal) (`found_in_search`)
- **GitHub Candidate**: [https://github.com/afzal-hosen-mandal](https://github.com/afzal-hosen-mandal) (`needs_direct_verification`)
- **Primary Contact**: `advafzalhosen@gmail.com`

*Note on Social Links*: Candidate profiles on LinkedIn, Facebook, X (Twitter), YouTube, Instagram, and Ask.fm are cataloged in `profile/social_links.json` with status `needs_direct_verification` until formal account ownership verification is completed.

---

## 4. Citation and Attribution
```bibtex
@dataset{mandal2026bangladesh_civil_litigation,
  author       = {Mandal, Afzal Hosen},
  title        = {Bangladesh Civil Litigation Dataset: A Comprehensive Bilingual Benchmark for Civil Procedure, Case Law, and Statutory Informatics},
  year         = {2026},
  publisher    = {Hugging Face},
  version      = {1.0.0},
  url          = {https://huggingface.co/datasets/advafzal/bangladesh-civil-litigation-dataset}
}
```

---

## 5. Non-Advisory Legal Disclaimer
This dataset is compiled solely for legal research, educational analysis, NLP benchmarking, and software engineering. It does not constitute formal legal advice or create an advocate-client relationship. Litigants should consult a licensed Advocate of the Bangladesh Bar Council for specific judicial matters.
