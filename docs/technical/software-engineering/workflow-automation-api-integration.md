# Workflow Automation & API Integration

I automate repetitive work and connect systems that do not talk to each other. At work this means a backend that links a customer portal to a project management system and a machine translation engine, scripts that prepare material for translation, a daily backup of translation memories driven through a tool with no programmable interface, and a mailbox monitoring toolkit with scheduled jobs and alerts.

In personal projects I wrote a Telegram bot and a script that updates an Excel price list from a public REST API. I mostly write Python and PowerShell, with scheduled tasks to run them. Some of this work is done by other team members and I say which part is mine; some personal projects are stopped.

## Tools and technologies

Python, PowerShell, FastAPI, Microsoft Graph, Exchange Online PowerShell, Windows Task Scheduler, AutoHotkey, SQLite, openpyxl, REST API, python-telegram-bot, xlwings, Docker.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Automation for language production](https://alesop95.github.io/projects/en/company/translation-production-automation/) (10/2024 - ongoing): Python scripts that prepare material for translation and a daily PowerShell backup of the translation memories, with AutoHotkey driving the export tool, retention and a scheduled task. Written by me, with the team on one folder. The flow is now being moved to a new network destination.
- [Integration backend for a translation service](https://alesop95.github.io/projects/en/company/translation-integration-backend/) (11/2025 - ongoing): A REST backend that links the customer portal to a translation project system and a machine translation engine, from quote to first draft. It is mostly the team's work. I created the repository, did the security review and fixed the credit calculation.
- [Forwarding RMM platform alerts to Telegram](https://alesop95.github.io/projects/en/company/rmm-alert-relay/) (07/2026 - ongoing): Runs as a scheduled task and is covered by tests against simulated services, so that it can change without touching the real platform.
- [Impact analysis and integrations on the company ERP](https://alesop95.github.io/projects/en/company/erp-integration-impact-analysis/) (05/2025 - ongoing): The portal-to-ERP integration creates records automatically instead of by hand; it is a prototype, documented as not yet fit for production.
- [Corporate mailbox monitoring toolkit](https://alesop95.github.io/projects/en/company/mailbox-monitoring-toolkit/) (05/2026 - ongoing): A PowerShell toolkit, written and run by me, that reads all mailboxes through Microsoft Graph with certificate authentication, stores 22 metrics in SQLite and sends threshold alerts. Excel reports are produced by Python. In daily use since May 2026.

### Personal projects

- [telegram-bot](https://alesop95.github.io/projects/en/personal/telegram-bot/) (09/2025 - 06/2026, paused): A Telegram bot in Python with inline buttons, templates and per-user settings, with SQLite locally and PostgreSQL in the cloud, Docker files and a GitHub Actions workflow. Scheduled messages are still in development. The project is stopped.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2024-2026) I automated the entry of service orders from a customer's portal into the ERP: a request wizard that loads the customer's work lists, a wrapper that creates sales orders, and service reports.
