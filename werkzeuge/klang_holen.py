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

Schlagzeug (Backing Tracks, Teilstufe BT-2, Auftrag Chat 29.12.2026): zweite Quelle, die Versilian Community Sample
Library (VCSL) von Versilian Studios, https://github.com/sgossner/VCSL, ebenfalls fest auf einen Commit (VCSL_COMMIT),
Lizenz CC0 1.0 (README und LICENSE des Repos: gemeinfrei, keine Namensnennung nötig; die App nennt sie trotzdem).
Je Klang eine WAV-Datei (SCHLAGZEUG): ffmpeg macht daraus Mono-MP3, auf SCHLAGZEUG_DAUER Sekunden gekürzt und am Ende
ausgeblendet (ffmpeg muss dafür installiert sein; schon geholte Dateien werden nicht neu erzeugt). Schlüssel sind die
General-MIDI-Nummern des Schlagzeugs: 36 Bassdrum, 37 Rimclick, 38 Snare, 42 Hi-Hat zu, 46 Hi-Hat offen.

Streicher (Backing Tracks, Teilstufe BT-3b, Auftrag Chat 02.01.2027): dritte Quelle, VSCO 2 Community Edition von
Versilian Studios, https://github.com/sgossner/VSCO-2-CE, fest auf einen Commit (VSCO_COMMIT), Lizenz CC0 1.0 (LICENSE);
die Readme erlaubt jeden Zweck, auch kommerziell, bittet um Nennung und darum, die Samples nicht direkt zu verkaufen.
Je Ton der gehaltene Teil der Bratschen-Gruppe (STREICHER_AB, STREICHER_DAUER), im Verlauf ausgeglichen; die App macht
daraus beim Laden eine nahtlose Schleife (schleife: true).

