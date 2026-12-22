"""Baut eigene Aufnahmen als Klangsatz in die App ein (Umbau Stufe 5, Teilstufe 5c).

Ablauf nach docs/eigene-samples.md: Andreas nimmt die Töne eines Klangs am Stück in EINER WAV-Datei auf
(je Ton anschlagen, mindestens 4 Sekunden ausklingen lassen, abdämpfen, 2 Sekunden Stille) und legt sie in
samples-roh/ ab (nicht im Repository). Dieses Werkzeug

  1. liest die Datei (über ffmpeg, jedes Format, Stereo wird zu Mono),
  2. findet die Töne an der Stille dazwischen; die Anzahl muss zur Tonliste passen, sonst bricht es ab,
  3. prüft die Tonhöhe jedes Tons gegen die Tonliste (falsche Reihenfolge, verstimmte Saite),
  4. schneidet jeden Ton (ab dem Anschlag, höchstens LAENGE Sekunden, ausgeblendet), normalisiert ihn auf
     SPITZE und wandelt ihn in MP3 um (Mono, 44,1 kHz, BITRATE; spielen iPad-Safari und Edge),
  5. legt die Töne unter pentatonik/klang/<ordner>/<Ton>-<Prüfsumme>.mp3 ab und trägt den Klangsatz in
     pentatonik/klang/klangsaetze.json ein (ersetzt einen gleichnamigen, die übrigen bleiben).

Ein eigener Klang erscheint in der App als weiterer Knopf in der Fußleiste neben „Gitarre | E-Gitarre |
Klavier“. „--art“ sagt, wie er gespielt wird (Anschlag, Versatz, Rückfall-Klang): wie die Gitarre, die
E-Gitarre (Standard, z. B. Strat über den Kemper) oder das Klavier. Das Werkzeug löscht nichts: Töne, die
nicht mehr zum Satz gehören, meldet es nur.

Aufruf (aus dem Repo oder von überall; braucht ffmpeg und numpy):
    python werkzeuge/eigene_klaenge.py samples-roh/strat-clean.wav --toene E2,E4,E5
                                                   # Probeeinbau mit drei Tönen; Name „Strat clean“ aus der Datei
    python werkzeuge/eigene_klaenge.py samples-roh/strat-clean.wav
                                                   # alle 16 Töne nach docs/eigene-samples.md (E2 … Cis6)
    python werkzeuge/eigene_klaenge.py <wav> --name "Strat clean" --art egitarre --notiz "Strat, Kemper, Hals-PU"
    python werkzeuge/eigene_klaenge.py <wav> --nur-pruefen    # nur Töne finden und prüfen, nichts schreiben
    python werkzeuge/eigene_klaenge.py --selbsttest           # mit erzeugten Test-Aufnahmen in einem Temp-Ordner

Tonnamen: C D E F G A H mit # oder is (erhöht) bzw. b oder es (erniedrigt) und Oktave, z. B. E2, Cis3,
C#3, Bb2, H3. Ein einzelnes „B“ ist mehrdeutig (deutsch B♭, englisch H) und wird abgelehnt. MIDI-Zahlen gehen auch.
"""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

import numpy as np

WURZEL = pathlib.Path(__file__).resolve().parent.parent
APP = WURZEL / "pentatonik"

RATE = 44100            # Abtastrate der MP3-Dateien
BITRATE = "96k"         # Mono; ein Ton von 4 s ≈ 50 kB
LAENGE = 4.5            # höchstens so viele Sekunden je Ton (die App kürzt beim Laden ohnehin auf 3,2 bzw. 4 s)
AUSBLENDEN = 0.4        # Sekunden Ausblenden am Ende
SPITZE = 0.7            # −3 dBFS: Luft für das Überschwingen der MP3-Umwandlung (die App gleicht beim Laden an)
STILLE_DB = -40.0       # unter dieser Lautstärke (relativ zum lautesten Ton) gilt ein Abschnitt als Stille
LUECKE = 0.7            # so lange Stille trennt zwei Töne (Anleitung: 2 s)
KUERZESTER = 0.3        # kürzere laute Stellen sind Geräusche (Klick, Abdämpfen), keine Töne
WARN_CENT = 30          # Abweichung, ab der gewarnt wird (verstimmt)
FEHLER_CENT = 70        # Abweichung, ab der es ein anderer Ton ist
ARTEN = ("gitarre", "egitarre", "klavier")
STANDARD_TOENE = list(range(40, 86, 3))     # E2 … Cis6, ein Ton je kleiner Terz (docs/eigene-samples.md)

