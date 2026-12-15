"""Prüft docs/griffe-gaengig.md (gängige Griffe mit Fingersatz, Einstieg „Akkord“, Umbau Stufe 2).

Wird von akkordtypen_einbauen.py vor dem Einbetten aufgerufen; einzeln:

    python werkzeuge/griffe_pruefen.py

Geprüft wird je Zeile (Griff und leichte Form), Standardstimmung E A D G H e:
- jeder Griff ergibt genau die Töne seines Akkords (fehlende und fremde Töne werden gemeldet; eine
  weggelassene reine Quinte ist erlaubt wie bei den Griffen der App und erscheint als Hinweis)
- Finger und Griff passen zusammen: „x“ ↔ „x“, „0“ ↔ Leersaite, 1–4 ↔ gegriffener Bund
- ein Finger liegt nur in einem Bund; liegt er auf mehreren Saiten (Barré), klingt darunter keine Leersaite
- andere Fingersätze im Hinweis passen ebenso zum Griff
- Spalte „Liste“ nur leer oder ★

Gefundene Fehler werden gemeldet, nichts wird still korrigiert (Auftrag des Chats, 15.12.2026).
"""
import pathlib
import re
import sys

WURZEL = pathlib.Path(__file__).resolve().parent.parent
QUELLE = WURZEL / "docs" / "griffe-gaengig.md"

OFFEN = [4, 9, 2, 7, 11, 4]          # E A D G H e (Tonhöhenklassen, C = 0)
GRUND = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "H": 11}
# Akkordtypen, die in der Tabelle vorkommen (Intervalle über dem Grundton)
TYPEN = {
    "": {0, 4, 7}, "m": {0, 3, 7}, "7": {0, 4, 7, 10}, "m7": {0, 3, 7, 10}, "maj7": {0, 4, 7, 11},
    "sus4": {0, 5, 7}, "sus2": {0, 2, 7}, "add9": {0, 2, 4, 7},
}
TONNAME = ["C", "Cis", "D", "Es", "E", "F", "Fis", "G", "Gis", "A", "B", "H"]


def akkord_toene(name: str):
    """Deutscher Akkordname (H, B = B♭, Fis, Es …) → (Grundton, Tonmenge) oder None."""
    if not name or name[0] not in "ABCDEFGH":
        return None
    buchstabe, rest = name[0], name[1:]
    # Vorzeichen: „is“ (+1), „es“ bzw. nach E und A „s“ (−1); passt der Rest dann nicht, ohne Vorzeichen (Esus4)
    for vz, schritt in (("is", 1), ("es", -1), ("s", -1), ("", 0)):
        if not rest.startswith(vz) or (vz == "s" and buchstabe not in "EA"):
            continue
        typ = rest[len(vz):]
        if typ not in TYPEN:
            continue
        if buchstabe == "B":
            if vz:
                return None
            grund = 10
        else:
            grund = (GRUND[buchstabe] + schritt) % 12
        return grund, {(grund + i) % 12 for i in TYPEN[typ]}
    return None


def zeilen(text: str):
    """Tabellenzeilen unter den Überschriften „## …“ (ohne Kopf und Trennzeile)."""
    for nr, zeile in enumerate(text.splitlines(), 1):
        if not zeile.startswith("|") or zeile.startswith("|---") or zeile.startswith("| Akkord |"):
            continue
        zellen = [z.strip() for z in zeile.strip().strip("|").split("|")]
        if len(zellen) != 6:
            yield nr, None, f"{len(zellen)} Spalten statt 6"
            continue
        yield nr, zellen, None


def lies_griff(text: str):
    teile = text.split()
    if len(teile) != 6:
        return None
    return [None if t == "x" else int(t) if t.isdigit() else "?" for t in teile]


