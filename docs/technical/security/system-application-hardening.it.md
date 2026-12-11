# Hardening di sistemi e applicazioni

Faccio hardening di sistemi e applicazioni soprattutto come la persona che porta un servizio in produzione e lo mantiene. In azienda significa segmentazione della rete e una campagna di hardening sul perimetro di sicurezza, interventi numerati di irrobustimento sulle macchine virtuali che gestisco, controllo degli accessi e autenticazione delle richieste su un portale clienti e sul suo backend Python, e limiti di frequenza sul server web.

Nei progetti personali scrivo io le regole di sicurezza: regole Firestore provate su emulatore, rate limiting, validazione degli upload sui byte reali, infrastruttura descritta come codice, e un password manager self-hosted con backup cifrati e ripristino verificato. Gran parte del codice applicativo in azienda è del team; il mio lavoro è revisione, controllo degli accessi e lato produzione. Il progetto di rete domestica è ancora su carta.

## Strumenti e tecnologie

Nginx, Proxmox VE, Ubuntu, SSH, Next.js, FastAPI, Firestore, App Check, Terraform, Caddy, Vaultwarden, Docker Compose, age, VLAN 802.1Q, OPNsense, Auth.js, Zod.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Backend di integrazione per un servizio di traduzione](https://alesop95.github.io/projects/company/translation-integration-backend/) (11/2025 - in corso): Ho creato il repository e ne ho fatto la revisione di sicurezza e la pulizia, poi ho aggiunto l'autenticazione degli endpoint e la verifica della firma dei webhook. La maggior parte del codice applicativo è del team.
- [Scenia®: portale SaaS multilingua per un servizio di traduzione](https://alesop95.github.io/projects/company/translation-service-portal/) (10/2024 - in corso): Sul portale clienti, in gran parte opera del team, seguo la sicurezza in produzione: controlli d'accesso, limiti di frequenza, aggiornamento delle dipendenze. Sul backend Python ho scelto un middleware globale di accesso con token separati.
- [Applicazione di integrazione con il gestionale e parsing dati di fatturazione](https://alesop95.github.io/projects/company/invoicing-data-integration-app/) (11/2024 - in corso): Ho preso in carico un'applicazione che esisteva già e l'ho messa su una macchina virtuale interna, che ho irrobustito con interventi documentati e reversibili.
- [Analisi dei dati commerciali da due gestionali e dalla posta, con lead per il CRM](https://alesop95.github.io/projects/company/commercial-data-analysis-leads/) (11/2026 - in corso): Ho irrobustito la macchina virtuale Ubuntu su cui gira la pipeline: accesso con chiave SSH personale, rilasci dal ramo principale che portano le impronte dei file e il commit. Ci lavoro con il team.
- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): Ho condotto una campagna di hardening sul perimetro di sicurezza e la segmentazione in VLAN per classe di dispositivo, applicando io i cambi di configurazione sugli apparati con una conferma prima di ogni salvataggio.

### Progetti personali

- [my-wedding-day](https://alesop95.github.io/projects/personal/my-wedding-day/) (04/2026 - in corso): Ho messo in sicurezza questa app serverless dopo un audit fatto a luglio: chiuso un open relay email, aggiunto rate limiting dei login e App Check, password dello staff con scrypt, entrambi gli ambienti descritti come codice Terraform.
- [pw-manager](https://alesop95.github.io/projects/personal/pw-manager/) (06/2026 - in corso): Gestisco un Vaultwarden self-hosted dietro Caddy con TLS automatico, backup del database cifrati con age, segreti ripartiti su tre custodi, e un ripristino dal bundle cifrato che ho provato dopo un riavvio.
- [windows-status](https://alesop95.github.io/projects/personal/windows-status/) (06/2026 - in corso): Baseline di 15 controlli di sicurezza su Windows (RDP, SMB, logging di PowerShell, LSA, ASR, Secure Boot, BitLocker e altri) con report di sola lettura, applicazione una categoria alla volta e rollback; gli strumenti di terze parti sono appuntati a un commit e verificati con SHA-256 prima di eseguirli.
- [civitanext](https://alesop95.github.io/projects/personal/civitanext/) (07/2026 - in corso): Da sviluppatore unico ho aggiunto rate limit per IP, validazione degli upload sui byte reali, guardie di autorizzazione, moderazione e cancellazione dell'account secondo il GDPR. La piattaforma non è ancora in produzione.
- [home-lab-cybersec-networking](https://alesop95.github.io/projects/personal/home-lab-cybersec-networking/) (01/2026 - in corso): Ho progettato la segmentazione e l'assetto del firewall di una rete domestica su OPNsense. Il firewall ha il sistema operativo installato ma la rete non è configurata: la pagina dimostra progettazione, non hardening applicato.