NAMEN = ["C", "Cs", "D", "Ds", "E", "F", "Fs", "G", "Gs", "A", "As", "B"]   # Dateinamen wie in klang_holen.py
ANZEIGE = ["C", "Cis", "D", "Dis", "E", "F", "Fis", "G", "Gis", "A", "B", "H"]


def tonname(midi: int) -> str:
    return f"{NAMEN[midi % 12]}{midi // 12 - 1}"


def anzeige(midi: int) -> str:
    return f"{ANZEIGE[midi % 12]}{midi // 12 - 1}"


def lies_ton(text: str) -> int:
    """Tonname oder MIDI-Zahl -> MIDI. Wirft ValueError mit verständlicher Meldung."""
    t = text.strip().replace("♯", "#").replace("♭", "b")
    if re.fullmatch(r"\d{2,3}", t):
        return int(t)
    m = re.fullmatch(r"([A-Ha-h])(#|is|s|b|es)?(-?\d)", t)
    if not m:
        raise ValueError(f"„{text}“ ist kein Tonname (z. B. E2, Cis3, C#3, Bb2, H3)")
    buchstabe, vz, okt = m.group(1).upper(), m.group(2) or "", int(m.group(3))
    if buchstabe == "B" and not vz:
        raise ValueError(f"„{text}“ ist mehrdeutig: Bb{okt} (deutsch B) oder H{okt} schreiben")
    grund = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "H": 11, "B": 11}[buchstabe]
    if buchstabe == "B":            # Bb / Bes = B♭; B# gibt es praktisch nicht, wird zu C
        grund = 11
    schritt = {"": 0, "#": 1, "is": 1, "s": 1, "b": -1, "es": -1}[vz]
    if buchstabe in ("E", "A") and vz == "s":     # „Es“, „As“ sind deutsch erniedrigt
        schritt = -1
    return 12 * (okt + 1) + grund + schritt


def ffmpeg_pfad() -> str:
    pfad = shutil.which("ffmpeg")
    if pfad:
        return pfad
    # winget legt einen Link an, den eine schon offene Konsole noch nicht im PATH hat
    for kandidat in pathlib.Path.home().glob("AppData/Local/Microsoft/WinGet/Packages/*FFmpeg*/*/bin/ffmpeg.exe"):
        return str(kandidat)
    raise SystemExit("Fehler: ffmpeg nicht gefunden (Installation: winget install Gyan.FFmpeg)")


def lies_wav(pfad: pathlib.Path) -> np.ndarray:
    """Beliebige Audiodatei -> Mono float32 mit RATE."""
    roh = subprocess.run([ffmpeg_pfad(), "-v", "error", "-i", str(pfad), "-ac", "1", "-ar", str(RATE),
                          "-f", "f32le", "-"], capture_output=True, check=False)
    if roh.returncode:
        raise SystemExit(f"Fehler: ffmpeg kann {pfad} nicht lesen: {roh.stderr.decode(errors='replace').strip()}")
    return np.frombuffer(roh.stdout, dtype=np.float32).copy()


def finde_toene(x: np.ndarray) -> list:
    """Abschnitte (Anfang, Ende) in Samples, getrennt durch Stille."""
    rahmen = int(RATE * 0.01)
    n = len(x) // rahmen
    if n == 0:
        return []
    rms = np.sqrt(np.mean(x[: n * rahmen].reshape(n, rahmen).astype(np.float64) ** 2, axis=1)) + 1e-12
    db = 20 * np.log10(rms / rms.max())
    laut = db > STILLE_DB
    abschnitte, i = [], 0
    while i < n:
        if not laut[i]:
            i += 1
            continue
        a = i
        stille = 0
        while i < n and stille < LUECKE / 0.01:
            stille = 0 if laut[i] else stille + 1
            i += 1
        e = i - stille
        if (e - a) * 0.01 >= KUERZESTER:
            abschnitte.append((a * rahmen, min(len(x), e * rahmen)))
    return abschnitte


def anschlag(x: np.ndarray, a: int, e: int) -> int:
    """Erstes Sample, das 5 % der Spitze des Abschnitts erreicht, 3 ms davor."""
    teil = np.abs(x[a:e])
    erstes = int(np.argmax(teil >= teil.max() * 0.05))
    return max(0, a + erstes - int(RATE * 0.003))


