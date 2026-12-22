"""Kopiert die Texte aus docs/ unverändert in die App (pentatonik/index.html).

Die App bleibt eine einzelne Datei ohne Nachladen. Die Texte stehen deshalb als Blöcke
<script type="text/markdown" …> in index.html und werden beim Start ausgelesen:

    docs/akkordtypen.md -> Block mdAkkordtypen („Akkord erklärt“, „Akkordlehre“, Funktionen)
    docs/skalen.md      -> Block mdSkalen      („Skala erklärt“)
    docs/griffe-gaengig.md -> Block mdGriffe   (gängige Griffe mit Fingersatz, Einstieg „Akkord“); vorher prüft
                           griffe_pruefen.py die Tabelle (Töne, Finger). Meldungen werden ausgegeben, nichts wird
                           still korrigiert; eingebettet wird trotzdem, der Exitcode ist dann 1
    docs/wissen/*.md    -> je Artikel ein Block class="mdWissen" (Einstieg „Nachschlagen“), zwischen
                           <!-- mdWissen-Anfang --> und <!-- mdWissen-Ende -->, in der Reihenfolge der
                           Tabelle „Inhalt“ in docs/wissen/README.md (dort fehlende Artikel dahinter,
                           nach Dateinamen; README.md selbst nicht). Vorher prüft das Werkzeug die Artikel auf
                           interne Verweise (Regel „Artikel sind für Leser der App geschrieben“ in
                           docs/wissen/README.md, Befund 4): „docs/“, „.py“, „STAND“, „Chat“ und Namen von
                           .md-Dateien, die keine eingebetteten Artikel sind. Treffer werden mit Datei und Zeile
                           gemeldet, eingebettet wird trotzdem, der Exitcode ist dann 1. Ebenso Codeblöcke
                           (Befund 1 zu PR #22): ``` nur als eigene Zeile, jeder Block geschlossen – sonst bliebe
                           ``` in der App stehen

Nach jeder Änderung an einer dieser Dateien (Korrekturen und neue Artikel kommen über den Chat):

    python werkzeuge/akkordtypen_einbauen.py           # Blöcke erneuern
    python werkzeuge/akkordtypen_einbauen.py --pruefen # nur prüfen, ob die Blöcke aktuell sind (Exitcode 1, wenn nicht)

Aufruf aus dem Repo-Wurzelordner oder von überall (Pfade relativ zu diesem Skript).
"""
import pathlib
import re
import sys

sys.dont_write_bytecode = True   # kein __pycache__ neben den Skripten
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import griffe_pruefen  # noqa: E402

WURZEL = pathlib.Path(__file__).resolve().parent.parent
APP = WURZEL / "pentatonik" / "index.html"
BLOECKE = [
    (WURZEL / "docs" / "akkordtypen.md", "mdAkkordtypen"),
    (WURZEL / "docs" / "skalen.md", "mdSkalen"),
    (WURZEL / "docs" / "griffe-gaengig.md", "mdGriffe"),
]
WISSEN = WURZEL / "docs" / "wissen"
WISSEN_ANFANG = "<!-- mdWissen-Anfang -->"
WISSEN_ENDE = "<!-- mdWissen-Ende -->"
ENDE = "</script>"


def lies(quelle: pathlib.Path) -> str:
    md = quelle.read_text(encoding="utf-8").replace("\r\n", "\n").strip("\n")
    if "</script" in md.lower():
        raise ValueError(f"{quelle.relative_to(WURZEL)} enthält „</script“ und kann so nicht eingebettet werden.")
    return md


def einsetzen(html: str, quelle: pathlib.Path, block_id: str) -> str:
    md = lies(quelle)
    anfang = f'<script type="text/markdown" id="{block_id}">'
    if anfang not in html:
        raise ValueError(f"Block {block_id} fehlt in index.html.")
    a = html.index(anfang) + len(anfang)
    b = html.index(ENDE, a)
    return html[:a] + "\n" + md + "\n" + html[b:]


def wissen_artikel() -> list:
    """Artikel in der Reihenfolge der Tabelle „Inhalt“ in docs/wissen/README.md, übrige dahinter."""
    vorhanden = sorted(p.name for p in WISSEN.glob("*.md") if p.name.lower() != "readme.md")
    reihe = []
    inhalt = (WISSEN / "README.md").read_text(encoding="utf-8") if (WISSEN / "README.md").exists() else ""
    m = re.search(r"^## Inhalt\s*$(.*?)(?=^## |\Z)", inhalt, re.M | re.S)
    if m:
        for datei in re.findall(r"\]\(([^)#\s]+\.md)\)", m.group(1)):
            if datei in vorhanden and datei not in reihe:
                reihe.append(datei)
    return reihe + [d for d in vorhanden if d not in reihe]