Weitere Stufen („hoch“) kommen als weitere Einträge in SAETZE. Eigene Aufnahmen (Teilstufe 5c) trägt
werkzeuge/eigene_klaenge.py in dieselbe JSON-Datei ein; dieses Werkzeug lässt Sätze, die nicht in SAETZE stehen,
unverändert stehen (hinter den mitgelieferten).
"""
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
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
     # Ausgleich je Ton in dB (Befund 1 zu PR #29, gemessen 02.01.2027): Die App bringt jeden Ton auf gleiche Spitze,
     # gleich laut sind sie damit nicht (Spanne 6 dB). Lautheit mit K-Bewertung (ITU-R BS.1770) der ersten 0,4 s bei
     # Spitze 0,9, angeglichen auf -16,3 dB (Mittel der Töne Fis2 … A3, die Begleitung bleibt also gleich laut)
     "ausgleichDb": {42: 0.3, 45: 0.0, 48: 0.3, 51: -1.1, 54: 1.4, 57: -0.9, 60: -0.4, 63: -2.5, 66: -0.9, 69: -3.6,
                     72: -1.6, 75: -3.2, 78: 2.2, 81: 2.6, 84: -0.6},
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


# Schlagzeug (BT-2): VCSL, CC0. Bassdrum „Bass Drum 1“ (Schwerpunkt um 87 Hz, nach 0,18 s um 20 dB leiser: ein
# Schlagzeug, keine Konzerttrommel), Snare „Snare Drum, Modern 2“ mit Teppich, Rimclick als Cross-Stick derselben
# Snare, Hi-Hat zu und offen. Eine Lautstärkestufe je Klang; leise und betont macht die App über die Lautstärke.
VCSL_REPO = "https://github.com/sgossner/VCSL"
VCSL_COMMIT = "7f9e4b50cf48d03092cbcb8091c77bc67cd81409"   # master vom 28.12.2026
VCSL_ROH = f"https://raw.githubusercontent.com/sgossner/VCSL/{VCSL_COMMIT}/"
LIZENZ_VCSL = {
    "name": "Versilian Community Sample Library (VCSL), Versilian Studios",
    "adresse": VCSL_REPO,
    "lizenz": "CC0 1.0 (gemeinfrei)",
    "lizenzAdresse": "https://creativecommons.org/publicdomain/zero/1.0/",
    "commit": VCSL_COMMIT,
}
SCHLAGZEUG_DAUER = 1.6                             # Sekunden; die offene Hi-Hat klingt sonst fast 6 s
SCHLAGZEUG_SPITZE = -3.0                           # dB; wie die Bass-Samples (die VCSL-Aufnahmen liegen bei -11 bis -25 dB)
SCHLAGZEUG = {
    "id": "schlagzeug-sparsam", "instrument": "schlagzeug", "stufe": "sparsam", "ordner": "schlagzeug",
    "dateien": {
        36: ("BD", "Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v5_rr1_Sum.wav"),
        37: ("RS", "Membranophones/Struck Membranophones/Snare Drum, Modern 2/Snare3M_Xstick_v2_rr1_Mid.wav"),
        38: ("SD", "Membranophones/Struck Membranophones/Snare Drum, Modern 2/Snare3M_HitSN_v4_rr1_Mid.wav"),
        42: ("HH", "Idiophones/Struck Idiophones/Hi-Hat Cymbal/HiHat_HitC_v3_rr1_Mid.wav"),
        46: ("HHo", "Idiophones/Struck Idiophones/Hi-Hat Cymbal/HiHat_HitO_rr1_Mid.wav"),
    },
    "herkunft": "Versilian Studios: Bass Drum 1, Snare Drum Modern 2 (mit Teppich und Cross-Stick), Hi-Hat Cymbal",
    "herkunftAdresse": VCSL_REPO,
}


def als_mp3(wav: bytes) -> bytes:
    """WAV -> Mono-MP3, gekürzt auf SCHLAGZEUG_DAUER, am Ende 0,5 s ausgeblendet, Spitze auf SCHLAGZEUG_SPITZE,
    ohne Metadaten."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg fehlt (nötig für die Schlagzeug-Klänge)")
    with tempfile.TemporaryDirectory() as tmp:
        ein, aus = pathlib.Path(tmp) / "ein.wav", pathlib.Path(tmp) / "aus.mp3"
        ein.write_bytes(wav)
        ende = SCHLAGZEUG_DAUER - 0.5
        messung = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", str(ein), "-t", str(SCHLAGZEUG_DAUER),
                                  "-ac", "1", "-af", "volumedetect", "-f", "null", "-"],
                                 check=True, capture_output=True, text=True).stderr
        spitze = float(re.search(r"max_volume: (-?[0-9.]+) dB", messung).group(1))
        subprocess.run([ffmpeg, "-v", "error", "-y", "-i", str(ein), "-t", str(SCHLAGZEUG_DAUER), "-ac", "1",
                        "-af", f"volume={SCHLAGZEUG_SPITZE - spitze:.2f}dB,afade=t=out:st={ende}:d=0.5", "-map_metadata", "-1", "-id3v2_version", "0",
                        "-write_xing", "0", "-fflags", "+bitexact", "-flags:a", "+bitexact", "-b:a", "96k", str(aus)],
                       check=True)
        return aus.read_bytes()


