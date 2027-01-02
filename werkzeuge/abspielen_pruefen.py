"""Prüft die Abspielknöpfe der App mit echten Mausklicks (Befund 1 zu PR #19, 22.12.2026).

Anlass: „▶ Anschlag“ spielte nichts, weil der Knopf das Klick-Ereignis als Zeit an anschlag() weitergab. Die
automatischen Prüfungen hatten anschlag() direkt aufgerufen und den Fehler deshalb nicht gesehen. Dieses Werkzeug
öffnet die App unsichtbar in Edge (headless, eigenes leeres Profil), klickt die Knöpfe wie mit der Maus an
(DevTools-Protokoll: Input.dispatchMouseEvent auf die Mitte des Knopfs) und prüft für jeden Klang (Gitarre,
E-Gitarre, Klavier):

- Einstieg „Akkord“, Akkord C: „▶ Anschlag“ (alle Töne des Griffs), „▶ Ton für Ton“
- Einstieg „Griffbrett lernen“: „▶ Skala“, ein Punkt auf dem Griffbrett (ein Ton)
- Einstieg „Lied / Akkordfolge“: Vorlage „12-Takt-Blues“, „▶ Folge abspielen“ mit „Ein Anschlag“ und mit dem
  Schlagmuster „Pop“ (Umbau Stufe 5b: Ab- und Aufschläge im Protokoll schlagProtokoll) und mit der Begleitfigur
  „Boogie 5–6–♭7–6“ (Zweiklänge Grundton + Stufe, Töne der Figur im Griffbild) und mit dem Bass „Boogie A · Achtel“
  (Einzeltöne vom E-Bass, über einen Server als Sample) und mit dem Schlagzeug „Pop“ (BT-2: Hi-Hat, Snare, Bassdrum im
  Protokoll schlagzeugProtokoll, über einen Server als Sample)
- Umschalten des Klangs über die Knöpfe der Fußleiste

Geprüft wird, dass Töne im Protokoll der App landen (tonProtokoll, mit Zeit als Zahl und Klang) und kein
Skriptfehler auftritt. Ob es gut klingt, prüft das Werkzeug nicht. Über file:// lädt die App keine Samples und
spielt den selbst erzeugten Klang; für die Knöpfe ist das gleich.

Geprüft werden alle Klänge der Fußleiste, auch eigene Aufnahmen (Teilstufe 5c). Die erscheinen nur, wenn die App
die Klangliste laden kann, also über einen Server: dann statt des Pfads die Adresse angeben, z. B.
http://localhost:8080/pentatonik/ (Server wie in der README).

Ohne Bibliotheken (Edge und Hilfen aus hilfe_pruefen.py).
Aufruf: python werkzeuge/abspielen_pruefen.py [Pfad zu index.html | Adresse der App]
Exitcode 0 = alles spielt, 1 = mindestens ein Knopf nicht, 2 = Edge nicht gefunden oder App lädt nicht.
"""
import json, os, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hilfe_pruefen import APP, EDGE, WS, auswerten  # noqa: E402

KLAENGE = ['gitarre', 'egitarre', 'klavier']   # mitgeliefert; eigene kommen aus der Fußleiste dazu


def klick(ws, selektor):
    """Element in die Mitte scrollen und mit der Maus anklicken; False, wenn es fehlt oder nicht sichtbar ist."""
    r = auswerten(ws, f"""(() => {{ const e = document.querySelector({json.dumps(selektor)});
      if (!e || !e.offsetParent && e.tagName !== 'circle' || e.disabled) return null;
      e.scrollIntoView({{ block: 'center' }}); const b = e.getBoundingClientRect();
      return [b.x + b.width / 2, b.y + b.height / 2]; }})()""")
    if not r:
        return False
    for art in ('mousePressed', 'mouseReleased'):
        ws.call('Input.dispatchMouseEvent', type=art, x=r[0], y=r[1], button='left', clickCount=1)
    return True


def toene(ws):
    return auswerten(ws, "tonProtokoll.map(t => ({ midi: t.midi, t: t.t, klang: t.klang }))")