# Interne Verweise in Artikeln (Befund 4, 22.12.2026): Leser der App können mit Dateien des Repos nichts anfangen.
# Adressen (http…) werden vorher entfernt, damit z. B. docs.python.org in einer Quelle nicht anschlägt.
INTERN = [
    (re.compile(r"docs/"), "Verweis auf eine interne Datei (docs/…)"),
    (re.compile(r"\.py\b"), "Verweis auf ein Werkzeug (.py)"),
    (re.compile(r"STAND"), "Verweis auf STAND.md"),
    (re.compile(r"\bChat\b", re.I), "„Chat“ (Kopfzeile und Belege ohne „Chat“)"),
]
ADRESSE = re.compile(r"https?://[^\s)>\]]+")
MD_DATEI = re.compile(r"[\w.-]+\.md\b")


def artikel_pruefen() -> list:
    """Meldungen „datei:zeile: Grund: Ausschnitt“ für interne Verweise und Codeblöcke in den Artikeln; leer, wenn
    alles passt. Codeblöcke: Die App zeigt nur Blöcke zwischen zwei Zeilen, die mit ``` beginnen; ``` mitten in
    einer Zeile oder ein nicht geschlossener Block bliebe als ``` im Ergebnis stehen."""
    artikel = set(wissen_artikel())
    meldungen = []
    for d in wissen_artikel():
        offen = None                                     # Zeile, in der ein Codeblock begonnen hat
        for nr, zeile in enumerate(lies(WISSEN / d).split("\n"), 1):
            if zeile.strip().startswith("```"):
                if offen is None:
                    offen = nr
                elif zeile.strip() == "```":
                    offen = None
                else:
                    meldungen.append(f"wissen/{d}:{nr}: Codeblock: schließendes ``` mit Text dahinter: {zeile.strip()[:100]}")
                continue
            if offen is not None:
                continue                                 # Inhalt eines Codeblocks (Tabulatur) nicht prüfen
            if "```" in zeile:
                meldungen.append(f"wissen/{d}:{nr}: Codeblock: ``` mitten in der Zeile (nur als eigene Zeile erlaubt): {zeile.strip()[:100]}")
            ohne = ADRESSE.sub("", zeile)
            gruende = [grund for muster, grund in INTERN if muster.search(ohne)]
            fremd = sorted({m.split("/")[-1] for m in MD_DATEI.findall(ohne)} - artikel)
            if fremd:
                gruende.append("Datei, die kein Artikel der App ist (" + ", ".join(fremd) + ")")
            for grund in gruende:
                meldungen.append(f"wissen/{d}:{nr}: {grund}: {zeile.strip()[:100]}")
        if offen is not None:
            meldungen.append(f"wissen/{d}:{offen}: Codeblock: ``` ohne schließendes ```")
    return meldungen


def wissen_einsetzen(html: str) -> str:
    if WISSEN_ANFANG not in html or WISSEN_ENDE not in html:
        raise ValueError("Marken <!-- mdWissen-Anfang --> / <!-- mdWissen-Ende --> fehlen in index.html.")
    bloecke = "".join(f'<script type="text/markdown" class="mdWissen" data-datei="{d}">\n{lies(WISSEN / d)}\n</script>\n'
                      for d in wissen_artikel())
    a = html.index(WISSEN_ANFANG) + len(WISSEN_ANFANG)
    b = html.index(WISSEN_ENDE, a)
    return html[:a] + "\n" + bloecke + html[b:]


def main() -> int:
    # gängige Griffe zuerst prüfen (Meldung statt stillem Übergehen)
    griffe_fehler = griffe_pruefen.main() != 0
    # Artikel auf interne Verweise prüfen (Meldung statt stillem Übergehen; eingebettet wird trotzdem)
    intern = artikel_pruefen()
    for m in intern:
        print("Meldung:", m)
    print(f"docs/wissen: {len(wissen_artikel())} Artikel geprüft, {len(intern)} interne Verweise bzw. offene Codeblöcke")
    roh = APP.read_bytes().decode("utf-8")
    crlf = "\r\n" in roh
    html = roh.replace("\r\n", "\n")
    neu = html
    try:
        for quelle, block_id in BLOECKE:
            neu = einsetzen(neu, quelle, block_id)
        neu = wissen_einsetzen(neu)
    except ValueError as fehler:
        print("Fehler:", fehler)
        return 2
    if "--pruefen" in sys.argv:
        if neu == html:
            print("aktuell: Blöcke in index.html entsprechen docs/akkordtypen.md, docs/skalen.md, "
                  "docs/griffe-gaengig.md und docs/wissen/")
            return 1 if griffe_fehler or intern else 0
        print("veraltet: python werkzeuge/akkordtypen_einbauen.py ausführen")
        return 1
    if crlf:
        neu = neu.replace("\n", "\r\n")
    APP.write_bytes(neu.encode("utf-8"))   # UTF-8 ohne BOM
    namen = [q.name for q, _ in BLOECKE] + ["wissen/" + d for d in wissen_artikel()]
    print("eingebaut:", ", ".join(namen), "->", APP.relative_to(WURZEL))
    if griffe_fehler:
        print("Achtung: docs/griffe-gaengig.md hat Meldungen (siehe oben); eingebettet wie in der Datei")
    if intern:
        print("Achtung: Artikel mit internen Verweisen (siehe oben); eingebettet wie in der Datei")
    return 1 if griffe_fehler or intern else 0


if __name__ == "__main__":
    sys.exit(main())