def tonhoehe(x: np.ndarray) -> float:
    """Gemessene Tonhöhe als MIDI-Zahl (mit Nachkomma), YIN über 38 Hz … 2,1 kHz: die erste Periode, bei der sich
    das Signal deutlich wiederholt. So gilt ein kräftiger Oberton (z. B. die Oktave) nicht als Grundton."""
    stueck = x[int(RATE * 0.12): int(RATE * 0.12) + int(RATE * 0.5)].astype(np.float64)
    lag_min, lag_max = int(RATE / 2100), int(RATE / 38)
    w = len(stueck) - lag_max - 1
    if w < RATE * 0.05:
        return float("nan")
    stueck = stueck - stueck.mean()
    d = np.array([np.sum((stueck[:w] - stueck[l: l + w]) ** 2) for l in range(1, lag_max + 1)])
    kum = np.cumsum(d) / np.arange(1, lag_max + 1)
    dn = d / np.where(kum == 0, 1, kum)                 # dn[k] gehört zur Verschiebung k + 1
    k = None
    for i in range(lag_min - 1, lag_max - 1):
        if dn[i] < 0.15:                                # erste deutliche Wiederholung, dann deren Minimum
            while i + 1 < lag_max and dn[i + 1] < dn[i]:
                i += 1
            k = i
            break
    if k is None:
        k = int(np.argmin(dn[lag_min - 1:])) + lag_min - 1
    if 0 < k < len(dn) - 1:                             # parabolische Verfeinerung
        a_, b_, c_ = dn[k - 1], dn[k], dn[k + 1]
        verschub = 0.5 * (a_ - c_) / (a_ - 2 * b_ + c_) if (a_ - 2 * b_ + c_) else 0
    else:
        verschub = 0
    return 69 + 12 * np.log2(RATE / (k + 1 + verschub) / 440)


def schneide(x: np.ndarray, a: int, e: int) -> np.ndarray:
    start = anschlag(x, a, e)
    ende = min(len(x), e, start + int(RATE * LAENGE))
    y = x[start:ende].astype(np.float64)
    aus = min(len(y), int(RATE * AUSBLENDEN))
    y[len(y) - aus:] *= np.linspace(1, 0, aus)
    spitze = np.abs(y).max()
    return (y * (SPITZE / spitze if spitze else 1)).astype(np.float32)


