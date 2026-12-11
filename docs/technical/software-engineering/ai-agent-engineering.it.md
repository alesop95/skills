# Ingegneria e governo degli agenti di IA

Progetto l'ambiente di lavoro degli agenti di codifica (Claude Code e Codex): come un progetto tiene la propria memoria su disco e non nella chat, quali regole un agente segue sempre, che cosa può e non può fare, e come lo stesso sistema si comporta sui due client. Lo faccio da autore unico, su una trentina di miei repository, da più di sei mesi.

La prova principale è il mio template di progetto: memoria versionata, regole sempre attive con un budget di dimensione misurato, skill di sistema, controlli meccanici per le regole che altrimenti verrebbero violate in silenzio, e commit che restano manuali. Ho anche costruito un sistema di tutoraggio su subagent di Claude Code, oggi fermo. È pratica personale, non agenti messi in esercizio per clienti.

## Strumenti e tecnologie

Claude Code, Codex, Model Context Protocol (MCP), Python, PowerShell, Markdown, Git, git-filter-repo, SSH, GitHub CLI, Anki.

## Dove si vede

### Progetti personali

- [spanish-learning](https://alesop95.github.io/projects/personal/spanish-learning/) (07/2026, fermo): Un sistema di tutoraggio di spagnolo su Claude Code con tre subagent (tutor, retriever, examiner), comandi slash e una knowledge base locale. Una lezione è stata erogata; il collegamento live ad Anki non è attivo. Il progetto è fermo.
- [template-claude-developing](https://alesop95.github.io/projects/personal/template-claude-developing/) (06/2026 - in corso): Un sistema portabile scritto da solo: memoria e decisioni versionate nel repository, regole sempre attive con budget di dimensione misurato, 21 skill, hook, matrice di parità fra Claude Code e Codex, commit manuali. Lo usano una trentina di repository. 365 commit da giugno 2026.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2026) Ho studiato come trasformare l'assistente RAG aziendale in client del Model Context Protocol, confrontando modelli locali sull'affidabilità del tool calling. È un documento di studio, nessuna modifica applicata al sistema.
