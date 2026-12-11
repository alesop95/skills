# System Administration & Troubleshooting

I administer servers and virtual infrastructure as the IT Manager of a language services company, where I am also the person who diagnoses the faults. The work I can document is mostly migrations: moving older Windows Server machines and a historical application onto supported systems, on a Proxmox VE virtualization host.

I work by isolating the cause with measurements before changing anything, for example separating a network segmentation symptom from a hardware fault, and by choosing to rebuild a service rather than recover a machine that would not boot. In my own projects I apply the same habits to Windows administration with PowerShell and scheduled tasks.

## Tools and technologies

Proxmox VE, Windows Server 2022, Ubuntu Server 24.04 LTS, Docker, PowerShell, robocopy, Windows Task Scheduler, IIS, MariaDB, VMware vSphere.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Software license migration and lifecycle management](https://alesop95.github.io/projects/en/company/software-license-lifecycle-management/) (01/2025 - 03/2025): I moved a network license manager from Windows Server 2012 R2 to 2022 during a hypervisor replacement, as the person deciding the steps. I discarded an incompatible installer, activated online and reinstalled the workstations from an administrative install point to avoid exceeding the licenses.
- [Time and attendance software migration](https://alesop95.github.io/projects/en/company/time-attendance-software-management/) (02/2025, completed): I diagnosed a biometric reader that stopped syncing, ruling out cables and switches and tracing the symptom to VLAN segmentation, then replaced the reader. When the virtual machine looped on reboot, I migrated its IIS and MariaDB services to a new Windows Server 2022 machine.
- [Migration of a legacy management software to a supported operating system](https://alesop95.github.io/projects/en/company/legacy-management-software-migration/) (02/2026 - ongoing): I rebuilt a legacy management application on a virtual machine with a supported system, with containers and separate production and test instances.

### Personal projects

- [sync-dev](https://alesop95.github.io/projects/en/personal/sync-dev/) (06/2026 - ongoing): A personal Windows backup built only with native tools: robocopy, Task Scheduler and PowerShell. It checks the destination disk, volume health and free space before copying, caps disk queries with a timeout, and I hardened it after real disk failures.
- [windows-status](https://alesop95.github.io/projects/en/personal/windows-status/) (06/2026 - ongoing): I wrote the setup that brings a fresh Windows 11 machine to a debloated, documented state: a single menu drives the initial image, the profile, tool verification and a two-stage debloat, with generic versioned scripts and each machine's data kept out of the repository.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2025-2026) I wrote and applied procedures to reimage laptops with Windows 11 or an Ubuntu live session, clone disks, and remove manufacturer software, with PowerShell checks before and after the reinstall.
- (2024-2026) I handled first-line support for the team: corrupted taskbar icons, missing file previews, remote desktop access, locked mailboxes, with a short written procedure for each case solved.
- (2024-2026) I administered the shared translation-memory server used by the linguists: user permissions on memories and terminology, export procedures, project set-up, and the integration with the cloud file storage.
