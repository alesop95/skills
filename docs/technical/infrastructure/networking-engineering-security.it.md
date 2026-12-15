# Progettazione e sicurezza delle reti

In azienda sono il responsabile tecnico della rete: decido le modifiche e le applico io, oppure con il fornitore di assistenza. Ho segmentato la LAN in VLAN per staff, ospiti e fonia, ho sostituito gli access point con modelli Wi-Fi 7 gestiti da cloud e amministro il firewall di sede.

Seguo anche il collegamento IPsec con un datacenter esterno. La topologia sta in un file JSON versionato, da cui si generano la mappa di rete e le verifiche di deriva contro gli snapshot degli apparati. La documentazione è scritta con agenti di IA sotto il mio controllo.

Ho scritto procedure proprie sulla gestione dei domini: DNS, autenticazione della posta con SPF, DKIM e DMARC, certificati wildcard e migrazione di siti e hosting.

Fuori dal lavoro ho progettato una rete domestica segmentata con OPNsense e VLAN 802.1Q. Quella è solo progettazione: il firewall ha il sistema operativo installato, ma la rete non è ancora configurata.

## Strumenti e tecnologie

VLAN 802.1Q, OPNsense, IPsec, firewall, cloud-managed Wi-Fi 7, PowerShell, Python, JSON, Markdown.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): VLAN per staff, ospiti e fonia, access point Wi-Fi 7 gestiti da cloud, firewall di sede e tunnel IPsec verso un datacenter esterno. Decido e applico le modifiche con il fornitore di assistenza; la topologia è un JSON da cui si genera la mappa.

### Progetti personali

- [home-lab-cybersec-networking](https://alesop95.github.io/projects/personal/home-lab-cybersec-networking/) (01/2026 - in corso): Progetto di una rete domestica segmentata con firewall OPNsense, VLAN 802.1Q e DNS interno, con alternative confrontate e decisioni registrate. È progettazione: il firewall ha il sistema operativo installato, la rete non è configurata e switch e access point non sono acquistati.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2026) Ho rivisto la configurazione della rete d'ufficio e del firewall e progettato la segmentazione per il server di virtualizzazione, lasciando il firewall al livello 3 e spostando il tagging delle VLAN su switch e hypervisor.
- (2025-2026) Ho mantenuto l'accesso remoto per il personale (guida al client VPN, desktop remoto sulle postazioni) e le procedure del centralino telefonico, tra cui la deviazione di gruppo e le verifiche sul traffico in uscita.
