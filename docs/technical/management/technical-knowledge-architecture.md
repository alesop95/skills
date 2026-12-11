# Technical Documentation & Knowledge Architecture

I treat documentation as part of the system it describes. At work I keep the network documentation as a versioned repository with structured sheets, a chronological timeline of interventions and a topology in JSON from which the network map is generated, checked against snapshots of the real infrastructure. I also introduced decision records, technical sheets tied to the code and a versioned project memory in a product team, which adopted them.

In personal projects I apply the same method: decision registers, step-by-step operation logs, source registers that say what was read and what was only catalogued, and a reusable template that keeps a project's state recoverable between sessions. I also write long technical texts in LaTeX, such as a mathematical treatise and a book toolchain. Much of this writing is done with AI assistants under my control over commits and decisions. I do not work as a professional technical writer.

## Tools and technologies

Markdown, LaTeX (LuaLaTeX, memoir, biblatex), MkDocs, Git, Architecture Decision Records, Mermaid, SVG, JSON, Python, PowerShell, LilyPond, TinyTeX, Obsidian, Claude Code.

## Where it shows

### At work

*Company projects are described without names of the company, its customers or suppliers.*

- [Assisted filling of security and privacy questionnaires and a company document base](https://alesop95.github.io/projects/en/company/security-questionnaire-compiler/) (08/2026 - ongoing): Part of the project turns the company's content into branded documents: Markdown to HTML, Word and PDF with a design system, with each statement traceable to its source document. Documentation rules and checks run at every closure. Sole developer.
- [Scenia®: multilingual SaaS portal for a translation service](https://alesop95.github.io/projects/en/company/translation-service-portal/) (10/2024 - ongoing): In a product team that is mostly a colleague's code, I introduced the documentation system with decision records, technical sheets and versioned memory, later adopted by the team, and a sheet linking the product to external regulatory obligations. Used in a product in production.
- [Corporate network design and documentation](https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/) (10/2024 - ongoing; documentation repository since 06/2026): A documentation repository with narrative and technical layers, a timeline of interventions and a network map generated from a JSON source of truth, plus scripts comparing the documented topology with infrastructure snapshots. I am the technical owner; AI assistants help write it.

### Personal projects

- [harmony-book](https://alesop95.github.io/projects/en/personal/harmony-book/) (06/2026 - ongoing): A publishing toolchain for a harmony book: LuaLaTeX with memoir, LilyPond music examples, biblatex bibliography, a reproducible TeX environment, and Python tools for the theory used. The manuscript is kept out of git. Sole author.
- [template-claude-developing](https://alesop95.github.io/projects/en/personal/template-claude-developing/) (06/2026 - ongoing): A portable system of project memory, technical sheets anchored to commits and decision records, with a skill that updates the sheets that drift from the code. Used on about thirty of my repositories. Sole maintainer, built with Claude Code and Codex.
- [diy-2way-monitors-home](https://alesop95.github.io/projects/en/personal/diy-2way-monitors-home/) (06/2026 - ongoing): The setup is documented step by step in an operations log with the outcome of each intervention, plus a register of decisions and an 18-page thesis with resolved citations. The documentation is far ahead of the physical work, which has not started.
- [e-scooter-diagnosys](https://alesop95.github.io/projects/en/personal/e-scooter-diagnosys/) (07/2025 - ongoing): A method and a dataset documented so that charts, tables and documents for the warranty case are regenerated from the data by one command with consistency checks. The repository publishes method and code; photos and personal data stay out. The case is open.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/en/personal/retrogame-mod-pok-dev/) (08/2026 - ongoing): A byte-level technical reference of save formats, a decision register and a source register that says what each source documents and how reliable it is, and distinguishes sources read from sources only catalogued. Sole author.
- [lettore-doc](https://alesop95.github.io/projects/en/personal/lettore-doc/) (05/2026 - ongoing): A pipeline that turns local technical documents into a private knowledge vault and into anonymised evidence blocks for the public competence pages, without publishing the documents. Output goes through a sanitisation gate and a human review. Sole developer.
- [my-wedding-day](https://alesop95.github.io/projects/en/personal/my-wedding-day/) (04/2026 - ongoing): A web app with a register of design decisions and technical documentation, and a public documentation-only repository planned once personal data is removed. Here documentation accompanies a software project; it is not the point of the project. Sole author.

### Earlier work

*From work documents that predate the project repositories; no public page to link.*

- (2022-2026) I kept a library of written operating procedures for the IT service: reimaging, backup restore, translation-memory export, year-end ERP changes and recurring user problems, each in a step-by-step format.