def pruefe_knopf(ws, name, selektor, warten, mindestens, klang, danach_stopp=False):
    auswerten(ws, "tonProtokoll.length = 0; __fehler.length = 0; 1")
    if not klick(ws, selektor):
        return name, [f'Knopf {selektor} nicht gefunden, nicht sichtbar oder gesperrt']
    time.sleep(warten)
    t, fehler = toene(ws), auswerten(ws, "__fehler.slice()")
    if danach_stopp:
        klick(ws, selektor)                     # nochmal tippen hält an
        time.sleep(0.2)
    probleme = [f'Skriptfehler: {f}' for f in fehler]
    if len(t) < mindestens:
        probleme.append(f'{len(t)} Töne statt mindestens {mindestens}')
    if any(not isinstance(x['t'], (int, float)) for x in t):
        probleme.append('Zeit eines Tons ist keine Zahl')
    if any(x['klang'] != klang for x in t):
        probleme.append('Ton mit falschem Klang')
    return name, probleme


def main():
    ziel = sys.argv[1] if len(sys.argv) > 1 else str(APP)
    adresse = ziel if ziel.startswith(('http://', 'https://')) else Path(ziel).resolve().as_uri()
    edge = next((e for e in EDGE if os.path.exists(e)), None)
    if not edge:
        print('Edge nicht gefunden:', ' bzw. '.join(EDGE))
        return 2
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        port = s.getsockname()[1]
    ergebnis = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profil:
        p = subprocess.Popen([edge, '--headless=new', '--disable-gpu', '--no-first-run', '--autoplay-policy=no-user-gesture-required',
                              f'--remote-debugging-port={port}', f'--user-data-dir={profil}', '--window-size=1280,1000',
                              adresse], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            ws = None
            for _ in range(100):
                try:
                    seiten = [t for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if t['type'] == 'page']
                    if seiten:
                        ws = ws or WS(seiten[0]['webSocketDebuggerUrl'])
                        if auswerten(ws, "typeof state !== 'undefined' && typeof Akkordfolge !== 'undefined' && document.readyState === 'complete'"):
                            break
                except (OSError, ValueError):
                    pass
                time.sleep(0.2)
            else:
                print('Die App lädt nicht:', adresse)
                return 2
            auswerten(ws, "window.__fehler = []; addEventListener('error', e => __fehler.push(e.message)); "
                          "state.ton = true; state.vorzaehler = false; state.tempo = 200; render(); 1")
            # eigene Klänge: Knöpfe erscheinen, sobald die Klangliste geladen ist (über file:// nie)
            for _ in range(25):
                if auswerten(ws, "typeof samples === 'undefined' || samples.saetze !== null"):
                    break
                time.sleep(0.2)
            klaenge = auswerten(ws, "[...document.querySelectorAll('#klang button')].map(b => b.dataset.v)") or KLAENGE
            for klang in klaenge:
                auswerten(ws, "state.tab = 'akkord'; render(); 1")
                if not klick(ws, f'#klang button[data-v="{klang}"]') or auswerten(ws, 'state.klang') != klang:
                    ergebnis.append((klang, 'Klang wählen', ['Knopf in der Fußleiste wählt den Klang nicht']))
                    continue
                # Einstieg „Akkord“, Ansicht „Einfach“, gängiger Akkord C
                auswerten(ws, "state.stufe = 'einfach'; state.cmode = 'name'; state.cName = 'C'; state.cPick = 0; render(); 1")
                ergebnis.append((klang, *pruefe_knopf(ws, '▶ Anschlag', '#cStrum', 0.5, 3, klang)))
                ergebnis.append((klang, *pruefe_knopf(ws, '▶ Ton für Ton', '#cArp', 1.2, 2, klang, danach_stopp=True)))
                # Einstieg „Griffbrett lernen“
                auswerten(ws, "state.tab = 'griffbrett'; render(); 1")
                ergebnis.append((klang, *pruefe_knopf(ws, '▶ Skala', '#sPlay', 1.2, 2, klang, danach_stopp=True)))
                ergebnis.append((klang, *pruefe_knopf(ws, 'Punkt auf dem Griffbrett', '#svg circle.punkt.spielbar', 0.3, 1, klang)))
                # Einstieg „Lied / Akkordfolge“: Vorlage 12-Takt-Blues
                auswerten(ws, "state.tab = 'lied'; render(); 1")
                vorlage = auswerten(ws, """(() => { const b = [...document.querySelectorAll('.folge .vorlagen button')]
                  .find(b => b.textContent.trim() === TEXTE.folge.vorlagen.blues[0]); if (!b) return false; b.id = 'pruefVorlage'; return true; })()""")
                if not vorlage or not klick(ws, '#pruefVorlage'):
                    ergebnis.append((klang, '12-Takt-Blues', ['Vorlage nicht gefunden']))
                else:
                    time.sleep(0.2)
                    # Klavier (BT-3b): Begleitarten statt Schlagmuster; Boogie über A7 mit der linken Hand A2 C♯3 E3 F♯3 G3
                    if auswerten(ws, f"artVon({klang!r})") == 'klavier':
                        for art, mindestens in (('gehalten', 3), ('viertel', 4), ('achtel', 6), ('arpeggio', 4), ('boogie', 4)):
                            if not klick(ws, f'.klavier-arten button[data-id="{art}"]'):
                                ergebnis.append((klang, f'Folge, Klavier „{art}“', ['Knopf nicht gefunden']))
                                continue
                            auswerten(ws, "spurProtokoll.length = 0; 1")
                            name, probleme = pruefe_knopf(ws, f'Folge, Klavier „{art}“', '#lPlay', 1.7, mindestens, klang, danach_stopp=True)
                            links = auswerten(ws, "spurProtokoll.filter(s => s.hand === 'L').map(s => s.midi[0])")
                            if art == 'boogie' and links[:5] != [45, 49, 52, 54, 55]:
                                probleme.append(f'linke Hand {links[:5]} statt A2 C♯3 E3 F♯3 G3')
                            ergebnis.append((klang, name, probleme))
                        klick(ws, '.klavier-arten button[data-id="gehalten"]')
                    else:
                        klick(ws, '.muster-vorlagen button[data-id="einzeln"]')
                        ergebnis.append((klang, *pruefe_knopf(ws, '▶ Folge abspielen', '#lPlay', 1.5, 3, klang, danach_stopp=True)))
                        # Schlagmuster „Pop“ (D DU UDU): Ab- und Aufschläge
                        if not klick(ws, '.muster-vorlagen button[data-id="pop"]'):
                            ergebnis.append((klang, 'Folge mit Muster „Pop“', ['Knopf „Pop“ nicht gefunden']))
                        else:
                            auswerten(ws, "schlagProtokoll.length = 0; 1")
                            name, probleme = pruefe_knopf(ws, 'Folge mit Muster „Pop“', '#lPlay', 1.5, 3, klang, danach_stopp=True)
                            arten = auswerten(ws, "schlagProtokoll.map(s => s.art).join('')")
                            if 'D' not in arten or 'U' not in arten:
                                probleme.append(f'Anschläge „{arten}“ statt Ab- und Aufschlägen')
                            ergebnis.append((klang, name, probleme))
                        # Begleitfigur „Boogie 5–6–♭7–6“: Zweiklang Grundton + Stufe, A7 auf der leeren A-Saite
                        if not klick(ws, '.muster-vorlagen button[data-id="boogie5676"]'):
                            ergebnis.append((klang, 'Folge mit „Boogie 5–6–♭7–6“', ['Knopf „Boogie 5–6–♭7–6“ nicht gefunden']))
                        else:
                            auswerten(ws, "schlagProtokoll.length = 0; 1")
                            name, probleme = pruefe_knopf(ws, 'Folge mit „Boogie 5–6–♭7–6“', '#lPlay', 1.5, 4, klang, danach_stopp=True)
                            fig = auswerten(ws, "schlagProtokoll.filter(s => s.figur).map(s => ({ stufe: s.stufe, midi: s.midi }))")
                            if not fig or any(len(x['midi']) != 2 for x in fig):
                                probleme.append('keine Zweiklänge der Figur im Protokoll')
                            elif [x['stufe'] for x in fig[:5]] != ['5', '5', '6', '6', '♭7'] or fig[0]['midi'] != [45, 52]:
                                probleme.append(f"Figur {[x['stufe'] for x in fig[:5]]}, erster Zweiklang {fig[0]['midi']} statt A + E")
                            if not auswerten(ws, "document.querySelectorAll('#lBilder circle.figur').length"):
                                probleme.append('Töne der Figur fehlen im Griffbild')
                            ergebnis.append((klang, name, probleme))
                        klick(ws, '.muster-vorlagen button[data-id="einzeln"]')
                    # Bass „Boogie A · Achtel“ (Backing Tracks BT-1, Töne × Rhythmus): Einzeltöne vom E-Bass, über A7
                    # A1 C♯2 E2 F♯2 A2; über einen Server als Sample (nach dem Laden), über die Datei als Rückfall.
                    # Listen „Töne“ und „Rhythmus“ stehen sichtbar in der Zeile „Bass“; wie bei einer Wahl setzen
                    if not auswerten(ws, "!!(document.querySelector('.bass-toene') && document.querySelector('.bass-toene').offsetParent)"):
                        ergebnis.append((klang, 'Folge mit Bass „Boogie A“', ['Zeile „Bass“ nicht gefunden']))
                    else:
                        auswerten(ws, """(() => { for (const [k, v] of [['.bass-toene', 'v:boogieA'], ['.bass-rhythmus', 'v:achtel']]) {
                          const s = document.querySelector(k); s.value = v; s.dispatchEvent(new Event('change')); } return 1; })()""")
                        auswerten(ws, "bassProtokoll.length = 0; 1")
                        name, probleme = pruefe_knopf(ws, 'Folge mit Bass „Boogie A“', '#lPlay', 1.6, 1, klang, danach_stopp=True)
                        b = auswerten(ws, "bassProtokoll.map(b => ({ midi: b.midi, quelle: b.quelle }))")
                        if [x['midi'] for x in b[:5]] != [33, 37, 40, 42, 45]:
                            probleme.append(f"Basstöne {[x['midi'] for x in b[:5]]} statt A1 C♯2 E2 F♯2 A2")
                        if adresse.startswith('http') and not any(x['quelle'] == 'sample' for x in b):
                            probleme.append('Bass spielt nicht als Sample')
                        ergebnis.append((klang, name, probleme))
                        auswerten(ws, "(() => { const s = document.querySelector('.bass-toene'); s.value = 'ohne'; s.dispatchEvent(new Event('change')); return 1; })()")
                    # Schlagzeug „Pop“ (Backing Tracks BT-2): im ersten Takt Hi-Hat in Achteln, Snare auf 2 und 4,
                    # Bassdrum auf 1 und 3; über einen Server als Sample, über die Datei selbst erzeugt
                    if not auswerten(ws, "!!(document.querySelector('.groove-wahl') && document.querySelector('.groove-wahl').offsetParent)"):
                        ergebnis.append((klang, 'Folge mit Schlagzeug „Pop“', ['Zeile „Schlagzeug“ nicht gefunden']))
                    else:
                        auswerten(ws, "(() => { const s = document.querySelector('.groove-wahl'); s.value = 'v:pop'; s.dispatchEvent(new Event('change')); return 1; })()")
                        auswerten(ws, "schlagzeugProtokoll.length = 0; 1")
                        name, probleme = pruefe_knopf(ws, 'Folge mit Schlagzeug „Pop“', '#lPlay', 2.2, 1, klang, danach_stopp=True)
                        g = auswerten(ws, "schlagzeugProtokoll.map(b => ({ spur: b.spur, quelle: b.quelle }))")
                        zahl = {k: sum(1 for x in g[:12] if x['spur'] == k) for k in ('HH', 'SD', 'BD')}
                        if zahl != {'HH': 8, 'SD': 2, 'BD': 2}:
                            probleme.append(f"erster Takt {zahl} statt 8 Hi-Hat, 2 Snare, 2 Bassdrum")
                        if adresse.startswith('http') and not any(x['quelle'] == 'sample' for x in g):
                            probleme.append('Schlagzeug spielt nicht als Sample')
                        ergebnis.append((klang, name, probleme))
                        auswerten(ws, "(() => { const s = document.querySelector('.groove-wahl'); s.value = 'ohne'; s.dispatchEvent(new Event('change')); return 1; })()")
        finally:
            p.terminate()
            try:
                p.wait(10)
            except subprocess.TimeoutExpired:
                p.kill()
    falsch = [e for e in ergebnis if e[2]]
    for klang, name, probleme in ergebnis:
        print(f"{'FEHLER' if probleme else 'ok    '} {klang:<17} {name:<28}" + (f"  ({'; '.join(probleme)})" if probleme else ''))
    print(f"{len(ergebnis)} Knöpfe geprüft, {len(falsch)} spielen nicht")
    return 1 if falsch else 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
