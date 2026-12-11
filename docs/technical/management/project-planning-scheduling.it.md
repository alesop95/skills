# Pianificazione e conduzione dei progetti

Pianifico e conduco progetti IT come IT Manager di un'azienda di servizi linguistici. Il lavoro documentato è un intervento sulla rete portato avanti per fasi in più di un anno: prima la documentazione, poi la segmentazione in VLAN per classe di dispositivo, un audit del livello fisico ed elettrico, una campagna di hardening e la migrazione della telefonia, ciascuna registrata in una cronologia con le sue decisioni.

Valuto gli strumenti prima di adottarli. Per pianificare attività con dipendenze ho confrontato quattro soluzioni con diagrammi di Gantt e installato una piattaforma open source, che per ora non è in uso, e lo dico. Ho costruito un portale di inventario e revisioni per supportare la parte operativa di un percorso di certificazione ISO/IEC 27001; è un pilota e l'effetto sulla preparazione agli audit non è misurato.

I miei piani sono documenti di lavoro e non project management formale con strumenti dedicati: la roadmap vive nei repository e nei registri delle decisioni.

## Strumenti e tecnologie

OpenProject, Docker Compose, Gantt charts, Architecture Decision Records, ISO/IEC 27001:2022, Proxmox VE, Markdown, Git, Mermaid, Flutter.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Deploy containerizzato di una piattaforma open source di project management](https://alesop95.github.io/projects/company/it-project-management-platform/) (10/2025, installata e non in uso): Ho confrontato quattro strumenti con diagrammi di Gantt e installato OpenProject con Docker Compose, poi ridimensionato la macchina dopo l'esaurimento del disco. L'istanza gira sulla rete interna ma non è in uso: la pagina dimostra la valutazione, non l'adozione.
- [Portale di gestione asset IT e conformità ISO/IEC 27001](https://alesop95.github.io/projects/company/it-asset-management-portal/) (06/2026 - in corso): Ho progettato questo portale, come product owner e sviluppatore, per supportare la parte operativa di una certificazione ISO/IEC 27001:2022: ciclo di vita degli asset, incidenti, vulnerabilità, revisioni pianificate e mapping ai controlli dell'Annex A. È un pilota interno senza effetto ancora misurato.
- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): Il progetto è passato dalla sola documentazione a un intervento a fasi sulla rete: segmentazione in VLAN, audit fisico ed elettrico, hardening e migrazione della telefonia, seguiti in una cronologia con registri delle decisioni. Perimetro e priorità li fisso io.

### Progetti personali

- [app-cross-training](https://alesop95.github.io/projects/personal/app-cross-training/) (06/2026, fermo): Un progetto personale, ora fermo: da una presentazione e un foglio di calcolo ho ricavato dieci documenti di specifica, un modello dati, cinque direzioni grafiche e uno scaffold Flutter. Nulla è stato compilato, perché Flutter non era installato sulla mia macchina.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2026) Ho scritto il piano operativo della migrazione di rete: sequenza degli interventi ordinata per rischio, punti di ritorno, backup e finestra di manutenzione, partendo dalle modifiche senza impatto sul traffico di produzione.
