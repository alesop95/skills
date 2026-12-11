# Amministrazione di Microsoft 365

Amministro Microsoft 365 per un'azienda di servizi linguistici come IT Manager, soprattutto con script e meno dal portale di amministrazione. Uso PowerShell con Exchange Online e l'API Microsoft Graph, con applicazioni registrate che hanno soli permessi di lettura concessi dall'amministratore, e l'autenticazione a certificato quando un compito deve girare senza presidio.

Il lavoro che posso mostrare copre tre aree: il monitoraggio di occupazione e quote delle caselle con avvisi pianificati, l'esportazione di intere caselle in un archivio statico verificato, e l'estrazione di conversazioni di chat con catena di custodia documentata. In ogni caso verifico la completezza contando gli elementi rispetto al server e tengo la cancellazione come fase separata e manuale.

Annoto anche i limiti incontrati, come un requisito di licenza che mi ha portato a esportare da un client desktop invece che con lo strumento lato server.

## Strumenti e tecnologie

Microsoft 365, Exchange Online, Microsoft Graph, PowerShell, Outlook COM automation, PST files, SQLite, Python, openpyxl, Windows Task Scheduler, SHA-256.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Toolkit di esportazione e archiviazione di caselle di posta](https://alesop95.github.io/projects/company/mailbox-export-archiving-toolkit/) (06/2026, concluso): Ho esportato due caselle condivise complete di archivio da Outlook classico, perché lo strumento lato server richiedeva una licenza aggiuntiva. Ho provato la completezza con conteggi per cartella, archiviato con SHA-256 e scritto uno script Graph per le chat.
- [Toolkit di monitoraggio caselle di posta aziendali](https://alesop95.github.io/projects/company/mailbox-monitoring-toolkit/) (05/2026 - in corso): Faccio girare ogni giorno uno script che legge tutte le caselle con Graph ed Exchange Online con autenticazione a certificato, salva 22 metriche per casella in SQLite e invia avvisi all'80% e al 95% di occupazione. È in esercizio quotidiano da maggio 2026.
- [Acquisizione documentata di conversazioni con catena di custodia](https://alesop95.github.io/projects/company/conversation-evidence-acquisition/) (11/2026 - in corso): Ho costruito strumenti PowerShell e Python che acquisiscono una conversazione diretta con Microsoft Graph solo dopo un incarico firmato, e producono viste leggibili, archivio tecnico, verbale PDF e manifesto SHA-256, confrontando ogni messaggio fra le copie.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2024-2026) Ho amministrato il tenant Microsoft 365: creazione degli account per i nuovi colleghi e delle loro cartelle cloud, archivi delle caselle e un piano d'azione per l'autenticazione a più fattori.
