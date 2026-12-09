"""Kopiert die Texte aus docs/ unverändert in die App (pentatonik/index.html).

Die App bleibt eine einzelne Datei ohne Nachladen. Die Texte stehen deshalb als Blöcke
<script type="text/markdown" id="…"> in index.html und werden beim Start ausgelesen:

    docs/akkordtypen.md -> Block mdAkkordtypen („Akkord erklärt“, „Akkordlehre“, Funktionen)
    docs/skalen.md      -> Block mdSkalen      („Skala erklärt“)

Nach jeder Änderung an einer dieser Dateien (Korrekturen kommen über den Chat):

    python werkzeuge/akkordtypen_einbauen.py           # Blöcke erneuern
    python werkzeuge/akkordtypen_einbauen.py --pruefen # nur prüfen, ob die Blöcke aktuell sind (Exitcode 1, wenn nicht)

Aufruf aus dem Repo-Wurzelordner oder von überall (Pfade relativ zu diesem Skript).
"""
import pathlib
import sys

WURZEL = pathlib.Path(__file__).resolve().parent.parent
APP = WURZEL / "pentatonik" / "index.html"
BLOECKE = [
    (WURZEL / "docs" / "akkordtypen.md", "mdAkkordtypen"),
    (WURZEL / "docs" / "skalen.md", "mdSkalen"),
]
ENDE = "</script>"


def einsetzen(html: str, quelle: pathlib.Path, block_id: str) -> str:
    md = quelle.read_text(encoding="utf-8").replace("\r\n", "\n").strip("\n")
    if "</script" in md.lower():
        raise ValueError(f"docs/{quelle.name} enthält „</script“ und kann so nicht eingebettet werden.")
    anfang = f'<script type="text/markdown" id="{block_id}">'
    if anfang not in html:
        raise ValueError(f"Block {block_id} fehlt in index.html.")
    a = html.index(anfang) + len(anfang)
    b = html.index(ENDE, a)
    return html[:a] + "\n" + md + "\n" + html[b:]


def main() -> int:
    roh = APP.read_bytes().decode("utf-8")
    crlf = "\r\n" in roh
    html = roh.replace("\r\n", "\n")
    neu = html
    try:
        for quelle, block_id in BLOECKE:
            neu = einsetzen(neu, quelle, block_id)
    except ValueError as fehler:
        print("Fehler:", fehler)
        return 2
    if "--pruefen" in sys.argv:
        if neu == html:
            print("aktuell: Blöcke in index.html entsprechen docs/akkordtypen.md und docs/skalen.md")
            return 0
        print("veraltet: python werkzeuge/akkordtypen_einbauen.py ausführen")
        return 1
    if crlf:
        neu = neu.replace("\n", "\r\n")
    APP.write_bytes(neu.encode("utf-8"))   # UTF-8 ohne BOM
    print("eingebaut:", ", ".join(q.name for q, _ in BLOECKE), "->", APP.relative_to(WURZEL))
    return 0


if __name__ == "__main__":
    sys.exit(main())
