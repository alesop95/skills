# Backup, Storage & Disaster Recovery

At work I configured the backup of the virtual machines to a network NAS with scheduled jobs, and I ran isolated restore tests: the VM is restored powered off and without network, and the content is checked with SHA-256 hashes. I also investigated backup speed through successive measurements.

I wrote a PowerShell script that drives, with AutoHotkey, a translation-memory export tool that has no API, creating dated folders with a retention policy. In 2026 I prepared an encrypted share on the NAS for a new export whose code belongs to the team.

In personal projects I built a robocopy-based local backup with checks on the destination disk identity, and encrypted age backups copied to cloud object storage for a self-hosted password manager, with a restore actually tested. A home NAS with a mirrored ZFS pool is still being assembled.

## Tools and technologies

Proxmox VE, PowerShell, AutoHotkey, Windows Task Scheduler, robocopy, age, rclone, SQLite, TrueNAS SCALE, ZFS.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Automation for language production](https://alesop95.github.io/projects/en/company/translation-production-automation/) (10/2024 - ongoing): I wrote the PowerShell and AutoHotkey scripts that export the translation memories into dated folders with retention, as a scheduled task. In 2026 I prepared the new destination on a company NAS with restricted access and encrypted transport.
- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): I configured Proxmox VM backup jobs to a network NAS and ran isolated restore tests: VM restored powered off and without network, content checked with SHA-256 hashes. I investigated backup speed through successive measurements.

### Personal projects

- [sync-dev](https://alesop95.github.io/projects/en/personal/sync-dev/) (06/2026 - ongoing): A local backup of my development projects with only Windows native tools: dated snapshots with robocopy, window retention, and checks on disk model, health and free space before and after each copy. I wrote regression tests and distinct exit codes for each failure.
- [home-lab-cybersec-networking](https://alesop95.github.io/projects/en/personal/home-lab-cybersec-networking/) (01/2026 - ongoing): I installed a TrueNAS SCALE NAS on decommissioned hardware, with a ZFS pool mirrored on two NVMe drives, and planned how the pool grows and how the system configuration is exported and recovered. Recovery tests are planned, not yet done.
- [pw-manager](https://alesop95.github.io/projects/en/personal/pw-manager/) (06/2026, paused): Database backups of a self-hosted Vaultwarden: consistent SQLite copy, age encryption, upload to cloud object storage with rclone and 30-day retention. I verified the recovery of the SSH key from the encrypted bundle after a VM reboot.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2025-2026) I studied business continuity and disaster recovery: the role of the security officer, continuity management standards and the related certification paths.
- (2025) I documented and tested the restore of a workstation from an encrypted backup taken with the endpoint management platform, and the creation of Exchange Online mailbox archives with a quota check.
