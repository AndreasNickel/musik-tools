# musik-tools

Kleine Werkzeuge rund ums Musikmachen – reines HTML/CSS/JavaScript, kein Build, offline-fähig.

Veröffentlicht über GitHub Pages: https://andreasnickel.github.io/musik-tools/

## Skalen & Akkorde – Griffbrett (`pentatonik/`)

Skalen (u. a. Pentatonik mit Positionen/Boxen) und Akkorde auf dem Gitarrengriffbrett,
Akkorderkennung aus Griff oder Name. Einstellungen werden im Browser gespeichert (localStorage).

- App: https://andreasnickel.github.io/musik-tools/pentatonik/

### Reiter „Akkorde“

Eingabe auf vier Arten: **Baukasten**, **Akkordname**, **Töne eingeben**, **Griff eingeben**.

- **Akkordname:** z. B. `F2`, `Csus4`, `D°`, `D°7`, `Am7`, `Cmaj7`, `G7`, `C/E`, `C6/9`, `Cm7b5`, `C7(♭9)`.
  `F2` gilt als Fsus2, Fadd9 steht als zweite Deutung daneben. `°` = verminderter Dreiklang,
  `°7` = verminderter Septakkord, `13` = 7, 9 und 13 (ohne 11), `Cmaj`/`CM` = Dur, `CΔ` = Cmaj7.
  Mit dem Schalter „Deutsch“ gilt `H` = h und `B` = b (B♭); `Fis`, `Es`, `As` gehen immer.
  Der Name wird über dieselbe Akkorderkennung wie die anderen Eingaben gedeutet; angezeigt wird
  deren Schreibweise (z. B. `C-7` → Cm7). Was nicht verstanden wird, gibt eine Meldung.
- **Griffe:** Unter dem Akkord (außer bei „Griff eingeben“) stehen spielbare Griffe, nach Lage
  sortiert („offen“, „1. Bund“ …), je Lage höchstens zwei. Ein Klick zeigt nur diesen Griff, die
  übrigen Akkordtöne bleiben blass sichtbar; „alle Töne“ oder ein zweiter Klick zeigt wieder alle.
  Regeln: ein Ton pro Saite, gedämpfte Saiten nur am Rand, höchstens 4 Bünde Spannweite
  (Leersaiten zählen nicht), mindestens 4 klingende Saiten, höchstens 4 Finger (Barré über den
  tiefsten Bund zählt als einer, darunter keine Leersaite), alle Akkordtöne außer der reinen
  Quinte müssen erklingen, der tiefste Ton ist der Basston. „offen“ = mit Leersaiten, gegriffen
  höchstens bis zum 4. Bund; sonst ist die Lage der tiefste gegriffene Bund. Die Griffe richten
  sich nach der gewählten Stimmung und Bundzahl.

### iPad einrichten

1. Den App-Link in **Safari** öffnen.
2. Teilen-Symbol → „Zum Home-Bildschirm“.
3. Die App einmal vom Home-Bildschirm starten (mit Internet) – danach läuft sie offline.

Neue Versionen lädt die App bei Internetverbindung im Hintergrund und übernimmt sie beim
**nächsten** Start. Die Home-Bildschirm-App hat einen eigenen Speicher, getrennt von Safari.

### Aufbau

| Datei | Zweck |
|---|---|
| `index.html` | die App (alles in einer Datei) |
| `manifest.webmanifest` | Name, Icon, Vollbild-Start für den Home-Bildschirm |
| `sw.js` | Service Worker: Offline-Betrieb, Updates beim nächsten Start (Aufbau wie Setlist-Tool) |
| `icons/` | App-Icons (192, 512, maskable 512, apple-touch 180) |

Neue Dateien der App müssen in `sw.js` (Liste `DATEIEN`) eingetragen werden.
Cache-Namen in `sw.js` müssen je App eindeutig sein, weil sich alle Apps unter
`andreasnickel.github.io` einen Speicher teilen.

## Lokal starten

```
python -m http.server 8000
```

Dann `http://localhost:8000/pentatonik/` öffnen. Auf `localhost` gilt „Netz zuerst“,
Änderungen sind also sofort sichtbar.

Getestet: Chromium-Browser (Windows) und iPad-Safari. Akkordname und Griffliste (07.12.2026):
Edge (Windows), automatisch über eine Testseite; iPad-Safari noch nicht.
