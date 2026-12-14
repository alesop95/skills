# Cybersecurity e governance IT

Mi occupo di governance della sicurezza informatica come IT Manager di un'azienda di servizi linguistici, dove sono il responsabile tecnico della rete e dei sistemi. In pratica documento l'infrastruttura come fonte di verità verificabile contro lo stato reale, segmento la rete, tengo i log degli accessi degli amministratori con un modello di custodia che separa chi amministra da chi conserva la prova, e traduco i requisiti contrattuali di sicurezza di un cliente in misure tecniche con le relative evidenze.

Uso ISO/IEC 27001 come riferimento per la documentazione e per un portale interno che tiene l'inventario degli asset e lo collega ai controlli dell'Annex A; il portale gira come pilota interno. Non sono un auditor né un consulente di certificazione: lavoro sul lato tecnico. A casa ho un progetto di rete segmentata che per ora è progettazione documentata, non infrastruttura in esercizio.

## Strumenti e tecnologie

ISO/IEC 27001, Proxmox VE, VLAN 802.1Q, PowerShell, Python, RFC 3161, SHA-256, Keycloak, PostgreSQL, Node.js, Fastify, React, OPNsense, Microsoft 365, Markdown, Git.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Attestazione crittografica d'integrità dei documenti ricevuti e delle traduzioni](https://alesop95.github.io/projects/company/document-integrity-attestation/) (10/2026 - in corso): Ho tradotto un requisito contrattuale di sicurezza in un prototipo che registra le impronte dei documenti ricevuti e le ancora a una marca temporale esterna. È uno studio con prototipo, non ancora adottato come misura aziendale.
- [Portale di gestione asset IT e conformità ISO/IEC 27001](https://alesop95.github.io/projects/company/it-asset-management-portal/) (06/2026 - in corso): Ho progettato e sviluppato da solo il portale che tiene inventario degli asset IT, incidenti, revisioni e mapping ai 93 controlli dell'Annex A, con registro di audit append-only. È un pilota interno e l'effetto sugli audit non è ancora misurato.
- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): Tengo la documentazione della rete come fonte di verità verificabile contro l'infrastruttura reale, con taglio ISO/IEC 27001 per la sicurezza di rete. Decido e applico la segmentazione in VLAN; gli agenti di IA redigono gran parte del testo sotto il mio controllo. Conduco il percorso verso la certificazione ISO/IEC 27001:2022: una cinquantina di interventi in quattro fasi, ciascuno con la prova di chiusura e i controlli dell'Annex A che soddisfa, in un registro versionato; la parte tecnica è mia, la direzione approva perimetro e rischi, e la certificazione non è ancora ottenuta.
- [Collettore centrale degli accessi degli amministratori di sistema](https://alesop95.github.io/projects/company/admin-access-log-collector/) (09/2026 - in corso): Ho progettato un collettore sul principio che chi amministra i sistemi non custodisce la prova dei propri accessi. Il progetto è in corso e le garanzie che offrirà sono dichiarate una per una e verificate per collaudo.

### Progetti personali

- [home-lab-cybersec-networking](https://alesop95.github.io/projects/personal/home-lab-cybersec-networking/) (01/2026 - in corso): Ho progettato una rete domestica segmentata con firewall dedicato, VLAN e monitoraggio di sicurezza, e registrato 50 decisioni architetturali. Il firewall ha il sistema operativo installato ma la rete non è ancora configurata: è progettazione, non esercizio.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2025-2026) Ho studiato per certificazioni di sicurezza (CISSP, CompTIA Security+, ISO/IEC 27001 Foundation e nanodegree di sicurezza per i ruoli di analyst, engineer e architect). Sono percorsi di studio, non esperienza di lavoro.
- (2025) Ho lavorato sui documenti di sicurezza delle informazioni dell'azienda: la politica di sicurezza secondo ISO/IEC 27001:2022 e il regolamento sull'uso di postazioni, posta, internet e password.
