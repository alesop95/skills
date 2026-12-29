# Test, CI/CD e rilascio

Imposto test, integrazione continua e rilasci ripetibili per il software che scrivo. Nei progetti personali uso pipeline GitHub Actions, prove unitarie e end-to-end con Vitest e Playwright, container con Docker e infrastruttura descritta come codice con Terraform.

In azienda rilascio strumenti interni su macchine virtuali e VPS: Nginx o Caddy davanti, systemd o PM2 come gestori di processo, sonde in sola lettura che controllano il server prima e dopo ogni rilascio, linter e controllo dei tipi come cancello nella pipeline. Su Scenia la procedura di rilascio è mia, mentre il codice applicativo è in gran parte del team.

Il mio livello è quello di uno sviluppatore che manda in esercizio ciò che scrive, non di un release engineer dedicato. Diverse pipeline riguardano progetti fermi o non ancora in produzione, e li segno come tali.

## Strumenti e tecnologie

GitHub Actions, Docker, Docker Compose, Terraform, Playwright, Vitest, pytest, Nginx, Caddy, systemd, PM2, Ruff, Mypy, Firebase Hosting, Proxmox VE, Lighthouse CI, Prometheus, Grafana.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Sito aziendale intrawelt.com: migrazione, ricostruzione e messa in produzione](https://alesop95.github.io/projects/company/company-website-migration-containerization/) (07/2026 - in corso): Sul sito aziendale intrawelt.com, di cui sono co-autore, conduco ambienti e rilascio: tre rami per tre macchine, staging in LAN, produzione su server cloud, pull request di rilascio compresa la messa in produzione del 16/11/2026, e la regola per cui ogni correzione passa da staging con una sola pull request.
- [Verifica di qualità delle traduzioni con LLM locali e via API](https://alesop95.github.io/projects/company/translation-qa-verifier/) (10/2026 - in corso): Ho aggiunto il cancello in CI con Ruff e Mypy a zero segnalazioni, un banco di prova per lingua con difetti iniettati e controlli deterministici. Solo il codice delle prime fasi è di un altro autore. L'installazione sul server è da fare.
- [Attestazione crittografica d'integrità dei documenti ricevuti e delle traduzioni](https://alesop95.github.io/projects/company/document-integrity-attestation/) (10/2026 - in corso): Ho definito la politica di firma del codice e di distribuzione, creato l'autorità di firma aziendale e il certificato e pubblicato la prima versione firmata del prototipo, in versioni datate. Lo strumento resta una proposta, non una misura adottata.
- [Applicazione di integrazione con il gestionale e parsing dati di fatturazione](https://alesop95.github.io/projects/company/invoicing-data-integration-app/) (11/2024 - in corso): Ho preso in carico un'applicazione che girava su una sola postazione, l'ho documentata passo per passo e messa in esercizio su una macchina virtuale interna dietro un reverse proxy, con ambienti di prova e di produzione separati.
- [Collettore centrale degli accessi degli amministratori di sistema](https://alesop95.github.io/projects/company/admin-access-log-collector/) (09/2026 - in corso): Ho scritto i moduli Python e una suite pytest che comprende mutazioni introdotte apposta per verificare che le prove le rilevino, più un runbook per ogni sorgente di log. Il collaudo reale è tenuto distinto dalle prove locali.
- [Scenia®: portale SaaS multilingua per un servizio di traduzione](https://alesop95.github.io/projects/company/translation-service-portal/) (10/2024 - in corso): Ho scritto la procedura di rilascio ripetibile, con sonde in sola lettura prima e dopo, ho qualificato il nuovo runtime Node.js e aggiunto l'osservazione dei limiti di frequenza in Nginx. Il codice applicativo è in gran parte del team.

### Progetti personali

- [trader-bot](https://alesop95.github.io/projects/personal/trader-bot/) (06/2026, fermo): Uno stack Docker con IB Gateway, PostgreSQL, Prometheus e Grafana, controlli di salute e un workflow di deploy via SSH, con prove unitarie. Fermo: il bot non è mai entrato in esercizio, quindi il percorso di rilascio non è mai stato usato in produzione.
- [blog](https://alesop95.github.io/projects/personal/blog/) (05/2026 - in corso): Una pipeline GitHub Actions che compila e pubblica il sito statico su GitHub Pages, con un cancello di qualità di TypeScript, Biome, Vitest, Playwright con controlli di accessibilità axe-core e Lighthouse CI. La prova di accessibilità ha ancora fallimenti di contrasto noti.
- [frontend-evolution-drum-machine](https://alesop95.github.io/projects/personal/frontend-evolution-drum-machine/) (12/2026, concluso): Un flusso GitHub Actions di sette lavori che confronta 27 moduli con il codice da cui prendono gli estratti, esegue 26 laboratori con e senza soluzione, prova e costruisce sei applicazioni, con ogni azione fissata a un commit. Verifica il corso, non pubblica niente.
- [civitanext](https://alesop95.github.io/projects/personal/civitanext/) (07/2026 - in corso): Una suite di prove con Vitest e Playwright su un Postgres reale e una CI che avvia l'app anche sul runtime di Cloudflare Workers. Il deploy è preparato ma non eseguito, sulla piattaforma scelta, Cloudflare Workers con Neon.
- [my-wedding-day](https://alesop95.github.io/projects/personal/my-wedding-day/) (04/2026 - in corso): Una pipeline CI a quattro lavori (app, funzioni, regole Firestore, end-to-end Playwright su emulatori), due ambienti descritti in Terraform con il piano letto prima di applicarlo, e script di rilascio e di migrazione dei dati. Tutto scritto da me.