def schlagzeug(alt: dict):
    """Satz Schlagzeug aus VCSL; schon vorhandene Dateien bleiben (kein neues Umwandeln)."""
    s = SCHLAGZEUG
    ordner = KLANG / s["ordner"]
    ordner.mkdir(parents=True, exist_ok=True)
    toene, groesse = {}, 0
    for midi, (name, pfad) in s["dateien"].items():
        alter_satz = alt.get(s["id"], {})
        vorher = alter_satz.get("toene", {}).get(str(midi)) if alter_satz.get("spitzeDb") == SCHLAGZEUG_SPITZE else None
        if vorher and (ordner / vorher).exists():
            datei, b = vorher, (ordner / vorher).read_bytes()
        else:
            b = als_mp3(hole(VCSL_ROH + urllib.parse.quote(pfad)))
            if not ist_mp3(b):
                print(f"Fehler: {pfad} ergab keine MP3-Datei")
                return None
            datei = f"{name}-{hashlib.sha256(b).hexdigest()[:8]}.mp3"
            (ordner / datei).write_bytes(b)
        toene[str(midi)] = datei
        groesse += len(b)
    uebrig = sorted(p.name for p in ordner.glob("*.mp3") if p.name not in toene.values())
    if uebrig:
        print(f"Hinweis: {s['ordner']}/ enthält Dateien, die nicht mehr zum Satz gehören: {', '.join(uebrig)}")
    print(f"{s['id']}: {len(toene)} Klänge, {groesse / 1e6:.2f} MB")
    return {"id": s["id"], "instrument": s["instrument"], "stufe": s["stufe"], "ordner": s["ordner"],
            "toene": toene, "bytes": groesse, "spitzeDb": SCHLAGZEUG_SPITZE,
            "quelle": {**LIZENZ_VCSL, "dateien": {str(m): p for m, (_, p) in s["dateien"].items()},
                       "herkunft": s["herkunft"], "herkunftAdresse": s["herkunftAdresse"]}}


# Streicher (BT-3b): Bratschen-Gruppe (mehrere Spieler, gestrichen mit Vibrato, leise Stufe), die mittlere Lage C3 … G4
# und höher bis G5. Die Dateinamen der Quelle zählen die Oktaven eins tiefer (C2 klingt als C3, MIDI 48; nachgemessen).
VSCO_REPO = "https://github.com/sgossner/VSCO-2-CE"
VSCO_COMMIT = "52ceb8232052f43e60090dbdccc6eff7d0252ac2"   # master, Version 1.1.0
VSCO_ROH = f"https://raw.githubusercontent.com/sgossner/VSCO-2-CE/{VSCO_COMMIT}/"
LIZENZ_VSCO = {
    "name": "VSCO 2 Community Edition, Versilian Studios (Sam Gossner, Simon Dalzell)",
    "adresse": VSCO_REPO,
    "lizenz": "CC0 1.0 (gemeinfrei)",
    "lizenzAdresse": "https://creativecommons.org/publicdomain/zero/1.0/",
    "commit": VSCO_COMMIT,
}
STREICHER_AB = 1.0                                 # Sekunden: hinter dem langsamen Anstrich
STREICHER_DAUER = 5.2                              # Schleife der App: 4 s, dazu 1 s Überblendung und Reserve
STREICHER_RMS = -20.0                              # dB, mittlere Lautstärke je Datei
STREICHER = {
    "id": "streicher-sparsam", "instrument": "streicher", "stufe": "sparsam", "ordner": "streicher",
    "dateien": {midi: (tonname(midi), f"Strings/Viola Section/susvib/ViolaEns_susvib_{tonname(midi - 12)}_v1_1.wav")
                for midi in (48, 50, 52, 55, 59, 62, 65, 69, 72, 76, 79)},
    "herkunft": "Versilian Studios, VSCO 2 Community Edition: Viola Section (Bratschen-Gruppe, gehalten mit Vibrato)",
    "herkunftAdresse": "https://vis.versilstudios.net/vsco-community.html",
}


