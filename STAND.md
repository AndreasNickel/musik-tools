# Stand musik-tools

Stand: 15.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop und iPad getestet; Nacharbeit Stufe 1 und Umbau Stufe 2 „Akkord Einfach“ (gängige Akkorde, senkrechtes Griffbild, Fingersatz, Ansichtsstufen) gemergt (PR #12, #13, 15.12.2026), Laptop getestet | Andreas: iPad-Test Stufe 2 (Testanleitung PR #13), dann archivieren | `pentatonik/` |

## Geplant

## Unterbrochen

### Skalen & Akkorde – Umbau Stufe 2 – Akkord Einfach
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 15.12.2026 · **Zuletzt:** 15.12.2026
- **Schlagworte:** Umbau, Anfänger, Fingersatz, senkrechtes Griffbild, Ansichtsstufe, Griffstil, Lagerfeuer
- **Ziel:** Der Einstieg „Akkord“ ist für Anfänger (P2) brauchbar: Akkord antippen oder eintippen,
  senkrechtes Griffbild wie im Liederbuch mit Fingersatz, leichtere Form, anhören. Die
  Ansichtsstufe blendet erstmals wirklich etwas aus. Anforderungen B-01 bis B-06 und B-11 aus
  `docs/anforderungen.md`; Skizze https://claude.ai/artifact/6RtvUEwqQXit24FZnwotMS (Bildschirm 1)
- **Fertig, wenn:**
  - **Daten:** `docs/griffe-gaengig.md` (vom Chat geschrieben, von Andreas bestätigt) wird wie die
    anderen Texte per Skript in die App eingebettet (Griff, Finger, Leichter, Liste ★, Hinweis).
    Die App berechnet hier nichts, sie zeigt, was in der Datei steht. Bei der Einbettung prüfen:
    jeder Griff ergibt die Töne seines Akkords, jede Fingerzahl passt zu einem gegriffenen Bund
    (Meldung statt stillem Übergehen)
  - **Senkrechtes Griffbild** (Saiten senkrecht, tiefe E-Saite links, Sattel oben, 4–5 Bünde, ab
    dem 2. Bund mit Bundangabe „3.“ usw. neben dem Bild; `x` und `○` über den Saiten), eigene
    Zeichenfunktion über die Weiche `koord()` bzw. eine entsprechende für die senkrechte Ansicht
  - **Umschalter „Im Griffbild zeigen: Finger | Ton“** (gespeichert):
    - Finger: Fingerzahl im Punkt; Barré als Balken mit der Zahl; Legende 1 Zeigefinger … 4 kleiner
      Finger, ○ leer anschlagen, × nicht anschlagen. Ohne Fingersatz (Griff nicht in der Tabelle):
      leere Punkte und der Hinweis „Fingersatz nur für gängige Griffe“
    - Ton: Punkt nach der Rolle des Tons gefärbt und mit der Zahl beschriftet: 1 Grundton orange,
      3 Terz blau, 5 Quinte grün, 7 Septime violett; übrige Töne (2, 4, 6, 9, 11, 13) dunkelgrau
      mit ihrer Zahl. Leersaiten als Ring in der Farbe mit Zahl. Farben deutlich verschieden hell
      (Farbschwäche). Dieselben Farben gelten künftig überall für Akkordtöne (Entscheidung in
      `docs/anforderungen.md`, Abschnitt 6)
  - **Leichte Form** neben der vollen Form (beide senkrecht), Überschriften „Leichte Form“ /
    „Volle Form“, je eine kurze Zeile aus dem Hinweis. Leichte Formen mit anderem tiefstem Ton heißen
    „leichte Form von C“, nicht C/E
  - **Andere Fingersätze** aus dem Hinweis als Text unter dem Griffbild
  - **Liste „gängige Akkorde“** zum Antippen: die 17 mit ★, als große Knöpfe (mind. 44 px), in der
    Reihenfolge der Datei; Schreibweise nach „Deutsch“
  - **Griffstil** „Lagerfeuer | Standard“ (gespeichert, Start „Lagerfeuer“): Lagerfeuer zeigt nur die
    Griffe aus der Tabelle; Standard die heute berechneten Griffe (mit senkrechtem Griffbild, ohne
    Fingersatz). Steht ein Akkord nicht in der Tabelle, zeigt „Lagerfeuer“ den ersten Standard-Griff
    mit dem Hinweis. „Band“ und „Dreiklänge“ kommen später (nicht als Knopf zeigen)
  - **Anhören:** „Anschlag“ und „Ton für Ton“ für den gezeigten Griff (vorhandene Funktion über die
    Weiche „Instrument“), Mitleuchten im senkrechten Griffbild
  - **Ansichtsstufen im Einstieg „Akkord“** (erstmals wirksam, über die Kennzeichnung `data-ab`):
    - **Einfach:** Namen eintippen, Liste gängiger Akkorde, Griffstil, senkrechtes Griffbild mit
      Finger/Ton, leichte Form, andere Fingersätze, Anhören, „weitere Griffe“ (blättert durch die
      Griffe des Griffstils)
    - **Mehr:** dazu Griffbrett, Griffliste mit Lage-Filter, ★/✕, Überlagerung, „Akkord erklärt“
    - **Alles:** dazu Baukasten, Töne eingeben, Griff eingeben, Basston-Filter, Akkordlehre, Regeln
    - Die anderen Einstiege bleiben in jeder Stufe wie bisher (kommt in späteren Stufen)
    - Wechsel der Stufe verliert keinen Zustand (gewählter Akkord, Griff, Filter bleiben)
  - **Start:** Neue Nutzer starten im Einstieg „Akkord“ mit „Einfach“; wer schon eine Stufe
    gespeichert hat, behält sie
  - Funktioniert in Edge und iPad-Safari (iPad quer und hoch), offline; README ergänzt
- **Grenzen:** kein berechneter Fingersatz (nur Tabelle), keine Griffstile „Band“/„Dreiklänge“,
  kein Kapo, keine Änderungen an „Lied“ und „Griffbrett lernen“ außer gemeinsamen Teilen
- **Punkte:**
  - [x] Entscheidungen im Chat (15.12.2026, Andreas): Fingersatz fest hinterlegt (Variante A) statt
        berechnet; Tabelle `docs/griffe-gaengig.md` mit 38 Griffen, 17 in der kurzen Liste; A mit
        2 1 3; andere Fingersätze werden erwähnt; leichte Formen heißen „leichte Form von …“;
        Aufteilung der Ansichtsstufen wie unter „Fertig, wenn“; Griffstile zunächst Lagerfeuer und
        Standard; Start neuer Nutzer in „Einfach“; Umschalter Finger/Ton mit Farben je Rolle
  - [x] Umsetzen (Claude Code, 15.12.2026): PR #13, Branch `akkord-einfach`. Tabelle als Block
        `mdGriffe` eingebettet, neues Prüfskript `werkzeuge/griffe_pruefen.py` läuft beim Einbetten
        mit (38 Akkorde, 0 Meldungen; Hinweis: C7 ohne Quinte, erlaubt wie bei den Griffregeln der
        App). Einstieg „Akkord“: Liste gängiger Akkorde, Griffstil Lagerfeuer/Standard, senkrechtes
        Griffbild über `koordSenk()` mit Finger/Ton (Barré-Balken, Bundangabe, Farben `--r1` … `--rx`),
        leichte Form, andere Fingersätze, „Weitere Griffe“, Mitleuchten. Ansichtsstufen wirken im
        Einstieg „Akkord“ (`data-ab`, neu `data-ab-akkord` für gemeinsame Teile, `data-nur`); Lied
        unverändert. Neue Nutzer starten in „Akkord“ mit „Einfach“ und C. Edge automatisch geprüft
        (alle 38 Griffe, Stufen ohne Zustandsverlust, Kern mit „Standard“/„Alles“ unverändert,
        8 803 Fälle), Bildschirmfotos 1280/1180/820 px. README und Steckbrief ergänzt
  - [x] Testversuch Andreas (15.12.2026, 21:40): Die App startete in „Alles“ ohne die neuen Teile,
        „Einfach“ änderte nichts. Ursache: lokal war `main` ausgecheckt (`.git/HEAD`), Andreas hat
        also den alten Stand über `file:///D:/Dev/musik-tools/pentatonik/index.html` geöffnet. Kein
        Fehler in PR #13
  - [x] Fragen 1–5 beantwortet (Chat, 15.12.2026):
        1. **17 ist richtig**, „18“ war ein Zählfehler des Chats (Datei und `docs/anforderungen.md`
           korrigiert)
        2. Passt so: Griffliste in „Mehr“ zeigt weiter alle berechneten Griffe, der Tabellengriff ist
           gewählt
        3. Passt so: Tabelle nur in Standardstimmung und ohne anderen Basston
        4. Passt so: weggelassene reine Quinte erlaubt, als Hinweis im Prüfskript
        5. Passt so: „Ton für Ton“ in „Einfach“, sonst „Arpeggio“
  - [x] Testbranch (Claude Code, 15.12.2026): `docs/griffe-gaengig.md` (17 ★) neu eingebettet,
        Testanleitungen von PR #12 und #13 mit Schritt 0 (Branch und sichtbares Merkmal),
        `akkord-einfach` lokal ausgecheckt und bleibt es bis zum Test
  - [x] Test durch Andreas am Laptop (15.12.2026, PR #13 mit PR #12): erfolgreich. Wunsch:
        **andere Fingersätze zusätzlich als Griffbild.** Entscheidung (Chat, 15.12.2026, Andreas):
        Jeder andere Fingersatz aus dem Hinweis erscheint als eigenes senkrechtes Griffbild mit der
        Überschrift „Anderer Fingersatz“ und der kurzen Erläuterung aus dem Hinweis (bei G „praktisch,
        wenn danach C kommt“), **rechts** neben den vorhandenen Griffbildern, in allen Ansichtsstufen
        (auch „Einfach“). Bei „Ton“ zeigen alle Griffbilder dasselbe; der Umschalter wirkt auf alle.
        Die Textzeile mit den anderen Fingersätzen entfällt. Bei wenig Platz umbrechen (iPad hoch)
  - [x] Wunsch umgesetzt (Claude Code, 15.12.2026, auf `akkord-einfach`, Commit `08fe785`): je
        anderer Fingersatz ein Griffbild „Anderer Fingersatz“ (derselbe Griff, Finger aus dem
        Hinweis, Erläuterung aus der Klammer darunter); Reihenfolge nach Andreas „Volle Form“,
        „Anderer Fingersatz“, „Leichte Form“; Textzeile entfällt; Prüfskript prüft die anderen
        Fingersätze mit. Edge automatisch (G, A, Em, C; „Ton“ auf allen Bildern), Kern und bisherige
        Tests unverändert, Bildschirmfotos 1280/820 px. README und Testanleitung (Schritt 4, 4a) ergänzt
  - [x] Test durch Andreas am Laptop (15.12.2026): passt. PR #13 gemergt (15.12.2026, Merge-Commit
        `e4e3edb`), PR #12 danach ebenfalls (Inhalt schon in #13, `main` unverändert, `4cf97c4`);
        GitHub Pages gebaut, veröffentlichte Datei gleich `main`
  - [ ] Test durch Andreas auf dem iPad (quer und hoch, Testanleitung PR #13; Home-Bildschirm-App
        lädt den neuen Stand beim übernächsten Start)
- **Nächster Handgriff:** Andreas: iPad-Test nach der Testanleitung von PR #13; danach beide Blöcke
  (Stufe 2, Nacharbeit) archivieren
- **Wartet auf Andreas:** iPad-Test
- **Wo:** `main` (PR #13 und #12 gemergt; Branches `akkord-einfach`, `nacharbeit-stufe1` bestehen noch), `pentatonik/index.html`, `docs/griffe-gaengig.md`,
  `werkzeuge/akkordtypen_einbauen.py`, `werkzeuge/griffe_pruefen.py`, `README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:** (beantwortet, siehe Punkte)
  1. **Liste ★: 17 statt 18.** In `docs/griffe-gaengig.md` tragen 17 Akkorde ein ★ (Dur C D E F G A,
     Moll Am Dm Em Hm, 7 A7 H7 C7 D7 E7 G7, dazu Fmaj7); hier und in den Entscheidungen der Datei
     steht 18. Die App zeigt die 17 aus der Datei. Fehlt einer, oder ist „18“ falsch?
  2. **Lagerfeuer und Griffliste:** „Lagerfeuer zeigt nur die Griffe aus der Tabelle“ ist so umgesetzt:
     Griffbild und „Weitere Griffe“ zeigen nur den Tabellengriff; ein neuer Akkord wählt ihn auch in
     der Griffliste von „Mehr“, die Liste zeigt aber weiter alle berechneten Griffe (sonst wären
     Lage-Filter und ★/✕ bei Lagerfeuer leer). Passt das?
  3. **Nur Standardstimmung, nur Grundstellung:** Die Tabelle gilt nur in Standardstimmung und ohne
     anderen Basston (C/E nimmt nicht den C-Griff); sonst zeigt „Lagerfeuer“ den ersten Standard-Griff
     mit Hinweis. Passt das?
  4. **Quinte weggelassen:** C7 `x 3 2 3 1 0` hat kein G. Das Prüfskript erlaubt eine weggelassene
     reine Quinte (wie die Griffregeln der App) und zeigt sie als Hinweis. Passt das, oder soll die
     Tabelle für jeden Griff alle Töne verlangen?
  5. **„Ton für Ton“:** In „Einfach“ heißt „▶ Arpeggio“ im Einstieg „Akkord“ „▶ Ton für Ton“ (B-11,
     keine Fachbegriffe); in „Mehr“, „Alles“ und im Lied weiter „Arpeggio“. Passt das?

### Skalen & Akkorde – Nacharbeit Umbau Stufe 1
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 15.12.2026 · **Zuletzt:** 15.12.2026
- **Schlagworte:** Nachschlagewerk, Texte, Moll-Blues, Schreibweise
- **Ziel:** Die beiden offenen Fragen an den Chat aus dem archivierten Block „Umbau Stufe 1“
  (`ARCHIV.md`) sind beantwortet und eingebaut
- **Punkte:**
  - [x] Antworten des Chats (15.12.2026):
        1. `docs/wissen/typische-akkordfolgen.md`, Abschnitt 9: „Moll-Blues“ in der Aufzählung der
           Vorlagen ergänzt; Punkt 3 beschreibt jetzt den richtigen Weg (Skala in „Griffbrett
           lernen“ wählen, im Einstieg „Akkord“ die Überlagerung einschalten)
        2. **Moll-Blues in Es-Moll mit `Ces7`:** bleibt so. Ces ist als ♭VI von es-Moll richtig und
           passt zu den Stufen; gilt wie Entscheidung q) (ungewohnte Namen bleiben, mit klingendem
           Ton). Wo der Akkordname groß steht (Einstieg „Lied“ unter der Folge), wie in „Akkord
           erklärt“ den klingenden Namen dazuschreiben: „Ces7 (klingend H7)“; in der Akkordreihe
           selbst nur `Ces7` (zu wenig Platz)
  - [x] Text einbauen (`python werkzeuge/akkordtypen_einbauen.py`) und „klingend“ beim Akkordnamen im
        Lied (Claude Code, 15.12.2026): PR #12, Branch `nacharbeit-stufe1`. Großer Akkordname im
        Einstieg „Lied“ mit klingendem Namen bei ungewohntem Grund- oder Basston („Ces7 (klingend
        H7)“, international „C♭7 (klingend B7)“), klein und grau; Akkordreihe und Einstieg „Akkord“
        unverändert. Edge automatisch geprüft, Kern und bisherige Tests unverändert, 820 px passt.
        README ergänzt
  - [x] Kurzer Test durch Andreas am Laptop (15.12.2026, zusammen mit PR #13): passt. Gemergt mit
        PR #13 (`e4e3edb`), PR #12 danach als gemergt geschlossen (`4cf97c4`)
- **Nächster Handgriff:** mit dem Block „Umbau Stufe 2“ archivieren (nach dem iPad-Test dort)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #12 gemergt; Branch `nacharbeit-stufe1` besteht noch), `pentatonik/index.html`, `docs/wissen/typische-akkordfolgen.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Griffe nach Lage und Eingabe per Akkordname
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 14.12.2026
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
  - [x] Gebaut und in Edge (Windows) getestet (07.12.2026, Claude Code), Branch
        `akkordname-griffe`: Modus „Akkordname“, Griffliste nach Lage, Klick zeigt den Griff,
        übrige Akkordtöne blass; alle Testfälle aus „Fertig, wenn“ bestanden (automatisch über
        eine Testseite); 471 Griffe aus 18 Akkorden in Standard und Drop D ohne Regelverstoß;
        Reiter „Skalen“ und die alten Eingabemodi zeichnen genau wie auf `main`; gespeicherte
        Einstellungen bleiben. `sw.js` unverändert: Die Update-Prüfung vergleicht den Inhalt aller
        Dateien, die geänderte `index.html` wird also erkannt; neue Dateien gibt es nicht.
        Regeln ergänzt (Umsetzung): höchstens 4 Finger, Barré nur über den tiefsten Bund und ohne
        Leersaite darunter, gleicher Bund mit höherem dazwischen nur als Teilbarré; je Lage
        höchstens zwei Griffe, der zweite nicht bloß der erste mit weniger Saiten
  - [x] Entscheidungen im Chat zu den Griffregeln (07.12.2026, Antworten auf die Fragen an den
        Chat und zwei Ergänzungen von Andreas):
        a) **Daumen:** Ein Ton auf der tiefen E-Saite darf mit dem Daumen gegriffen werden und
           zählt nicht als Finger. Solche Griffe tragen in der Liste den Zusatz „Daumen“; ob sie
           spielbar sind, entscheidet Andreas selbst
        b) **Flacher Finger auf Nachbarsaiten:** Direkt benachbarte Saiten im selben Bund dürfen
           in jedem Bund mit einem flachen Finger gegriffen werden und zählen als ein Finger.
           Testfall: `2 2 4 4 5 5` (drei Finger) muss erscheinen. Liegt eine Saite mit anderem
           Bund dazwischen, gilt weiter die bestehende Teilbarré-Regel
        c) **Optionstöne:** Pflicht ist immer der Ton, der im Namen steht (add9 → 9, 11 → 11,
           13 → 13), dazu Grundton, Terz (bzw. 2/4 bei sus) und Septime. Bei 13er-Akkorden
           dürfen 9, 11 und Quinte fehlen (die 11 ist dort üblicherweise weggelassen), bei
           11er-Akkorden die 9 und die Quinte
        d) **Sortierung:** Ungewohnte Griffe nicht löschen, sondern nach hinten: zuerst die
           gebräuchlichen Griffe nach Lage, dahinter die ungewohnten (z. B. F `1 0 3 2 x x`,
           Daumen-Griffe, Exoten aus b)), optisch abgesetzt. Was als ungewohnt gilt, ergibt sich
           aus der Bewertung (Umsetzung); der Barré-Griff für F muss vor `1 0 3 2 x x` stehen
  - [x] Regeln a) bis d) umgesetzt und in Edge getestet (07.12.2026, Claude Code): `2 2 4 4 5 5`
        erscheint bei F♯m11 (so benennt „Griff eingeben“ ihn) unter „ungewohnt“; F-Barré vorn,
        Daumen-Griff hinten; C13 (20 Griffe) und Cmaj9 (20) haben mehrere; Fadd9 enthält in jedem
        Griff das G; 754 Griffe ohne Regelverstoß; alte Modi und Reiter „Skalen“ wie auf `main`.
        Abweichung: F `1 0 3 2 1 x` erscheint als `1 0 3 2 1 1 · Daumen` (gleiche Handform mit
        hoher e-Saite; die Variante mit einer Saite weniger entfällt nach der Regel gegen bloße
        Teilmengen); `1 0 3 2 x x` entfällt aus demselben Grund. Umsetzung: ungewohnt = nur mit
        Daumen oder flachem Finger spielbar oder ≥ 2 gedämpfte hohe Saiten; je Lage 2 gebräuchliche
        und 3 ungewohnte; in der Bewertung zählt der Daumen wie ein Finger, zwei Nachbarsaiten im
        tiefsten Bund gelten nicht als Barré, bei 11er/13er-Akkorden kein Bonus für die Quinte
  - [x] Entscheidungen im Chat (07.12.2026): Abweichung `1 0 3 2 1 1 · Daumen` statt
        `1 0 3 2 x x` akzeptiert. Griffliste: gebräuchliche Griffe immer sichtbar, ungewohnte
        eingeklappt hinter einer Zeile „weitere Griffe (n)“, keine Bundgrenze. Blättern: Knöpfe
        ◀ ▶ neben dem Akkordnamen für vorigen/nächsten Griff, am Laptop zusätzlich Pfeiltasten
        links/rechts; geblättert wird durch die sichtbaren Griffe (ungewohnte nur, wenn
        aufgeklappt). Klick auf einen Listeneintrag bleibt wie gebaut
  - [x] Eingeklappte Liste und Blättern umgesetzt und in Edge getestet (07.12.2026, Claude Code):
        G zeigt 18 gebräuchliche Griffe, „weitere Griffe (10)“ klappt auf (28) und zu; ◀ ▶ und
        Pfeiltasten wechseln den Griff und markieren den Eintrag; Reihenfolge „alle Töne“, dann
        die sichtbaren Griffe, kein Umlauf (am Anfang/Ende Knopf ausgegraut, Pfeiltaste ohne
        Wirkung); Pfeiltasten wirken nicht in Eingabe- und Auswahlfeldern, nicht mit Umschalt/Strg,
        nicht im Reiter „Skalen“ und nicht bei „Griff eingeben“; Zuklappen mit gewähltem
        ungewohntem Griff springt auf „alle Töne“; Auf/Zu wird gespeichert; ◀ ▶ 44 × 44 px,
        Listenknöpfe 36 px hoch; bisherige Tests weiter grün
  - [x] Test durch Andreas (07.12.2026): Auswahl der Griffe verbesserungswürdig, manche schwer zu
        greifen, gute fehlen. Beispiel C13: `8 5 8 5 5 5` erscheint, `6 5 5 5 5 5` nicht (Grund:
        B im Bass, also Umkehrung C13/B). Eine echte Spielbarkeitsprüfung ist zu aufwendig und
        wird nicht gebaut
  - [x] Entscheidungen im Chat (07.12.2026), drei Ergänzungen:
        e) **Schalter „Umkehrungen“** (Standard aus): an = jeder Akkordton darf im Bass liegen.
           Solche Griffe heißen mit Bass, z. B. „C13/B“, und tragen bei Terz, Quinte, Septime im
           Bass den Zusatz „1. / 2. / 3. Umkehrung“ (bei 9, 11, 13 im Bass nur der Slash-Name).
           Slash-Akkorde aus dem Akkordnamen (`C/E`) gelten weiter fest
        f) **Eigene Bewertung:** An jedem Griff „★“ (gut) und „✕“ (ausblenden). Gute Griffe stehen
           vorn, ausgeblendete verschwinden; eine Möglichkeit, Ausgeblendete wieder zu zeigen und
           zurückzuholen, gehört dazu. Gilt für genau diesen Akkord und Griff, gespeichert im
           Browser (je Gerät getrennt, kein Abgleich)
        g) **CAGED-Formen benennen:** In Standardstimmung werden Dur- und Moll-Griffe, die einer
           der fünf CAGED-Formen entsprechen, mit der Form bezeichnet, z. B. „2. Bund · D-Form“.
           Eine CAGED-Form ist **keine Umkehrung** (der Grundton liegt im Bass), sondern eine
           andere Griffform desselben Akkords. Vorlagen sind die offenen Griffe, verschoben, der
           Sattel wird zum Barré bzw. Zeigefinger:
           Dur: C `x 3 2 0 1 0`, A `x 0 2 2 2 0`, G `3 2 0 0 0 3`, E `0 2 2 1 0 0`, D `x x 0 2 3 2`;
           Moll: C `x 3 1 0 1 x`, A `x 0 2 2 1 0`, G `3 1 0 0 3 3`, E `0 2 2 0 0 0`,
           D `x x 0 2 3 1`.
           Ein Griff gilt als Form, wenn jede klingende Saite dem verschobenen Vorbild entspricht
           (Teilgriffe mit mindestens 4 Saiten zählen) und der tiefste Ton der Grundton ist.
           Fehlt eine Form in der Liste, wird sie ergänzt, sofern sie die Griffregeln erfüllt
           (die volle C- und G-Form sind oft schwer; dann reicht ein Teilgriff). CAGED-Formen
           gelten als gebräuchlich. Andere Stimmungen und Septakkorde: keine Formnamen
        h) **Blättern:** ▶ klappt die ungewohnten Griffe nicht automatisch auf; sie kommen erst
           nach „weitere Griffe“ dazu (bleibt wie gebaut)
  - [x] e) bis g) umgesetzt und in Edge getestet (07.12.2026, Claude Code): E, C, Am zeigen alle
        fünf CAGED-Formen (G-Form voll), in Drop D und bei C7/Cmaj7/C/E keine Formnamen; C13 mit
        Umkehrungen zeigt `6 5 5 5 5 5` als „C13/B · 3. Umkehrung“ (ohne Schalter nicht), C zeigt
        `0 3 2 0 1 0` als „C/E · 1. Umkehrung“; ★ und ✕ (44 px, neben ◀ ▶, wie entschieden statt an
        jedem Griff) überstehen ein Neuladen, „ausgeblendet (n)“ zeigt und ✕ holt zurück, ◀ ▶ folgt
        der Reihenfolge. **Abweichung:** Die D-Form (`x x 2 4 5 4`) verstieß gegen die Fingerregel
        „gleicher Bund mit höherem dazwischen nur als Barré“; für CAGED-Formen gilt sie deshalb nicht.
        Umkehrungen: Auswahl je Lage und Basston (sonst verdrängen sie sich gegenseitig). Bisherige
        Tests weiter grün
  - [x] Erste Tests durch Andreas (07.12.2026): (1) D°7 listet „Cesbb7“: Fehler in der
        Benennung, richtig wäre H°7 (dim7 ist symmetrisch: D°7 = F°7 = As°7 = H°7; Ces → H, nie
        „bb7“ im Namen); (2) Einklang-Dopplungen wie `0 3 2 0 5 0` bei C/E (E auf H5 und leerer
        e-Saite) sollen grundsätzlich herausfallen; (3) mit Umkehrungen wird die Liste
        unüberschaubar (H7: über 70 Griffe), es braucht Filter
  - [x] **Entscheidung (07.12.2026, Andreas: „erst einmal so machen“, Ergebnis wird geprüft):**
        (1) als Fehlerbehebung; (2) Filter „keine Einklang-Dopplung“, immer aktiv, ohne Schalter
        (Oktaven bleiben erlaubt); (3a) Basston-Auswahl statt Schalter „Umkehrungen“: Knöpfe
        Grundton, Terz, Quinte, Septime (bei Optionsakkorden auch 9, 11, 13), mehrfach wählbar,
        Standard nur Grundton; (3b) Lage-Filter mit Knöpfen alle, offen–4., 5.–8., 9.–12.,
        ab 12. Bund, mehrfach wählbar. Damit ist auch die Frage an den Chat beantwortet
  - [x] (1) bis (3b) umgesetzt und in Edge getestet (07.12.2026, Claude Code): (1) „Cesbb7“ war
        die Tonliste (Ces mit Intervall ♭♭7); jetzt D°7 | F°7 | As°7 | H°7 ohne Schrägstrich (en:
        A♭°7, B°7), Töne D F As H, Intervall „°7“ statt „♭♭7“ (auch auf dem Griffbrett bei
        „Intervalle“); (2) Einklang-Filter wirkt stark: G 21 → 11 gebräuchliche Griffe, vor allem
        fallen Griffe mit Leersaite und gleichem gegriffenem Ton weg (z. B. `3 2 5 0 0 x`); (3a)
        Basston-Knöpfe nur für vorhandene Töne, sus „Vorhalt“, Optionstöne mit Intervall, letzter
        wirksamer Knopf bleibt an, bei C/E keine Knöpfe; H7: Grundton 12 (15 mit weiteren), Terz 9
        (nur H7/Dis), beide 21; (3b) „5.–8.“ zeigt nur Lagen 5–8, kombinierbar, gilt auch für ★;
        Auswahl übersteht Neuladen; ◀ ▶ nur durch gefilterte Griffe. Standardfilter: H7 12 Griffe
        (15 mit „weitere Griffe“), C13 7 (19). Alter Schalter „Umkehrungen“ wird verworfen,
        Bewertungen bleiben. Bisherige Tests weiter grün
  - [x] iPad-Safari: von Andreas erfolgreich getestet (07.12.2026)
  - [x] Entscheidung (07.12.2026): Lage-Bereiche „9.–11.“ und „ab 12.“ (statt „9.–12.“), damit jeder
        Griff genau einem Bereich angehört; ab dem 12. Bund wiederholen sich die offenen Griffe
  - [x] Entscheidung (07.12.2026): Erklärteile unter dem Griffbrett werden zu **Knöpfen**, die je
        einen aufklappbaren Bereich unter dem Griffbrett öffnen (kein Fenster darüber, Griffbrett
        bleibt sichtbar):
        i) **„Akkord erklärt“** (Reiter „Akkorde“): zum angezeigten Akkord und Griff. Aus der
           Rechnung: ausgeschriebener Name, Töne mit Rolle (z. B. H Grundton, Dis große Terz …),
           Aufbau als Terzen und Halbtonschritte, andere Namen für dieselben Töne (inkl. der
           Deutungen der Namensfindung), Tonarten, in denen der Akkord leitereigen vorkommt, mit
           Stufe (Dur und natürliches Moll), wohin er sich auflöst (bei Dominanten: Quintfall);
           zum gewählten Griff: Basston/Umkehrung, CAGED-Form, fehlende Töne, Dopplungen,
           Leersaiten/Barré/Daumen. Aus `docs/akkordtypen.md` (je Akkordtyp): Ausgeschrieben,
           Klang, Stil, Gebräuchlichkeit (Alltag/Stilmittel/Exot), Verwendung, Skalen; Skalen als
           Link, der in den Reiter „Skalen“ wechselt und Skala und Grundton einstellt
        j) **„Akkordlehre“**: feste Kurztexte aus `docs/akkordtypen.md`, der zum Akkord passende
           Abschnitt hervorgehoben
        k) **„Regeln“**: die bisherigen Texte „Namensfindung“ und „Griffe“; im Reiter „Skalen“
           entsprechend ein Knopf „Positionen“ mit dem bisherigen Text
        Die Inhalte je Akkordtyp hat der Chat geschrieben (`docs/akkordtypen.md`); Andreas liest
        mit, Korrekturen laufen über den Chat
  - [x] Lage-Bereich „9.–11.“/„ab 12.“ geändert (07.12.2026, PR #2)
  - [x] Knöpfe i) bis k) umgesetzt (07.12.2026, Branch `akkord-erklaert`, PR #2). Texte aus
        `docs/akkordtypen.md` unverändert als Block in `index.html`, eingebaut mit
        `werkzeuge/akkordtypen_einbauen.py` (nach Korrekturen erneut ausführen). Zuordnung über
        Intervalle (Varianten, Umkehrungen, Slash treffen denselben Eintrag; C9sus4 = C11 ohne
        Terz). Alle Testfälle aus dem Auftrag in Edge bestanden, bisherige Tests weiter grün.
        Abweichung: Die bisherigen Hinweistexte sind jetzt eingeklappt (Knöpfe „Regeln“ bzw.
        „Positionen“) statt immer sichtbar
  - [x] Entscheidungen im Chat zu den Fragen 1–4 (07.12.2026, Empfehlungen des Chats von Andreas
        übernommen):
        1) Abschnitte „Terzschichtung“ und „Stufen und Funktion“ werden immer angezeigt, aber **nie
           hervorgehoben**; in `docs/akkordtypen.md` heißen sie jetzt „(Grundlage)“ statt „(immer)“
        2) C7♯11: kein eigener Skalen-Eintrag mehr; der Text nennt Lydisch-Dominant als anderen Namen
           derselben Tonleiter (in `docs/akkordtypen.md` geändert)
        3) `Cj7` (deutsche Jazz-Schreibweise, eindeutig) wird in der Namenseingabe verstanden.
           `C7+` wird **nicht** aufgenommen: mehrdeutig (Jazz meist C7♯5, französische und
           lateinamerikanische Notation Cmaj7); in `docs/akkordtypen.md` ersetzt durch `C+7`
        4) ♯9 bleibt als übermäßige None geschrieben (Fisis bei E7♯9: große Terz und ♯9 klingen
           gleichzeitig, das ist der Witz des Akkords), mit klingendem Ton daneben: „Fisis (klingend G)“
  - [x] Entscheidungen 1–4 umgesetzt (07.12.2026, PR #2): „(Grundlage)“ nie hervorgehoben (C: nur
        „Die vier Dreiklänge“ und „CAGED“); Texte neu eingebaut; `Cj7`/`Cj9`/`Cj13` = maj, `C+7` =
        C7♯5 ging schon, `C7+` bleibt unverstanden; „Fisis (klingend G)“ in Tonliste und „Akkord
        erklärt“, auf dem Griffbrett nur „Fisis“. Gilt für alle ungewohnten Namen (Doppelvorzeichen,
        Ces, Fes, Eis, His), z. B. As-Moll: „Ces (klingend H)“. Alle Tests in Edge grün
  - [x] Test durch Andreas (07.12.2026, Testanleitung PR #2, Edge): 2, 3, 5–7, 10–12, 14–17 passen;
        Wünsche zu 1, 4, 8, 9/14 und zur Schriftgröße bei „Regeln“; 13 (iPad) noch offen
  - [x] Entscheidungen im Chat (07.12.2026) zum Test:
        l) **Knöpfe exklusiv:** Es ist höchstens ein Bereich offen. Ein Knopf öffnet seinen Bereich
           und schließt einen anderen offenen; ein zweiter Tipp auf den aktiven Knopf schließt ihn.
           Gespeichert wird, welcher Knopf offen ist
        m) **Tonarten verständlicher** („Akkord erklärt“): Einleitungssatz, z. B. „C kommt in diesen
           Tonarten als leitereigener Akkord vor:“; je Tonart Stufe **und** Funktionsname mit kurzer
           Erklärung in Klammern, z. B. „C-Dur: I · Tonika (Grundakkord, Zuhause)“, „F-Dur: V ·
           Dominante (führt zurück zum F)“, „G-Dur: IV · Subdominante (entfernt sich vom G)“, in Moll
           z. B. „a-Moll: III · Durparallele“. Übrige Stufen mit den deutschen Funktionsnamen
           (Tonikaparallele, Subdominantparallele, Dominantparallele …). Sortierung: zuerst die
           Tonart, in der der Akkord Tonika ist, dann die übrigen
        n) **Gleichwertige Namen als Link** (z. B. D°7 → F°7, As°7, H°7, ebenso bei übermäßigen
           Dreiklängen und anderen Mehrfachdeutungen): Ein Tipp öffnet diesen Akkord im Modus
           „Akkordname“, damit man sieht, dass die Töne gleich bleiben und der Griff wandert. Kein
           Link ins Internet (App läuft offline)
        o) **Akkordlehre nur passende Abschnitte:** Angezeigt werden nur die Abschnitte, die zum
           Akkord passen, darunter ein Knopf „alle Abschnitte zeigen“ (dort ohne Hervorhebung).
           Die Abschnitte „(Grundlage)“ erscheinen nur noch unter „alle“; das **ersetzt
           Entscheidung 1)** von vorhin
        p) **Schrift bei „Regeln“ und „Positionen“** so groß wie der übrige Erklärtext
        q) **„klingend“ bleibt bei allen ungewohnten Namen** (Doppelvorzeichen, Ces, Fes, Eis, His),
           wie gebaut: Die App ist für einen Gitarristen, dort sind diese Namen ungewohnt. Damit ist
           die Frage an den Chat beantwortet
  - [x] l) bis p) umgesetzt (07.12.2026): Knöpfe im Reiter „Akkorde“ exklusiv; Tonarten mit
        Einleitungssatz, Stufe und Funktion (Tonika zuerst, Tonartname passend zur Schreibweise:
        Fis ist IV in Cis-Dur); andere und gleichwertige Namen als Links (bei °7 und + ohne
        Bassangabe: C+ = E+ = As+); Akkordlehre nur passende Abschnitte mit „alle Abschnitte
        zeigen“; Schrift in „Regeln“ und „Positionen“ 15 px wie der übrige Text. Testanleitung in
        PR #2 angepasst, alle Tests in Edge grün
  - [x] Test durch Andreas (07.12.2026, Edge): Testanleitung PR #2, Punkte 1–12 und 14–20 passen
  - [x] Entscheidungen im Chat (07.12.2026) zu den Fragen nach dem zweiten Test:
        r) **Zielgruppe erweitert:** Das Tool ist zuerst für Andreas, soll aber auch an andere
           weitergegeben werden, die weniger Grundwissen haben. Erklärtexte deshalb ausführlicher
           und ohne Fachwissen verständlich (Fachbegriffe erklären statt voraussetzen)
        s) **Funktionstexte nach `docs/akkordtypen.md`:** Die Kurzerklärungen der Funktionen
           (Konstante `FUNKTION`) wandern als eigener Abschnitt in die Datei und werden dort vom
           Chat nach r) ausführlicher geschrieben; die App bekommt sie über
           `werkzeuge/akkordtypen_einbauen.py`
        t) **D°7 zeigt „Septakkorde“ und „Symmetrische Akkorde“:** bleibt so, beides trifft zu
        Reihenfolge (Andreas): erst Merge und iPad-Test, dann s)
  - [x] iPad-Safari (07.12.2026, Andreas): nur flüchtig getestet, sah gut aus; gründlich wurde am
        Laptop getestet. Andreas belässt es dabei (Punkt 13 gilt als erledigt)
  - [x] Beobachtung auf dem iPad und Entscheidung im Chat (07.12.2026):
        u) **„Positionen“ (Reiter „Skalen“) zeigt nur den Text zur gewählten Skala:** bei
           Pentatonik und Blues die 5 Boxen (2 Töne pro Saite, Blue Note), bei 7-Ton-Skalen die
           7 Positionen (3 Töne pro Saite). Bisher stand bei Dur auch der Pentatonik-/Blues-Text da.
           Hinweis zu offenen und Drop-Stimmungen bleibt bei beiden
        Eine Erklärung je Skala („Skala erklärt“) ist eine eigene Aufgabe, siehe Block „Skala erklärt“
  - [x] u) umgesetzt (07.12.2026, Branch `positionen-funktionen`, PR #3): „Positionen“ zeigt bei
        Pentatonik und Blues nur die 5 Boxen, bei 7-Ton-Skalen nur die 7 Positionen (dazu der Satz
        zum Charakterton); Hinweis zu offenen und Drop-Stimmungen bei beiden; Wechsel tauscht den Text
  - [x] s) umgesetzt (07.12.2026, PR #3): Abschnitt „Funktionen“ am Ende von
        `docs/akkordtypen.md`, je Stufe „### Dur, Stufe V“ bzw. „### Moll, Stufe V“ mit Feldern
        `Funktion` und `Erklärung`; **T** = Grundton der Tonart (bisher `§` im Code). Texte
        unverändert; Anzeige in Edge gegen `main` verglichen (19 Akkorde, deutsch und englisch: gleich)
  - [x] PR #3 getestet (Andreas, Testanleitung im PR): passt (Rückmeldung im Chat 09.12.2026)
  - [x] PR #3 gemergt (09.12.2026, auf Wunsch von Andreas über den Auftrag, Merge-Commit `3001616`);
        GitHub Pages neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`. Chat-Änderungen
        (`docs/akkordtypen.md` Kopf, `docs/skalen.md`) direkt danach auf `main` gesichert, damit der
        Branch für „Skala erklärt“ sie schon enthält
  - [x] Frage von Claude Code beantwortet (Chat, 09.12.2026): Einleitung zu „## Akkordlehre“ in
        `docs/akkordtypen.md` auf das Verhalten nach o) angepasst (nur Doku, keine Anzeige)
  - [x] Funktionstexte ausführlicher geschrieben (Chat, 14.12.2026): Abschnitt „Funktionen“ in
        `docs/akkordtypen.md`, je Stufe neues Feld **Ausführlich** (Einsteiger, feste Beispiele in
        C-Dur bzw. a-Moll); Feld `Erklärung` bleibt als Kurztext für die Zeile „Tonarten“; neu am
        Ende „### Grundbegriffe der Funktionen“ (Stufe, Funktion, Hauptfunktionen, Parallele,
        Kadenz, Leitton). Kurztexte unverändert
  - [x] Ergänzt (Chat, 14.12.2026, Wunsch von Andreas: „In C-Dur wird gerne D-Dur als
        Übergangsakkord nach G-Dur verwendet“): Einträge „### Doppeldominante“ und
        „### Zwischendominante“ (mit Herkunft der Namen und englischen Bezeichnungen) sowie
        Grundbegriff „Funktionstheorie und Stufentheorie“
  - [x] Entscheidungen im Chat (14.12.2026, Andreas):
        ae) **„T“ ausgeschrieben:** In den Kurztexten steht jetzt „Grundton der Tonart“ statt des
            Platzhalters T (Wunsch von Andreas, obwohl die App dort bisher den Ton zeigte; Chat hat
            darauf hingewiesen). Die App zeigt den Text, wie er in der Datei steht
        af) **Ausführliche Texte** in „Akkord erklärt“: unter der Zeile „Tonarten“ aufklappbar „Was
            bedeuten die Funktionen?“ mit den ausführlichen Texten der Funktionen, die in der Zeile
            vorkommen (je Funktion einmal), darunter „Grundbegriffe der Funktionen“
        ag) **Doppeldominante und Zwischendominanten** erscheinen in der Zeile „Tonarten“, nach den
            leitereigenen Einträgen, nur bei Dur-Dreiklängen und Septakkorden und nur in Tonarten,
            in denen der Akkord **nicht** leitereigen ist. In Dur-Tonarten als Dominante zur II., IV.,
            V. und VI. Stufe (V/V heißt „Doppeldominante“, die übrigen „Zwischendominante zu …“);
            in Moll-Tonarten nur die Doppeldominante (H7 in a-Moll). Beispiele: D → „C-Dur:
            Doppeldominante (führt zur Dominante G)“, „F-Dur: Zwischendominante zu Gm“, „B-Dur:
            Zwischendominante zu Gm“; E7 → „C-Dur: Zwischendominante zu Am“; C7 → „C-Dur:
            Zwischendominante zu F“, C (ohne 7) dort nicht
  - [x] Chat-Texte auf `main` gesichert und gepusht (14.12.2026, Claude Code, Commit `e0b93aa`):
        `docs/wissen/wie-akkorde-zusammenspielen.md` (neu, auf GitHub lesbar),
        `docs/akkordtypen.md` (Abschnitt „Funktionen“), `IDEEN.md`, `STAND.md`
  - [x] ae) bis ag) umgesetzt (14.12.2026, Claude Code, Branch `dominanten`, PR #7): Kurztexte wie
        in der Datei; Doppeldominante und Zwischendominanten nach den leitereigenen Einträgen unter
        „Außerhalb der Tonart, als Dominante zu einem ihrer Akkorde:“; „Was bedeuten die
        Funktionen?“ aufklappbar mit den ausführlichen Texten (je Funktion einmal) und den
        Grundbegriffen. Alle Fälle aus dem Auftrag in Edge bestanden (D, E7, C7, C, H7, Cmaj7,
        Moll-Akkorde); leitereigene Einträge in 18 Akkorden gleich wie `main`. **Umsetzung
        entschieden:** Reihenfolge Doppeldominante zuerst (Dur vor Moll), dann Zwischendominanten
        zur II., IV., VI. Stufe; nach der Regel ag) erscheinen auch Moll-Doppeldominanten bei
        Dur-Dreiklängen (D → „c-Moll: Doppeldominante“) und z. B. „E-Dur: Zwischendominante zu A“
        bei E7. Nebenbei: Klasse `.teil` aus PR #6 doppelt vergeben, Griff-Abschnitt in „Akkord
        erklärt“ war seit PR #6 grau und schmal – in PR #7 behoben (`.teilhinweis`)
  - [x] Test PR #7 durch Andreas am Laptop (14.12.2026): passt
  - [x] PR #7 gemergt (14.12.2026, auf Wunsch von Andreas, Merge-Commit `e229977`); GitHub Pages
        neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] Test iPad (Andreas, 14.12.2026, Testanleitung PR #7, Schritt 9): passt
  - [x] Frage von Claude Code beantwortet (Chat, 14.12.2026, Andreas bestätigt): Der Hinweis
        „a-Moll-Einträge wie bisher“ bei E7 im Auftrag war falsch (E7 hatte nie einen).
        aj) **Dur-Dominante in Moll:** Die Zeile „Tonarten“ zeigt bei E und E7 (allgemein: Dur-Dreiklang
            und Septakkord auf der 5. Stufe einer Moll-Tonart) „a-Moll: V · Dur-Dominante (aus Harmonisch
            Moll, führt stark zurück zum Grundton der Tonart)“, bei den
            leitereigenen Einträgen. Text: neuer Eintrag „### Moll, Dur-Dominante“ in
            `docs/akkordtypen.md` (Chat, 14.12.2026); erscheint auch in „Was bedeuten die Funktionen?“
  - [x] aj) umgesetzt (14.12.2026, Claude Code, Branch `moll-dominante-skalennamen`, PR #8, zusammen
        mit ak)): E, E7 → „a-Moll: V · Dur-Dominante (…)“, H7 in e-Moll, A7 in d-Moll; Em weiter
        Moll-Dominante; Doppeldominante H7 in a-Moll unverändert; „Was bedeuten die Funktionen?“ mit
        dem neuen Text. Regel: Dur-Dreiklang oder Dominantseptakkord auf der 5. Stufe einer
        Moll-Tonart, alle Töne in Harmonisch Moll (deshalb auch z. B. C in f-Moll, G7 in c-Moll).
        Übrige Einträge in 18 Akkorden gleich wie `main`
  - [x] Test PR #8 durch Andreas am Laptop (14.12.2026): passt
  - [x] PR #8 gemergt (14.12.2026, auf Wunsch von Andreas, Merge-Commit `cede196`); GitHub Pages
        neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] Test iPad (Andreas, 14.12.2026, Testanleitung PR #8, Schritt 11): passt
  - [ ] Übrige Texte in `docs/akkordtypen.md` nach r) durchsehen (Chat)
  - [x] PR #2 gemergt (07.12.2026, auf Wunsch von Andreas über den Auftrag, Merge-Commit `dd645c1`);
        GitHub Pages neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] PR #1 gemergt (07.12.2026, auf Wunsch von Andreas, Merge-Commit `5795a15`)
- **Nächster Handgriff:** Chat: übrige Texte in `docs/akkordtypen.md` durchsehen
- **Ungeprüft / unsicher:** iPad-Safari (Touch, Breite der Griffliste); welche Griffe „die
  besten“ und welche „ungewohnt“ sind, ist eine Bewertung (Formel in `findGrips`); Daumen-Griffe
  nur grob begrenzt (Daumen höchstens 2 Bünde vom Zeigefinger entfernt); per Doppelklick
  (`file://`) nur geprüft, dass die App lädt und zeichnet (Tests liefen über einen lokalen Server)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #1–#3, #7 und #8 gemergt; Branches `dominanten`, `moll-dominante-skalennamen` bestehen noch; Branches `akkordname-griffe`, `akkord-erklaert`,
  `positionen-funktionen` bestehen noch); `pentatonik/index.html`, `pentatonik/README.md`,
  `README.md`, `docs/akkordtypen.md`, `werkzeuge/akkordtypen_einbauen.py`
- **Nicht gesichert:** –
- **Chats:** https://claude.ai/chat/f6239a54-6cce-4100-a2ce-972dac427489
- **Auftrag:**
- **Fragen an den Chat:**
