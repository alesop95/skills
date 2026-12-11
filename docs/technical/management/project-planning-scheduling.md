# Project Planning & Delivery

I plan and run IT projects as the IT Manager of a language services company. The documented work is a network overhaul carried out in stages over more than a year: documentation first, then VLAN segmentation by device class, an audit of the physical and electrical layer, a hardening campaign and a telephony migration, each recorded in a chronological log with its decisions.

I also evaluate tools before adopting them. For task scheduling with dependencies I compared four Gantt options and installed an open source platform, which is not in use yet, and I say so. I built an inventory and review portal to support the operational side of an ISO/IEC 27001 certification path; it is a pilot and its effect on audit preparation is not measured.

My plans are working documents, not formal project management with dedicated tooling: the roadmap lives in the repositories and the records of decisions.

## Tools and technologies

OpenProject, Docker Compose, Gantt charts, Architecture Decision Records, ISO/IEC 27001:2022, Proxmox VE, Markdown, Git, Mermaid, Flutter.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Containerized deployment of an open-source project management platform](https://alesop95.github.io/projects/en/company/it-project-management-platform/) (10/2025, installed and not in use): I compared four Gantt tools and installed OpenProject with Docker Compose, then resized the machine after the disk filled up. The instance runs on the internal network but is not in use: this shows the evaluation, not adoption.
- [IT asset management portal and ISO/IEC 27001 compliance](https://alesop95.github.io/projects/en/company/it-asset-management-portal/) (06/2026 - ongoing): I designed this portal, as product owner and developer, to support the operational side of an ISO/IEC 27001:2022 certification: asset lifecycle, incidents, vulnerabilities, scheduled reviews and mapping to the Annex A controls. It is an internal pilot with no measured effect yet.
- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): The project grew from documentation into a staged network overhaul: VLAN segmentation, a physical and electrical audit, hardening and a telephony migration, tracked in a chronological timeline with decision records. I set the scope and priorities; AI agents drafted much of the text.

### Personal projects

- [app-cross-training](https://alesop95.github.io/projects/en/personal/app-cross-training/) (06/2026, paused): A personal project, now on hold: from a presentation and a spreadsheet I wrote ten specification documents, a data model, five design directions and a Flutter scaffold. Nothing was compiled, because Flutter was not installed on my machine.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2026) I wrote the operating plan for the network migration: sequence of changes ordered by risk, rollback points, backups and a maintenance window, starting with the changes that have no impact on production traffic.
