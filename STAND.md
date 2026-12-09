# Stand musik-tools

Stand: 09.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet | siehe Block | `pentatonik/` |

## Unterbrochen

### Skalen & Akkorde – Griffe nach Lage und Eingabe per Akkordname
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 09.12.2026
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
  - [ ] Funktionstexte ausführlicher schreiben (Chat, danach); anschließend die übrigen Texte in
        `docs/akkordtypen.md` nach r) durchsehen (Chat)
  - [x] PR #2 gemergt (07.12.2026, auf Wunsch von Andreas über den Auftrag, Merge-Commit `dd645c1`);
        GitHub Pages neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] PR #1 gemergt (07.12.2026, auf Wunsch von Andreas, Merge-Commit `5795a15`)
- **Nächster Handgriff:** Chat: Funktionstexte in `docs/akkordtypen.md` (Abschnitt „Funktionen“)
  ausführlicher schreiben
- **Ungeprüft / unsicher:** iPad-Safari (Touch, Breite der Griffliste); welche Griffe „die
  besten“ und welche „ungewohnt“ sind, ist eine Bewertung (Formel in `findGrips`); Daumen-Griffe
  nur grob begrenzt (Daumen höchstens 2 Bünde vom Zeigefinger entfernt); per Doppelklick
  (`file://`) nur geprüft, dass die App lädt und zeichnet (Tests liefen über einen lokalen Server)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #1–#3 gemergt; Branches `akkordname-griffe`, `akkord-erklaert`,
  `positionen-funktionen` bestehen noch); `pentatonik/index.html`, `pentatonik/README.md`,
  `README.md`, `docs/akkordtypen.md`, `werkzeuge/akkordtypen_einbauen.py`
- **Nicht gesichert:** –
- **Chats:** https://claude.ai/chat/f6239a54-6cce-4100-a2ce-972dac427489
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Skala erklärt
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 09.12.2026
- **Schlagworte:** Skalen, Erklärung, Tonleitern, Kirchentonarten, Einsteiger
- **Ziel:** Im Reiter „Skalen“ erklärt ein Knopf „Skala erklärt“ die gewählte Skala so, dass auch
  jemand ohne Vorwissen versteht, was sie ist, woher sie kommt, wie sie klingt und wofür man sie
  nimmt (Gegenstück zu „Akkord erklärt“, Zielgruppe nach Entscheidung r))
- **Fertig, wenn:**
  - Knopf „Skala erklärt“ neben „Positionen“, exklusiv wie die Knöpfe im Reiter „Akkorde“ (l))
  - Inhalt je Skala aus `docs/skalen.md` (vom Chat geschrieben, je Skala ein Eintrag): Name und
    Herkunft des Namens, Aufbau (Ganz-/Halbtonschritte, Vergleich mit Dur bzw. Moll,
    Charakterton), Klang, Verwendung (Stile, typische Beispiele), „Über ganze Stücke“ (dazu die
    Akkorde der Tonart, von der App berechnet, als Link in den Reiter „Akkorde“), „Über einzelne
    Akkorde“ (Akkordsymbole als Link), verwandte Skalen als Link; dazu aus der Rechnung die Töne der Skala auf dem
    gewählten Grundton
  - Einbau per Skript wie bei `docs/akkordtypen.md` (App bleibt eine Datei)
  - Anzeigename **„Dur“** statt „Dur (Ionisch)“ in der Auswahl, „Ionisch“ als Zweitname in der
    Erklärung (entsprechend prüfen: „Natürlich Moll (Äolisch)“)
  - Funktioniert in Edge und iPad-Safari, offline
