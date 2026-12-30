# LLM e intelligenza artificiale generativa

Uso i modelli linguistici come componenti di software funzionante, nell'azienda dove sono Head of IT e nei progetti personali. In azienda ho costruito e misurato impianti locali: un assistente interno che risponde sulla documentazione aziendale senza inviarla a servizi esterni, un verificatore di qualità delle traduzioni che usa prima un modello locale e tiene un modello via API di riserva, e un benchmark su GPU con whitepaper.

Nei progetti personali uso i modelli con il recupero di documenti (RAG), con server di strumenti (MCP) e con pipeline di trascrizione locale, e sviluppo ogni giorno con Claude Code. Il livello è ingegneria applicata: progetto la pipeline, i confini dei dati e le misure. Una parte di questo lavoro è ancora in prova o ferma, e lo dico in ogni pagina. Non addestro modelli.

## Strumenti e tecnologie

Ollama, Anthropic API, Claude Code, Qdrant, bge-m3, n8n, Model Context Protocol (MCP), WhisperX, SQLite FTS5, FastAPI, Python, spaCy, LaTeX, NVIDIA CUDA.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Benchmark di modelli linguistici locali su GPU, con whitepaper](https://alesop95.github.io/projects/company/local-llm-benchmark/) (10/2026 - in pausa dall'inizio di novembre 2026): Ho disegnato un benchmark riproducibile di modelli open source su una GPU consumer da 16 GB, con prove di carico e termiche e un whitepaper in LaTeX. Ogni prova conserva configurazione e impronte dei file. Il progetto è fermo dopo questa fase.
- [Compilazione assistita dei questionari di sicurezza e privacy e base documentale aziendale](https://alesop95.github.io/projects/company/security-questionnaire-compiler/) (08/2026 - in corso): Uno strumento che compila i questionari di sicurezza dei clienti da una base di risposte validate. La corrispondenza è deterministica e i modelli locali servono solo alla ricerca semantica. I dati dei clienti restano fuori dal repository. La parte LLM del lavoro è piccola.
- [Piattaforma interna di intelligenza artificiale generativa](https://alesop95.github.io/projects/company/internal-generative-ai-platform/) (03/2025 - in corso): Ho costruito una chat RAG sui documenti aziendali, con Ollama su una GPU condivisa con altri servizi interni e Qdrant, così che i documenti restino sulla rete interna. Un server MCP con strumenti per reparto esiste solo in un ambiente di test, non in produzione.
- [Verifica di qualità delle traduzioni con LLM locali e via API](https://alesop95.github.io/projects/company/translation-qa-verifier/) (10/2026 - in corso): Webapp condivisa: i project manager caricano un export di traduzione e ricevono un report Excel con la valutazione dei segmenti da un modello. Il modello locale è il primario; quello via API è di riserva, mai sui progetti riservati. Parte del codice è di altri.
- [Analisi dei dati commerciali da due gestionali e dalla posta, con lead per il CRM](https://alesop95.github.io/projects/company/commercial-data-analysis-leads/) (11/2026 - in corso): In una pipeline di dati uso un modello linguistico locale per la somiglianza fra clienti e per i settori. Il modello è un passo fra molti passi ETL deterministici, e i dati non escono da un server dedicato. Lo sviluppo con il team.

### Progetti personali

- [legal-consultant](https://alesop95.github.io/projects/personal/legal-consultant/) (06/2026 - in corso): Un server MCP locale che permette a Claude Desktop di cercare nel diritto italiano, con ricerca full-text BM25 su SQLite e installer a un clic. L'ho scritto da solo, con Claude Code. La giurisprudenza è stata studiata ma non integrata, e lo strumento è informativo.
- [local-audio-transcriptor](https://alesop95.github.io/projects/personal/local-audio-transcriptor/) (06/2026 - 10/2026, fermo): Uno strumento offline che trasforma audio e video in testo ricercabile con WhisperX, aggiunge domande e risposte con citazioni e sintesi tramite un modello locale su Ollama, e traduce i sottotitoli offline. Il retrieval semantico non è costruito. Il progetto è fermo.
- [lettore-doc](https://alesop95.github.io/projects/personal/lettore-doc/) (05/2026 - in corso): Una pipeline che trasforma documenti locali in un grafo di conoscenza privato e in evidenze anonimizzate per la tassonomia pubblica. Gli script deterministici fanno quasi tutto; il passo con il modello è l'estrazione del grafo con graphify in Claude Code, con revisione umana.
- [template-claude-developing](https://alesop95.github.io/projects/personal/template-claude-developing/) (06/2026 - in corso): Uso Claude Code e Codex ogni giorno su una quarantina di repository, miei e di lavoro, e questo template è dove ho registrato ciò che funziona: budget delle istruzioni, instradamento dei modelli per compito, modelli locali su macchine senza GPU. Riguarda l'uso dei modelli, non la loro costruzione.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2025-2026) Ho progettato un benchmark riproducibile per un assistente conversazionale RAG, con metriche quantitative e qualitative, tre configurazioni di modello e hardware e inferenza locale con Ollama, così che i dati restino sui nostri server.
- (2025) Ho scritto una procedura per ospitare in proprio modelli linguistici open source su hardware nostro: installazione, modelli quantizzati, supporto GPU e motivi di privacy e di costo rispetto ai servizi cloud a consumo.
