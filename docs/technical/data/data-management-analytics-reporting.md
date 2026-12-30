# Data Engineering, Analytics & Reporting

At work I build data pipelines. The main one is an ETL on a dedicated server that brings the commercial data of two management systems and of some mailboxes into one analytical store, with shared SQL views and lead files prepared for the CRM. I develop it with the team: I handled the architecture, the read-only extractors, the common format and the release. I also wrote Python scripts that prepare material for translation and a pipeline that fills in security questionnaires from a base of question-answer pairs.

In personal projects I use the same tools on other kinds of data: binary save formats with checksums, series of observations read with local OCR, a full-text SQLite index of Italian law, Excel workbooks with live formulas. In my studies I did statistics on listening-test ratings (ANOVA, regression, support vector regression). The datasets I handle fit on a single machine: I have not worked on distributed platforms or very large volumes.

## Tools and technologies

Python, DuckDB, SQL, Parquet, SQLite (FTS5), openpyxl, Excel, Odoo (XML-RPC), Microsoft Graph, PostgreSQL, spaCy, NLTK, RapidOCR, TypeScript, MATLAB, Ollama.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Commercial data analysis from two management systems and email, with leads for the CRM](https://alesop95.github.io/projects/en/company/commercial-data-analysis-leads/) (11/2026 - ongoing): ETL from two management systems and the mail into DuckDB and Parquet, with one file of SQL views for both sources and an import file of assigned leads for the CRM, so far loaded only into a test instance. Developed with the team, who wrote the business views.
- [Assisted filling of security and privacy questionnaires and a company document base](https://alesop95.github.io/projects/en/company/security-questionnaire-compiler/) (08/2026 - ongoing): A Python pipeline that reads Excel and Word questionnaires, finds answers in a base of question-answer pairs with a lexical matcher I wrote, and fills the file while keeping its formatting. I am the only developer.
- [Benchmark of local language models on a GPU, with a whitepaper](https://alesop95.github.io/projects/en/company/local-llm-benchmark/) (10/2026 - paused since early November 2026): A benchmark of open-source language models on a consumer GPU, with the experimental design written before the measurements and every run keeping configuration, sources and file fingerprints for repeatability. I am the main author of the current phase; on hold.
- [Automation for language production](https://alesop95.github.io/projects/en/company/translation-production-automation/) (10/2024 - ongoing): Python scripts that extract text from HTML, PDF, XML, Word and Excel, sample translation memories and extract n-grams with spaCy and NLTK to find recurring terminology. Used in 2024 and 2025 projects; no longer developed, and part of the scripts was written by other team members.

### Personal projects

- [e-scooter-diagnosys](https://alesop95.github.io/projects/en/personal/e-scooter-diagnosys/) (07/2025 - ongoing): More than thirteen months of observations turned into comparable series, reasoned by battery serial number. A local OCR reader reproduced the manual transcription on 834 of 885 values in the fourth window, and one command regenerates charts and tables with eight consistency checks.
- [fiscal-toolkit](https://alesop95.github.io/projects/en/personal/fiscal-toolkit/) (07/2026 - ongoing): A deterministic gross-to-net calculation where every item carries its parameter and its legal source. Parameters are versioned per tax year and checked against the legislation. The comparison with self-employment is not implemented yet. Sole author.
- [lettore-doc](https://alesop95.github.io/projects/en/personal/lettore-doc/) (05/2026 - ongoing): A pipeline of Python scripts for tiered parsing, entity extraction with regex and local spaCy NER, graph building and classification, with a gate that strips sensitive residues before export. It feeds the competence taxonomy of this site. Sole developer.
- [pok-collecting_update_collection](https://alesop95.github.io/projects/en/personal/pok-collecting-update-collection/) (05/2026 - 06/2026, paused): A script that treats an Excel workbook as the source of truth, reads prices from a REST API, keeps an append-only price history in SQLite and matches sheet names to the catalogue by fuzzy matching. On hold; the code was produced with an assistant.
- [real-estate](https://alesop95.github.io/projects/en/personal/real-estate/) (08/2026 - ongoing): A Python engine that produces an Excel workbook with live formulas and a risk simulation of 1000 draws with a declared seed, written as fixed values so the result is reproducible. Each tax parameter cites its source and verification date. Sole author.
- [crosswords](https://alesop95.github.io/projects/en/personal/crosswords/) (07/2026, completed): A dictionary of about 350,000 entries generated from a public morphological lexicon and weighted by corpus frequency, so the solver prefers common words. A small data task inside a browser app; sole author.
- [feature-based_characterization_loudspeakers](https://alesop95.github.io/projects/en/personal/feature-based-characterization-loudspeakers/) (01/2020 - 05/2020, completed): Master's thesis statistics: ratings from fifteen listeners weighted with STATIS, thirteen spectral features per driver, linear, stepwise and support vector regression with ReliefF selection, and ANOVA in MATLAB and Python. I wrote the whole pipeline.
- [legal-consultant](https://alesop95.github.io/projects/en/personal/legal-consultant/) (06/2026 - ongoing): A full-text SQLite FTS5 index with BM25 ranking over Italian legislation. A completeness audit showed many missing acts; I filled the gaps from the official open-data API and added a check that flags absent acts. One act remains unavailable at the source.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/en/personal/retrogame-mod-pok-dev/) (08/2026 - ongoing): A byte-level reference of the first three generations of save formats, with checksums and encryption, and a Python library that reads and writes them with round-trip tests. A repaired corrupted save is checked by reading it back. Sole author.
- [trader-bot](https://alesop95.github.io/projects/en/personal/trader-bot/) (06/2026, paused): A trading bot with PostgreSQL persistence, migrations and Prometheus metrics, and backtesting kept outside the production container. It was never put into operation, so there are no trading results; this page shows data plumbing, not analysis.

### Studies

- [Channel Estimation and Equalization for MIMO Systems](https://alesop95.github.io/projects/en/academic/channel-estimation-mimo/) (2017/2018): A course project on a matrix scheme for channel estimation and equalization in MIMO systems, done during my master's degree. The page gives few details, so it shows statistical signal processing at study level only.
