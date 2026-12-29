"""Holt die Klangsätze (Samples) für die App und beschreibt sie als Daten (Umbau Stufe 5, Teilstufe 5a).

Quelle: tonejs-instruments von Nicholaus P. Brosowsky, https://github.com/nbrosowsky/tonejs-instruments,
fest auf einen Commit (QUELLE_COMMIT), damit jeder Lauf dieselben Dateien liefert. Samples dort unter
CC-BY 3.0 (README des Repos, Abschnitt „LICENSE“); Herkunft laut sample-source-info.txt: Akustikgitarre
University of Iowa (Musical Instrument Samples, frei ohne Einschränkung), E-Gitarre Karoryfer, Klavier VSO2
(Versilian Studios), E-Bass Karoryfer. Lizenzen und Namensnennung: README.md, Abschnitt „Klänge und Urheber“.

„Sparsam“ (Entscheidung Chat und Andreas, 17.12.2026): ein Ton je kleiner Terz, eine Lautstärkestufe,
komprimiert. Die MP3-Dateien der Quelle bleiben unverändert (iPad-Safari und Edge spielen MP3); die App
schneidet die Stille am Anfang beim Laden ab und gleicht die Lautstärke an. Andere Töne spielt die App vom
nächstgelegenen Sample, höher oder tiefer abgespielt (höchstens 1,5 Halbtöne innerhalb des Bereichs).

Ergebnis:
    pentatonik/klang/<satz>/<Ton>-<Prüfsumme>.mp3   die Töne; die Prüfsumme im Namen ändert sich mit dem Inhalt,
                                                   der Service Worker darf gleichnamige Dateien deshalb behalten
    pentatonik/klang/klangsaetze.json              die Klangsätze als Daten: Instrument, Stufe, Töne (MIDI ->
                                                   Datei), Größe, Quelle und Lizenz

Aufruf aus dem Repo oder von überall:
    python werkzeuge/klang_holen.py            # Dateien holen (fehlende bzw. geänderte), JSON schreiben
    python werkzeuge/klang_holen.py --pruefen  # nur prüfen: JSON und Dateien stimmen überein (Exitcode 1, wenn nicht)

Weitere Stufen („hoch“) kommen als weitere Einträge in SAETZE. Eigene Aufnahmen (Teilstufe 5c) trägt
werkzeuge/eigene_klaenge.py in dieselbe JSON-Datei ein; dieses Werkzeug lässt Sätze, die nicht in SAETZE stehen,
unverändert stehen (hinter den mitgelieferten).
"""
import hashlib
import json
import pathlib
import sys
import urllib.request

sys.dont_write_bytecode = True

WURZEL = pathlib.Path(__file__).resolve().parent.parent
KLANG = WURZEL / "pentatonik" / "klang"
JSON_DATEI = KLANG / "klangsaetze.json"
QUELLE_REPO = "https://github.com/nbrosowsky/tonejs-instruments"
QUELLE_COMMIT = "622c2f1c32c8cfce4158ddc3eb26e518ddef37e5"   # master vom 07.05.2022
ROH = f"https://raw.githubusercontent.com/nbrosowsky/tonejs-instruments/{QUELLE_COMMIT}/samples/"

NAMEN = ["C", "Cs", "D", "Ds", "E", "F", "Fs", "G", "Gs", "A", "As", "B"]   # Dateinamen der Quelle (Cs = Cis)


def tonname(midi: int) -> str:
    return f"{NAMEN[midi % 12]}{midi // 12 - 1}"


LIZENZ_QUELLE = {
    "name": "tonejs-instruments (Nicholaus P. Brosowsky)",
    "adresse": QUELLE_REPO,
    "lizenz": "CC BY 3.0",
    "lizenzAdresse": "https://creativecommons.org/licenses/by/3.0/",
    "commit": QUELLE_COMMIT,
}
# Ein Ton je kleiner Terz (Schritt 3), Bereich nach dem, was die Quelle hat
SAETZE = [
    {"id": "akustikgitarre-sparsam", "instrument": "gitarre", "stufe": "sparsam", "ordner": "akustikgitarre",
     "quelleOrdner": "guitar-acoustic", "toene": list(range(40, 75, 3)),          # E2 … Cis5
     "herkunft": "University of Iowa Electronic Music Studios, Musical Instrument Samples (frei ohne Einschränkung)",
     "herkunftAdresse": "https://theremin.music.uiowa.edu/MIS.html"},
    {"id": "egitarre-sparsam", "instrument": "egitarre", "stufe": "sparsam", "ordner": "egitarre",
     "quelleOrdner": "guitar-electric", "toene": list(range(42, 85, 3)),          # Fis2 … C6
     "herkunft": "Karoryfer Samples (freie Bibliothek; genaue Bibliothek in der Quelle nicht genannt)",
     "herkunftAdresse": "https://shop.karoryfer.com/"},
    {"id": "klavier-sparsam", "instrument": "klavier", "stufe": "sparsam", "ordner": "klavier",
     "quelleOrdner": "piano", "toene": list(range(33, 97, 3)),                    # A1 … C7
     "herkunft": "Versilian Studios, VSCO 2 Community Edition",
     "herkunftAdresse": "https://vis.versilstudios.net/vsco-community.html"},
    # E-Bass für die Bassfiguren (Backing Tracks, Teilstufe BT-1): kein Knopf in der Fußleiste, spielt nur die Basslinie
    {"id": "bass-sparsam", "instrument": "bass", "stufe": "sparsam", "ordner": "bass",
     "quelleOrdner": "bass-electric", "toene": list(range(28, 56, 3)),            # E1 … G3
     "herkunft": "Karoryfer Samples (freie Bibliothek; genaue Bibliothek in der Quelle nicht genannt)",
     "herkunftAdresse": "https://shop.karoryfer.com/"},
]


