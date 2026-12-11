# ERP e applicazioni gestionali

Come IT Manager seguo le applicazioni gestionali dell'azienda e scrivo codice che si collega ad esse. Lavoro soprattutto con un ERP open source attraverso la sua interfaccia XML-RPC: lettura delle righe degli ordini per i report di fatturazione mensile, estrazione di dati per l'analisi commerciale, caricamento di lead nel CRM.

Migro anche sistemi gestionali fuori da piattaforme non più supportate, come un gestionale storico spostato da una versione di Ubuntu fuori supporto a una supportata in container, e un sistema di rilevazione presenze portato su un nuovo Windows Server. Sul portale clienti ho preso decisioni di progetto sull'integrazione con l'ERP, oggi sospesa. Non sono un consulente ERP: non configuro contabilità o moduli, integro le applicazioni e le tengo in esercizio.

## Strumenti e tecnologie

Odoo, XML-RPC, Python, Flask, Next.js, DuckDB, SQL, Docker, Proxmox VE, Ubuntu, Windows Server, IIS, MariaDB, Microsoft Graph.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Analisi d'impatto e integrazioni sul gestionale aziendale](https://alesop95.github.io/projects/company/erp-integration-impact-analysis/) (05/2025 - in corso): Analisi d'impatto sul codice del gestionale aziendale prima di cambiarlo: dove sono usati un campo, una regola o una vista, con i link alle righe esatte, più personalizzazioni e un prototipo di integrazione fra un portale web e il gestionale.
- [Applicazione di integrazione con il gestionale e parsing dati di fatturazione](https://alesop95.github.io/projects/company/invoicing-data-integration-app/) (11/2024 - in corso): Ho preso in carico un'applicazione che esisteva già, l'ho documentata e spostata su una macchina virtuale interna. Legge dal gestionale le righe degli ordini via XML-RPC per costruire il report di fatturazione mensile. In seguito ho anche riscritto la logica di conversione.
- [Analisi dei dati commerciali da due gestionali e dalla posta, con lead per il CRM](https://alesop95.github.io/projects/company/commercial-data-analysis-leads/) (11/2026 - in corso): Ho scritto l'estrattore in sola lettura del gestionale via XML-RPC e il passo finale che prepara i lead per il CRM, assegnati ai commerciali; per ora sono caricati solo su un'istanza di prova. Sono proprietario dell'architettura e rivedo le pull request di altri membri del team che scrivono le viste SQL di business.
- [Migrazione di un gestionale legacy a un sistema operativo supportato](https://alesop95.github.io/projects/company/legacy-management-software-migration/) (02/2026 - in corso): Ho ricostruito un gestionale storico, oggi archivio di consultazione, su una macchina virtuale Ubuntu supportata, con container e istanze separate di esercizio e collaudo. Lavoro svolto con il gruppo di lavoro.
- [Scenia®: portale SaaS multilingua per un servizio di traduzione](https://alesop95.github.io/projects/company/translation-service-portal/) (10/2024 - in corso): Sul portale clienti, sviluppato soprattutto dal team, ho esteso l'integrazione con il gestionale e preso le decisioni di dominio che la reggono, registrate come ADR: crediti all'utente, fattura all'azienda, ordini di vendita in bozza. Mai in produzione; sospesa.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2025-2026) Ho sviluppato sul gestionale con un flusso controllato con il partner esterno di sviluppo: branch locale, push sull'istanza di test, revisione e poi rilascio in produzione.
- (2024-2026) Ho amministrato il gestionale aziendale usato per ordini, acquisti e fatturazione: cambio anno delle sequenze, configurazione del server di posta e diagnosi degli errori di sessione segnalati dagli utenti, documentati in ticket scritti.
