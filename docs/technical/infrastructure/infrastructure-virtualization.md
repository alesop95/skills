# Infrastructure & Virtualization

At work I administer the Proxmox VE node that hosts the virtual machines of our internal services. In early 2025 I moved the services that ran on the old virtualization host to the new one: the license manager and the time-and-attendance software, rebuilt on Windows Server 2022. In 2026 I rebuilt a legacy management application, used as a historical archive, on a supported system.

For newer services I use Docker Compose behind a reverse proxy: a project management platform, the company website, a billing application and an internal assistant whose model runs on a dedicated GPU. I also produce infrastructure snapshots through the Proxmox REST API.

This is system administration on a small company infrastructure, not large-scale platform engineering.

## Tools and technologies

Proxmox VE, Docker Compose, Docker, Ubuntu Server 24.04, Windows Server 2022, VMware vSphere, Nginx, Caddy, systemd, IIS, MariaDB, PostgreSQL, Ollama, PowerShell, Proxmox REST API.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Company website intrawelt.com: migration, rebuild and go-live](https://alesop95.github.io/projects/en/company/company-website-migration-containerization/) (07/2026 - ongoing): I moved the WordPress site from the external host to an internal VM in three containers and prepared LAN staging and cloud production with key-only SSH and a restricted firewall; I bound the database to the local interface after measuring that the firewall does not protect ports published by Docker. The new site has been live since 16/11/2026.
- [Migration of a legacy management software to a supported operating system](https://alesop95.github.io/projects/en/company/legacy-management-software-migration/) (02/2026 - ongoing): I rebuilt on an Ubuntu LTS VM in Proxmox a management application that ran on an unsupported system, with application and database in containers and separate production and test instances.
- [Containerized deployment of an open-source project management platform](https://alesop95.github.io/projects/en/company/it-project-management-platform/) (10/2025, installed and not in use): I deployed OpenProject with Docker Compose on an Ubuntu 24.04 VM in Proxmox, configured outgoing mail and resized the disk after it filled up. The instance is installed but not in use.
- [ERP integration application and invoicing data parsing](https://alesop95.github.io/projects/en/company/invoicing-data-integration-app/) (11/2024 - ongoing): I took over an application that already existed and moved it from one workstation to an internal VM, with nginx as reverse proxy, a systemd service and separate staging and production, then hardened the VM.
- [Time and attendance software migration](https://alesop95.github.io/projects/en/company/time-attendance-software-management/) (02/2025, completed): I migrated the time-and-attendance software from the old vSphere host to Proxmox: the Windows VM looped on reboot after a direct move, so I rebuilt IIS and MariaDB on Windows Server 2022. I also diagnosed a reader fault linked to VLAN segmentation.
- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): I document the Proxmox node (bridges, physical ports, reboot runbook) and a PowerShell script reads its REST API to produce infrastructure snapshots; a second script compares documented topology and snapshots. Documentation is written with AI agents under my control.
- [Internal generative artificial intelligence platform](https://alesop95.github.io/projects/en/company/internal-generative-ai-platform/) (03/2025 - ongoing): Containers (Node.js backend, React frontend, Qdrant) behind a reverse proxy, with Ollama inference on an internal host with a GPU shared with other internal services. I am developer and owner of the environment; the weight here is on the application and GPU host rather than on virtualization.
- [Software license migration and lifecycle management](https://alesop95.github.io/projects/en/company/software-license-lifecycle-management/) (01/2025 - 03/2025): I moved the OCR license manager from Windows Server 2012 R2 on the old host to a Windows Server 2022 VM on Proxmox, choosing the steps and resolving activation and duplicate-serial issues. The first reinstalled workstation read the license correctly.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2025-2026) I worked on a Proxmox VE server: connecting to virtual machines, reusing a disk image as a VM, and reorganizing the virtual network into separate segments.
