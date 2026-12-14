# Backup, storage e disaster recovery

In azienda ho configurato il backup delle macchine virtuali su un NAS di rete con job pianificati e ho eseguito prove di ripristino isolato: la VM viene ripristinata spenta e senza rete, e il contenuto si controlla con hash SHA-256. Ho anche indagato la velocità dei salvataggi per misure successive.

Ho scritto uno script PowerShell che pilota con AutoHotkey l'esportatore delle memorie di traduzione, privo di interfaccia programmabile, creando cartelle datate con una politica di conservazione. Nel 2026 ho preparato sul NAS una condivisione cifrata per un nuovo export, il cui codice è di un collaboratore.

Nei progetti personali ho costruito un backup locale con robocopy e controllo dell'identità del disco di destinazione, e backup cifrati con age copiati su object storage cloud per un password manager self-hosted, con un ripristino provato davvero. Un NAS domestico con pool ZFS in specchio è ancora in assemblaggio.

## Strumenti e tecnologie

Proxmox VE, PowerShell, AutoHotkey, Windows Task Scheduler, robocopy, age, rclone, SQLite, TrueNAS SCALE, ZFS.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Automazioni per la produzione linguistica](https://alesop95.github.io/projects/company/translation-production-automation/) (10/2024 - in corso): Ho scritto gli script PowerShell e AutoHotkey che esportano le memorie di traduzione in cartelle datate con una retention, come attività pianificata. Nel 2026 ho predisposto la nuova destinazione su un NAS aziendale con accesso ristretto e cifratura del trasporto.
- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): Ho configurato i job di backup delle VM Proxmox su un NAS di rete e ho eseguito prove di ripristino isolato: VM ripristinata spenta e senza rete, contenuto verificato con hash SHA-256. Ho indagato la velocità dei salvataggi per misure successive.

### Progetti personali

- [sync-dev](https://alesop95.github.io/projects/personal/sync-dev/) (06/2026 - in corso): Backup locale dei miei progetti con soli strumenti nativi di Windows: snapshot datati con robocopy, retention a finestra, controlli su modello, salute e spazio del disco prima e dopo ogni copia. Ho scritto test di regressione e un codice di uscita per ogni guasto.
- [home-lab-cybersec-networking](https://alesop95.github.io/projects/personal/home-lab-cybersec-networking/) (01/2026 - in corso): Ho installato un NAS TrueNAS SCALE, su hardware dismesso, con un pool ZFS in specchio su due NVMe, e ho pianificato la crescita del pool e l'esportazione e il recupero della configurazione di sistema. Le prove di recupero sono pianificate, non ancora eseguite.
- [pw-manager](https://alesop95.github.io/projects/personal/pw-manager/) (06/2026, fermo): Backup del database di un Vaultwarden self-hosted: copia coerente di SQLite, cifratura con age, upload su object storage cloud con rclone e retention a 30 giorni. Ho verificato il recupero della chiave SSH dal bundle cifrato dopo un riavvio della VM.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2025-2026) Ho studiato continuità operativa e disaster recovery: il ruolo del responsabile della sicurezza, gli standard di gestione della continuità e i percorsi di certificazione.
- (2025) Ho documentato e provato il ripristino di una postazione da un backup cifrato della piattaforma di gestione degli endpoint e la creazione di archivi delle caselle Exchange Online con verifica della quota.
