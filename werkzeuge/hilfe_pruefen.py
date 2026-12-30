"""Prüft die Beispiele der Hilfe „?“ (TEXTE.hilfe in pentatonik/index.html) gegen die App selbst.

Antwort 6 des Chats (21.12.2026): Die Schreibweisen in der Hilfe sind von Hand geschrieben, was die App versteht,
steht nur im Code. Dieses Werkzeug öffnet die App unsichtbar in Edge (headless, eigenes leeres Profil), setzt jedes
Beispiel in das echte Eingabefeld, bestätigt es wie mit Enter und prüft das Ergebnis:

- Hilfe „folge“ (Lied / Akkordfolge): ganze Zeile in das Feld „Akkorde“; keine Meldung zu Takten, Taktart oder Kapo,
  mindestens ein Akkord, jeder Akkord lesbar
- Hilfe „akkordname“ (Einstieg „Akkord“): jedes Beispiel der Zeile einzeln in das Feld „Akkordname“; der Name ist
  danach lesbar (parseChordName ohne Fehler)
- Hilfe „muster“ (Schlagmuster im Lied, Umbau Stufe 5b): jedes Beispiel ganz, gelesen mit musterLesen im 4/4-Takt
  (Leerzeichen sind Luftschläge); keine Meldung
- Hilfe „bass“ (Bass im Lied, Töne × Rhythmus): jedes Beispiel ganz, gelesen mit bassEingabe im 4/4-Takt (Töne,
  Rhythmus oder volle Figur); keine Meldung
- Hilfe „groove“ (Schlagzeug im Lied, BT-2): jedes Beispiel ganz, gelesen mit grooveLesen im 4/4-Takt; keine Meldung
- Artikel im Einstieg „Nachschlagen“ (Befund 1 zu PR #22): jeder Artikel so dargestellt, wie die App ihn zeigt;
  kein ``` im Ergebnis, je Codeblock (Paar von ```-Zeilen) ein <pre>

Die Beispiele sind deutsch geschrieben (H, B, Fis, Es), geprüft wird mit Schalter „Deutsch“ an.
Ohne Bibliotheken (Edge über das DevTools-Protokoll). Aufruf: python werkzeuge/hilfe_pruefen.py [Pfad zu index.html]
Exitcode 0 = alles lesbar, 1 = mindestens ein Beispiel nicht, 2 = Edge nicht gefunden oder App lädt nicht.
"""
import base64, json, os, socket, struct, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / 'pentatonik' / 'index.html'
EDGE = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
        r'C:\Program Files\Microsoft\Edge\Application\msedge.exe']


