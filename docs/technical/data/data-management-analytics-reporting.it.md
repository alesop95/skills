# Ingegneria dei dati, analisi e reportistica

In azienda costruisco pipeline di dati. La principale è un ETL su un server dedicato che porta in un unico archivio analitico i dati commerciali di due gestionali e di alcune caselle di posta, con viste SQL comuni e file di lead preparati per il CRM. La sviluppo con il team: io ho curato architettura, estrattori in sola lettura, formato comune e rilascio. Ho scritto anche script Python che preparano il materiale da tradurre e una pipeline che compila questionari di sicurezza da una base di coppie domanda-risposta.

Nei progetti personali uso gli stessi strumenti su dati di altro genere: formati binari di salvataggio con checksum, serie di osservazioni lette con OCR locale, un indice full-text SQLite sul diritto italiano, workbook Excel a formule vive. Negli studi ho fatto statistica sulle valutazioni di ascolto (ANOVA, regressione, support vector regression). I dataset che gestisco stanno su una sola macchina: non ho lavorato su piattaforme distribuite né su volumi molto grandi.

## Strumenti e tecnologie

Python, DuckDB, SQL, Parquet, SQLite (FTS5), openpyxl, Excel, Odoo (XML-RPC), Microsoft Graph, PostgreSQL, spaCy, NLTK, RapidOCR, TypeScript, MATLAB, Ollama.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Analisi dei dati commerciali da due gestionali e dalla posta, con lead per il CRM](https://alesop95.github.io/projects/company/commercial-data-analysis-leads/) (11/2026 - in corso): ETL da due gestionali e dalla posta verso DuckDB e Parquet, con un solo file di viste SQL per entrambe le sorgenti e un file d'importazione dei lead assegnati per il CRM, per ora caricato solo su un'istanza di prova. Sviluppato con il team, che ha scritto le viste di business.
- [Benchmark di modelli linguistici locali su GPU, con whitepaper](https://alesop95.github.io/projects/company/local-llm-benchmark/) (10/2026 - in pausa dall'inizio di novembre 2026): Un benchmark di modelli linguistici open source su una GPU di fascia consumer, con il disegno sperimentale scritto prima delle misure e ogni prova che conserva configurazione, fonti e impronte dei file per poterla rifare. Sono l'autore principale della fase corrente; il progetto è fermo.
- [Compilazione assistita dei questionari di sicurezza e privacy e base documentale aziendale](https://alesop95.github.io/projects/company/security-questionnaire-compiler/) (08/2026 - in corso): Una pipeline Python che legge questionari Excel e Word, cerca le risposte in una base di coppie domanda-risposta con un motore di corrispondenza lessicale scritto da me e compila il file conservandone la formattazione. Sono l'unico sviluppatore.
- [Automazioni per la produzione linguistica](https://alesop95.github.io/projects/company/translation-production-automation/) (10/2024 - in corso): Script Python che estraggono testo da HTML, PDF, XML, Word ed Excel, riducono a campione le memorie di traduzione ed estraggono n-grammi con spaCy e NLTK. Usati nei progetti del 2024 e 2025, oggi non più sviluppati; una parte è di altri membri del team.

### Progetti personali

- [e-scooter-diagnosys](https://alesop95.github.io/projects/personal/e-scooter-diagnosys/) (07/2025 - in corso): Oltre tredici mesi di osservazioni diventati serie confrontabili, ragionate sul numero di serie delle batterie. Un lettore OCR locale ha riprodotto la trascrizione manuale su 834 valori su 885 nella quarta finestra, e un comando rigenera grafici e tabelle con otto controlli di coerenza.
- [fiscal-toolkit](https://alesop95.github.io/projects/personal/fiscal-toolkit/) (07/2026 - in corso): Un calcolo deterministico dal lordo al netto in cui ogni voce porta il parametro usato e la norma d'origine. I parametri sono versionati per anno d'imposta e verificati sul testo di legge. Il confronto con la partita IVA non è ancora implementato. Autore unico.
- [lettore-doc](https://alesop95.github.io/projects/personal/lettore-doc/) (05/2026 - in corso): Una pipeline di script Python per parsing a livelli, estrazione di entità con regex e NER spaCy locale, costruzione del grafo e classificazione, con un gate che toglie i residui sensibili prima dell'export. Alimenta la tassonomia di competenze di questo sito. Unico sviluppatore.
- [pok-collecting_update_collection](https://alesop95.github.io/projects/personal/pok-collecting-update-collection/) (05/2026 - 06/2026, fermo): Uno script che tratta un workbook Excel come fonte di verità, legge i prezzi da un'API REST, conserva in SQLite uno storico dei prezzi in sola aggiunta e associa i fogli al catalogo per fuzzy matching. Fermo; il codice è stato prodotto con un assistente.
- [real-estate](https://alesop95.github.io/projects/personal/real-estate/) (08/2026 - in corso): Un motore Python che produce un workbook Excel a formule vive e una simulazione del rischio su mille estrazioni con seme dichiarato, scritte come valori fissi perché il risultato sia riproducibile. Ogni parametro fiscale cita fonte e data di verifica. Autore unico.
- [crosswords](https://alesop95.github.io/projects/personal/crosswords/) (07/2026, concluso): Un dizionario di circa 350.000 voci generato da un lessico morfologico pubblico e pesato con le frequenze di un corpus, così che il risolutore preferisca le parole comuni. Un compito sui dati piccolo, dentro un'app per browser; autore unico.
- [feature-based_characterization_loudspeakers](https://alesop95.github.io/projects/personal/feature-based-characterization-loudspeakers/) (01/2020 - 05/2020, concluso): La statistica della tesi magistrale: valutazioni di quindici ascoltatori pesate con STATIS, tredici descrittori spettrali per driver, regressione lineare, stepwise e a vettori di supporto con selezione ReliefF, e ANOVA in MATLAB e Python. Ho scritto l'intera pipeline.
- [legal-consultant](https://alesop95.github.io/projects/personal/legal-consultant/) (06/2026 - in corso): Un indice full-text SQLite FTS5 con ranking BM25 sulla normativa italiana. Un audit di completezza ha mostrato molti atti mancanti; ho colmato le lacune dall'API open data ufficiale e aggiunto un controllo che segnala gli atti assenti. Un atto resta non disponibile alla fonte.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/personal/retrogame-mod-pok-dev/) (08/2026 - in corso): Una referenza byte per byte dei formati di salvataggio delle prime tre generazioni, con checksum e cifratura, e una libreria Python che li legge e li scrive con prove di simmetria. Un salvataggio corrotto è stato riparato e verificato per rilettura. Autore unico.
- [trader-bot](https://alesop95.github.io/projects/personal/trader-bot/) (06/2026, fermo): Un bot di trading con persistenza PostgreSQL, migrazioni e metriche Prometheus, con il backtesting tenuto fuori dal container di produzione. Non è mai stato messo in esercizio, quindi non ci sono risultati di trading: la pagina mostra l'impianto dei dati, non un'analisi.

### Studi

- [Channel Estimation and Equalization for MIMO Systems](https://alesop95.github.io/projects/academic/channel-estimation-mimo/) (2017/2018): Un progetto di corso su uno schema matriciale per la stima e l'equalizzazione del canale in sistemi MIMO, svolto durante la laurea magistrale. La pagina dà pochi dettagli: mostra elaborazione statistica dei segnali solo a livello di studio.
