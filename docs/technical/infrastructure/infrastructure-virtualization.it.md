# Infrastruttura e virtualizzazione

In azienda amministro il nodo Proxmox VE che ospita le macchine virtuali dei servizi interni. All'inizio del 2025 ho spostato sul nuovo host i servizi che giravano sul vecchio virtualizzatore: il gestore di licenze e il software di rilevazione presenze, ricostruiti su Windows Server 2022. Nel 2026 ho ricostruito su un sistema supportato un gestionale storico usato come archivio.

Per i servizi più recenti uso Docker Compose dietro un reverse proxy: una piattaforma di project management, il sito aziendale, un'applicazione di fatturazione e un assistente interno il cui modello gira su una GPU dedicata. Produco anche snapshot dell'infrastruttura tramite l'API REST di Proxmox.

È lavoro da sistemista su un'infrastruttura aziendale piccola, non ingegneria di piattaforma su larga scala.

## Strumenti e tecnologie

Proxmox VE, Docker Compose, Docker, Ubuntu Server 24.04, Windows Server 2022, VMware vSphere, Nginx, Caddy, systemd, IIS, MariaDB, PostgreSQL, Ollama, PowerShell, Proxmox REST API.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Migrazione di un gestionale legacy a un sistema operativo supportato](https://alesop95.github.io/projects/company/legacy-management-software-migration/) (02/2026 - in corso): Ho ricostruito su una VM Ubuntu LTS in Proxmox un gestionale che girava su un sistema non più supportato, con applicazione e database in container e istanze separate di esercizio e collaudo.
- [Sito aziendale intrawelt.com: migrazione, ricostruzione e messa in produzione](https://alesop95.github.io/projects/company/company-website-migration-containerization/) (07/2026 - in corso): Ho portato il sito WordPress dall'hosting esterno a una VM interna in tre container e preparato staging in LAN e produzione cloud con SSH solo a chiave e firewall ristretto; ho legato il database alla sola interfaccia locale dopo aver misurato che il firewall non protegge le porte pubblicate da Docker. Il nuovo sito è in produzione dal 16/11/2026.
- [Applicazione di integrazione con il gestionale e parsing dati di fatturazione](https://alesop95.github.io/projects/company/invoicing-data-integration-app/) (11/2024 - in corso): Ho preso in carico un'applicazione che esisteva già e l'ho spostata da una sola postazione a una VM interna, con nginx come reverse proxy, servizio systemd e staging separato dalla produzione, poi ho irrobustito la configurazione della VM.
- [Deploy containerizzato di una piattaforma open source di project management](https://alesop95.github.io/projects/company/it-project-management-platform/) (10/2025, installata e non in uso): Ho installato OpenProject con Docker Compose su una VM Ubuntu 24.04 in Proxmox, configurato la posta in uscita e ridimensionato il disco dopo che si era riempito. L'istanza è installata ma non in uso.
- [Migrazione del software di rilevazione presenze](https://alesop95.github.io/projects/company/time-attendance-software-management/) (02/2025, concluso): Ho migrato il software di rilevazione presenze dal vecchio host vSphere a Proxmox: la VM Windows andava in ciclo di riavvii dopo lo spostamento diretto, quindi ho ricostruito IIS e MariaDB su Windows Server 2022. Ho diagnosticato anche un guasto del lettore legato alle VLAN.
- [Migrazione e gestione del ciclo di vita di licenze software](https://alesop95.github.io/projects/company/software-license-lifecycle-management/) (01/2025 - 03/2025): Ho spostato il gestore delle licenze OCR da Windows Server 2012 R2 sul vecchio host a una VM Windows Server 2022 su Proxmox, scegliendo i passi e risolvendo i problemi di attivazione e di seriale duplicato. La prima postazione reinstallata legge correttamente la licenza.
- [Piattaforma interna di intelligenza artificiale generativa](https://alesop95.github.io/projects/company/internal-generative-ai-platform/) (03/2025 - in corso): Container (backend Node.js, frontend React, Qdrant) dietro un reverse proxy, con inferenza Ollama su un host interno con una GPU condivisa con altri servizi interni. Sono sviluppatore e responsabile dell'ambiente; qui il peso sta nell'applicazione e nell'host GPU più che nella virtualizzazione.
- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): Documento il nodo Proxmox (bridge, porte fisiche, runbook di riavvio) e uno script PowerShell ne legge l'API REST per produrre snapshot dell'infrastruttura; un secondo script confronta topologia documentata e snapshot. La documentazione è scritta con agenti di IA sotto il mio controllo.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2025-2026) Ho lavorato su un server Proxmox VE: connessione alle macchine virtuali, riuso di un'immagine disco come VM e riorganizzazione della rete virtuale in segmenti separati.
