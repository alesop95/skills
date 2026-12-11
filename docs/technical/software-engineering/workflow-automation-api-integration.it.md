# Automazione dei flussi e integrazione di API

Automatizzo il lavoro ripetitivo e collego sistemi che non si parlano fra loro. In azienda significa un backend che collega un portale clienti a un sistema di gestione progetti e a un motore di traduzione automatica, script che preparano il materiale da tradurre, un backup giornaliero delle memorie di traduzione pilotato attraverso uno strumento senza interfaccia programmabile, e un toolkit di monitoraggio delle caselle di posta con attività pianificate e avvisi.

Nei progetti personali ho scritto un bot Telegram e uno script che aggiorna un listino prezzi in Excel da un'API REST pubblica. Scrivo soprattutto Python e PowerShell, con attività pianificate per eseguirli. Una parte del lavoro è di altri membri del team e dico quale parte è mia; alcuni progetti personali sono fermi.

## Strumenti e tecnologie

Python, PowerShell, FastAPI, Microsoft Graph, Exchange Online PowerShell, Windows Task Scheduler, AutoHotkey, SQLite, openpyxl, REST API, python-telegram-bot, xlwings, Docker.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Automazioni per la produzione linguistica](https://alesop95.github.io/projects/company/translation-production-automation/) (10/2024 - in corso): Script Python per preparare il materiale da tradurre e backup giornaliero in PowerShell delle memorie di traduzione, con AutoHotkey che pilota lo strumento di esportazione, conservazione e attività pianificata. Scritti da me, con il team su una cartella. Il flusso viene ora portato su una nuova destinazione di rete.
- [Backend di integrazione per un servizio di traduzione](https://alesop95.github.io/projects/company/translation-integration-backend/) (11/2025 - in corso): Backend REST che collega il portale clienti a un sistema di gestione progetti di traduzione e a un motore di traduzione automatica, dal preventivo alla prima bozza. Per lo più opera del team. Ho creato il repository, fatto la revisione di sicurezza e corretto i crediti.
- [Analisi d'impatto e integrazioni sul gestionale aziendale](https://alesop95.github.io/projects/company/erp-integration-impact-analysis/) (05/2025 - in corso): L'integrazione fra portale e gestionale crea i record in automatico invece che a mano; è un prototipo, documentato come non ancora adatto alla produzione.
- [Inoltro degli avvisi di una piattaforma RMM su Telegram](https://alesop95.github.io/projects/company/rmm-alert-relay/) (07/2026 - in corso): Gira come attività pianificata ed è coperto da prove contro servizi simulati, così si può cambiare senza toccare la piattaforma reale.
- [Toolkit di monitoraggio caselle di posta aziendali](https://alesop95.github.io/projects/company/mailbox-monitoring-toolkit/) (05/2026 - in corso): Un toolkit PowerShell, scritto e gestito da me, che legge tutte le caselle con Microsoft Graph e autenticazione a certificato, salva 22 metriche in SQLite e invia avvisi a soglia. I report Excel li produce Python. In uso quotidiano da maggio 2026.

### Progetti personali

- [telegram-bot](https://alesop95.github.io/projects/personal/telegram-bot/) (09/2025 - 06/2026, fermo): Un bot Telegram in Python con bottoni inline, template e impostazioni per utente, con SQLite in locale e PostgreSQL in cloud, file Docker e un workflow GitHub Actions. La programmazione dei messaggi è ancora in sviluppo. Il progetto è fermo.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2024-2026) Ho automatizzato l'inserimento degli ordini di servizio da un portale cliente nel gestionale: un wizard di richiesta che carica gli elenchi di lavoro del cliente, un wrapper che crea gli ordini di vendita e report sui servizi.
