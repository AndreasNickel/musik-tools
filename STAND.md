# Stand musik-tools

Stand: 07.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz | siehe Block | `pentatonik/` |

## Unterbrochen

### Skalen & Akkorde – Griffe nach Lage und Eingabe per Akkordname
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde
- **Seit:** 07.12.2026 · **Zuletzt:** 07.12.2026
- **Schlagworte:** Akkorde, Griffe, Lagen, Voicings, Akkordsymbol
- **Ziel:** Im Reiter „Akkorde“ sieht man spielbare Griffe eines Akkords nach Lage statt aller
  Akkordtöne auf einmal, und man kann einen Akkord direkt über seinen Namen eingeben
  (z. B. `F2`, `D°`, `C/E`)
- **Fertig, wenn:**
  - Neuer Eingabemodus „Akkordname“ neben Baukasten, Töne eingeben, Griff eingeben
  - Testfälle Akkordname: `F2` → Fsus2, Fadd9 als zweiter Vorschlag; `Csus4`; `D°` →
    verminderter Dreiklang; `D°7` → verminderter Septakkord; `C/E` → Basston E; `Am7`,
    `Cmaj7`, `G7`; mit Schalter „Deutsch“: `H7` = H-Dur mit Septime, `B` = B♭, `Fism` bzw.
    `F#m` = Fis-Moll; Unsinn wie `X9` gibt eine verständliche Meldung statt eines Fehlers
  - Griffliste für den aktuellen Akkord (aus jedem Eingabemodus außer „Griff eingeben“),
    sortiert nach Lage (tiefster gegriffener Bund), Bezeichnung z. B. „offen“, „1. Bund“,
    „5. Bund“; Klick zeigt genau diesen Griff auf dem Griffbrett, die übrigen Akkordtöne
    bleiben blass sichtbar
  - Plausibel geprüft: C-Dur zeigt den offenen C-Griff, F-Dur den Barré-Griff im 1. Bund,
    Fsus2 und Csus4 liefern spielbare Griffe; kein Griff überschreitet die Spannweite
  - Funktioniert in Chromium (Windows) und iPad-Safari; Offline-Betrieb bleibt erhalten (neue
    Version in `sw.js` übernommen); README beschreibt die neuen Funktionen
- **Grenzen:** App bleibt eine einzelne Datei ohne externe Bibliotheken; Reiter „Skalen“ und
  die bestehenden Eingabemodi verhalten sich unverändert; gespeicherte Einstellungen
  (localStorage) dürfen nicht verloren gehen
- **Punkte:**
  - [x] Entscheidungen im Chat (07.12.2026): eigener Modus „Akkordname“ (kein gemeinsames Feld
        mit „Töne eingeben“, weil z. B. `E` sonst mehrdeutig ist); `F2` primär als sus2, add9 als
        Alternative; `°` = verminderter Dreiklang, `°7` = verminderter Septakkord;
        Slash-Akkorde unterstützt; deutsche Namen folgen dem vorhandenen Schalter
  - [x] Entscheidung im Chat (07.12.2026): Lagen als **konkrete Griffe** (Variante B), nicht
        als bloßes Bundfenster; übrige Akkordtöne blass im Hintergrund
  - [ ] Akkordname-Eingabe bauen
  - [ ] Griffberechnung und Griffliste bauen
  - [ ] Testen (Testfälle oben), README und `sw.js` nachziehen
- **Nächster Handgriff:** Auftrag ausführen
- **Wo:** `pentatonik/index.html`, `pentatonik/sw.js`, `pentatonik/README.md`, `README.md`
- **Nicht gesichert:** –
- **Chats:** https://claude.ai/chat/f6239a54-6cce-4100-a2ce-972dac427489
- **Auftrag:**
  Zuerst die Dateien unter „Nicht gesichert“ committen (Kleinigkeit, direkt auf `main`).
  Dann die Aufgabe nach Ziel, „Fertig, wenn“ und Grenzen umsetzen. Regeln für Griffe als
  Ausgangspunkt (Feinheiten sind Umsetzung, auffällige Abweichungen nennen): ein Ton pro
  Saite oder gedämpft; gedämpfte Saiten nur am Rand des Griffs (Bass- oder Diskantseite),
  nicht in der Mitte; Spannweite höchstens 4 Bünde ohne Leersaiten; Leersaiten erlaubt;
  mindestens 4 klingende Saiten; Grundton und Terz (bei sus die 2 bzw. 4) und ggf. Septime
  müssen enthalten sein, die Quinte darf fehlen; tiefster Ton ist der Basston des Akkords
  (bei Slash-Akkord der angegebene Bass). Pro Lage nur die besten Griffe zeigen, damit die
  Liste übersichtlich bleibt. Akkordnamen über die vorhandene Erkennung (`analyzeChord`,
  `recognize`) gegenprüfen, statt eine zweite Namenslogik aufzubauen. Eine neue Frage zum
  Was oder Warum in „Fragen an den Chat“ schreiben.
- **Fragen an den Chat:**
