# Documentazione tecnica e architettura della conoscenza

Considero la documentazione parte del sistema che descrive. In azienda tengo la documentazione della rete come repository versionato con schede strutturate, una timeline cronologica degli interventi e una topologia in JSON da cui si genera la mappa di rete, verificata contro snapshot dell'infrastruttura reale. In un team di prodotto ho introdotto anche registri delle decisioni, schede tecniche legate al codice e una memoria di progetto versionata, che il team ha adottato.

Nei progetti personali applico lo stesso metodo: registri delle decisioni, diari operativi passo per passo, registri delle fonti che dicono che cosa è stato letto e che cosa soltanto catalogato, e un template riusabile che mantiene recuperabile lo stato di un progetto fra una sessione e l'altra. Scrivo anche testi tecnici lunghi in LaTeX, come una trattazione matematica e la toolchain di un libro. Molta di questa scrittura avviene con assistenti di IA, con me che controllo commit e decisioni. Non lavoro come technical writer di professione.

## Strumenti e tecnologie

Markdown, LaTeX (LuaLaTeX, memoir, biblatex), MkDocs, Git, Architecture Decision Records, Mermaid, SVG, JSON, Python, PowerShell, LilyPond, TinyTeX, Obsidian, Claude Code.

## Dove si vede

### In azienda

*I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.*

- [Compilazione assistita dei questionari di sicurezza e privacy e base documentale aziendale](https://alesop95.github.io/projects/company/security-questionnaire-compiler/) (08/2026 - in corso): Una parte del progetto trasforma i contenuti dell'azienda in documenti con la grafica aziendale: da Markdown a HTML, Word e PDF con un design system, con ogni affermazione risalibile al documento di origine. Regole e controlli sulla documentazione girano a ogni chiusura. Unico sviluppatore.
- [Scenia®: portale SaaS multilingua per un servizio di traduzione](https://alesop95.github.io/projects/company/translation-service-portal/) (10/2024 - in corso): In un team di prodotto il cui codice è in gran parte di un collega, ho introdotto il sistema di documentazione con registri delle decisioni, schede tecniche e memoria versionata, poi adottato dal team, e una scheda degli obblighi normativi esterni. Prodotto in produzione.
- [Progettazione e documentazione della rete aziendale](https://alesop95.github.io/projects/company/network-infrastructure-documentation/) (10/2024 - in corso; repository di documentazione dal 06/2026): Un repository di documentazione con livelli narrativo e tecnico, una timeline degli interventi e una mappa di rete generata da una fonte di verità in JSON, più script che confrontano la topologia con gli snapshot. Sono il responsabile tecnico; assistenti di IA aiutano a scriverlo.

### Progetti personali

- [harmony-book](https://alesop95.github.io/projects/personal/harmony-book/) (06/2026 - in corso): Una toolchain di pubblicazione per un libro di armonia: LuaLaTeX con memoir, esempi musicali in LilyPond, bibliografia biblatex, un ambiente TeX riproducibile e strumenti Python per la teoria usata. Il manoscritto resta fuori da git. Autore unico.
- [template-claude-developing](https://alesop95.github.io/projects/personal/template-claude-developing/) (06/2026 - in corso): Un sistema portabile di memoria di progetto, schede tecniche ancorate ai commit e registri delle decisioni, con una skill che aggiorna le schede che si discostano dal codice. Usato su una trentina dei miei repository. Unico manutentore, costruito con Claude Code e Codex.
- [diy-2way-monitors-home](https://alesop95.github.io/projects/personal/diy-2way-monitors-home/) (06/2026 - in corso): L'ambiente è documentato passo per passo in un diario operativo con l'esito di ogni intervento, più un registro delle decisioni e una tesi di 18 pagine con citazioni risolte. La documentazione è molto avanti rispetto al lavoro fisico, che non è iniziato.
- [e-scooter-diagnosys](https://alesop95.github.io/projects/personal/e-scooter-diagnosys/) (07/2025 - in corso): Un metodo e un dataset documentati in modo che grafici, tabelle e documenti per il caso di garanzia si rigenerino dai dati con un comando e controlli di coerenza. Il repository pubblica metodo e codice; foto e dati personali restano fuori. Il caso è aperto.
- [retrogame-mod-pok-dev](https://alesop95.github.io/projects/personal/retrogame-mod-pok-dev/) (08/2026 - in corso): Una referenza tecnica byte per byte dei formati di salvataggio, un registro delle decisioni e un registro delle fonti che dice che cosa documenta ciascuna fonte e con quale affidabilità, distinguendo le fonti lette da quelle soltanto catalogate. Autore unico.
- [lettore-doc](https://alesop95.github.io/projects/personal/lettore-doc/) (05/2026 - in corso): Una pipeline che trasforma documenti tecnici locali in un vault di conoscenza privato e in blocchi di evidenza anonimizzati per le pagine pubbliche di competenza, senza pubblicare i documenti. L'uscita passa da un gate di sanitizzazione e da una revisione umana. Unico sviluppatore.
- [my-wedding-day](https://alesop95.github.io/projects/personal/my-wedding-day/) (04/2026 - in corso): Una web app con un registro delle decisioni di progetto e documentazione tecnica, e un repository pubblico con la sola documentazione previsto dopo aver tolto i dati personali. Qui la documentazione accompagna un progetto software, non ne è lo scopo. Autore unico.

### Esperienze precedenti

*Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.*

- (2022-2026) Ho tenuto una raccolta di procedure operative scritte per il servizio IT: reinstallazione dei PC, ripristino dei backup, esportazione delle memorie di traduzione, cambio anno del gestionale e problemi ricorrenti degli utenti, ciascuna passo per passo.
