# Sviluppo full-stack

Costruisco applicazioni web dall'inizio alla fine: modello dati, backend, interfaccia, autenticazione e rilascio. Lo stack principale è TypeScript con Next.js e React, Prisma su PostgreSQL, Node.js con Fastify e Python con FastAPI; per i piccoli prodotti personali uso anche Firebase e i siti statici.

In azienda progetto e scrivo strumenti full-stack: un portale di gestione degli asset IT e della conformità ISO/IEC 27001, un verificatore di qualità delle traduzioni e un assistente interno di intelligenza artificiale generativa. Su Scenia, il portale clienti dell'azienda, l'impianto applicativo è del team; il mio contributo è la sicurezza, il middleware del backend Python, il rilascio e le decisioni di dominio sull'integrazione con il gestionale.

Fuori dal lavoro mantengo diversi prodotti personali, da un'app web per un matrimonio a una piattaforma di partecipazione civica. Alcuni sono fermi o non ancora in produzione, e ogni pagina lo dice.

## Strumenti e tecnologie

TypeScript, Next.js, React, Node.js, Prisma, PostgreSQL, Python, FastAPI, Fastify, Firebase, Tailwind CSS, Zod, Auth.js, Keycloak, Vite, Playwright, Vitest, MariaDB.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Portale di gestione asset IT e conformità ISO/IEC 27001](https://alesop95.github.io/projects/company/it-asset-management-portal/) (06/2026 - in corso): L'ho progettato e sviluppato come product owner e unico sviluppatore full-stack: backend Fastify con validazione a runtime, frontend React, schema PostgreSQL tipizzato, accesso con Keycloak e registro di audit append-only. È un pilota interno, non esposto all'esterno.
- [Scenia®: portale SaaS multilingua per un servizio di traduzione](https://alesop95.github.io/projects/company/translation-service-portal/) (10/2024 - in corso): Scenia è un prodotto di squadra e l'impianto applicativo è del team. Il mio lavoro full-stack è il middleware globale di accesso sul backend Python, con token separati per chiamate, callback e avanzamento, il lavoro di sicurezza in produzione e le decisioni di dominio dell'integrazione con il gestionale, oggi sospesa.
- [Piattaforma interna di intelligenza artificiale generativa](https://alesop95.github.io/projects/company/internal-generative-ai-platform/) (03/2025 - in corso): Nel 2026 ho riscritto l'assistente interno con backend Node.js, frontend React e Qdrant, in container dietro un reverse proxy e con accesso tramite l'identità aziendale. È una chat RAG sui documenti interni, in produzione.

### Progetti personali

- [blog](https://alesop95.github.io/projects/personal/blog/) (05/2026 - in corso): Il mio blog bilingue su Next.js 16 e MDX, esportato come sito statico con ricerca e immagini social generate in fase di build, pubblicato su GitHub Pages. Ne sono unico autore e sviluppatore.
- [civitanext](https://alesop95.github.io/projects/personal/civitanext/) (07/2026 - in corso): Una piattaforma di partecipazione civica che ho costruito da solo su Next.js 16, Prisma e Auth.js, con ruoli, moderazione e cancellazione dell'account. Le funzioni sono implementate e provate; non è ancora in produzione perché il primo deploy, sulla piattaforma scelta (Cloudflare Workers con Neon), non è ancora stato eseguito.
- [crosswords](https://alesop95.github.io/projects/personal/crosswords/) (07/2026, concluso): Un costruttore di cruciverba che gira interamente nel browser, in TypeScript e Vite, con un risolutore a vincoli in un Web Worker e un dizionario italiano di circa 350.000 voci. Scritto da solo, versione 1 pubblicata e chiusa.
- [frontend-evolution-drum-machine](https://alesop95.github.io/projects/personal/frontend-evolution-drum-machine/) (12/2026, concluso): Un corso che ho costruito attorno a una drum machine scritta sedici volte, dallo script semplice a React 19 con TypeScript, un'API Node.js e SQLite, passando per jQuery, Backbone, Redux, Next.js e Svelte 5. La prima nasce da un corso del Politecnico di Milano del 2018/19, prima degli assistenti AI per il codice. Si avvia in locale e non è in rete.
- [holiday-template](https://alesop95.github.io/projects/personal/holiday-template/) (06/2026 - in corso): Un template per pianificare viaggi: una shell statica in moduli ES, un file di configurazione per viaggio, un backend Firebase condiviso con sincronizzazione in tempo reale e quattro servizi FastAPI locali. Scritto da solo; i servizi non sono ancora pubblicati.
- [my-wedding-day](https://alesop95.github.io/projects/personal/my-wedding-day/) (04/2026 - in corso): Una single page app in React e TypeScript su backend Firebase, scritta da solo: accesso per ruolo con Cloud Functions, regole di sicurezza Firestore, pannello di amministrazione e viste dedicate allo staff. Serve un matrimonio reale ed è ancora in corso.
- [pok--competitive-teambuilder](https://alesop95.github.io/projects/personal/pok-competitive-teambuilder/) (06/2026, fermo): Un generatore di squadre in TypeScript con server Fastify, riga di comando e una versione statica in Vite che gira nel browser. Scritto da solo; fermo, con lo scoring del danno raffinato e la modalità manuale ancora da fare.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2025-2026) Ho analizzato e documentato l'architettura di una piattaforma web: perché adottare Next.js con rendering lato server invece di un backend separato, modellazione delle entità con Prisma, repository pattern e autenticazione lato server.