def ist_mp3(daten: bytes) -> bool:
    return daten[:3] == b"ID3" or (len(daten) > 1 and daten[0] == 0xFF and daten[1] & 0xE0 == 0xE0)


def hole(url: str) -> bytes:
    anfrage = urllib.request.Request(url, headers={"User-Agent": "klang-holen"})
    with urllib.request.urlopen(anfrage, timeout=60) as antwort:
        return antwort.read()


def lies_json() -> dict:
    return json.loads(JSON_DATEI.read_text(encoding="utf-8")) if JSON_DATEI.exists() else {}


def pruefen() -> int:
    """JSON und Dateien stimmen überein: jede genannte Datei da, Prüfsumme im Namen passt, MP3."""
    daten, fehler = lies_json(), []
    if not daten:
        print("Fehler: pentatonik/klang/klangsaetze.json fehlt")
        return 1
    ids = [s["id"] for s in daten.get("saetze", [])]
    for soll in SAETZE:
        if soll["id"] not in ids:
            fehler.append(f"Klangsatz {soll['id']} fehlt in klangsaetze.json")
    for satz in daten.get("saetze", []):
        for midi, datei in satz["toene"].items():
            p = KLANG / satz["ordner"] / datei
            if not p.exists():
                fehler.append(f"{satz['id']}: {datei} fehlt")
                continue
            b = p.read_bytes()
            if not ist_mp3(b) or hashlib.sha256(b).hexdigest()[:8] not in datei:
                fehler.append(f"{satz['id']}: {datei} ist keine MP3-Datei oder die Prüfsumme passt nicht")
    for f in fehler:
        print("Fehler:", f)
    print(f"klangsaetze.json: {len(daten.get('saetze', []))} Klangsätze geprüft, {len(fehler)} Fehler")
    return 1 if fehler else 0


def main() -> int:
    if "--pruefen" in sys.argv:
        return pruefen()
    alt = {s["id"]: s for s in lies_json().get("saetze", [])}
    saetze = []
    for s in SAETZE:
        ordner = KLANG / s["ordner"]
        ordner.mkdir(parents=True, exist_ok=True)
        toene, groesse = {}, 0
        for midi in s["toene"]:
            name = tonname(midi)
            vorher = alt.get(s["id"], {}).get("toene", {}).get(str(midi))
            if vorher and (ordner / vorher).exists():          # schon da: nicht neu laden
                datei, b = vorher, (ordner / vorher).read_bytes()
            else:
                b = hole(f"{ROH}{s['quelleOrdner']}/{name}.mp3")
                if not ist_mp3(b):
                    print(f"Fehler: {s['quelleOrdner']}/{name}.mp3 ist keine MP3-Datei")
                    return 1
                datei = f"{name}-{hashlib.sha256(b).hexdigest()[:8]}.mp3"
                (ordner / datei).write_bytes(b)
            toene[str(midi)] = datei
            groesse += len(b)
        # Dateien, die nicht mehr zum Satz gehören, nur melden (das Werkzeug löscht nichts)
        uebrig = sorted(p.name for p in ordner.glob("*.mp3") if p.name not in toene.values())
        if uebrig:
            print(f"Hinweis: {s['ordner']}/ enthält Dateien, die nicht mehr zum Satz gehören: {', '.join(uebrig)}")
        saetze.append({"id": s["id"], "instrument": s["instrument"], "stufe": s["stufe"], "ordner": s["ordner"],
                       "toene": toene, "bytes": groesse,
                       "quelle": {**LIZENZ_QUELLE, "ordner": s["quelleOrdner"], "herkunft": s["herkunft"],
                                  "herkunftAdresse": s["herkunftAdresse"]}})
        print(f"{s['id']}: {len(toene)} Töne ({tonname(s['toene'][0])} … {tonname(s['toene'][-1])}), "
              f"{groesse / 1e6:.2f} MB")
    # Sätze aus anderen Werkzeugen (eigene Aufnahmen) unverändert behalten
    eigene = [s for sid, s in alt.items() if sid not in {x["id"] for x in SAETZE}]
    for s in eigene:
        print(f"{s['id']}: behalten (nicht aus dieser Quelle)")
    saetze += eigene
    daten = {"format": "klangsaetze", "version": 1, "saetze": saetze}
    JSON_DATEI.write_text(json.dumps(daten, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"zusammen {sum(s['bytes'] for s in saetze) / 1e6:.2f} MB -> {JSON_DATEI.relative_to(WURZEL)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
