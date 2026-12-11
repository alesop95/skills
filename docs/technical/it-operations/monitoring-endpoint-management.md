# Monitoring, Logging & Endpoint Management

I build monitoring and logging for the infrastructure I look after as IT Manager of a language services company. The tools are mine, written in PowerShell and Python: a daily mailbox monitor with a history database and threshold alerts, a snapshot script that reads the hypervisor API and compares the result with the documented network topology, and a central collector for system administrators' access logs.

I design them so that the evidence is kept apart from the people it concerns, and I test them source by source, not only with local tests. I do not use a commercial monitoring suite in these projects, so I describe custom tooling rather than platform administration.

## Tools and technologies

Python, PowerShell, Proxmox VE REST API, systemd, Debian, SQLite, pytest, RFC 3161, SHA-256, Windows Task Scheduler, Microsoft Graph.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Forwarding RMM platform alerts to Telegram](https://alesop95.github.io/projects/en/company/rmm-alert-relay/) (07/2026 - ongoing): A service that polls the alerts of the endpoint management platform through its API and forwards them to Telegram, with deduplication and a per-organization filter that blocks by default.
- [Central collector for system administrator access logs](https://alesop95.github.io/projects/en/company/admin-access-log-collector/) (09/2026 - ongoing): I wrote a central collector of administrators' access logs, split into collection, evidence and analysis, with RFC 3161 timestamps and sealed batches. Each guarantee is stated one by one.
- [Corporate mailbox monitoring toolkit](https://alesop95.github.io/projects/en/company/mailbox-monitoring-toolkit/) (05/2026 - ongoing): A daily scheduled script that collects 22 metrics per mailbox into a history database and sends tiered alerts to IT and to mailbox owners. I am the sole author and operator, and it has run every day since May 2026.
- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): I keep the network topology as a structured source of truth, with a PowerShell script that snapshots the virtualization infrastructure through the Proxmox REST API and a second script that flags differences from the documented state.
