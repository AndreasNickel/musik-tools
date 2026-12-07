"""Kopiert docs/akkordtypen.md unverändert in die App (pentatonik/index.html).

Die App bleibt eine einzelne Datei ohne Nachladen. Die Texte für „Akkord erklärt“ und „Akkordlehre“
stehen deshalb als Block <script type="text/markdown" id="mdAkkordtypen"> in index.html und werden
beim Start ausgelesen. Nach jeder Änderung an docs/akkordtypen.md (Korrekturen kommen über den Chat):

    python werkzeuge/akkordtypen_einbauen.py           # Block erneuern
    python werkzeuge/akkordtypen_einbauen.py --pruefen # nur prüfen, ob der Block aktuell ist (Exitcode 1, wenn nicht)

Aufruf aus dem Repo-Wurzelordner oder von überall (Pfade relativ zu diesem Skript).
"""
import pathlib
import sys

WURZEL = pathlib.Path(__file__).resolve().parent.parent
QUELLE = WURZEL / "docs" / "akkordtypen.md"
APP = WURZEL / "pentatonik" / "index.html"
ANFANG = '<script type="text/markdown" id="mdAkkordtypen">'
ENDE = "</script>"


def main() -> int:
    md = QUELLE.read_text(encoding="utf-8").replace("\r\n", "\n").strip("\n")
    if "</script" in md.lower():
        print("Fehler: docs/akkordtypen.md enthält „</script“ und kann so nicht eingebettet werden.")
        return 2
    roh = APP.read_bytes().decode("utf-8")
    crlf = "\r\n" in roh
    html = roh.replace("\r\n", "\n")
    a = html.index(ANFANG) + len(ANFANG)
    b = html.index(ENDE, a)
    neu = html[:a] + "\n" + md + "\n" + html[b:]
    if "--pruefen" in sys.argv:
        if neu == html:
            print("aktuell: Block in index.html entspricht docs/akkordtypen.md")
            return 0
        print("veraltet: python werkzeuge/akkordtypen_einbauen.py ausführen")
        return 1
    if crlf:
        neu = neu.replace("\n", "\r\n")
    APP.write_bytes(neu.encode("utf-8"))   # UTF-8 ohne BOM
    print("eingebaut:", QUELLE.name, "->", APP.relative_to(WURZEL))
    return 0


if __name__ == "__main__":
    sys.exit(main())
