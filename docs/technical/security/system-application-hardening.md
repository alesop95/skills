# System & Application Hardening

I harden systems and applications mostly as the person who takes a service into production and keeps it there. At work that means network segmentation and a hardening campaign on the security perimeter, numbered hardening steps on the virtual machines I run, access control and request authentication on a customer portal and its Python backend, and rate limits at the web server.

On my own projects I write the security rules myself: Firestore rules tested on an emulator, rate limiting, upload validation on real bytes, infrastructure described as code, and a self-hosted password manager with encrypted backups and a tested recovery. Much of the application code at work belongs to the team; my part is review, access control and the production side. The home network design is still on paper.

## Tools and technologies

Nginx, Proxmox VE, Ubuntu, SSH, Next.js, FastAPI, Firestore, App Check, Terraform, Caddy, Vaultwarden, Docker Compose, age, VLAN 802.1Q, OPNsense, Auth.js, Zod.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Integration backend for a translation service](https://alesop95.github.io/projects/en/company/translation-integration-backend/) (11/2025 - ongoing): I created the repository and did its security review and cleanup, then added endpoint authentication and webhook signature checks. Most of the application code is by the team.
- [Scenia®: multilingual SaaS portal for a translation service](https://alesop95.github.io/projects/en/company/translation-service-portal/) (10/2024 - ongoing): On the customer portal, largely built by the team, I look after security in production: access controls, rate limits, dependency updates. On the Python backend I chose a global access middleware with separate tokens.
- [ERP integration application and invoicing data parsing](https://alesop95.github.io/projects/en/company/invoicing-data-integration-app/) (11/2024 - ongoing): I took over an application that already existed and moved it to an internal virtual machine, which I hardened with documented, reversible changes.
- [Commercial data analysis from two management systems and email, with leads for the CRM](https://alesop95.github.io/projects/en/company/commercial-data-analysis-leads/) (11/2026 - ongoing): I hardened the Ubuntu virtual machine the pipeline runs on: access by personal SSH key, releases from the main branch carrying file fingerprints and the commit. I work on it with the team.
- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): I ran a hardening campaign on the security perimeter and the VLAN segmentation by device class, applying configuration changes myself on the devices with a confirmation before each save.

### Personal projects

- [my-wedding-day](https://alesop95.github.io/projects/en/personal/my-wedding-day/) (04/2026 - ongoing): I secured this serverless app after an audit I ran in July: closed an open email relay, added login rate limiting and App Check, stored staff passwords with scrypt, and described both environments as Terraform code.
- [pw-manager](https://alesop95.github.io/projects/en/personal/pw-manager/) (06/2026 - ongoing): I run a self-hosted Vaultwarden behind Caddy with automatic TLS, database backups encrypted with age, secrets split across three custodians, and a recovery from the encrypted bundle that I tested after a reboot.
- [windows-status](https://alesop95.github.io/projects/en/personal/windows-status/) (06/2026 - ongoing): A baseline of 15 Windows security checks (RDP, SMB, PowerShell logging, LSA, ASR, Secure Boot, BitLocker and others) with a read-only report, one-category-at-a-time application and rollback; third-party tools are pinned to a commit and verified with SHA-256 before they run.
- [civitanext](https://alesop95.github.io/projects/en/personal/civitanext/) (07/2026 - ongoing): As sole developer I added per-IP rate limiting, validation of uploads on their real bytes, authorisation guards, moderation and GDPR account deletion. The platform is not in production yet.
- [home-lab-cybersec-networking](https://alesop95.github.io/projects/en/personal/home-lab-cybersec-networking/) (01/2026 - ongoing): I designed the segmentation and firewall layout of a home network on OPNsense. The firewall has its operating system installed but the network is not configured, so this page shows design, not applied hardening.
