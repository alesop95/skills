# Monitoraggio, raccolta log e gestione degli endpoint

Costruisco monitoraggio e raccolta log per l'infrastruttura che seguo come Head of IT di un'azienda di servizi linguistici. Gli strumenti sono miei, scritti in PowerShell e Python: un monitor giornaliero delle caselle con database storico e avvisi a soglia, uno script di snapshot che interroga l'API dell'hypervisor e confronta il risultato con la topologia di rete documentata, e un collettore centrale degli accessi degli amministratori di sistema.

Li progetto in modo che la prova sia custodita separatamente da chi ne è oggetto, e li collaudo sorgente per sorgente oltre che con prove locali. In questi progetti non uso una suite di monitoraggio commerciale, quindi descrivo strumenti su misura e non l'amministrazione di una piattaforma.

## Strumenti e tecnologie

Python, PowerShell, Proxmox VE REST API, systemd, Debian, SQLite, pytest, RFC 3161, SHA-256, Windows Task Scheduler, Microsoft Graph.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Inoltro degli avvisi di una piattaforma RMM su Telegram](https://alesop95.github.io/projects/company/rmm-alert-relay/) (07/2026 - in corso): Un servizio che interroga via API gli avvisi della piattaforma di gestione degli endpoint e li inoltra su Telegram, con deduplica e un filtro per organizzazione che blocca per impostazione predefinita.
- [Collettore centrale degli accessi degli amministratori di sistema](https://alesop95.github.io/projects/company/admin-access-log-collector/) (09/2026 - in corso): Ho scritto un collettore centrale dei log di accesso degli amministratori, diviso in raccolta, prova e analisi, con marche temporali RFC 3161 e lotti sigillati. Le garanzie sono dichiarate una per una.
- [Toolkit di monitoraggio caselle di posta aziendali](https://alesop95.github.io/projects/company/mailbox-monitoring-toolkit/) (05/2026 - in corso): Uno script pianificato ogni giorno che raccoglie 22 metriche per casella in un database storico e invia avvisi a due livelli al reparto IT e ai titolari delle caselle. Ne sono autore e operatore unico, ed è in esercizio quotidiano da maggio 2026.
- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): Tengo la topologia di rete come fonte di verità strutturata, con uno script PowerShell che fotografa l'infrastruttura virtuale tramite l'API REST di Proxmox e un secondo script che segnala le differenze rispetto allo stato documentato.

### Progetti personali

- [windows-status](https://alesop95.github.io/projects/personal/windows-status/) (06/2026 - in corso): Lo stato della macchina si rigenera con script di sola lettura e due fotografie si confrontano per vedere che cosa è cambiato; gli script per il monitoraggio continuo con windows_exporter, Prometheus e Grafana sono scritti e non ancora in servizio.
