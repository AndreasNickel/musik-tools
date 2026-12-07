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
  `°7` = verminderter Septakkord (symmetrisch: D°7 zeigt die Deutungen D°7, F°7, As°7, H°7, ohne
  Schrägstrich; Töne ohne Ces/Eses, die verminderte Septime heißt „°7“), `13` = 7, 9 und 13 (ohne 11), `Cmaj`/`CM` = Dur, `CΔ` = Cmaj7.
  Mit dem Schalter „Deutsch“ gilt `H` = h und `B` = b (B♭); `Fis`, `Es`, `As` gehen immer.
  Der Name wird über dieselbe Akkorderkennung wie die anderen Eingaben gedeutet; angezeigt wird
  deren Schreibweise (z. B. `C-7` → Cm7). Was nicht verstanden wird, gibt eine Meldung.
- **Griffe:** Unter dem Akkord (außer bei „Griff eingeben“) stehen spielbare Griffe, nach Lage
  sortiert („offen“, „1. Bund“ …). Ein Klick zeigt nur diesen Griff, die übrigen Akkordtöne
  bleiben blass sichtbar; „alle Töne“ oder ein zweiter Klick zeigt wieder alle. Die ungewohnten
  Griffe (siehe unten) sind eingeklappt hinter „weitere Griffe (n)“; der Zustand wird gespeichert.
  **Blättern:** ◀ ▶ neben dem Akkordnamen, am Laptop auch die Pfeiltasten ← → (nicht, solange ein
  Eingabe- oder Auswahlfeld aktiv ist). Reihenfolge: „alle Töne“, dann die sichtbaren Griffe der
  Liste; kein Umlauf, am Anfang bzw. Ende ist der Knopf ausgegraut. Wird beim Zuklappen ein
  ungewohnter Griff unsichtbar, springt die Anzeige auf „alle Töne“.
  **Filter** (beide gespeichert, gelten auch für ★-Griffe und für ◀ ▶):
  - **Basston:** Knöpfe Grundton, Terz (bei sus „Vorhalt“), Quinte, Septime und die Optionstöne
    des Akkords, mehrfach wählbar, Standard nur Grundton. Die Auswahl gilt für alle Akkorde; fehlt
    ein gewählter Ton im Akkord, bleibt er ohne Wirkung; der letzte wirksame Knopf lässt sich nicht
    abwählen. Griffe mit anderem Bass heißen mit Bass, z. B. „C/E · 1. Umkehrung“ (Terz 1.,
    Quinte 2., Septime 3.; bei 9, 11, 13 im Bass nur der Slash-Name). Bei einem vorgegebenen Bass
    (`C/E`, Fremdbass im Baukasten) gibt es die Knöpfe nicht.
  - **Lage:** alle, offen–4., 5.–8., 9.–12., ab 12. Bund, mehrfach wählbar; „alle“ hebt die
    Bereiche auf, ohne Bereich gilt „alle“. Ein Griff im 12. Bund gehört zu „9.–12.“ und „ab 12.“.
  **Eigene Bewertung:** Für den gewählten Griff ★ (gut, steht vorn und ist immer sichtbar) oder ✕
  (ausblenden; „ausgeblendet (n)“ zeigt sie wieder, ✕ holt einen zurück). Nochmal tippen hebt die
  Bewertung auf. Sie gilt je Akkord (Stimmung, Grundton, Töne, Bass, nicht die Schreibweise) und
  Griff und liegt im localStorage, also je Gerät und Browser getrennt.
  **CAGED-Formen:** In Standardstimmung tragen Dur- und Moll-Griffe den Formnamen (z. B.
  „2. Bund · D-Form“), wenn jede klingende Saite zur verschobenen offenen Vorlage passt
  (Teilgriffe ab 4 Saiten). Vorlagen Dur `x 3 2 0 1 0`, `x 0 2 2 2 0`, `3 2 0 0 0 3`, `0 2 2 1 0 0`,
  `x x 0 2 3 2`; Moll `x 3 1 0 1 x`, `x 0 2 2 1 0`, `3 1 0 0 3 3`, `0 2 2 0 0 0`, `x x 0 2 3 1`.
  CAGED-Formen gelten als gebräuchlich; fehlt eine in der Auswahl, wird sie ergänzt. Für sie gilt
  die Fingerregel „gleicher Bund mit höherem dazwischen nur als Barré“ nicht (sonst fiele die
  D-Form `x x 2 4 5 4` heraus).
  Regeln:
  - ein Ton pro Saite, kein Ton doppelt im Einklang (Oktaven erlaubt), gedämpfte Saiten nur am Rand, höchstens 4 Bünde Spannweite (Leersaiten
    zählen nicht), mindestens 4 klingende Saiten, der tiefste Ton ist der Basston
  - höchstens 4 Finger: ein Barré über den tiefsten Bund zählt als einer (darunter keine
    Leersaite); gleicher Bund mit einem höheren Bund dazwischen geht nur so
  - Pflicht sind Grundton, Terz (bzw. 2/4 bei sus), Septime und der Ton aus dem Namen (add9 → 9);
    weglassen darf man die reine Quinte, bei 13er-Akkorden auch 9 und 11, bei 11er-Akkorden die 9
  - **ungewohnte Griffe** stehen hinten, gestrichelt, hinter „weitere Griffe (n)“: Griffe, die nur mit dem
    **Daumen** auf der tiefen E-Saite gehen (Zusatz „Daumen“, zählt nicht als Finger), nur mit einem
    **flachen Finger** über benachbarte Saiten im selben Bund (z. B. `2 2 4 4 5 5`), oder mit zwei
    und mehr gedämpften hohen Saiten
  - je Lage (und Basston) höchstens zwei gebräuchliche und drei ungewohnte Griffe; ein Griff, der nur ein
    gezeigter mit weniger Saiten ist, entfällt (deshalb erscheint F `1 0 3 2 1 x` als
    `1 0 3 2 1 1 · Daumen`)

  „offen“ = mit Leersaiten, gegriffen höchstens bis zum 4. Bund; sonst ist die Lage der tiefste
  gegriffene Bund. Die Griffe richten sich nach der gewählten Stimmung und Bundzahl.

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
