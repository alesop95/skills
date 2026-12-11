# Microsoft 365 Administration

I administer Microsoft 365 for a language services company as its IT Manager, mostly through scripts rather than the admin portal. I use PowerShell with Exchange Online and the Microsoft Graph API, with registered applications that have read-only permissions granted by the administrator, and certificate authentication when a task must run unattended.

The work I can show covers three areas: monitoring mailbox occupancy and quotas with scheduled alerts, exporting full mailboxes to a verified static archive, and extracting chat conversations with a documented chain of custody. In each case I check completeness by counting items against the server and I keep deletion as a separate, manual step.

I also record the limits I met, such as a licensing requirement that led me to export from a desktop client instead of the server-side tool.

## Tools and technologies

Microsoft 365, Exchange Online, Microsoft Graph, PowerShell, Outlook COM automation, PST files, SQLite, Python, openpyxl, Windows Task Scheduler, SHA-256.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Corporate mailbox monitoring toolkit](https://alesop95.github.io/projects/en/company/mailbox-monitoring-toolkit/) (05/2026 - ongoing): I wrote and run a daily script that reads all mailboxes through Graph and Exchange Online with certificate authentication, stores 22 metrics per mailbox in SQLite and sends alerts at 80% and 95% occupancy. It has run daily since May 2026.
- [Mailbox export and archiving toolkit](https://alesop95.github.io/projects/en/company/mailbox-export-archiving-toolkit/) (06/2026, completed): I exported two full shared mailboxes with their archives from the desktop client, since the server-side tool required an additional license. I proved completeness with per-folder counts, archived with SHA-256, and wrote a read-only Graph script for Teams chats.
- [Documented acquisition of conversations with chain of custody](https://alesop95.github.io/projects/en/company/conversation-evidence-acquisition/) (11/2026 - ongoing): I built PowerShell and Python tools that acquire a direct Microsoft Graph conversation only after a signed assignment, then produce readable views, a technical archive, a PDF report and a SHA-256 manifest, and cross-check every message across copies.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2024-2026) I administered the Microsoft 365 tenant: creating accounts for new staff and their cloud folders, mailbox archives, and an action plan for multi-factor authentication.
