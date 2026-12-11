# Amministrazione di sistema e diagnosi dei guasti

Amministro server e infrastruttura virtuale come IT Manager di un'azienda di servizi linguistici, dove sono anche la persona che diagnostica i guasti. Il lavoro che posso documentare è soprattutto di migrazione: spostare macchine Windows Server più vecchie e un'applicazione storica su sistemi supportati, su un host di virtualizzazione Proxmox VE.

Procedo isolando la causa con misure prima di cambiare qualcosa, per esempio distinguendo un sintomo di segmentazione di rete da un guasto hardware, e preferisco ricostruire un servizio piuttosto che recuperare una macchina che non si avvia. Nei miei progetti applico le stesse abitudini all'amministrazione di Windows con PowerShell e attività pianificate.

## Strumenti e tecnologie

Proxmox VE, Windows Server 2022, Ubuntu Server 24.04 LTS, Docker, PowerShell, robocopy, Windows Task Scheduler, IIS, MariaDB, VMware vSphere.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Migrazione del software di rilevazione presenze](https://alesop95.github.io/projects/company/time-attendance-software-management/) (02/2025, concluso): Ho diagnosticato un lettore biometrico che non sincronizzava ricondotto alla segmentazione in VLAN, poi ho sostituito il lettore. Quando la macchina virtuale è finita in un ciclo di riavvii, ho migrato i servizi IIS e MariaDB su un nuovo Windows Server 2022.
- [Migrazione e gestione del ciclo di vita di licenze software](https://alesop95.github.io/projects/company/software-license-lifecycle-management/) (01/2025 - 03/2025): Ho spostato un gestore di licenze di rete da Windows Server 2012 R2 a 2022 durante la sostituzione dell'hypervisor, decidendo io i passi. Ho scartato un pacchetto incompatibile, attivato online e reinstallato le postazioni da un punto di installazione amministrativa per non superare le licenze.
- [Migrazione di un gestionale legacy a un sistema operativo supportato](https://alesop95.github.io/projects/company/legacy-management-software-migration/) (02/2026 - in corso): Ho ricostruito un gestionale legacy su una macchina virtuale con un sistema supportato, con contenitori e istanze separate di esercizio e collaudo.

### Progetti personali

- [sync-dev](https://alesop95.github.io/projects/personal/sync-dev/) (06/2026 - in corso): Un backup personale per Windows costruito con soli strumenti nativi: robocopy, Utilità di pianificazione e PowerShell. Controlla disco di destinazione, salute del volume e spazio prima di copiare, limita nel tempo le interrogazioni dei dischi, e l'ho rinforzato dopo guasti reali dei dischi.
- [windows-status](https://alesop95.github.io/projects/personal/windows-status/) (06/2026 - in corso): Ho scritto l'impianto che porta un Windows 11 vergine a uno stato alleggerito e documentato: un menu unico guida immagine iniziale, profilo, verifica degli strumenti e debloat in due tempi, con script generici versionati e i dati di ogni macchina fuori dal repository.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2025-2026) Ho scritto e applicato procedure per reinstallare portatili con Windows 11 o con una sessione live di Ubuntu, clonare dischi e rimuovere il software del produttore, con controlli in PowerShell prima e dopo.
- (2024-2026) Ho gestito l'assistenza di primo livello al team: icone corrotte nella barra, anteprime dei file scomparse, accesso desktop remoto, caselle bloccate, con una breve procedura scritta per ogni caso risolto.
- (2024-2026) Ho amministrato il server condiviso delle memorie di traduzione usato dai linguisti: permessi su memorie e terminologia, procedure di esportazione, creazione dei progetti, integrazione con l'archiviazione cloud dei file.