- **Punkte:**
  - [x] Entscheidung im Chat (07.12.2026), Anlass: Andreas kannte „Ionisch“ nicht, „Akkord erklärt“
        bei C bietet die Skala an, im Reiter „Skalen“ fehlte jede Erklärung
  - [x] Texte `docs/skalen.md` geschrieben (Chat, 09.12.2026): 14 Skalen in 4 Gruppen, dazu ein
        Abschnitt „Grundbegriffe“ (Tonleiter, Grundton, Ganz-/Halbton, Stufen, Dur/Moll,
        Charakterton, Pentatonik, Blue Note, Modus, Leitton, Position). Anzeigenamen dort
        festgelegt (u. a. „Natürliches Moll“ statt „Natürlich Moll (Äolisch)“)
  - [x] Entscheidung im Chat (09.12.2026): „Grundakkorde“ war missverständlich (klang, als passe
        die A-Moll-Pentatonik nur über Am, Am7, A7, A5). Ersetzt durch zwei Felder nach den beiden
        Denkweisen „Skala zur Tonart“ („Über ganze Stücke“) und „Skala zum Akkord“ („Über einzelne
        Akkorde“), dazu ein Grundbegriff, der beide erklärt; R im Dateikopf erklärt (auch in
        `docs/akkordtypen.md`)
  - [x] `docs/skalen.md` gegengelesen (Andreas, 09.12.2026): passt
  - [x] Auftrag des Chats (09.12.2026) zur Umsetzung, ergänzend zu „Fertig, wenn“: Reihenfolge
        Name mit anderen Namen, „In einem Satz“, Töne (gerechnet), Herkunft, Aufbau, Charakterton,
        Klang, Verwendung, Über ganze Stücke, Über einzelne Akkorde, Verwandt, darunter aufklappbar
        „Grundbegriffe“; „Was sind Kirchentonarten?“ bei Dur, Natürliches Moll und den fünf Modi;
        R überall ersetzen, Verwandt und Akkordsymbole als Links; Akkorde der Tonart gerechnet (bei
        Pentatonik/Blues die von Natürliches Moll bzw. Dur); Charakterton passend zu `char`/Blue Note;
        alte Skalennamen aus `docs/akkordtypen.md` müssen weiter funktionieren
  - [x] Umgesetzt und in Edge getestet (09.12.2026, Claude Code, Branch `skala-erklaert`, PR #4):
        Knopf „Skala erklärt“ neben „Positionen“, beide exklusiv (alter Speicherstand mit beiden offen
        wird bereinigt). Texte als Block `mdSkalen` in `index.html`, eingebaut mit
        `werkzeuge/akkordtypen_einbauen.py` (baut jetzt beide Dateien ein). Alle Testfälle aus dem
        Auftrag bestanden, dazu 336 Kombinationen (14 Skalen × 12 Grundtöne × deutsch/englisch) ohne
        Befund; Reiter „Akkorde“ in 52 Fällen gleich wie `main`; Bildschirmfotos in 1280 und 820 px.
        Alte Namen („Dur (Ionisch)“ …) bleiben als Zweitnamen in der App zugeordnet, `docs/akkordtypen.md`
        unverändert. **Umsetzung entschieden:** Verwandt-Link heißt „Dur auf C“, die Lage steht
        daneben („– einen Ganzton unter D“); beim Charakterton steht der Ton dazu („auf D: H“);
        Akkorde der Tonart mit Stufe (Dm I · Em II …); aufgeklappte Abschnitte bleiben beim
        Neuzeichnen offen
  - [x] PR #4 getestet (Andreas, 09.12.2026, Testanleitung im PR): alle Tests bestanden
  - [x] Änderungswünsche aus dem Test, entschieden im Chat (09.12.2026):
        v) **Feldnamen schwarz und groß:** In „Skala erklärt“ stehen die Feldnamen (Töne auf …,
           Herkunft, Aufbau …) in normaler Textfarbe und in derselben Schriftgröße wie der Satz
           „In einem Satz“, nicht grau und kleiner. Gleiches gilt für „Akkord erklärt“, damit
           beide gleich aussehen
        w) **Akkord öffnen mit Bünde 0–4 und erstem Griff:** Bei **jedem** neuen Akkord (Link aus
           „Skala erklärt“/„Akkord erklärt“, Namenseingabe, Töne, Griff, Baukasten) ist der
           Bundbereich 0–4 gewählt und der erste Griff der Liste ausgewählt (wie nach einem Klick
           auf den Pfeil nach rechts). Die bisherige Darstellung aller Akkordtöne über den ganzen
           Hals bekommt einen eigenen Knopf **„ganzer Hals“** rechts neben „ab 12“. Gibt es in
           0–4 keinen Griff, gilt der erste Bereich, in dem es einen gibt
        x) **Frage 1 von Claude Code** (feste Beispiele wie „bei A: E7“, „über Dm7 in C-Dur“): bleiben
           Text ohne Link; Umschreiben in R-Schreibweise wäre für Einsteiger zu abstrakt
           (Empfehlung des Chats; Andreas hatte die festen Beispiele beim Test gesehen und nicht
           beanstandet)
  - [x] Klärung vor der Umsetzung (09.12.2026, Andreas bestätigt): Im Modus „Griff eingeben“ gibt es
        weder Griffliste noch Lage-Knöpfe, er bleibt unverändert; der Fall „kein Griff in 0–4“ wird
        mit einem Akkordnamen geprüft. Der Lage-Filter wird bei jedem neuen Akkord (andere Töne oder
        anderer Bass, auch Zwischenstände beim Tippen) auf „offen–4.“ gesetzt; „alle“ bleibt
  - [x] v) und w) umgesetzt und in Edge getestet (09.12.2026, Claude Code, PR #4): Feldnamen in
        Textfarbe und 15 px, halbfett, „In einem Satz“ gleich groß; neuer Akkord → Lage „offen–4.“
        bzw. erster Bereich mit sichtbarem Griff, erster Griff gewählt (Link E7♭9, Name, Baukasten,
        Töne); „ganzer Hals“ rechts neben „ab 12.“ ersetzt „alle Töne“ in der Griffliste, ◀ und ←
        enden dort; „Griff eingeben“ unverändert. Kein Akkordname unter 70 geprüften ohne Griff in
        0–4; der Fall wurde nachgestellt (bei C alle Griffe in 0–4 mit ✕ ausgeblendet → „5.–8.“).
        72 Prüfungen grün, Reiter „Akkorde“ bei „alle“/„ganzer Hals“ weiter gleich wie `main`;
        Testanleitung in PR #4 um Punkte 14–20 ergänzt
  - [x] Nachtest durch Andreas (09.12.2026): passt
  - [x] PR #4 gemergt (09.12.2026, auf Wunsch von Andreas, Merge-Commit `550583e`); GitHub Pages neu
        gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] iPad-Test (Andreas, 09.12.2026, Testanleitung PR #4 Punkt 13): passt
- **Nächster Handgriff:** – (alle Punkte erledigt; als erledigt nach `ARCHIV.md` ablegen, wenn
  Andreas es sagt). Als Nächstes im Repo: „Töne abspielen“ (Auftrag liegt bereit)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #4 gemergt, Branch `skala-erklaert` besteht noch); `pentatonik/index.html`, `docs/skalen.md`,
  `werkzeuge/akkordtypen_einbauen.py`, `README.md`, `pentatonik/README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Skala über Akkord nach Position
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 07.12.2026
- **Schlagworte:** Skalen, Überlagerung, Positionen, Boxen, CAGED, Solospiel
- **Ziel:** Solospiel über Akkorde überall auf dem Hals üben: zu einem Akkord bzw. einem gewählten
  Griff die Skala nur in der passenden Position sehen, mit erkennbaren Zieltönen und Akkordtönen
  außerhalb der Skala; Pentatonik-Boxen und CAGED-Griffe sprechen dieselbe Sprache
- **Fertig, wenn:**
  - **Überlagerung in allen Eingabemodi:** Der Schalter „Skala aus Reiter ‚Skalen‘ einblenden“ wirkt
    nicht nur im Baukasten, sondern auch bei Akkordname, Töne eingeben, Griff eingeben und bei
    einem gewählten Griff aus der Griffliste
  - **Überlagerung nach Position:** Die Überlagerung zeigt die Skala im Bereich der Position bzw.
    Box, die im Reiter „Skalen“ gewählt ist („alle“ = ganzer Hals). Ist die Überlagerung an, stehen
    die Positionsknöpfe auch im Reiter „Akkorde“ (derselbe Zustand wie im Reiter „Skalen“, damit
    man auf dem iPad nicht wechseln muss)
  - **Akkordtöne außerhalb der Skala** sind bei aktiver Überlagerung eigens gekennzeichnet
    (Griffbrett und Legende, z. B. „nicht in der Skala“). Testfall: E7 mit A-Moll-Pentatonik → Gis
    gekennzeichnet
  - **Boxen mit CAGED-Namen:** In Standardstimmung tragen die 5 Boxen von Pentatonik und Blues den
    Namen der CAGED-Form des Grundton-Akkords, die in der Box liegt (Dur-Akkord bei Dur-Pentatonik
    und Dur-Blues, Moll-Akkord bei Moll-Pentatonik und Moll-Blues), z. B. „Box 1 · E-Form“. Nach
    Einschätzung des Chats ist die Reihenfolge ab Box 1 E–D–C–A–G; **nicht übernehmen, sondern
    berechnen bzw. prüfen** (die Form liegt im Bundbereich der Box, Formvorlagen wie im Reiter
    „Akkorde“). Andere Stimmungen und 7-Ton-Skalen: keine Formnamen
  - Testfälle: Am als Griff „5. Bund · E-Form“ + A-Moll-Pentatonik Box 1 → Skalentöne nur im
    Bereich der Box; C mit C-Dur-Pentatonik „alle“ → ganze Skala wie bisher; Baukasten verhält
    sich ohne Überlagerung wie bisher
  - Funktioniert in Edge und iPad-Safari; Offline-Betrieb bleibt; README beschreibt die Funktionen
- **Grenzen:** eine Datei ohne Bibliotheken; Reiter „Skalen“ zeichnet unverändert (bis auf die
  Boxnamen); gespeicherte Einstellungen bleiben erhalten
- **Punkte:**
  - [x] Entscheidung im Chat (07.12.2026): Lücken 1–4 aus der Durchsicht des Skalen-Reiters
        werden eine Aufgabe; Akkordfolge durchschalten und 3NPS-Pentatonik/CAGED für 7-Ton-Skalen
        sind Ideen (`IDEEN.md`), „nicht zu viel auf einmal“
  - [ ] Umsetzen (Claude Code)
  - [ ] Test iPad (Andreas)
- **Nächster Handgriff:** PR #2 ist gemergt (07.12.2026): neuer Branch von `main`, Auftrag umsetzen
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 07.12.2026) Nach dem Merge von PR #2 umsetzen wie unter „Fertig, wenn“.
  Darstellung der Kennzeichnung „nicht in der Skala“ und die Lage der Positionsknöpfe im Reiter
  „Akkorde“ entscheidet die Umsetzung (iPad-tauglich, Knöpfe mindestens 36 px)
- **Fragen an den Chat:**

### Skalen & Akkorde – Töne abspielen
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 09.12.2026 · **Zuletzt:** 09.12.2026
- **Schlagworte:** Ton, Klang, Web Audio, Anschlag, Arpeggio, Skala abspielen, Mitleuchten
- **Ziel:** Akkorde und Skalen hören, nicht nur sehen: den gewählten Griff anschlagen, eine Skala in
  der geübten Position abspielen, einzelne Töne antippen; der klingende Ton leuchtet auf dem
  Griffbrett mit, damit sich Klang und Lage verbinden
- **Fertig, wenn:**
  - **Klang:** gezupfte Saite (Karplus-Strong) über die Web Audio API, selbst erzeugt; keine
    Audiodateien, keine Bibliothek, offline; Tonhöhe je Saite aus Stimmung und Bund
  - **Akkorde:** Knopf „▶ Anschlag“ spielt den gewählten Griff, Saiten leicht versetzt von tief nach
    hoch (Abschlag); Knopf „▶ Arpeggio“ spielt die Saiten einzeln nacheinander; nicht gespielte
    Saiten (x) bleiben stumm. Ist „ganzer Hals“ gewählt und kein Griff ausgewählt, erklingt der
    Akkord eng in Grundstellung (wie auf dem Klavier, mittlere Lage)
  - **Skalen:** Knopf „▶ Skala“ spielt auf- und abwärts; mit gewählter Position bzw. Box genau deren
    Töne von der tiefen zur hohen Saite, bei „alle“ eine Oktave ab dem tiefsten Grundton;
    Tempo-Regler (etwa 60–200 Schläge pro Minute, ein Ton pro Achtel); erneuter Tipp während des
    Abspielens hält an
  - **Antippen:** Ein Tipp auf einen Punkt im Griffbrett spielt diesen Ton, in beiden Reitern, auch
    in der Griffeingabe (zusätzlich zum bisherigen Verhalten)
  - **Mitleuchten:** Der gerade klingende Ton leuchtet auf dem Griffbrett kurz auf (Anschlag,
    Arpeggio, Skala, Antippen)
  - **Schalter „Ton an/aus“**, gespeichert; aus = Antippen still, Abspielknöpfe ausgegraut
  - **iPad:** Ton startet nach dem ersten Antippen (Safari-Vorgabe); im Test prüfen, ob Stummschalter
    bzw. Stumm-Modus den Ton unterdrückt, Ergebnis im README
  - Funktioniert in Edge und iPad-Safari; README beschreibt die Funktion
- **Grenzen:** eine Datei ohne Bibliotheken; bisheriges Verhalten beim Antippen (z. B. Griffeingabe)
  bleibt; Lautstärke über das Gerät
- **Punkte:**
  - [x] Entwurf im Chat, von Andreas bestätigt (09.12.2026); bewusst später: Akkordfolge
        durchschalten (`IDEEN.md`), Metronom, eigene Rhythmen
  - [ ] Umsetzen (Claude Code)
  - [ ] Test Edge und iPad (Andreas)
- **Nächster Handgriff:** erst nach dem Merge von PR #4 (und dem iPad-Test dort) beginnen, neuer
  Branch von `main`
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 09.12.2026) Nach dem Merge von PR #4 umsetzen wie unter „Fertig, wenn“. Klang
  (Abklingzeit, Helligkeit), Versatz beim Anschlag, Aussehen von Knöpfen und Mitleuchten
  entscheidet die Umsetzung (iPad-tauglich, Knöpfe mindestens 36 px); PR mit Testanleitung
- **Fragen an den Chat:**