def als_mp3(y: np.ndarray) -> bytes:
    r = subprocess.run([ffmpeg_pfad(), "-v", "error", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-",
                        "-c:a", "libmp3lame", "-b:a", BITRATE, "-map_metadata", "-1", "-f", "mp3", "-"],
                       input=y.tobytes(), capture_output=True, check=False)
    if r.returncode or not r.stdout:
        raise SystemExit(f"Fehler: ffmpeg kann nicht in MP3 umwandeln: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout


def kennung(text: str) -> str:
    t = text.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def verarbeite(wav: pathlib.Path, toene: list, name: str, art: str, notiz: str, app: pathlib.Path,
               nur_pruefen: bool, ausgabe=print) -> int:
    x = lies_wav(wav)
    if not len(x) or not np.abs(x).max():
        ausgabe(f"Fehler: {wav.name} ist leer oder still")
        return 1
    spitze_db = 20 * np.log10(float(np.abs(x).max()))
    abschnitte = finde_toene(x)
    ausgabe(f"{wav.name}: {len(x) / RATE:.1f} s, Spitze {spitze_db:.1f} dBFS, {len(abschnitte)} Töne gefunden, "
            f"erwartet {len(toene)} ({', '.join(anzeige(m) for m in toene)})")
    if spitze_db > -0.1:
        ausgabe("Warnung: Die Aufnahme erreicht 0 dBFS, vermutlich übersteuert (Anleitung: etwa −6 dBFS)")
    if len(abschnitte) != len(toene):
        for i, (a, e) in enumerate(abschnitte, 1):
            ausgabe(f"  Ton {i}: {a / RATE:6.2f} s – {e / RATE:6.2f} s")
        ausgabe("Fehler: Die Zahl der gefundenen Töne passt nicht zur Tonliste (--toene). Zwischen den Tönen "
                "mindestens eine Sekunde Stille lassen; Nebengeräusche abdämpfen.")
        return 1
    fehler, geschnitten = 0, []
    for (a, e), midi in zip(abschnitte, toene):
        gemessen = tonhoehe(x[anschlag(x, a, e):e])
        cent = (gemessen - midi) * 100
        dauer = (e - a) / RATE
        zeile = f"  {anzeige(midi):<5} bei {a / RATE:6.2f} s, {dauer:4.1f} s lang, "
        if np.isnan(gemessen):
            ausgabe(zeile + "Tonhöhe nicht messbar (zu kurz?)")
            fehler += 1
            continue
        nah = int(round(gemessen))
        if abs(cent) >= FEHLER_CENT:
            ausgabe(zeile + f"klingt wie {anzeige(nah)} ({cent:+.0f} Cent) – FEHLER: falscher Ton oder Reihenfolge")
            fehler += 1
        elif abs(cent) >= WARN_CENT:
            ausgabe(zeile + f"{cent:+.0f} Cent – Warnung: verstimmt")
        else:
            ausgabe(zeile + f"{cent:+.0f} Cent")
        if dauer < 2:
            ausgabe(f"  Warnung: {anzeige(midi)} klingt nur {dauer:.1f} s (Anleitung: mindestens 4 s ausklingen)")
        geschnitten.append((midi, schneide(x, a, e)))
    if fehler:
        ausgabe(f"Fehler: {fehler} Töne passen nicht; nichts geschrieben")
        return 1
    if nur_pruefen:
        ausgabe("nur geprüft, nichts geschrieben")
        return 0

    ident = "eigen-" + kennung(name)
    ordner = app / "klang" / ident
    ordner.mkdir(parents=True, exist_ok=True)
    dateien, groesse = {}, 0
    for midi, y in geschnitten:
        b = als_mp3(y)
        datei = f"{tonname(midi)}-{hashlib.sha256(b).hexdigest()[:8]}.mp3"
        (ordner / datei).write_bytes(b)
        dateien[str(midi)] = datei
        groesse += len(b)
    uebrig = sorted(p.name for p in ordner.glob("*.mp3") if p.name not in dateien.values())
    if uebrig:
        ausgabe(f"Hinweis: klang/{ident}/ enthält Dateien, die nicht mehr zum Satz gehören: {', '.join(uebrig)}")
    json_datei = app / "klang" / "klangsaetze.json"
    daten = json.loads(json_datei.read_text(encoding="utf-8")) if json_datei.exists() else \
        {"format": "klangsaetze", "version": 1, "saetze": []}
    satz = {"id": ident, "instrument": ident, "stufe": "sparsam", "ordner": ident, "toene": dateien,
            "bytes": groesse, "eigen": True, "name": name, "art": art,
            "quelle": {"name": "Eigene Aufnahme", "herkunft": notiz, "lizenz": "eigene Aufnahme",
                       "datei": wav.name}}
    saetze = [s for s in daten.get("saetze", []) if s.get("id") != ident]
    neu = not any(s.get("id") == ident for s in daten.get("saetze", []))
    saetze.append(satz)
    daten["saetze"] = saetze
    json_datei.write_text(json.dumps(daten, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    ausgabe(f"{ident}: {len(dateien)} Töne, {groesse / 1e6:.2f} MB -> klang/{ident}/, "
            f"klangsaetze.json {'ergänzt' if neu else 'aktualisiert'} (Knopf „{name}“, gespielt wie {art})")
    return 0


# ----------------------------------------------------------------- Selbsttest
def test_aufnahme(toene: list, verstimmt: dict = None, sr: int = 48000) -> np.ndarray:
    """Gezupfte Saiten (Karplus-Strong) mit Stille dazwischen und leisem Rauschen, wie eine echte Aufnahme."""
    rng = np.random.default_rng(1)
    teile = [np.zeros(int(sr * 1.0))]
    for midi in toene:
        f = 440 * 2 ** ((midi + (verstimmt or {}).get(midi, 0) / 100 - 69) / 12)
        n = int(sr * 4.5)
        p = sr / f
        L = int(p + 0.5)                        # Mittelwert aus x[n-L] und x[n-L+1]: Periode L - 0,5 + Allpass
        frac = p + 0.5 - L                            # Allpass für die Nachkommastelle der Periode (genaue Tonhöhe)
        c = (1 - frac) / (1 + frac)
        verlust = np.exp(-1 / (f * 3.0))       # je Periode: ein hoher Ton klingt so lange wie ein tiefer
        puf = rng.uniform(-1, 1, L)
        y = np.zeros(n)
        vor_x = vor_y = 0.0
        for i in range(n):
            j = i % L
            v = verlust * 0.5 * (puf[j] + puf[(j + 1) % L])
            ap = c * v + vor_x - c * vor_y
            vor_x, vor_y = v, ap
            y[i] = puf[j]
            puf[j] = ap
        y *= np.exp(-np.arange(n) / (sr * 1.5)) * 0.5
        y[-int(sr * 0.08):] *= np.linspace(1, 0, int(sr * 0.08))      # abgedämpft
        teile += [y, np.zeros(int(sr * 2.0))]
    x = np.concatenate(teile)
    return x + rng.normal(0, 10 ** (-70 / 20), len(x))


def schreibe_wav(pfad: pathlib.Path, x: np.ndarray, sr: int = 48000):
    """24 Bit mono WAV über ffmpeg (wie die Aufnahme aus Samplitude)."""
    subprocess.run([ffmpeg_pfad(), "-v", "error", "-y", "-f", "f64le", "-ar", str(sr), "-ac", "1", "-i", "-",
                    "-c:a", "pcm_s24le", str(pfad)], input=x.astype(np.float64).tobytes(), check=True)


def selbsttest() -> int:
    fehler = []
    ok = lambda bed, text: None if bed else fehler.append(text)
    for t, soll in (("E2", 40), ("Cis3", 49), ("C#3", 49), ("Bb2", 46), ("B♭2", 46), ("H3", 59), ("Es4", 63),
                    ("As3", 56), ("Fis4", 66), ("64", 64)):
        ok(lies_ton(t) == soll, f"lies_ton({t}) = {lies_ton(t)}, erwartet {soll}")
    for t in ("B2", "X3", "E"):
        try:
            lies_ton(t)
            fehler.append(f"lies_ton({t}) hätte abgelehnt werden müssen")
        except ValueError:
            pass
    ok(STANDARD_TOENE[0] == 40 and STANDARD_TOENE[-1] == 85 and len(STANDARD_TOENE) == 16, "Standard-Tonliste")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        app = tmp / "app"
        (app / "klang").mkdir(parents=True)
        (app / "klang" / "klangsaetze.json").write_text(json.dumps({"format": "klangsaetze", "version": 1,
            "saetze": [{"id": "gitarre-test", "instrument": "gitarre", "toene": {}}]}), encoding="utf-8")
        probe = [40, 64, 76]
        schreibe_wav(tmp / "probe-clean.wav", test_aufnahme(probe))
        zeilen = []
        r = verarbeite(tmp / "probe-clean.wav", probe, "Probe clean", "egitarre", "Test", app, False, zeilen.append)
        ok(r == 0, "Probe: " + " | ".join(zeilen))
        d = json.loads((app / "klang" / "klangsaetze.json").read_text(encoding="utf-8"))
        ids = [s["id"] for s in d["saetze"]]
        ok(ids == ["gitarre-test", "eigen-probe-clean"], f"Klangsätze danach: {ids}")
        satz = d["saetze"][-1]
        ok(satz.get("eigen") is True and satz["art"] == "egitarre" and satz["name"] == "Probe clean"
           and satz["stufe"] == "sparsam", "Felder des eigenen Satzes")
        ok(sorted(satz["toene"]) == ["40", "64", "76"], f"Töne {sorted(satz['toene'])}")
        for midi, datei in satz["toene"].items():
            b = (app / "klang" / "eigen-probe-clean" / datei).read_bytes()
            ok(hashlib.sha256(b).hexdigest()[:8] in datei and datei.startswith(tonname(int(midi)) + "-"), datei)
            y = lies_wav(app / "klang" / "eigen-probe-clean" / datei)
            ok(2.5 < len(y) / RATE <= LAENGE + 0.2, f"{datei}: {len(y) / RATE:.2f} s")
            ok(0.4 < np.abs(y).max() < 0.95, f"{datei}: Spitze {np.abs(y).max():.2f}")
            anf = int(np.argmax(np.abs(y) > 0.05))
            ok(anf < RATE * 0.06, f"{datei}: Anschlag erst nach {anf / RATE * 1000:.0f} ms")
            g = tonhoehe(y[anf:])
            ok(abs(g - int(midi)) < 0.1, f"{datei}: Tonhöhe nach MP3 {g:.2f}")
        ok(any("−" in z or "Cent" in z for z in zeilen), "Ausgabe nennt Cent")
        # zweiter Lauf: ersetzt, hängt nicht doppelt an
        r = verarbeite(tmp / "probe-clean.wav", probe, "Probe clean", "egitarre", "Test", app, False, zeilen.append)
        d = json.loads((app / "klang" / "klangsaetze.json").read_text(encoding="utf-8"))
        ok(r == 0 and [s["id"] for s in d["saetze"]] == ["gitarre-test", "eigen-probe-clean"], "zweiter Lauf")
        # falsche Anzahl
        z2 = []
        ok(verarbeite(tmp / "probe-clean.wav", [40, 64], "X", "egitarre", "", app, True, z2.append) == 1
           and any("Zahl der gefundenen Töne" in z for z in z2), "falsche Anzahl erkannt")
        # falsche Reihenfolge
        z3 = []
        ok(verarbeite(tmp / "probe-clean.wav", [40, 76, 64], "X", "egitarre", "", app, True, z3.append) == 1
           and any("falscher Ton" in z for z in z3), "falsche Reihenfolge erkannt: " + " | ".join(z3))
        # verstimmt: Warnung, kein Fehler
        schreibe_wav(tmp / "verstimmt.wav", test_aufnahme([45], {45: 40}))
        z4 = []
        ok(verarbeite(tmp / "verstimmt.wav", [45], "X", "gitarre", "", app, True, z4.append) == 0
           and any("verstimmt" in z for z in z4), "Verstimmung gewarnt: " + " | ".join(z4))
        # alle 16 Töne
        schreibe_wav(tmp / "alle.wav", test_aufnahme(STANDARD_TOENE))
        z5 = []
        ok(verarbeite(tmp / "alle.wav", STANDARD_TOENE, "Alle", "egitarre", "", app, True, z5.append) == 0,
           "16 Töne: " + " | ".join(z5))
    for f in fehler:
        print("FEHLER:", f)
    print(f"Selbsttest: {'in Ordnung' if not fehler else f'{len(fehler)} Fehler'}")
    return 1 if fehler else 0


def main() -> int:
    p = argparse.ArgumentParser(description="Eigene Aufnahmen als Klangsatz einbauen (docs/eigene-samples.md)")
    p.add_argument("wav", nargs="?", help="Aufnahme, z. B. samples-roh/strat-clean.wav")
    p.add_argument("--toene", help="Töne in der Reihenfolge der Aufnahme, z. B. E2,E4,E5 (Standard: E2 … Cis6 je kleiner Terz)")
    p.add_argument("--name", help="Name des Knopfs in der App (Standard: aus dem Dateinamen, z. B. „Strat clean“)")
    p.add_argument("--art", choices=ARTEN, default="egitarre", help="gespielt wie (Standard: egitarre)")
    p.add_argument("--notiz", default="", help="Angabe zur Aufnahme in „Klänge und Urheber“, z. B. Gitarre und Profil")
    p.add_argument("--app", default=str(APP), help=argparse.SUPPRESS)        # für Tests: andere App-Kopie
    p.add_argument("--nur-pruefen", action="store_true", help="nur Töne finden und prüfen, nichts schreiben")
    p.add_argument("--selbsttest", action="store_true", help="Werkzeug mit erzeugten Test-Aufnahmen prüfen")
    a = p.parse_args()
    if a.selbsttest:
        return selbsttest()
    if not a.wav:
        p.error("Aufnahme fehlt (oder --selbsttest)")
    wav = pathlib.Path(a.wav)
    if not wav.is_absolute() and not wav.exists():
        wav = WURZEL / wav
    if not wav.exists():
        print(f"Fehler: {a.wav} nicht gefunden")
        return 1
    try:
        toene = [lies_ton(t) for t in a.toene.split(",")] if a.toene else STANDARD_TOENE
    except ValueError as e:
        print("Fehler:", e)
        return 1
    name = a.name or wav.stem.replace("-", " ").replace("_", " ").strip().capitalize()
    if not kennung(name):
        print("Fehler: --name braucht Buchstaben oder Ziffern")
        return 1
    return verarbeite(wav, toene, name, a.art, a.notiz, pathlib.Path(a.app), a.nur_pruefen)


if __name__ == "__main__":
    sys.exit(main())
