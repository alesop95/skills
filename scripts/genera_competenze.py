"""Genera le pagine delle competenze dalla mappa progetti-competenze.

La fonte e' `data/competenze.json` del repository projects (ADR-023 di my-cv):
tassonomia, mappa pagina -> competenze e righe di prova per coppia. I testi di
apertura di ogni competenza stanno qui, in `contenuti/competenze/<id>.json`,
scritti dall'agente e approvati dal proprietario. Titoli e periodi dei progetti
si leggono dalle pagine del sito projects, cosi' una pagina rinominata si
aggiorna qui alla rigenerazione successiva.

Uso:
    python scripts/genera_competenze.py            # scrive docs/ e il blocco nav di mkdocs.yml
    python scripts/genera_competenze.py --check    # esce con 1 se qualcosa e' da rigenerare
                                                   # o se una pagina di projects non ha competenze

Il repository projects si cerca accanto a questo (../projects) o in
$PROJECTS_REPO.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
LINGUE = ("en", "it", "es")
BASE_PROGETTI = "https://alesop95.github.io/projects/"
SEZIONI = ("company", "personal", "academic")

ETICHETTE = {
    "strumenti": {"en": "Tools and technologies", "it": "Strumenti e tecnologie", "es": "Herramientas y tecnologías"},
    "progetti": {"en": "Where it shows", "it": "Dove si vede", "es": "Dónde se ve"},
    "company": {"en": "At work", "it": "In azienda", "es": "En la empresa"},
    "personal": {"en": "Personal projects", "it": "Progetti personali", "es": "Proyectos personales"},
    "academic": {"en": "Studies", "it": "Studi", "es": "Estudios"},
    "nota_aziendale": {
        "en": "Company projects are described without names of the company, its customers or suppliers.",
        "it": "I progetti aziendali sono descritti senza i nomi dell'azienda, dei clienti e dei fornitori.",
        "es": "Los proyectos de empresa se describen sin los nombres de la empresa, sus clientes ni sus proveedores.",
    },
    "spostata": {
        "en": "This page has been merged into",
        "it": "Questa pagina è confluita in",
        "es": "Esta página se ha integrado en",
    },
    "progetti_n": {"en": "projects", "it": "progetti", "es": "proyectos"},
    "esperienze": {"en": "Earlier work", "it": "Esperienze precedenti", "es": "Experiencia anterior"},
    "nota_esperienze": {
        "en": "From work documents that predate the project repositories; no public page to link.",
        "it": "Dai documenti di lavoro precedenti ai repository dei progetti; non c'è una pagina pubblica da collegare.",
        "es": "De documentos de trabajo anteriores a los repositorios de los proyectos; no hay una página pública que enlazar.",
    },
}

INTRO_HOME = {
    "en": "This site lists what I can do, competence by competence, and for each one the projects where it can be checked: company work, personal projects and studies. Every project link leads to its page on the [projects site](https://alesop95.github.io/projects/), where context, role, technologies and results are described. The pages are generated from the same map that links each project to the competences it demonstrates, so they change when the projects change.",
    "it": "Questo sito elenca che cosa so fare, competenza per competenza, e per ognuna i progetti in cui si può verificare: lavoro in azienda, progetti personali e studi. Ogni progetto porta alla sua pagina sul [sito dei progetti](https://alesop95.github.io/projects/), con contesto, ruolo, tecnologie e risultati. Le pagine si generano dalla stessa mappa che collega ogni progetto alle competenze che dimostra, quindi cambiano quando cambiano i progetti.",
    "es": "Este sitio recoge lo que sé hacer, competencia por competencia, y para cada una los proyectos en los que se puede comprobar: trabajo en la empresa, proyectos personales y estudios. Cada proyecto lleva a su página en el [sitio de proyectos](https://alesop95.github.io/projects/), con contexto, rol, tecnologías y resultados. Las páginas se generan a partir del mismo mapa que relaciona cada proyecto con las competencias que demuestra, por lo que cambian cuando cambian los proyectos.",
}
TITOLO_HOME = {"en": "Competences", "it": "Competenze", "es": "Competencias"}

# Pagine della tassonomia precedente che non esistono piu': restano come
# rimando, perche' i loro indirizzi possono essere stati condivisi.
RIMANDI = {
    "technical/software-engineering/adhoc-internal-development": "sw-auto",
    "technical/it-operations/advanced-helpdesk": "ops-sys",
    "technical/it-operations/software-license-management": "ops-m365",
    "technical/it-operations/time-attendance-management": "sw-erp",
    "technical/it-operations/it-administration-billing": "lead",
    "technical/it-operations/formatting-machines-os": "ops-sys",
    "technical/it-operations/windows-shell-registry-customization": "ops-sys",
    "technical/management/quality-certification": "sec-gov",
    "technical/management/entrepreneurship-technical-leading": "lead",
    "technical/management/it-service-design-ux": "sw-full",
    "technical/management/product-management": "plan",
    "technical/management/technical-hiring-evaluation": "lead",
    "technical/management/ux-ui-design": "sw-full",
    # Le soft skill sono confluite in Leadership il 2026-12-11.
    "soft/index": "lead",
}

INIZIO_NAV = "# >>> nav generato da scripts/genera_competenze.py, non modificare a mano\n"
FINE_NAV = "# <<< fine nav generato\n"
INIZIO_TR = "# >>> traduzioni nav generate\n"
FINE_TR = "# <<< fine traduzioni nav\n"


def repo_progetti() -> Path:
    p = Path(os.environ.get("PROJECTS_REPO", RADICE.parent / "projects"))
    if not (p / "data" / "competenze.json").exists():
        sys.exit(f"repository projects non trovato in {p} (imposta PROJECTS_REPO)")
    return p


def file_lingua(base: Path, lingua: str, default: str) -> Path:
    if lingua == default:
        return base.with_suffix(".md")
    cand = base.with_name(base.name + f".{lingua}.md")
    return cand if cand.exists() else base.with_suffix(".md")


def info_pagina(progetti: Path, chiave: str, lingua: str) -> tuple[str, str]:
    sez, slug = chiave.split("/", 1)
    f = file_lingua(progetti / "docs" / sez / slug, lingua, "it")
    testo = f.read_text(encoding="utf-8")
    m = re.search(r"^# (.+)$", testo, re.M)
    titolo = m.group(1).strip() if m else slug
    m = re.search(r"^(?:- )?\*\*(?:Periodo|Period|Período)\*\*:\s*(.+)$", testo, re.M)
    periodo = m.group(1).strip() if m else ""
    return titolo, periodo


def url_progetto(chiave: str, lingua: str) -> str:
    return BASE_PROGETTI + ("" if lingua == "it" else lingua + "/") + chiave + "/"


def url_competenza(lingua: str, percorso: str, da: str) -> str:
    """Link relativo fra pagine del sito skills, scritto come file .md."""
    rel = os.path.relpath(percorso + ".md", os.path.dirname(da) or ".")
    return rel.replace(os.sep, "/")


def pagine_competenza(dati: dict, progetti: Path, testi: dict) -> dict[str, str]:
    out: dict[str, str] = {}
    mappa: dict[str, list[str]] = dati["mappa"]
    prove: dict = dati.get("prove", {})
    for c in dati["competenze"]:
        cid, percorso = c["id"], c["percorso"]
        testo = testi.get(cid, {})
        pagine = [k for k, v in mappa.items() if cid in v]
        # ordine: sezione, poi posizione della competenza nella lista del progetto, poi titolo
        for lingua in LINGUE:
            righe = [f"# {c['titolo'][lingua]}", ""]
            intro = testo.get("intro", {}).get(lingua, "")
            if intro:
                righe += [intro.strip(), ""]
            if testo.get("strumenti"):
                righe += [f"## {ETICHETTE['strumenti'][lingua]}", "", ", ".join(testo["strumenti"]) + ".", ""]
            righe += [f"## {ETICHETTE['progetti'][lingua]}", ""]
            for sez in SEZIONI:
                voci = [k for k in pagine if k.startswith(sez + "/")]
                if not voci:
                    continue
                voci.sort(key=lambda k: (mappa[k].index(cid), info_pagina(progetti, k, lingua)[0].lower()))
                righe += [f"### {ETICHETTE[sez][lingua]}", ""]
                if sez == "company":
                    righe += [f"*{ETICHETTE['nota_aziendale'][lingua]}*", ""]
                for k in voci:
                    titolo, periodo = info_pagina(progetti, k, lingua)
                    riga = f"- [{titolo}]({url_progetto(k, lingua)})"
                    if periodo:
                        riga += f" ({periodo})"
                    prova = prove.get(k, {}).get(cid, {}).get(lingua, "")
                    if prova:
                        riga += f": {prova.strip()}"
                    righe.append(riga)
                righe.append("")
            esperienze = [e for e in dati.get("esperienze", []) if e["competenza"] == cid]
            if esperienze:
                righe += [f"### {ETICHETTE['esperienze'][lingua]}", "", f"*{ETICHETTE['nota_esperienze'][lingua]}*", ""]
                for e in sorted(esperienze, key=lambda e: str(e.get("periodo", "")), reverse=True):
                    periodo = f"({e['periodo']}) " if e.get("periodo") else ""
                    righe.append(f"- {periodo}{e['testo'][lingua].strip()}")
                righe.append("")
            nome = percorso + (".md" if lingua == "en" else f".{lingua}.md")
            out[nome] = "\n".join(righe).rstrip() + "\n"
    return out


def pagine_rimando(dati: dict) -> dict[str, str]:
    per_id = {c["id"]: c for c in dati["competenze"]}
    out = {}
    for vecchio, cid in RIMANDI.items():
        c = per_id[cid]
        for lingua in LINGUE:
            link = url_competenza(lingua, c["percorso"], vecchio)
            nome = vecchio + (".md" if lingua == "en" else f".{lingua}.md")
            out[nome] = (f"# {c['titolo'][lingua]}\n\n{ETICHETTE['spostata'][lingua]} [{c['titolo'][lingua]}]({link}).\n")
    return out


def pagine_home(dati: dict) -> dict[str, str]:
    mappa = dati["mappa"]
    out = {}
    for lingua in LINGUE:
        righe = [f"# {TITOLO_HOME[lingua]}", "", INTRO_HOME[lingua], ""]
        for area, nomi in dati["aree"].items():
            comp = [c for c in dati["competenze"] if c["area"] == area]
            if not comp:
                continue
            righe += [f"## {nomi[lingua]}", ""]
            for c in comp:
                n = sum(c["id"] in v for v in mappa.values())
                righe.append(f"- [{c['titolo'][lingua]}]({c['percorso']}.md): {n} {ETICHETTE['progetti_n'][lingua]}")
            righe.append("")
        nome = "index.md" if lingua == "en" else f"index.{lingua}.md"
        out[nome] = "\n".join(righe).rstrip() + "\n"
    return out


def blocco_nav(dati: dict) -> tuple[str, str]:
    nav = ["nav:", "  - Home: index.md"]
    for area, nomi in dati["aree"].items():
        comp = [c for c in dati["competenze"] if c["area"] == area]
        if not comp:
            continue
        nav.append(f"  - {nomi['en']}:")
        for c in comp:
            nav.append(f"    - {c['titolo']['en']}: {c['percorso']}.md")
    traduzioni = {}
    for lingua in ("it", "es"):
        voci = {"Home": {"it": "Home", "es": "Inicio"}[lingua]}
        for area, nomi in dati["aree"].items():
            voci[nomi["en"]] = nomi[lingua]
        for c in dati["competenze"]:
            voci[c["titolo"]["en"]] = c["titolo"][lingua]
        traduzioni[lingua] = voci
    return "\n".join(nav) + "\n", json.dumps(traduzioni, ensure_ascii=False)


def scrivi_nav(yml: str, dati: dict) -> str:
    nav, _ = blocco_nav(dati)
    i, j = yml.find(INIZIO_NAV), yml.find(FINE_NAV)
    if i < 0 or j < 0:
        sys.exit("mkdocs.yml: marcatori del nav generato assenti")
    yml = yml[: i + len(INIZIO_NAV)] + nav + yml[j:]
    # traduzioni del nav, dentro il blocco i18n
    i, j = yml.find(INIZIO_TR), yml.find(FINE_TR)
    if i < 0 or j < 0:
        sys.exit("mkdocs.yml: marcatori delle traduzioni del nav assenti")
    righe = ["      languages:",
             "        - locale: en", "          default: true", "          name: English", "          build: true"]
    _, tr = blocco_nav(dati)
    tr = json.loads(tr)
    for lingua, nome in (("it", "Italiano"), ("es", "Español")):
        righe += [f"        - locale: {lingua}", f"          name: {nome}", "          build: true",
                  "          nav_translations:"]
        for k, v in tr[lingua].items():
            righe.append(f"            {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}")
    return yml[: i + len(INIZIO_TR)] + "\n".join(righe) + "\n" + yml[j:]


def pagine_senza_competenze(progetti: Path, mappa: dict) -> list[str]:
    mancanti = []
    for sez in SEZIONI:
        for f in sorted((progetti / "docs" / sez).glob("*.md")):
            if f.name.startswith(("_", "index")) or re.search(r"\.(en|es)\.md$", f.name):
                continue
            k = f"{sez}/{f.stem}"
            if k not in mappa and not (sez == "academic" and k in IGNORATE):
                mancanti.append(k)
    return mancanti


IGNORATE = {"academic/eolo-tv-spot"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    progetti = repo_progetti()
    dati = json.loads((progetti / "data" / "competenze.json").read_text(encoding="utf-8"))
    vecchi_ignorati = set(dati.get("ignorate", []))
    testi = {}
    for f in sorted((RADICE / "contenuti" / "competenze").glob("*.json")):
        t = json.loads(f.read_text(encoding="utf-8"))
        testi[t["id"]] = t
    attese: dict[str, str] = {}
    attese.update(pagine_competenza(dati, progetti, testi))
    attese.update(pagine_rimando(dati))
    attese.update(pagine_home(dati))
    yml_path = RADICE / "mkdocs.yml"
    yml_atteso = scrivi_nav(yml_path.read_text(encoding="utf-8"), dati)

    diversi = [n for n, t in attese.items()
               if not (RADICE / "docs" / n).exists() or (RADICE / "docs" / n).read_text(encoding="utf-8") != t]
    if yml_path.read_text(encoding="utf-8") != yml_atteso:
        diversi.append("mkdocs.yml")
    mancanti = [k for k in pagine_senza_competenze(progetti, dati["mappa"]) if k not in vecchi_ignorati]
    senza_testo = [c["id"] for c in dati["competenze"] if c["id"] not in testi]

    if a.check:
        ok = True
        if diversi:
            ok = False
            print(f"competenze: {len(diversi)} file da rigenerare con python scripts/genera_competenze.py")
        if mancanti:
            ok = False
            print("competenze: pagine di projects senza competenze nella mappa: " + ", ".join(mancanti))
        if senza_testo:
            print("competenze: senza testo di apertura: " + ", ".join(senza_testo))
        if ok:
            print("competenze: allineate")
        return 0 if ok else 1

    for n, t in attese.items():
        p = RADICE / "docs" / n
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(t.encode("utf-8"))
    yml_path.write_bytes(yml_atteso.encode("utf-8"))
    print(f"scritti {len(attese)} file e il nav di mkdocs.yml ({len(diversi)} cambiati)")
    if mancanti:
        print("attenzione, pagine di projects senza competenze: " + ", ".join(mancanti))
    if senza_testo:
        print("senza testo di apertura: " + ", ".join(senza_testo))
    return 0


if __name__ == "__main__":
    sys.exit(main())
