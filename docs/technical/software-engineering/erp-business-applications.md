# ERP & Business Applications

As IT Manager I look after the business applications of the company, and I write code that connects to them. I work mostly with an open source ERP through its XML-RPC interface: reading order lines for monthly invoicing reports, extracting data for commercial analysis, and loading leads into the CRM.

I also migrate business systems off unsupported platforms, such as a legacy management application moved from an out-of-support Ubuntu release to a supported one in containers, and a time and attendance system moved to a new Windows Server. On the customer portal I took design decisions on the ERP integration, which is currently suspended. I am not an ERP consultant: I do not configure accounting or modules, I integrate and keep applications running.

## Tools and technologies

Odoo, XML-RPC, Python, Flask, Next.js, DuckDB, SQL, Docker, Proxmox VE, Ubuntu, Windows Server, IIS, MariaDB, Microsoft Graph.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [ERP integration application and invoicing data parsing](https://alesop95.github.io/projects/en/company/invoicing-data-integration-app/) (11/2024 - ongoing): I took over an application written by a former colleague, documented it and moved it to an internal virtual machine. It reads order lines from the ERP over XML-RPC to build the monthly invoicing report. Later I also rewrote the conversion logic.
- [Impact analysis and integrations on the company ERP](https://alesop95.github.io/projects/en/company/erp-integration-impact-analysis/) (05/2025 - ongoing): Impact analysis of the company ERP code before changes: where a field, a rule or a view is used, with links to the exact lines, plus customizations and a prototype integration between a web portal and the ERP.
- [Commercial data analysis from two management systems and email, with leads for the CRM](https://alesop95.github.io/projects/en/company/commercial-data-analysis-leads/) (11/2026 - ongoing): I wrote the read-only extractor for the ERP over XML-RPC and the final step that prepares leads for the CRM, assigned to sales people; so far they are loaded only into a test instance. I own the architecture and review the pull requests of a colleague who writes the SQL business views.
- [Migration of a legacy management software to a supported operating system](https://alesop95.github.io/projects/en/company/legacy-management-software-migration/) (02/2026 - ongoing): I rebuilt a legacy management application, used as a historical archive, on a supported Ubuntu virtual machine with containers and separate production and test instances. Done with the working group.
- [Scenia®: multilingual SaaS portal for a translation service](https://alesop95.github.io/projects/en/company/translation-service-portal/) (10/2024 - ongoing): On the customer portal, built mainly by a colleague, I extended the ERP integration and took the domain decisions behind it, each recorded as an ADR: credits charged to the user, company invoiced, draft sales orders. Never in production; suspended.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2025-2026) I developed on the ERP following a controlled flow with the external development partner: local branch, push to the test instance, review, then release to production.
- (2022-2026) I administered the company ERP used for orders, purchases and invoicing: year-end sequence changes, mail server set-up, and diagnosis of session errors reported by users, documented as written tickets.
