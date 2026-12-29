# Testing, CI/CD & Release Engineering

I set up tests, continuous integration and repeatable releases for the software I write. In personal projects I use GitHub Actions pipelines, unit and end-to-end tests with Vitest and Playwright, containers with Docker, and infrastructure described as code with Terraform.

At work I release internal tools on virtual machines and VPS servers: Nginx or Caddy in front, systemd or PM2 as process managers, read-only probes that check the server before and after each release, and linters and type checkers gated in the pipeline. On Scenia the release procedure is mine, while the application code is mostly the team's.

I work as a developer who also runs the software I ship, not as a dedicated release engineer. Several pipelines cover projects that are paused or not yet in production, and I mark them as such.

## Tools and technologies

GitHub Actions, Docker, Docker Compose, Terraform, Playwright, Vitest, pytest, Nginx, Caddy, systemd, PM2, Ruff, Mypy, Firebase Hosting, Proxmox VE, Lighthouse CI, Prometheus, Grafana.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Company website intrawelt.com: migration, rebuild and go-live](https://alesop95.github.io/projects/en/company/company-website-migration-containerization/) (07/2026 - ongoing): On the company website intrawelt.com, which I co-author, I lead environments and release: three branches for three machines, staging on the LAN, production on a cloud server, the release pull requests including the go-live of 16/11/2026, and the rule that every fix goes through staging with a single pull request.
- [Translation quality verification with local and API-based LLMs](https://alesop95.github.io/projects/en/company/translation-qa-verifier/) (10/2026 - ongoing): I added a CI gate with Ruff and Mypy at zero findings, a per-language test bench with injected defects, and a deterministic checks layer. Only the original code of the first phases is by another author. Final installation on the server is still pending.
- [Cryptographic integrity attestation of received documents and translations](https://alesop95.github.io/projects/en/company/document-integrity-attestation/) (10/2026 - ongoing): I defined the code signing and distribution policy, set up the company signing authority and certificate, and shipped the first signed release of the prototype in dated versions. The tool is still a proposal, not an adopted measure.
- [Central collector for system administrator access logs](https://alesop95.github.io/projects/en/company/admin-access-log-collector/) (09/2026 - ongoing): I wrote the Python modules and a pytest suite that includes deliberately injected mutations to check that the tests catch them, plus one runbook per log source. A real-world acceptance test is kept distinct from local tests.
- [ERP integration application and invoicing data parsing](https://alesop95.github.io/projects/en/company/invoicing-data-integration-app/) (11/2024 - ongoing): I took over an application that ran on one workstation, documented it step by step, and put it into service on an internal virtual machine behind a reverse proxy, with separate test and production setups.
- [Scenia®: multilingual SaaS portal for a translation service](https://alesop95.github.io/projects/en/company/translation-service-portal/) (10/2024 - ongoing): I wrote the repeatable release procedure, with read-only probes before and after, qualified the new Node.js runtime and added monitoring of rate limits in Nginx. Most of the application code is the team's.

### Personal projects

- [trader-bot](https://alesop95.github.io/projects/en/personal/trader-bot/) (06/2026, paused): A Docker stack with IB Gateway, PostgreSQL, Prometheus and Grafana, health checks and an SSH deploy workflow, with unit tests. Stopped: the bot never went into operation, so the deployment path was never exercised in production.
- [blog](https://alesop95.github.io/projects/en/personal/blog/) (05/2026 - ongoing): A GitHub Actions pipeline that builds and publishes the static site on GitHub Pages, with a quality gate of TypeScript, Biome, Vitest, Playwright with axe-core accessibility checks, and Lighthouse CI. The accessibility run still has known contrast failures.
- [frontend-evolution-drum-machine](https://alesop95.github.io/projects/en/personal/frontend-evolution-drum-machine/) (12/2026, completed): A GitHub Actions workflow with seven jobs that checks 27 modules against their source code, runs 26 labs with and without the solution, and tests and builds six applications, with every action pinned to a commit. It verifies the course; it does not deploy anything.
- [civitanext](https://alesop95.github.io/projects/en/personal/civitanext/) (07/2026 - ongoing): A test suite with Vitest and Playwright against a real Postgres, and a CI that also starts the app on the Cloudflare Workers runtime. Deployment is prepared but not done, on the chosen platform, Cloudflare Workers with Neon.
- [my-wedding-day](https://alesop95.github.io/projects/en/personal/my-wedding-day/) (04/2026 - ongoing): A four-job CI pipeline (app, functions, Firestore rules, Playwright end-to-end on emulators), two environments described in Terraform with the plan read before applying, and release and data-migration scripts. All written by me.