def streicher_mp3(wav: bytes) -> bytes:
    """WAV -> Mono-MP3 des gehaltenen Teils: Verlauf ausgeglichen (dynaudnorm), im Mittel STREICHER_RMS, ohne Metadaten."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg fehlt (nötig für die Streicher)")
    with tempfile.TemporaryDirectory() as tmp:
        ein, glatt, aus = (pathlib.Path(tmp) / n for n in ("ein.wav", "glatt.wav", "aus.mp3"))
        ein.write_bytes(wav)
        subprocess.run([ffmpeg, "-v", "error", "-y", "-i", str(ein), "-ac", "1", "-af",
                        f"highpass=f=90,dynaudnorm=f=250:g=7:p=0.5:r=0.1:m=30,atrim={STREICHER_AB}:{STREICHER_AB + STREICHER_DAUER},asetpts=N/SR/TB",
                        str(glatt)], check=True)
        messung = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", str(glatt), "-af", "volumedetect", "-f", "null", "-"],
                                 check=True, capture_output=True, text=True).stderr
        rms = float(re.search(r"mean_volume: (-?[0-9.]+) dB", messung).group(1))
        subprocess.run([ffmpeg, "-v", "error", "-y", "-i", str(glatt), "-af", f"volume={STREICHER_RMS - rms:.2f}dB",
                        "-map_metadata", "-1", "-id3v2_version", "0", "-write_xing", "0", "-fflags", "+bitexact",
                        "-flags:a", "+bitexact", "-b:a", "96k", str(aus)], check=True)
        return aus.read_bytes()


def streicher(alt: dict):
    """Satz Streicher aus VSCO 2 CE; schon vorhandene Dateien bleiben (kein neues Umwandeln)."""
    s = STREICHER
    ordner = KLANG / s["ordner"]
    ordner.mkdir(parents=True, exist_ok=True)
    vorher, toene, groesse = alt.get(s["id"], {}).get("toene", {}), {}, 0
    for midi, (name, pfad) in s["dateien"].items():
        datei = vorher.get(str(midi))
        if datei and (ordner / datei).exists():
            b = (ordner / datei).read_bytes()
        else:
            b = streicher_mp3(hole(VSCO_ROH + urllib.parse.quote(pfad)))
            if not ist_mp3(b):
                print(f"Fehler: {pfad} ergab keine MP3-Datei")
                return None
            datei = f"{name}-{hashlib.sha256(b).hexdigest()[:8]}.mp3"
            (ordner / datei).write_bytes(b)
        toene[str(midi)] = datei
        groesse += len(b)
    uebrig = sorted(p.name for p in ordner.glob("*.mp3") if p.name not in toene.values())
    if uebrig:
        print(f"Hinweis: {s['ordner']}/ enthält Dateien, die nicht mehr zum Satz gehören: {', '.join(uebrig)}")
    print(f"{s['id']}: {len(toene)} Töne, {groesse / 1e6:.2f} MB")
    return {"id": s["id"], "instrument": s["instrument"], "stufe": s["stufe"], "ordner": s["ordner"],
            "toene": toene, "bytes": groesse, "schleife": True,
            "quelle": {**LIZENZ_VSCO, "dateien": {str(m): p for m, (_, p) in s["dateien"].items()},
                       "herkunft": s["herkunft"], "herkunftAdresse": s["herkunftAdresse"]}}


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
    for soll in SAETZE + [SCHLAGZEUG, STREICHER]:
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
                       **({"ausgleichDb": {str(m): db for m, db in s["ausgleichDb"].items()}} if "ausgleichDb" in s else {}),
                       "quelle": {**LIZENZ_QUELLE, "ordner": s["quelleOrdner"], "herkunft": s["herkunft"],
                                  "herkunftAdresse": s["herkunftAdresse"]}})
        print(f"{s['id']}: {len(toene)} Töne ({tonname(s['toene'][0])} … {tonname(s['toene'][-1])}), "
              f"{groesse / 1e6:.2f} MB")
    sz = schlagzeug(alt)
    if not sz:
        return 1
    saetze.append(sz)
    st = streicher(alt)
    if not st:
        return 1
    saetze.append(st)
    # Sätze aus anderen Werkzeugen (eigene Aufnahmen) unverändert behalten
    eigene = [s for sid, s in alt.items() if sid not in {x["id"] for x in SAETZE + [SCHLAGZEUG, STREICHER]}]
    for s in eigene:
        print(f"{s['id']}: behalten (nicht aus dieser Quelle)")
    saetze += eigene
    daten = {"format": "klangsaetze", "version": 1, "saetze": saetze}
    JSON_DATEI.write_text(json.dumps(daten, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"zusammen {sum(s['bytes'] for s in saetze) / 1e6:.2f} MB -> {JSON_DATEI.relative_to(WURZEL)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
