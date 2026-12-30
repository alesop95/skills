# Piattaforme e servizi cloud

Il mio lavoro sul cloud sta nei progetti personali, su piccola scala e per lo più su piani gratuiti. Ho costruito due applicazioni web su Firebase, con Firestore, Authentication, Cloud Functions e Hosting; per una di esse descrivo i servizi Google di sviluppo e produzione come codice Terraform, con un piano letto prima di ogni applicazione.

Gestisco un password manager self-hosted su una VM Oracle Cloud Always Free, con TLS automatico, DNS dinamico e backup cifrati su object storage, autenticati dall'istanza stessa. Ho preparato un'applicazione per Cloudflare Workers e un'altra web app sulla stessa piattaforma, ma nessuna delle due è ancora in rete.

In azienda uso servizi cloud da amministratore (posta, telefonia, una console di rete gestita da cloud) e un server cloud per il sito aziendale, non ancora pubblicato. Non ho certificazioni cloud.

## Strumenti e tecnologie

Firebase (Firestore, Authentication, Cloud Functions, Hosting), Terraform, Google Cloud (Secret Manager, Cloud Scheduler), Oracle Cloud Always Free, Oracle Object Storage, Cloudflare Workers, Render, GitHub Actions, rclone, Caddy, Docker Compose, deSEC.

## Dove si vede

### Progetti personali

- [pw-manager](https://alesop95.github.io/projects/personal/pw-manager/) (06/2026, fermo): Un Vaultwarden self-hosted su una VM Oracle Cloud Always Free: TLS automatico con Caddy, DNS dinamico e backup cifrati su object storage con rclone, autenticato dall'istanza. L'ho dimensionata dopo il ripiego da ARM a x86 per mancanza di capacità. In esercizio da giugno 2026.
- [civitanext](https://alesop95.github.io/projects/personal/civitanext/) (07/2026 - in corso): Un'applicazione Next.js preparata per Cloudflare Workers, con la CI che la avvia anche su quel runtime. Non è in produzione: la piattaforma è scelta (Cloudflare Workers con Neon) ma il primo deploy non è eseguito e restano segreti e account dei servizi esterni. Dimostra preparazione, non esercizio.
- [holiday-template](https://alesop95.github.io/projects/personal/holiday-template/) (06/2026 - in corso): Un solo progetto Firebase condiviso, con Firestore e Hosting, per più viaggi separati da un identificativo e un sito Hosting dedicato per viaggio. I servizi Python sono pubblicati su Render, nel piano gratuito, da luglio 2026.
- [real-estate](https://alesop95.github.io/projects/personal/real-estate/) (08/2026 - in corso): Un'applicazione web per Cloudflare, con un Worker, un database D1, tre ruoli e un'interfaccia React: le sei aree previste sono scritte e provate in locale, ma non è ancora in rete. Prova minore: il progetto è soprattutto un motore di calcolo locale.
- [my-wedding-day](https://alesop95.github.io/projects/personal/my-wedding-day/) (04/2026 - in corso): Un'app web per un matrimonio con backend solo Firebase (Firestore, Authentication, Cloud Functions, Hosting) e nessun server proprio. I servizi Google dei due ambienti sono codice Terraform, con un piano letto prima di ogni applicazione. Costruita da me con un agente di codifica.