def pruefe_griff(grund, toene, griff_text, finger_text, wo):
    """Liefert (Fehler, Hinweise)."""
    fehler = []
    griff, finger = lies_griff(griff_text), lies_griff(finger_text)
    if griff is None or "?" in griff:
        return [f"{wo}: Griff „{griff_text}“ ist keine Folge von 6 Werten (Zahl oder x)"], []
    if finger is None or "?" in finger:
        return [f"{wo}: Finger „{finger_text}“ ist keine Folge von 6 Werten (0–4 oder x)"], []
    klang = {(OFFEN[s] + f) % 12 for s, f in enumerate(griff) if f is not None}
    fehlt, fremd = toene - klang, klang - toene
    hinweise = []
    if fehlt == {(grund + 7) % 12} and grund is not None:   # reine Quinte weggelassen: erlaubt wie in der App
        hinweise.append(f"{wo}: Griff {griff_text} ohne Quinte ({TONNAME[(grund + 7) % 12]}), erlaubt")
        fehlt = set()
    if fehlt:
        fehler.append(f"{wo}: Griff {griff_text} – es fehlt {', '.join(TONNAME[p] for p in sorted(fehlt))}")
    if fremd:
        fehler.append(f"{wo}: Griff {griff_text} – fremder Ton {', '.join(TONNAME[p] for p in sorted(fremd))}")
    bund_je_finger = {}
    for s, (g, f) in enumerate(zip(griff, finger)):
        saite = "EADGHe"[s] + "-Saite"
        if (g is None) != (f is None) or (g == 0) != (f == 0) or (f is not None and not 0 <= f <= 4):
            fehler.append(f"{wo}: {saite}: Griff {'x' if g is None else g}, Finger {'x' if f is None else f} passen nicht zusammen")
            continue
        if f:
            bund_je_finger.setdefault(f, []).append((s, g))
    for f, stellen in bund_je_finger.items():
        if len({g for _, g in stellen}) > 1:
            fehler.append(f"{wo}: Finger {f} liegt in verschiedenen Bünden ({', '.join(str(g) for _, g in stellen)})")
            continue
        if len(stellen) > 1:   # Barré: zwischen der ersten und letzten Saite keine Leersaite, nichts tiefer
            a, b, bund = stellen[0][0], stellen[-1][0], stellen[0][1]
            for s in range(a + 1, b):
                if griff[s] is not None and griff[s] < bund:
                    fehler.append(f"{wo}: unter dem Barré von Finger {f} (Bund {bund}) liegt auf der "
                                  f"{'EADGHe'[s]}-Saite Bund {griff[s]}")
    return fehler, hinweise


def pruefe(text: str):
    """Liefert (Einträge, Meldungen = Fehler, Hinweise = erlaubte Besonderheiten)."""
    eintraege, meldungen, hinweise = [], [], []
    for nr, zellen, problem in zeilen(text):
        wo = f"griffe-gaengig.md:{nr}"
        if problem:
            meldungen.append(f"{wo}: {problem}")
            continue
        akkord, griff, finger, leichter, liste, hinweis = zellen
        name = akkord.split("(")[0].strip()
        wo = f"{wo} ({name})"
        t = akkord_toene(name)
        if not t:
            meldungen.append(f"{wo}: Akkordname „{name}“ nicht lesbar")
            continue
        f, h = pruefe_griff(t[0], t[1], griff, finger, wo)
        meldungen += f; hinweise += h
        if leichter:
            teile = [x.strip() for x in leichter.split("·")]
            if len(teile) != 2:
                meldungen.append(f"{wo}: leichte Form „{leichter}“ nicht im Format „Griff · Finger“")
            else:
                f, h = pruefe_griff(t[0], t[1], teile[0], teile[1], wo + ", leichte Form")
                meldungen += f; hinweise += h
        # andere Fingersätze im Hinweis: derselbe Griff, andere Finger (je sechs Zahlen, Erläuterung in Klammern)
        m = re.search(r"Andere Fingersätze:\s*(.*)$", hinweis)
        if m:
            for nr_v, teil in enumerate(re.split(r",\s*(?=[x0-4](?:\s+[x0-4]){5})", m.group(1)), 1):
                v = re.match(r"^((?:[x0-4]\s+){5}[x0-4])\s*(?:\((.*)\))?\s*$", teil.strip())
                if not v:
                    meldungen.append(f"{wo}: anderer Fingersatz „{teil.strip()}“ nicht lesbar (sechs Werte 0–4 bzw. x, "
                                     f"Erläuterung in Klammern)")
                    continue
                f, h = pruefe_griff(t[0], t[1], griff, v.group(1), f"{wo}, anderer Fingersatz {nr_v}")
                meldungen += f; hinweise += [x for x in h if "ohne Quinte" not in x]
        if liste not in ("", "★"):
            meldungen.append(f"{wo}: Spalte „Liste“ enthält „{liste}“ (erlaubt: leer oder ★)")
        eintraege.append(name)
    if len(set(eintraege)) != len(eintraege):
        doppelt = sorted({n for n in eintraege if eintraege.count(n) > 1})
        meldungen.append(f"griffe-gaengig.md: Akkord mehrfach: {', '.join(doppelt)}")
    return eintraege, meldungen, hinweise


def main() -> int:
    text = QUELLE.read_text(encoding="utf-8")
    eintraege, meldungen, hinweise = pruefe(text)
    for h in hinweise:
        print("Hinweis:", h)
    for m in meldungen:
        print("Meldung:", m)
    stern = sum(1 for z in zeilen(text) if z[1] and z[1][4] == "★")
    print(f"griffe-gaengig.md: {len(eintraege)} Akkorde geprüft, {stern} in der Liste ★, {len(meldungen)} Meldungen")
    return 1 if meldungen else 0


if __name__ == "__main__":
    sys.exit(main())
