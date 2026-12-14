# Stand musik-tools

Stand: 09.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad-Test offen; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad-Test offen; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad-Test offen | siehe Block | `pentatonik/` |

## Unterbrochen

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
  - [ ] Test iPad (Andreas, Testanleitung PR #7, Schritt 9)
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
  - [ ] Test iPad (Andreas, Testanleitung PR #8, Schritt 11)
  - [ ] Übrige Texte in `docs/akkordtypen.md` nach r) durchsehen (Chat)
  - [x] PR #2 gemergt (07.12.2026, auf Wunsch von Andreas über den Auftrag, Merge-Commit `dd645c1`);
        GitHub Pages neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] PR #1 gemergt (07.12.2026, auf Wunsch von Andreas, Merge-Commit `5795a15`)
- **Nächster Handgriff:** Andreas: iPad-Tests PR #7 (Schritt 9) und PR #8 (Schritt 11); Chat: übrige
  Texte durchsehen
- **Ungeprüft / unsicher:** iPad-Safari (Touch, Breite der Griffliste); welche Griffe „die
  besten“ und welche „ungewohnt“ sind, ist eine Bewertung (Formel in `findGrips`); Daumen-Griffe
  nur grob begrenzt (Daumen höchstens 2 Bünde vom Zeigefinger entfernt); per Doppelklick
  (`file://`) nur geprüft, dass die App lädt und zeichnet (Tests liefen über einen lokalen Server)