class WS:
    """Kleinster WebSocket-Client für das DevTools-Protokoll."""
    def __init__(self, url):
        host, rest = url[5:].split('/', 1)
        h, p = host.split(':')
        self.s = socket.create_connection((h, int(p)))
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall(f'GET /{rest} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                       f'Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n'.encode())
        buf = b''
        while b'\r\n\r\n' not in buf:
            buf += self.s.recv(1)
        self.id = 0

    def _rx(self, n):
        b = b''
        while len(b) < n:
            b += self.s.recv(n - len(b))
        return b

    def call(self, method, **params):
        self.id += 1
        b = json.dumps({'id': self.id, 'method': method, 'params': params}).encode()
        m, n = os.urandom(4), len(b)
        hdr = bytes([0x81]) + (bytes([0x80 | n]) if n < 126 else bytes([0x80 | 126]) + struct.pack('>H', n)
                               if n < 65536 else bytes([0x80 | 127]) + struct.pack('>Q', n))
        self.s.sendall(hdr + m + bytes(c ^ m[i % 4] for i, c in enumerate(b)))
        while True:
            h = self._rx(2)
            n = h[1] & 127
            if n == 126:
                n = struct.unpack('>H', self._rx(2))[0]
            elif n == 127:
                n = struct.unpack('>Q', self._rx(8))[0]
            r = json.loads(self._rx(n).decode('utf-8', 'replace'))
            if r.get('id') == self.id:
                return r.get('result', r.get('error'))


def auswerten(ws, ausdruck):
    r = ws.call('Runtime.evaluate', expression=ausdruck, returnByValue=True, awaitPromise=True)
    if 'exceptionDetails' in r:
        raise RuntimeError(r['exceptionDetails'].get('exception', {}).get('description', r['exceptionDetails']))
    return r.get('result', {}).get('value')


# Läuft in der App: liefert [{ hilfe, beispiel, fehler }] für jedes geprüfte Beispiel
PRUEFUNG = r"""(() => {
  state.german = true; render();
  const T = TEXTE.folge, ergebnis = [];
  const meldungFalsch = [T.kapoSo, T.kapoFalsch, T.kapoWartet, T.taktartSo];
  const feld = document.querySelector('.folge-text'), meldung = document.querySelector('.folge-meldung');
  // wie getippt: erst „input“ (die App liest den Text), dann Enter
  const tippe = (el, text) => { el.value = text; el.dispatchEvent(new Event('input', { bubbles: true })); };
  const enter = el => el.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true, cancelable: true }));
  for (const [beispiel] of TEXTE.hilfe.folge.zeilen) {
    tippe(feld, ''); feld.dispatchEvent(new Event('change'));          // neue Folge (auch die Wahl zum Kleinbuchstaben)
    meldung.textContent = '';
    tippe(feld, beispiel); enter(feld);
    const fehler = [], a = Akkordfolge.analyse(), akk = Akkordfolge.akkorde();
    fehler.push(...a.fehler);
    if (meldungFalsch.includes(meldung.textContent)) fehler.push(meldung.textContent);
    if (!akk.length) fehler.push('kein Akkord gelesen');
    akk.filter(x => !x.ok).forEach(x => fehler.push(`nicht lesbar: ${x.name}`));
    ergebnis.push({ hilfe: 'folge', beispiel, fehler, ergebnis: feld.value });
  }
  tippe(feld, ''); feld.dispatchEvent(new Event('change'));
  // Schlagmuster (Umbau Stufe 5b): jedes Beispiel ganz (Leerzeichen sind Luftschläge), gelesen wie im Feld
  for (const [beispiel] of TEXTE.hilfe.muster.zeilen) {
    const m = musterLesen(beispiel, '4/4');
    ergebnis.push({ hilfe: 'muster', beispiel, fehler: m.fehler ? [m.fehler] : [], ergebnis: m.fehler ? '' : m.zellen.length + ' Felder' });
  }
  // Bass (BT-1, Änderung 1 zu PR #26): jedes Beispiel ganz, gelesen wie im Feld „Töne“ bzw. „Rhythmus“ (bassEingabe)
  for (const [beispiel] of TEXTE.hilfe.bass.zeilen) {
    const b = bassEingabe(beispiel, '4/4');
    ergebnis.push({ hilfe: 'bass', beispiel, fehler: b.fehler ? [b.fehler] : [],
                    ergebnis: b.fehler ? '' : b.art === 'toene' ? b.toene.length + ' Töne' : b.zellen.length + ' Felder (' + b.art + ')' });
  }
  // Schlagzeug (BT-2): jedes Beispiel ganz, gelesen wie im Feld „Eigener Groove“ (grooveLesen)
  for (const [beispiel] of TEXTE.hilfe.groove.zeilen) {
    const g = grooveLesen(beispiel, '4/4');
    ergebnis.push({ hilfe: 'groove', beispiel, fehler: g.fehler ? [g.fehler] : [],
                    ergebnis: g.fehler ? '' : g.spuren.join('+') + ', ' + g.felder + ' Felder' });
  }
  const name = $('cNameIn');
  for (const [zeile] of TEXTE.hilfe.akkordname.zeilen)
    for (const beispiel of zeile.trim().split(/\s+/)) {
      tippe(name, beispiel); enter(name);
      const p = parseChordName(state.cName);
      ergebnis.push({ hilfe: 'akkordname', beispiel, fehler: p.error === undefined ? [] : [p.error || 'leer'], ergebnis: state.cName });
    }
  // Artikel: kein ``` im dargestellten Ergebnis, je Codeblock ein <pre> (Befund 1 zu PR #22)
  for (const a of WISSEN) {
    const html = mdArtikel(a.text), fehler = [];
    const bloecke = Math.floor(a.text.split('\n').filter(l => /^```/.test(l.trim())).length / 2);
    const pre = (html.match(/<pre>/g) || []).length;
    if (html.includes('```')) fehler.push('``` im Ergebnis');
    if (pre !== bloecke) fehler.push(`${pre} Codeblöcke dargestellt statt ${bloecke}`);
    ergebnis.push({ hilfe: 'artikel', beispiel: a.datei.replace(/\.md$/, '').slice(0, 16), fehler, ergebnis: bloecke ? bloecke + (bloecke === 1 ? ' Codeblock' : ' Codeblöcke') : 'ohne Codeblock' });
  }
  return ergebnis;
})()"""


def main():
    app = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else APP
    edge = next((e for e in EDGE if os.path.exists(e)), None)
    if not edge:
        print('Edge nicht gefunden:', ' bzw. '.join(EDGE))
        return 2
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        port = s.getsockname()[1]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profil:
        p = subprocess.Popen([edge, '--headless=new', '--disable-gpu', '--no-first-run', f'--remote-debugging-port={port}',
                              f'--user-data-dir={profil}', app.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
                print('Die App lädt nicht:', app)
                return 2
            ergebnis = auswerten(ws, PRUEFUNG)
        finally:
            p.terminate()
            try:
                p.wait(10)
            except subprocess.TimeoutExpired:
                p.kill()
    falsch = [e for e in ergebnis if e['fehler']]
    for e in ergebnis:
        zeichen = 'FEHLER' if e['fehler'] else 'ok    '
        print(f"{zeichen} {e['hilfe']:<10} {e['beispiel']:<16} → {e['ergebnis']}" + (f"   ({'; '.join(e['fehler'])})" if e['fehler'] else ''))
    print(f"{len(ergebnis)} Beispiele geprüft, {len(falsch)} nicht lesbar")
    return 1 if falsch else 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
