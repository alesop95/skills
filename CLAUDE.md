# skills-repo - Claude Code instructions

Sei nella cartella **pubblica** `skills-repo` (GitHub: alesop95/skills). Tutto ciò che scrivi qui finisce online su `alesop95.github.io/skills/`.

Dal 2026-12-10 le pagine si generano dalla mappa progetti-competenze (ADR-023 di my-cv): la tassonomia, la mappa pagina -> competenze e le righe di prova per coppia stanno in `data/competenze.json` del repository projects, accanto a questo (variabile `PROJECTS_REPO`, predefinito `../projects`), i testi di apertura di ogni competenza in `contenuti/competenze/<id>.json` qui. lettore-doc non alimenta più le pagine pubbliche.

---

## Regola fondamentale

**Non scrivere mai dati sensibili** (nomi di aziende, clienti, fornitori, persone, codici progetto interni, indirizzi, importi, credenziali). I progetti aziendali entrano solo con l'etichetta anonima della loro pagina sul sito projects. Ogni testo nuovo si scrive o si rilegge a mano, mai estratto in automatico da documenti.

---

## Come si aggiorna

```powershell
python scripts/genera_competenze.py           # rigenera pagine, home, nav e traduzioni del nav
python scripts/genera_competenze.py --check   # esce con 1 se qualcosa è da rigenerare o se una pagina di projects non ha competenze
```

I file sotto `docs/technical/` e `docs/index*.md` e il blocco fra marcatori di `mkdocs.yml` sono generati: si modifica la fonte e si rigenera. Ogni competenza ha tre file, inglese senza suffisso (lingua di default, URL già citati nel CV) e `.it.md`, `.es.md`. Le quattordici pagine della tassonomia precedente che non esistono più restano come rimando alla competenza in cui sono confluite (`RIMANDI` nel generatore), perché i loro indirizzi possono essere stati condivisi. Il controllo `--check` gira all'apertura di ogni sessione di my-cv.

Per aggiungere un progetto: in `projects/data/competenze.json` si aggiunge la pagina alla `mappa` con le competenze che dimostra e una riga di prova per competenza in tre lingue sotto `prove`, poi si rigenera qui. Per aggiungere una competenza: si aggiunge a `competenze` con un percorso stabile, si scrive `contenuti/competenze/<id>.json` e si rigenera.

Dal 2026-12-11 le soft skill sono confluite nella competenza di leadership (`contenuti/competenze/lead.json`) e `soft/` è un rimando generato; il grafo `graphify-out/` della tassonomia vecchia è stato tolto, e un grafo nuovo, se servirà, si genera dalla mappa delle competenze insieme alle pagine, così da restare sempre allineato.

---

## Deploy

Ogni `git push` su `main` trigga GitHub Actions che esegue `mkdocs build --strict` e pubblica su Pages. Le pagine generate si committano, perché la CI non vede il repository projects.

---

## SSH e identità corretta

Questo repo è personale, non aziendale. Usare l'alias SSH personale:

```powershell
git remote -v   # verifica che punti a git@github-personal:alesop95/skills.git
```

Se il remote è sbagliato:
```powershell
git remote set-url origin git@github-personal:alesop95/skills.git
```

---

## URL stabili del sito

| Percorso file | URL pubblico |
|---------------|-------------|
| `docs/index.md` | `alesop95.github.io/skills/` |
| `docs/technical/infrastructure/networking-engineering-security.md` | `alesop95.github.io/skills/technical/infrastructure/networking-engineering-security/` |
| `docs/soft/index.md` | `alesop95.github.io/skills/soft/` (rimando alla leadership) |

Nota: MkDocs Material con `use_directory_urls: true` (default) produce URL senza `.html`. Non cambiare mai il nome/percorso di un file già linkato nel CV **senza poi aggiornare anche il link lato CV**: la migrazione del 2026-07-14 (Capability tecniche spostate sotto `technical/`) e' stata fatta APPOSTA con l'ok esplicito dell'utente e con l'aggiornamento contestuale di tutti i link in `main.tex` - non e' un'eccezione alla regola, e' la procedura da seguire se in futuro serve spostare di nuovo qualcosa.

---

## Path locale e variabile d'ambiente

Il repo vive in locale a `E:\skills`. La variabile d'ambiente `LETTERDOC_SKILLS_REPO` deve puntare a questo path. Valore attuale: `E:\skills`.

Per verificare o aggiornare:

```powershell
[System.Environment]::GetEnvironmentVariable("LETTERDOC_SKILLS_REPO", "User")
# atteso: E:\skills

# Se necessario aggiornare:
[System.Environment]::SetEnvironmentVariable("LETTERDOC_SKILLS_REPO", "E:\skills", "User")
```