- **Wartet auf Andreas:** iPad-Tests (PR #7, Schritt 9; PR #8, Schritt 11)
- **Wo:** `main` (PR #1–#3, #7 und #8 gemergt; Branches `dominanten`, `moll-dominante-skalennamen` bestehen noch; Branches `akkordname-griffe`, `akkord-erklaert`,
  `positionen-funktionen` bestehen noch); `pentatonik/index.html`, `pentatonik/README.md`,
  `README.md`, `docs/akkordtypen.md`, `werkzeuge/akkordtypen_einbauen.py`
- **Nicht gesichert:** –
- **Chats:** https://claude.ai/chat/f6239a54-6cce-4100-a2ce-972dac427489
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Skala über Akkord nach Position
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 14.12.2026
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
  - [x] Rückfrage von Claude Code (09.12.2026, wie der Auftrag vom 07.12. mit w) vom 09.12.
        zusammenpasst) beantwortet im Chat (10.12.2026, von Andreas bestätigt):
        y) **Darstellung mit gewähltem Griff** (seit w) der Normalfall) wie von Claude Code
           vorgeschlagen: Griff kräftig, übrige Akkordtöne blass, Skalentöne als Ringe wie bisher
           im Baukasten, aber nur im Bereich der gewählten Box bzw. Position; Grifftöne außerhalb
           der Skala gekennzeichnet
        z) **Zwei Knopfreihen im Reiter „Akkorde“** wie vorgeschlagen: „Lage“ filtert die
           Griffliste; „Position“ bzw. „Box“ gilt für die Skala, erscheint nur bei aktiver
           Überlagerung und hat denselben Zustand wie im Reiter „Skalen“. **Aber Kopplung in eine
           Richtung:** Wählt man eine Box bzw. Position, wählt die App den Griff des Akkords, der
           in dieser Box liegt (bei Pentatonik und Blues die CAGED-Form aus Punkt 4, z. B. Box 1
           A-Moll-Pentatonik → Am in E-Form, 5. Bund), und die Lage springt mit. Wählt man danach
           eine andere Lage oder einen anderen Griff, bleibt die Box unverändert („Griff hier,
           Skala dort“ bleibt möglich). Liegt in der Box kein Griff des Akkords, bleiben Griff und
           Lage unverändert. Grund: Ohne Kopplung stünden im häufigsten Fall Griff (offen–4.) und
           Skala (5. Bund) getrennt – genau das soll der Block verhindern
        aa) **Kein „▶ Skala“ im Reiter „Akkorde“** (nicht beschlossen)
  - [x] Auftrag des Chats (07.12.2026, ergänzt 10.12.2026): umsetzen wie unter „Fertig, wenn“ mit
        y), z), aa); Testfälle zu z) (Am + A-Moll-Pentatonik Box 1, Lage danach ändern, Box ohne
        Griff); Kennzeichnung und Anordnung der Knopfreihen entscheidet die Umsetzung. Klärung vor
        dem Start (Andreas bestätigt, 10.12.2026): „in der Box“ = alle gegriffenen Bünde im
        Bundbereich, Leersaiten zählen nicht; Reihenfolge CAGED-Form der Box, sonst erster
        passender Griff der Liste; „Alle“ koppelt nicht
  - [x] Umgesetzt und in Edge getestet (10.12.2026, Claude Code, Branch `skala-ueber-akkord`,
        PR #6). Box-Formen berechnet: E–D–C–A–G für alle 12 Grundtöne, Dur wie Moll, Pentatonik wie
        Blues, je Box eindeutig (Einschätzung des Chats bestätigt). 45 neue Prüfungen, 106 bisherige
        grün, Griffbrett und Griffliste in 52 Fällen gleich wie `main`. **Umsetzung entschieden:**
        Schalter „Überlagerung“ neben „Eingabe“ (nicht mehr im Baukasten), darunter die Box-Knöpfe
        mit Überschrift „Box · A Moll-Pentatonik“; Formname klein unter der Nummer (Knöpfe 46 px),
        Tooltip „Box 1 · E-Form“; Kennzeichnung als gestrichelter violetter Ring nur an kräftig
        gezeichneten Akkordtönen; Ringe nur, wo kein Akkordton steht; die Überlagerung übernimmt
        die Blue Note, wenn sie im Reiter „Skalen“ ergänzt ist; Kopplung nur über die Box-Knöpfe im
        Reiter „Akkorde“, unter sichtbaren Griffen (★ zuerst); kommt eine Box zweimal auf dem Hals
        vor, gewinnt der Griff, der in der Liste zuerst steht. **Hinweis:** E7 über A-Moll-Pentatonik
        kennzeichnet Gis und auch H (Quinte, ebenfalls nicht in der Skala)
  - [x] Fehler gefunden (Andreas, 10.12.2026, auf `main`): A-Dur, Position 4, 15 Bünde → keine
        Position markiert, alle Töne grau „außerhalb der gewählten Position“, kein Hinweis. Ursache
        (Chat): `computeBox` übernimmt eine Position nur, wenn sie ganz in 0 … N Bünde passt;
        Position 4 reicht bis Bund 16, eine Oktave tiefer bis Bund −2. Betrifft auch die
        Überlagerung im Reiter „Akkorde“ (gleiche Regel)
  - [x] Entscheidung im Chat (10.12.2026, Andreas bestätigt):
        ab) **Teilweise sichtbare Position:** Passt eine Position nicht ganz auf das sichtbare
            Griffbrett, zeigt die App den sichtbaren Teil (statt nichts) und dazu einen Hinweis,
            z. B. „Position 4 reicht bis Bund 16 – für die ganze Position mehr Bünde einstellen“.
            Gibt es mehrere Lagen (Oktaven), zählt die mit den meisten sichtbaren Tönen; passt
            eine ganz, gilt wie bisher nur diese. Knöpfe werden nicht ausgegraut. Gilt im Reiter
            „Skalen“ und für die Überlagerung im Reiter „Akkorde“; die Kopplung Box → Griff (z))
            sucht den Griff im sichtbaren Teil
  - [x] ab) umgesetzt (14.12.2026, Claude Code, PR #6): A-Dur, Position 4, 15 Bünde → Bünde
        10–15 markiert, Hinweis „Position 4 reicht bis Bund 16 – für die ganze Position mehr Bünde
        einstellen“ unter den Positionsknöpfen (auch im Reiter „Akkorde“); 24 Bünde → ganze
        Position, kein Hinweis. Vergleich mit dem Stand vorher über alle Stimmungen, Bündezahlen,
        Skalen, Grundtöne und Boxen: 52 181 Fälle, die ganz passten, unverändert; 7 219 bisher leere
        zeigen jetzt einen Teil, keiner bleibt leer. Kopplung: Positionsknopf 4 wählt Am
        `x 0 14 14 13 12`. Nebenbei behoben: „▶ Skala“ lief bei einer solchen Position in einen
        Fehler. Bei Gleichstand der sichtbaren Töne gilt die tiefere Oktave; bei 12 Bünden zeigt
        Position 4 deshalb den Teil am Sattel (0.–4. Bund), der Hinweis nennt trotzdem Bund 16
  - [x] Frage von Andreas im Chat (10.12.2026): warum über den Box-/Positionsknöpfen im Reiter
        „Akkorde“ „Position · A Dur“ steht, obwohl der Akkord Am ist. Erklärung: Die Überlagerung
        zeigt die Skala aus dem Reiter „Skalen“ (dort A-Dur, Position 4); kein Fehler, aber
        missverständlich. Entscheidung (14.12.2026, Andreas bestätigt):
        ac) **Überschrift eindeutig:** „Skala A-Dur (aus Reiter ‚Skalen‘) · Position“, bei
            Pentatonik und Blues „· Box“; Skalenname und Grundton wie in der Auswahl
        ad) **Bindestrich zwischen Grundton und Skalenname überall in der App** (A-Dur,
            A-Moll-Pentatonik, Fis-Phrygisch-Dominant), auch in der Kopfzeile des Reiters „Skalen“
            („A Dur“ → „A-Dur“), in „Skala erklärt“, in Links und Hinweisen; deutsch wie englisch
            prüfen (im Englischen ohne Bindestrich üblich: „A Major“)
        Skalenauswahl direkt im Reiter „Akkorde“ bewusst nicht jetzt
  - [x] ac) und ad) umgesetzt (14.12.2026, Claude Code, PR #6): Überschrift „Skala A-Dur (aus
        Reiter ‚Skalen‘) · Position“ bzw. „… · Box“; Bindestrich über eine Funktion `skalaName` im
        Titel, in „gleiche Töne wie“ / „… Modus von“, in Tooltips der Skalen-Links, in „Akkorde
        von …“ und in der Legende. Alle 14 Skalen × 12 Grundtöne, „Deutsch“ an und aus, automatisch
        durchsucht: keine Stelle ohne Bindestrich (einzig „ab D Dorisch, ab E Phrygisch …“ im Text zu
        Kirchentonarten, dort Aufzählung, bleibt). „Englisch“ verstanden als Schalter „Deutsch“ aus
        (die Oberfläche ist nur deutsch): auch dort mit Bindestrich, „F♯-Moll-Pentatonik“.
        `main` in den Branch gemergt (Merge-Commit `8b58087`), PR #6 ohne Konflikt
  - [x] Test durch Andreas am Laptop (14.12.2026, Testanleitung PR #6, Schritte 1–16): passt,
        sobald im Reiter „Skalen“ die passende Skala eingestellt ist (3–9 A-Moll-Pentatonik, 10
        C-Dur-Pentatonik, 13 A-Dur). Teilweise sichtbare Position, Überschrift und Bindestriche
        (ab)–ad)) im Test gesehen. Befunde:
        - Schritte 6 und 7 schienen zu scheitern, weil die Testanleitung die Skala nicht nennt
          (A-Dur statt A-Moll-Pentatonik eingestellt) und weil die Lage „alle“ mit dem Skalenknopf
          „Alle“ verwechselt wurde
        - Am mit Skala A-Dur: C gepunktet – korrekt, zeigt aber, dass man zum Wechseln der Skala
          den Reiter wechseln muss (→ Idee „Passende Skala zum Akkord“ in `IDEEN.md`)
  - [x] Entscheidungen im Chat (14.12.2026, Andreas):
        ah) **Eindeutige Knopfnamen:** Reihe „Lage“: „alle“ → **„alle Lagen“**, „ganzer Hals“ →
            **„alle Akkordtöne“**; Reihe „Skala … · Position/Box“ im Reiter „Akkorde“ und die
            Positions-/Boxreihe im Reiter „Skalen“: „Alle“ → **„ganze Skala“**
        ai) **Testanleitung PR #6:** bei jedem Schritt angeben, welche Skala (Grundton, Skala,
            Position) im Reiter „Skalen“ eingestellt sein muss (3–9 A-Moll-Pentatonik, 10
            C-Dur-Pentatonik „ganze Skala“, 13 A-Dur Position 4 …)
  - [x] ah) und ai) umgesetzt (14.12.2026, Claude Code, PR #6): Knöpfe „alle Lagen“, „alle
        Akkordtöne“ und in beiden Box-/Positionsreihen „ganze Skala“; nur die Beschriftung, die
        gespeicherten Werte bleiben gleich (in Edge mit altem gespeichertem Zustand geprüft, ohne
        Fehler); Texte in App und README angepasst. Testanleitung PR #6 neu: jeder Schritt nennt
        die Skala im Reiter „Skalen“, neuer Schritt 17 (Umbenennung), iPad jetzt Schritt 18
  - [x] Nachtest der Umbenennung (Andreas, 14.12.2026): passt
  - [x] PR #6 gemergt (14.12.2026, auf Wunsch von Andreas, Merge-Commit `e5ad5b6`); GitHub Pages
        neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [ ] Test iPad nach dem Merge (Andreas, Schritt 18)
  - [x] Frage von Claude Code beantwortet (Chat, 14.12.2026, Andreas bestätigt):
        ak) **Skalennamen mit Grundton bei mehrteiligen Moll-Namen:** Adjektiv vorne –
            „natürliches A-Moll“, „harmonisches A-Moll“, „melodisches A-Moll“ (statt
            „A-Natürliches Moll“ usw.). Unverändert: „A-Dur“, „A-Dorisch“, „E-Phrygisch-Dominant“,
            „A-Moll-Pentatonik“, „A-Moll-Blues“. In der Skalenauswahl (ohne Grundton) bleiben die
            Namen wie bisher. Großschreibung bleibt (nicht „a-Moll“), damit Akkord- und
            Skalennamen einheitlich sind; englisch unverändert
  - [x] ak) umgesetzt (14.12.2026, Claude Code, PR #8 zusammen mit aj)): „natürliches A-Moll“,
        „harmonisches A-Moll“, „melodisches A-Moll“ in Titel, „gleiche Töne wie“, Überschrift der
        Überlagerung, Legende, „Akkorde von …“ und Tooltips; nach „von“ im Dativ („5. Modus von
        harmonischem D-Moll“, „Akkorde von melodischem A-Moll“). Alle 14 Skalen auf A, „Deutsch“ an
        und aus, in Edge geprüft; die übrigen 11 unverändert
  - [x] Test PR #8 durch Andreas am Laptop (14.12.2026): passt; PR #8 gemergt (Merge-Commit `cede196`)
- **Nächster Handgriff:** Andreas: iPad-Test (Testanleitung PR #6, Schritt 18; Home-Bildschirm-App
  einmal mit Internet starten, dann neu starten)
- **Ungeprüft / unsicher:** iPad (Umbruch des Positionshinweises); `file://` nicht eigens geprüft
- **Wartet auf Andreas:** iPad-Test (PR #6, Schritt 18)
- **Wo:** `main` (PR #6 gemergt; Branch `skala-ueber-akkord` besteht noch); `pentatonik/index.html`,
  `README.md`, `pentatonik/README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Klavierklang und gemeinsames Tempo
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 14.12.2026 · **Zuletzt:** 14.12.2026
- **Schlagworte:** Ton, Klavier, Klang, Tempo, Arpeggio, Umschalter
- **Ziel:** Akkorde und Skalen auch mit Klavierklang hören (Andreas hat ein Klavier im Haus) und das
  Arpeggio im eigenen Tempo üben
- **Fertig, wenn:**
  - **Klavierklang selbst erzeugt** (Web Audio, ohne Audiodateien, offline): mehrere Obertöne,
    schneller Anschlag, natürliches Ausklingen, leichte Verstimmung der Obertöne wie bei
    Klaviersaiten; soll erkennbar nach Klavier klingen (Digitalpiano-Niveau genügt)
  - **Umschalter „Gitarre | Klavier“** in beiden Reitern rechts neben dem Tempo-Regler; gilt für
    alles, was klingt (Anschlag, Arpeggio, Skala, Antippen); gespeichert
  - **Klavier bei „▶ Anschlag“:** alle Töne gleichzeitig statt versetzt; Tonhöhen wie im
    gewählten Griff (bzw. Grundstellung bei „alle Akkordtöne“)
  - **Gemeinsamer Tempo-Regler:** ein Wert für Skala (Reiter „Skalen“) und Arpeggio (Reiter
    „Akkorde“), in beiden Reitern angezeigt (im Reiter „Akkorde“ rechts neben „▶ Arpeggio“),
    Bereich wie bisher (60–200 Schläge pro Minute, ein Ton pro Achtel); ändern in einem Reiter
    ändert ihn im anderen; gespeichert, bisheriger gespeicherter Skalen-Tempowert wird übernommen
  - Funktioniert in Edge und iPad-Safari; README beschreibt beides
- **Grenzen:** eine Datei ohne Bibliotheken; Gitarrenklang unverändert
- **Punkte:**
  - [x] Entscheidung im Chat (14.12.2026, Andreas): zuerst selbst erzeugter Klavierklang; wenn er
        zu künstlich klingt, später Samples prüfen (dann Audiodateien, mehrere MB, Lizenz klären);
        ein gemeinsamer Tempo-Regler statt getrennter
  - [ ] Umsetzen (Claude Code)
  - [ ] Test Edge und iPad, Klang beurteilen (Andreas)
- **Nächster Handgriff:** erst nach dem Merge des PR mit aj) und ak) (Dur-Dominante in Moll,
  Skalennamen) beginnen, neuer Branch von `main`
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 14.12.2026) Nach dem Merge des PR mit aj) und ak) umsetzen wie unter „Fertig,
  wenn“; Klanggestaltung (Zahl und Stärke der Obertöne, Abklingzeiten, ggf. Hammergeräusch) und
  Aussehen des Umschalters entscheidet die Umsetzung; PR mit Testanleitung, nicht mergen
- **Fragen an den Chat:**
