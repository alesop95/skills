# Cybersecurity & IT Governance

I work on IT security governance as IT Manager of a language services company, where I am the technical owner of the network and the systems. In practice that means documenting the infrastructure as a source of truth that can be checked against the real thing, segmenting the network, keeping administrator access logs under a custody model that separates who administers from who holds the evidence, and turning a customer's contractual security requirements into technical measures with evidence.

I use ISO/IEC 27001 as the reference for the documentation and for an internal portal that holds the asset inventory and maps it to the Annex A controls; the portal runs as an internal pilot. I am not an auditor or a certification consultant: I work on the technical side. At home I keep a segmented network project that so far is documented design, not running infrastructure.

## Tools and technologies

ISO/IEC 27001, Proxmox VE, VLAN 802.1Q, PowerShell, Python, RFC 3161, SHA-256, Keycloak, PostgreSQL, Node.js, Fastify, React, OPNsense, Microsoft 365, Markdown, Git.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): I keep the network documentation as a source of truth that can be checked against the real infrastructure, with an ISO/IEC 27001 slant for network security. I decide and apply the VLAN segmentation; AI agents draft much of the text under my control. I lead the path towards ISO/IEC 27001:2022 certification: about fifty interventions in four phases, each with its closing evidence and the Annex A controls it satisfies, in a versioned register; the technical part is mine, management approves scope and risks, and certification has not been obtained yet.
- [Cryptographic integrity attestation of received documents and translations](https://alesop95.github.io/projects/en/company/document-integrity-attestation/) (10/2026 - ongoing): I turned a contractual security requirement into a prototype that records document fingerprints and anchors them to an external timestamp. It is a study and a prototype, not yet adopted as a company measure.
- [IT asset management portal and ISO/IEC 27001 compliance](https://alesop95.github.io/projects/en/company/it-asset-management-portal/) (06/2026 - ongoing): I designed and built, as sole developer, the portal that holds the IT asset inventory, incidents, reviews and the mapping to the 93 Annex A controls, with an append-only audit log. It is an internal pilot and its effect on audits is not measured yet.
- [Central collector for system administrator access logs](https://alesop95.github.io/projects/en/company/admin-access-log-collector/) (09/2026 - ongoing): I designed a collector on the principle that those who administer systems do not hold the evidence of their own access. The project is ongoing, and each guarantee it will offer is stated one by one and checked by acceptance testing.

### Personal projects

- [home-lab-cybersec-networking](https://alesop95.github.io/projects/en/personal/home-lab-cybersec-networking/) (01/2026 - ongoing): I designed a segmented home network with a dedicated firewall, VLANs and security monitoring, and recorded 50 architecture decisions. The firewall has its operating system installed but the network is not configured yet: this is design, not operation.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2025-2026) I studied for security certifications (CISSP, CompTIA Security+, ISO/IEC 27001 Foundation, and security nanodegrees for analyst, engineer and architect roles). These are study programmes, not work experience.
- (2025) I worked on the company's information security documents: the information security policy under ISO/IEC 27001:2022 and the rules for staff use of workstations, email, internet and passwords.
