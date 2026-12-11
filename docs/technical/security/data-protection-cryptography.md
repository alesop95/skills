# Data Protection, Evidence & Cryptography

I handle data protection, digital evidence and cryptography as a practical matter of keeping data where it belongs and making copies verifiable. At work that covers a pipeline that answers customer security questionnaires without client content entering the repository, mailbox and chat archiving checked with SHA-256 and item counts, a tool that acquires a conversation under a signed mandate and produces a verifiable package, and a prototype that anchors document fingerprints to an external timestamp.

In personal projects I apply the same habits: anonymisation gates before publishing, hashed catalogues of evidence files, and server-side rules on a web app holding real guests' data. I use cryptographic primitives (hashes, timestamps, signatures, public-key backups) as a user and integrator; I have designed, but not yet implemented, a client-side encryption module.

## Tools and technologies

SHA-256, RFC 3161, PowerShell, Python, Microsoft Graph, Exchange Online PowerShell, Authenticode, X.509, C#, DuckDB, Parquet, GPG, age, Firebase Authentication, Firestore, scrypt, Microsoft Entra ID, pytest.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Central collector for system administrator access logs](https://alesop95.github.io/projects/en/company/admin-access-log-collector/) (09/2026 - ongoing): I designed the integrity chain: log batches linked to RFC 3161 timestamps, verified, sealed and copied to a separate store that is read back. Tests include mutations introduced on purpose to check that the controls catch them.
- [Cryptographic integrity attestation of received documents and translations](https://alesop95.github.io/projects/en/company/document-integrity-attestation/) (10/2026 - ongoing): I chose and prototyped a hash-chained register anchored to an external RFC 3161 timestamp, instead of a key held in-house, and signed the program with Authenticode. It remains a proposal, not adopted.
- [Documented acquisition of conversations with chain of custody](https://alesop95.github.io/projects/en/company/conversation-evidence-acquisition/) (11/2026 - ongoing): I wrote the tool that acquires a conversation into five files, with a PDF report and a SHA-256 manifest whose fingerprint is kept apart. It stops before reading credentials until the mandate is signed, and the report states its limits.
- [Mailbox export and archiving toolkit](https://alesop95.github.io/projects/en/company/mailbox-export-archiving-toolkit/) (06/2026, completed): I archived two shared mailboxes, proving completeness by item counts folder by folder and copying with SHA-256 checks. I also wrote a read-only-permission script for chat extraction. Emptying the mailboxes is a separate phase, not yet done.
- [Assisted filling of security and privacy questionnaires and a company document base](https://alesop95.github.io/projects/en/company/security-questionnaire-compiler/) (08/2026 - ongoing): I wrote this pipeline alone: it fills customer security questionnaires from earlier answers. Code and data are kept apart, and an automatic check stops customer content from entering versioned files.
- [Commercial data analysis from two management systems and email, with leads for the CRM](https://alesop95.github.io/projects/en/company/commercial-data-analysis-leads/) (11/2026 - ongoing): I set the data rules for this pipeline, built with a colleague: a dedicated server the data never leaves, read-only extractors on authorised mailboxes only, mail on an encrypted disk, access through personal SSH keys.
- [Translation quality verification with local and API-based LLMs](https://alesop95.github.io/projects/en/company/translation-qa-verifier/) (10/2026 - ongoing): I handled the data-protection side of this web app, whose original code is another author's: reserved projects never go to the API model, sign-in uses the company account, and jobs are visible only to who started them and are not written to disk.

### Personal projects

- [telegram-drive-secure](https://alesop95.github.io/projects/en/personal/telegram-drive-secure/) (07/2026, paused): I designed the end-to-end client-side encryption module (Argon2id key derivation, chunked AEAD) but wrote none of it: the project is stopped for lack of a Rust toolchain. This page shows design only.
- [e-scooter-diagnosys](https://alesop95.github.io/projects/en/personal/e-scooter-diagnosys/) (07/2025 - ongoing): I treated thirteen months of observations as evidence: photos and videos catalogued with hash and capture time, integrity checked by hash at every move, and personal data kept out of a public repository by a commit-blocking check.
- [lettore-doc](https://alesop95.github.io/projects/en/personal/lettore-doc/) (05/2026 - ongoing): I built the sanitising gate that strips residual sensitive data before anything reaches the public site, with the anonymisation map applied before the single write point and a human review of the diff. Source documents stay on the machine.
- [template-claude-developing](https://alesop95.github.io/projects/en/personal/template-claude-developing/) (06/2026 - ongoing): The template I maintain carries a rule and a checking tool for anonymisation of publishable files, and a rule that keeps personal documents from being read without an express request. I use it on about thirty personal repositories.
- [my-wedding-day](https://alesop95.github.io/projects/en/personal/my-wedding-day/) (04/2026 - ongoing): On this app, which holds real guests' data, I wrote the Firestore security rules with tests on the emulator, server-side login with role tokens, rate limiting and App Check, and closed the findings of a security audit I ran in July.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2026) I studied the NIS2 directive and mapped its domains onto the ISO/IEC 27001 controls, covering governance, asset management, technical controls and supplier security. This is a reading exercise, not an audit.
- (2025-2026) I worked on the procedure for personal data breaches (register, notification to the authority within 72 hours) and on a data protection impact assessment built on the EDPB template for an AI platform.
