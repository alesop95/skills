# Protezione dei dati, prove digitali e crittografia

Mi occupo di protezione dei dati, prove digitali e crittografia in modo pratico: tenere i dati dove devono stare e rendere verificabili le copie. In azienda significa una pipeline che risponde ai questionari di sicurezza dei clienti senza che contenuti dei clienti entrino nel repository, l'archiviazione di caselle e chat verificata con SHA-256 e conteggio degli elementi, uno strumento che acquisisce una conversazione su incarico firmato e produce un pacchetto verificabile, e un prototipo che ancora le impronte dei documenti a una marca temporale esterna.

Nei progetti personali applico le stesse abitudini: filtri di anonimizzazione prima di pubblicare, cataloghi di file di prova con hash, regole lato server su un'app web che contiene dati reali di invitati. Uso le primitive crittografiche (hash, marche temporali, firme, backup a chiave pubblica) da utilizzatore e integratore; ho progettato, ma non ancora realizzato, un modulo di cifratura lato client.

## Strumenti e tecnologie

SHA-256, RFC 3161, PowerShell, Python, Microsoft Graph, Exchange Online PowerShell, Authenticode, X.509, C#, DuckDB, Parquet, GPG, age, Firebase Authentication, Firestore, scrypt, Microsoft Entra ID, pytest.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Acquisizione documentata di conversazioni con catena di custodia](https://alesop95.github.io/projects/company/conversation-evidence-acquisition/) (11/2026 - in corso): Ho scritto lo strumento che acquisisce una conversazione in cinque file, con verbale PDF e manifesto SHA-256 la cui impronta si conserva a parte. Si ferma prima di leggere le credenziali finché l'incarico non è firmato, e il verbale dichiara i propri limiti.
- [Attestazione crittografica d'integrità dei documenti ricevuti e delle traduzioni](https://alesop95.github.io/projects/company/document-integrity-attestation/) (10/2026 - in corso): Ho scelto e prototipato un registro a hash concatenati ancorato a una marca temporale RFC 3161 esterna, al posto di una chiave custodita in casa, e firmato il programma con Authenticode. Resta una proposta, non adottata.
- [Collettore centrale degli accessi degli amministratori di sistema](https://alesop95.github.io/projects/company/admin-access-log-collector/) (09/2026 - in corso): Ho progettato la catena di integrità: lotti di log legati a marche temporali RFC 3161, verificati, sigillati e copiati su un deposito separato che viene riletto. Le prove includono mutazioni introdotte apposta per controllare che i controlli le rilevino.
- [Toolkit di esportazione e archiviazione di caselle di posta](https://alesop95.github.io/projects/company/mailbox-export-archiving-toolkit/) (06/2026, concluso): Ho archiviato due caselle condivise, provando la completezza con il conteggio degli elementi cartella per cartella e copiando con verifica SHA-256. Ho scritto anche uno script a soli permessi di lettura per estrarre chat. Lo svuotamento delle caselle è una fase separata, non ancora eseguita.
- [Analisi dei dati commerciali da due gestionali e dalla posta, con lead per il CRM](https://alesop95.github.io/projects/company/commercial-data-analysis-leads/) (11/2026 - in corso): Ho fissato le regole sui dati di questa pipeline, costruita con un collega: server dedicato da cui i dati non escono, estrattori in sola lettura solo sulle caselle autorizzate, posta su disco cifrato, accesso con chiavi SSH personali.
- [Compilazione assistita dei questionari di sicurezza e privacy e base documentale aziendale](https://alesop95.github.io/projects/company/security-questionnaire-compiler/) (08/2026 - in corso): Ho scritto da solo questa pipeline che compila i questionari di sicurezza dei clienti dalle risposte già date. Codice e dati sono separati, e un controllo automatico impedisce che contenuti dei clienti entrino nei file versionati.
- [Verifica di qualità delle traduzioni con LLM locali e via API](https://alesop95.github.io/projects/company/translation-qa-verifier/) (10/2026 - in corso): Ho curato la protezione dei dati di questa webapp, il cui codice originale è di un altro autore: i progetti riservati non vanno mai al modello via API, l'accesso usa l'account aziendale, i job sono visibili solo a chi li lancia.

### Progetti personali

- [telegram-drive-secure](https://alesop95.github.io/projects/personal/telegram-drive-secure/) (07/2026, fermo): Ho progettato il modulo di cifratura end-to-end lato client (derivazione della chiave con Argon2id, AEAD a chunk) ma non ne ho scritto codice: il progetto è fermo per mancanza del toolchain Rust. Questa pagina dimostra solo progettazione.
- [e-scooter-diagnosys](https://alesop95.github.io/projects/personal/e-scooter-diagnosys/) (07/2025 - in corso): Ho trattato tredici mesi di osservazioni come materiale di prova: foto e filmati catalogati con hash e istante di scatto, integrità verificata per hash a ogni spostamento, dati personali fuori da un repository pubblico grazie a un controllo che blocca i commit.
- [lettore-doc](https://alesop95.github.io/projects/personal/lettore-doc/) (05/2026 - in corso): Ho costruito il gate di sanitizzazione che toglie i residui di dati sensibili prima che qualcosa arrivi al sito pubblico, con la mappa di anonimizzazione applicata prima dell'unico punto di scrittura e la revisione umana del diff. I documenti sorgente restano sulla macchina.
- [template-claude-developing](https://alesop95.github.io/projects/personal/template-claude-developing/) (06/2026 - in corso): Il template che mantengo porta una regola e uno strumento di controllo per l'anonimizzazione dei file pubblicabili, e una regola che impedisce di leggere documenti personali senza richiesta espressa. Lo uso su una trentina di repository personali.
- [my-wedding-day](https://alesop95.github.io/projects/personal/my-wedding-day/) (04/2026 - in corso): In questa app, che contiene dati reali di invitati, ho scritto le regole di sicurezza Firestore con prove sull'emulatore, il login lato server con token di ruolo, rate limiting e App Check, e chiuso i rilievi di un audit di sicurezza fatto a luglio.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2026) Ho studiato la direttiva NIS2 e ne ho mappato i domini sui controlli ISO/IEC 27001: governance, gestione degli asset, controlli tecnici e sicurezza dei fornitori. È un lavoro di lettura, non un audit.
- (2025-2026) Ho lavorato sulla procedura per le violazioni di dati personali (registro, notifica all'autorità entro 72 ore) e su una valutazione d'impatto sulla protezione dei dati costruita sul template EDPB per una piattaforma di IA.
