# LLMs & Generative AI

I work with language models as components of working software, in the company where I am Head of IT and in personal projects. At work I built and measured local setups: an internal assistant that answers on company documents without sending them to external services, a translation quality checker that runs a local model first and an API model as a reserve, and a GPU benchmark with a whitepaper.

In personal projects I use models through retrieval, tool servers (MCP) and local transcription pipelines, and I build with Claude Code every day. The level is applied engineering: I design the pipeline, the data boundaries and the measurements. Some of this work is still in test or stopped, and I say so on each page. I do not train models.

## Tools and technologies

Ollama, Anthropic API, Claude Code, Qdrant, bge-m3, n8n, Model Context Protocol (MCP), WhisperX, SQLite FTS5, FastAPI, Python, spaCy, LaTeX, NVIDIA CUDA.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Assisted filling of security and privacy questionnaires and a company document base](https://alesop95.github.io/projects/en/company/security-questionnaire-compiler/) (08/2026 - ongoing): A tool that fills in customer security questionnaires from a base of validated answers. The matching is deterministic, and local models are used only for semantic search. Customer data stays outside the repository. The LLM share of the work is small.
- [Benchmark of local language models on a GPU, with a whitepaper](https://alesop95.github.io/projects/en/company/local-llm-benchmark/) (10/2026 - paused since early November 2026): I designed a reproducible benchmark of open source models on a 16 GB consumer GPU, with load and thermal tests and a LaTeX whitepaper. Each run keeps configuration and file hashes. The project is stopped after this phase.
- [Internal generative artificial intelligence platform](https://alesop95.github.io/projects/en/company/internal-generative-ai-platform/) (03/2025 - ongoing): I built an internal RAG chat on company documents, with Ollama on a GPU shared with other internal services and Qdrant, so documents stay on the internal network. An MCP server for department tools exists only in a test environment, not in production.
- [Translation quality verification with local and API-based LLMs](https://alesop95.github.io/projects/en/company/translation-qa-verifier/) (10/2026 - ongoing): A shared web app: project managers upload a translation export and get an Excel report from a model judging segment batches. A local model is primary; the API model is a reserve, never used on confidential projects. Part of the code is by another author.
- [Commercial data analysis from two management systems and email, with leads for the CRM](https://alesop95.github.io/projects/en/company/commercial-data-analysis-leads/) (11/2026 - ongoing): In a data pipeline I use a local language model to measure similarity between customers and to classify sectors. The model is one step among deterministic ETL steps, and the data never leaves a dedicated server. I develop it with the team.

### Personal projects

- [legal-consultant](https://alesop95.github.io/projects/en/personal/legal-consultant/) (06/2026 - ongoing): A local MCP server that lets Claude Desktop search Italian law, with BM25 full-text search on SQLite and a one-click installer. I wrote it alone, with Claude Code. The case-law integration was studied but not built, and the tool is informational.
- [local-audio-transcriptor](https://alesop95.github.io/projects/en/personal/local-audio-transcriptor/) (06/2026 - 10/2026, paused): An offline tool that turns audio and video into searchable text with WhisperX, adds Q&A with citations and summaries through a local model on Ollama, and translates subtitles offline. Semantic retrieval is not built. The project is stopped.
- [lettore-doc](https://alesop95.github.io/projects/en/personal/lettore-doc/) (05/2026 - ongoing): A pipeline that turns local documents into a private knowledge graph and anonymized evidence for the public skills taxonomy. Deterministic scripts do most of the work; the model step is graph extraction with graphify in Claude Code, followed by human review.
- [template-claude-developing](https://alesop95.github.io/projects/en/personal/template-claude-developing/) (06/2026 - ongoing): I use Claude Code and Codex daily across about forty repositories, mine and at work, and this template is where I recorded what works: instruction budgets, model routing by task, local models on machines without a GPU. It is about working with models, not building them.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2025-2026) I designed a reproducible benchmark for a conversational RAG assistant, with quantitative and qualitative metrics, three model and hardware set-ups, and local inference with Ollama so that data stays on our own servers.
- (2025) I wrote a procedure to self-host open-source language models on our own hardware, covering installation, quantized models, GPU support, and the privacy and cost reasons against pay-per-use cloud services.
