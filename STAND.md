# Stand musik-tools

Stand: 17.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop und iPad getestet; Nacharbeit Stufe 1 und Umbau Stufe 2 „Akkord Einfach“ (gängige Akkorde, senkrechtes Griffbild, Fingersatz, Ansichtsstufen) gemergt (PR #12, #13, 15.12.2026), Laptop und iPad getestet; Umbau Stufe 3 „Lied“ (Griffbilder, Kapo, Zieltöne, Tonart korrigieren) gemergt (PR #14, 17.12.2026), Laptop und iPad getestet; Umbau Stufe 4 „Metronom und Taktarten“ gemergt (PR #15, 17.12.2026), Laptop und iPad getestet; Eingabe der Folge (Vereinheitlichen, Kleinbuchstaben, Hilfe „?“, Rücksprung aus Artikeln) gemergt (PR #16, 17.12.2026), Laptop und iPad getestet (21.12.2026); Antworten 1, 3–6 der Durchsicht (Tonartnamen, Rückfall-Taktart, Tempo-Grenze, Prüfwerkzeug Hilfe) als PR #17 (21.12.2026) | Andreas: Nachtest PR #17 (Befunde 1 und 2, siehe Block „Eingabe der Folge“); dann Stufe 5a | `pentatonik/` |

## Geplant

### Skalen & Akkorde – Texte in akkordtypen.md durchsehen
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 17.12.2026
- **Schlagworte:** Texte, akkordtypen, Einsteiger, Erklärung
- **Ziel:** Die übrigen Texte in `docs/akkordtypen.md` (Akkordtypen, Akkordlehre) sind nach
  Entscheidung r) vom 07.12.2026 für Einsteiger verständlich: Fachbegriffe erklärt statt
  vorausgesetzt (Funktionen sind schon erledigt)
- **Fertig, wenn:** Der Chat hat alle Abschnitte durchgesehen und überarbeitet, Andreas hat
  stichprobenartig gelesen; Claude Code hat die Texte mit `werkzeuge/akkordtypen_einbauen.py`
  eingebaut
- **Punkte:**
  - [ ] Texte überarbeiten (Chat)
  - [ ] Einbauen (Claude Code)
- **Nächster Handgriff:** Chat: bei Gelegenheit, nicht dringend (aus dem Block „Griffe nach Lage
  und Eingabe per Akkordname“ übernommen)
- **Wartet auf Andreas:** –
- **Wo:** `docs/akkordtypen.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Akkordtypen: eine Tabelle der Grundformen
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 21.12.2026 · **Zuletzt:** 21.12.2026
- **Schlagworte:** Akkorderkennung, Akkordtypen, Intervalle, eine Stelle je Regel, Tests
- **Ziel:** Welche Terz und Quinte zu Dur, Moll, vermindert, übermäßig und sus gehören, steht an
  einer Stelle (Tabelle der Grundformen). Heute legen das `parseChordSuffix` (Name → Intervalle)
  und `builderIntervals` (Baukasten) je für sich fest; `analyzeChord` geht den umgekehrten Weg
  (Töne → Name). Alle drei lesen künftig die Tabelle (Antwort 2 des Chats, 21.12.2026)
- **Fertig, wenn:**
  - Eine Tabelle der Grundformen, die `parseChordSuffix`, `builderIntervals` und `analyzeChord`
    lesen; keine zweite Festlegung im Code
  - Eigene Tests der Akkorderkennung: Vergleich vorher/nachher über alle Grundtöne, Akkordtypen und
    Schreibweisen (Name → Töne, Baukasten → Töne, Töne → Name) ohne Unterschied, dazu
    `werkzeuge/hilfe_pruefen.py` und `werkzeuge/griffe_pruefen.py` ohne Fehler
  - Eigener Branch und PR mit Testanleitung; README (Weichen, „Eine Stelle je Regel“)
  - **Vor** der Idee „Erklären statt still schlucken“ (`IDEEN.md`), die auf diese Stelle aufbaut
  - **Reihenfolge:** nach Teilstufe 5a (Andreas, 22.12.2026: reiner Umbau im Inneren, 5a bringt
    zuerst den Klang; gebraucht erst für die Lernhinweise)
- **Punkte:**
  - [ ] Tabelle anlegen, drei Stellen umstellen (Claude Code)
  - [ ] Vergleich vorher/nachher und Prüfwerkzeuge (Claude Code)
  - [ ] Test durch Andreas
- **Nächster Handgriff:** Claude Code: nach Teilstufe 5a (Entscheidung Andreas, 22.12.2026); bis dahin nicht beginnen
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Umbau Stufe 5 – Klang
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 17.12.2026 · **Zuletzt:** 17.12.2026
- **Schlagworte:** Umbau, Klang, Samples, Service Worker, mehrere Dateien, Schlagmuster, Shuffle, eigene Aufnahmen
- **Ziel:** Gitarre und Klavier klingen natürlich (A-04), Schlagmuster (B-10) und Shuffle sind
  abspielbar, eigene Aufnahmen von Andreas lassen sich einbauen. Die App wird dafür auf mehrere
  Dateien umgestellt (Rahmen „Klang“ in `docs/anforderungen.md`)
- **Fertig, wenn:**
  - **Erst nach Stufe 4** und dem Block „Eingabe der Folge: Korrektur und Hilfe“ (PR #16 gemergt)
  - **In drei Teilstufen**, jede mit eigenem Branch, PR, Testanleitung und Test durch Andreas
    (Entscheidung Chat, 17.12.2026, damit kein Riesen-PR entsteht):
    - **5a Mehrere Dateien und Samples:** Punkte „Mehrere Dateien“, „Instrumente“, „Sparsam“,
      „Rückfall“. Die App klingt danach natürlich, sonst ändert sich nichts an der Bedienung
    - **5b Schlagmuster und Shuffle:** Punkte „Schlagmuster“ und „Shuffle“, auf dem Klang von 5a
    - **5c Eigene Aufnahmen:** Punkt „Eigene Aufnahmen“ mit Werkzeug und Probeeinbau; die
      Probeaufnahme kann Andreas schon während 5a/5b machen
  - **Mehrere Dateien:** Code, Ordner mit Samples und Service Worker, der alles für den
    Offline-Betrieb speichert; Update-Erkennung wie bisher. GitHub Pages und iPad (Home-Bildschirm)
    funktionieren offline. Testen am Laptop über einen lokalen Server (`file://` kann keine Samples
    nachladen); die Testanleitung nennt den Befehl und die Adresse
  - **Instrumente:** Akustikgitarre (Stahlsaiten), E-Gitarre, Klavier. Quellen: tonejs-instruments
    (Samples CC-BY 3.0; E-Gitarre ursprünglich Karoryfer, CC-BY 4.0), Klavier Salamander Grand Piano
    (seit 2022 gemeinfrei) oder die Klavier-Samples aus tonejs-instruments. Lizenz jeder Quelle vor
    dem Einbau prüfen und in `README.md` festhalten; in den Einstellungen „Klänge und Urheber“ mit
    Namensnennung
  - **Sparsam:** ein Ton je kleiner Terz, eine Lautstärkestufe, komprimiert (Format, das
    iPad-Safari und Edge abspielen). Größe je Instrument in der README. **Qualität nachladbar:**
    Klangsätze sind als Daten beschrieben (Instrument, Stufe, Töne, Dateien); eine Einstellung
    „Klangqualität: sparsam | hoch“ lädt einen größeren Satz bei Bedarf nach und speichert ihn
    offline. In dieser Stufe nur „sparsam“ liefern, „hoch“ nur vorsehen
  - **Rückfall:** Bis die Samples geladen sind (und wenn sie fehlen), spielt der heutige
    synthetische Klang. Alles läuft weiter über die Weiche „Instrument“
  - **Eigene Aufnahmen:** Ablauf nach `docs/eigene-samples.md` (Chat, 17.12.2026): Andreas legt
    WAV-Dateien in `samples-roh/` (nicht veröffentlicht), ein Werkzeug in `werkzeuge/` schneidet die
    Töne, normalisiert, wandelt um und legt einen neuen Klangsatz an (z. B. „Strat clean“). Eigene
    Klänge erscheinen in der Klangauswahl neben den mitgelieferten. Zuerst ein Probeeinbau mit drei
    Tönen
  - **Schlagmuster (B-10):** ↓↑ im Takt-Raster (Schläge der Taktart aus Stufe 4, Unterteilung in
    Achtel), Vorlagen Pop, Reggae, Funk, Walzer, Shuffle; eigene Eingabe als Text (z. B.
    `↓ ↓↑ ↑↓↑` oder `D DU UDU`); Abschlag von tief nach hoch, Aufschlag umgekehrt, leicht versetzt;
    Anzeige wie in der Skizze (Bildschirm 2). Im Einstieg „Lied“ spielt die Folge mit dem Muster
  - **Shuffle:** Schalter „gerade | Shuffle“ für Schlagmuster, Akkordfolge und Metronom (Achtel
    lang–kurz im Triolenverhältnis)
  - Funktioniert in Edge und iPad-Safari, offline; README ergänzt
- **Grenzen:** kein Schlagzeug, kein Bass, keine Begleitfiguren (Backing Tracks); keine
  Effektkette außer ggf. einfachem Hall; Nylongitarre nicht nötig
- **Punkte:**
  - [x] Entscheidungen im Chat (17.12.2026, Andreas): Stahlsaiten, E-Gitarre und Klavier (Nylon
        vorerst nicht); erst sparsam, wenn sich höhere Qualität unkompliziert nachladen lässt;
        eigene Aufnahmen unbedingt vorsehen (Anleitung `docs/eigene-samples.md`); Schlagmuster und
        Shuffle gehören in diese Stufe
  - [ ] 5a umsetzen (Claude Code), Test Laptop (lokaler Server) und iPad, mergen
  - [ ] 5b umsetzen (Claude Code), Test, mergen
  - [ ] Probeaufnahme mit drei Tönen (Andreas, jederzeit)
  - [ ] 5c umsetzen (Claude Code), Test, mergen
- **Nächster Handgriff:** Claude Code: nach Merge von PR #16 Teilstufe 5a; Andreas: Probeaufnahme
  nach `docs/eigene-samples.md` (drei Töne E2, E4, E5)
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/`, `samples-roh/`, `werkzeuge/`, `README.md`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 17.12.2026) Erst Befund 1 in PR #16 (Block „Eingabe der Folge“). Nach dessen
  Merge Teilstufe 5a wie unter „Fertig, wenn“ (eigener Branch, z. B. `klang-5a`, PR mit Testanleitung
  inkl. Befehl für den lokalen Server); 5b und 5c erst nach Merge der vorigen Teilstufe.
  Bei Lizenzzweifeln oder wenn eine Quelle nicht passt: unten fragen statt selbst wählen
- **Fragen an den Chat:**

## Unterbrochen

### Skalen & Akkorde – Eingabe der Folge: Korrektur und Hilfe
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 17.12.2026 · **Zuletzt:** 22.12.2026
- **Schlagworte:** Eingabe, Akkordfolge, Schreibweise, Korrektur, Hilfe, Fragezeichen, Liederbuch
- **Ziel:** Die Eingabe der Akkordfolge vereinheitlicht sich selbst und erklärt sich; dazu ein
  einheitliches Hilfe-Muster („?“) für die ganze App
- **Fertig, wenn:**
  - **Nach Stufe 4**, vor Stufe 5
  - **Vereinheitlichen:** Beim Bestätigen (Enter oder Verlassen des Feldes) schreibt die App jeden
    erkannten Akkord in einheitlicher Form zurück (`am` → `Am`, `FIS7` → `Fis7` bzw. `F♯7` nach dem
    Schalter „Deutsch“, `cmaj7` → `Cmaj7`); Takte, Punkte und Vermerke bleiben. Darunter kurz
    „korrigiert: am → Am, …“ mit Knopf „rückgängig“. Die Akkordreihe und die Griffbilder zeigen jeden
    Akkord nur einmal (Befund: `c` und `C` erschienen als zwei Akkorde)
  - **Einzelner Kleinbuchstabe ohne Zusatz** (`c`, `a`, `fis`): mehrdeutig, weil in alten
    Liederbüchern Moll klein geschrieben wird. Die App fragt einmal je Folge: „‚a‘: [A-Dur]
    [a-Moll (alte Liederbuch-Schreibweise)]“; die Wahl gilt für alle Kleinbuchstaben dieser Folge und
    wird mit ihr gespeichert. Bis zur Antwort gilt Dur (wie heute)
  - **Hilfe, Stufe 1:** Platzhaltertext im leeren Feld (z. B. `z. B. C | Am | F G`); der lange graue
    Text neben dem Feld entfällt
  - **Hilfe, Stufe 2:** kleiner Knopf **?** am Feld öffnet einen aufklappbaren Hilfebereich (wie die
    Erklärbereiche, kein Fenster darüber): Schreibweise mit Beispielen (Takte `|`, Punkte, Vermerke
    `[3/4]`, „Kapo 2:“, deutsche Namen, Bass `C/E`, Kleinbuchstaben), Link in den Artikel
    „Taktarten“. Gleiches Muster für das Feld „Akkordname“ im Einstieg „Akkord“
  - **Muster für später:** Das „?“ ist ein Baustein (Knopf + Text aus der Sammlung der
    Oberflächentexte), den jedes Bedienelement bekommen kann; in dieser Stufe nur die zwei Felder
  - **Nachschlagewerk:** neue Artikel seit Stufe 4 einbetten (Stand 17.12.2026:
    `docs/wissen/tonleitern-und-tonarten.md`, Nr. 7; maßgeblich ist `docs/wissen/README.md`)
  - Funktioniert in Edge und iPad-Safari; README ergänzt
- **Grenzen:** keine Tooltips beim Darüberfahren (gibt es auf dem iPad nicht); keine weiteren
  „?“ außer den zwei Feldern
- **Punkte:**
  - [x] Befund und Entscheidungen im Chat (17.12.2026, Andreas): Vereinheitlichen beim Bestätigen;
        Rückfrage beim einzelnen Kleinbuchstaben; Hilfe zweistufig (Platzhalter, „?“ mit
        aufklappbarem Bereich) als einheitliches Muster für die App
  - [x] Umgesetzt (Claude Code, 17.12.2026, Commit `76d06d3`, Branch `eingabe-hilfe`, PR #16 mit
        Testanleitung): Vereinheitlichen bei Enter bzw. Verlassen (Grund- und Basston wie in der App,
        Akkordtyp bleibt) mit „korrigiert: …“ und „rückgängig“; Reihe und Griffbilder schon vorher
        mit einheitlichen Namen; Rückfrage einmal je Folge (Wahl im Datenformat als `klein`,
        zurückgesetzt bei Vorlage, Laden ohne Wahl und leerem Feld; „rückgängig“ nimmt sie zurück;
        bei Moll folgt die Tonart); Platzhalter, „?“ als Baustein `hilfeBaustein` mit Text in
        `TEXTE.hilfe` an „Akkorde“ und „Akkordname“ (dort statt des Hinweises in „Mehr“), Link zum
        Artikel „Taktarten“; Artikel 7 eingebettet. Edge automatisch, 820 und 390 px, alle Einstiege
        ohne Skriptfehler, Tests aus Stufe 4 weiter grün; README ergänzt. Entscheidungen von Claude
        Code (vorläufig): bei „Kapo 2: …“ keine Rückfrage (Wahl der Folge, sonst Dur); der
        Akkordtyp wird nicht vereinheitlicht (`Amin` bleibt `Amin`)
  - [x] Befund 1 aus dem Test (Andreas, 17.12.2026, Testschritt 5): Der Link aus dem „?“ in den
        Artikel ist eine Einbahnstraße; aus dem Artikel kommt man nicht auf demselben Weg zurück
        (auf dem iPad als Home-Bildschirm-App gibt es keine Zurück-Taste des Browsers)
  - [x] Befund 1 beheben (Entscheidung Chat, 17.12.2026):
        - Wer über einen Link in einen Artikel springt, sieht im Artikel oben **und** am Ende einen
          Knopf „← zurück zu Lied / Akkordfolge“ (bzw. „… zu Akkord“, Name des Einstiegs aus den
          Oberflächentexten), zusätzlich zum Knopf „Übersicht“
        - Zurück heißt: derselbe Einstieg, derselbe Zustand, dieselbe Scrollposition, der
          Hilfebereich „?“ ist weiter aufgeklappt
        - Wer den Einstieg über die Leiste wechselt, verlässt den Rücksprung (der Knopf verschwindet)
        - Am Laptop tut die Zurück-Taste des Browsers (bzw. Alt+←) dasselbe; nur für diesen Sprung,
          nicht für jeden Wechsel des Einstiegs
        - Muster für später: Jeder künftige Link in einen Artikel (Stufe 7 Nachschlagewerk) nutzt
          denselben Rücksprung; README ergänzen
        - Erledigt (Claude Code, 17.12.2026, Commit `770c486`, PR #16 „Nachtrag: Befund 1“,
          Testschritt 5 ergänzt): `zuArtikel(datei)` merkt Einstieg, Scrollposition und den
          zuvor in „Nachschlagen“ geöffneten Artikel; Knopf oben und am Ende, bleibt auch nach
          Umweg über Übersicht oder andere Artikel; Browser-Zurück über einen eigenen Eintrag im
          Verlauf, den ein Wechsel über die Leiste wieder entfernt. Edge automatisch (alle Fälle,
          übrige Tests grün); README ergänzt
  - [x] Test durch Andreas am Laptop (17.12.2026): alle Schritte durch, einziger Befund ist Befund 1
  - [x] Befund 2 (Andreas, 17.12.2026, beim Nachtest): Im Einstieg „Akkord“ wird `am` im Feld
        „Akkordname“ nicht zu `Am` vereinheitlicht. Prüfung im Chat (Code-Stand nach `770c486`):
        Das Lesen der Akkordnamen ist gemeinsam (`parseChordName`), aber die Regeln der Eingabe
        (Vereinheitlichen, einzelner Kleinbuchstabe, „korrigiert … rückgängig“) stecken nur im
        Baustein Akkordfolge (`istKlein`, `einheitlich`, `vereinheitlichen`); `cNameIn` hat nur einen
        `input`-Handler. Weitere doppelte Stellen gefunden: `akkordTeile` wiederholt die Suche nach
        Grund- und Basston aus `parseChordName`; `parseName` (Stimmung) ist eine zweite, schlichtere
        Lesart von Tonnamen neben `parseNoteSpelled`
  - [x] Befund 2 beheben (Entscheidung Chat, 17.12.2026):
        - **Eine Stelle für die Regeln der Akkord-Eingabe** in der App (nicht im Baustein): Sie
          vereinheitlicht einen Namen, erkennt den einzelnen Kleinbuchstaben und liefert, was sie
          geändert hat. Die Akkordfolge und das Feld „Akkordname“ nutzen sie beide; jedes künftige
          Eingabefeld für Akkordnamen ebenso
        - **Feld „Akkordname“:** beim Bestätigen (Enter, Verlassen) wie die Folge: `am` → `Am`,
          darunter „korrigiert: am → Am“ mit „rückgängig“. Einzelner Kleinbuchstabe (`a`): dieselbe
          Rückfrage A-Dur / a-Moll; die Wahl gilt nur für diesen Namen (nicht gespeichert), bis zur
          Antwort Dur. Hilfe „?“ zum Akkordnamen um die Zeile zur Kleinschreibung ergänzen
        - **Doppelte Lesarten zusammenführen:** `akkordTeile` und `parseChordName` auf eine
          gemeinsame Zerlegung (Grundton, Rest, Basston) stützen; `parseName` durch
          `parseNoteSpelled` ersetzen, wenn sich dabei nichts ändert
        - **Durchsicht:** Claude Code prüft den ganzen Code auf weitere doppelt definierte Regeln
          oder Daten (Tonnamen, Akkordtypen, Schreibweisen, Taktarten, Texte) und listet die Funde
          unten unter „Fragen an den Chat“. Zusammenführen nur, wo es eindeutig ist; sonst erst fragen
        - Nachweis: dieselben Eingaben (`am`, `FIS7`, `cmaj7`, `a`, `c/e`) ergeben in beiden Feldern
          dasselbe; alle bisherigen Tests grün
        - Erledigt (Claude Code, 17.12.2026, Commit `ad5ff28`, PR #16 „Nachtrag 2“ mit
          Testschritt 8): Regeln in der App (`einheitlicherName`, `vereinheitlicheEingabe`,
          `korrekturBaustein`), Folge und Akkordname nutzen sie; `zerlegeAkkord` für
          `parseChordName` und `akkordTeile` (22 680 Fälle wie vorher); `parseName` ersetzt durch
          `parseNoteSpelled(name, false)` (Saitennamen aller Stimmungen gleich); dazu eindeutig
          zusammengeführt: Tempo-Grenzen (`tempoInGrenzen`, Regler und Zahlenfeld aus den
          Konstanten), Fehlertexte für Akkordnamen in `TEXTE`, `esc` maskiert auch `"`. Nachweis:
          `am`, `FIS7`, `cmaj7`, `c/e`, `a`, `X9`, `Bb7`, `hm7/fis` deutsch und international in
          beiden Feldern gleich; alle Tests grün; README ergänzt. Übrige Funde unten als Fragen
  - [x] Nachtest Schritt 5 (Rückweg aus dem Artikel, Commit `770c486`) durch Andreas am Laptop
        (17.12.2026): in Ordnung; einziger neuer Befund ist Befund 2
  - [x] Nachtest Schritt 8 „Akkordname“ durch Andreas am Laptop (17.12.2026): passt
  - [x] PR #16 gemergt (17.12.2026, auf Wunsch von Andreas, Merge-Commit `3039f7b`); GitHub Pages neu
        gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] Test auf dem iPad (Andreas, 21.12.2026; Schritte 1, 3, 5 und 8): alles in Ordnung
  - [x] Fragen 1–6 von Claude Code (unten) entschieden (Andreas, 21.12.2026: „1–6 passt so“, wie
        vom Chat empfohlen): 1 eine Stelle, deutsche Regel „A-Dur, a-Moll“ (Dur groß, Moll
        klein) unabhängig vom Schalter „Deutsch“; 2 ja, aber als eigener Block mit eigenen Tests
        (berührt die Akkorderkennung), vor der Idee „Lernhinweise“; 3 so lassen (der Baustein
        bleibt unabhängig); 4 ja, Konstante; 5 ja, überall auf die Grenze setzen; 6 automatischer
        Test: jedes Beispiel der Hilfe „?“ muss sich lesen lassen
  - **Pause (Andreas, 17.12.2026, 23:47):** Andreas ist ein paar Tage unterwegs. Beim nächsten
    „weiter“ bringt ihn der Chat **sehr ausführlich** auf Stand: was seit dem 15.12. gebaut und
    entschieden wurde (Stufen 1–4, PR #16 mit Befunden 1 und 2), was offen ist (iPad-Test PR #16,
    Fragen 1–6), was als Nächstes kommt (Teilstufe 5a Klang, dann 5b, 5c; Probeaufnahme nach
    `docs/eigene-samples.md`), neue Ideen (`IDEEN.md`: „Erklären statt still schlucken“, „Melodieton
    → passende Akkorde“) und Chat-Aufgaben (Artikel „Wie ein Akkord gebaut ist“, „Melodie und
    Akkord: harmonisieren“, später „Stimmung und Klang“; Block „Texte in akkordtypen.md
    durchsehen“). Claude Code beginnt 5a erst nach dem iPad-Test und den Antworten auf 1–6
  - [x] Antworten 1, 3–6 umgesetzt (Claude Code, 21.12.2026, Branch `tonartnamen`, PR #17):
        `tonartName` (Dur groß, Moll klein, auch Skalentitel „natürliches a-Moll“; Skalennamen wie
        „A-Moll-Pentatonik“ bleiben groß), `TAKTART_RUECKFALL` (Baustein: `RUECKFALL`, 4/4 der alten
        Folgen und Vorlagen bleibt als Tatsache der Daten), Tempo auf die Grenze in `app.setzeTempo`
        und beim Start, `werkzeuge/hilfe_pruefen.py` (40 Beispiele lesbar); Edge automatisch geprüft
  - [x] Block „Akkordtypen: eine Tabelle der Grundformen“ unter „Geplant“ angelegt (21.12.2026)
  - [x] Befund 1 zu PR #17 (Andreas, 22.12.2026, beim Test): `Am | Dm` versehentlich ins Feld
        „Akkordname“ (Einstieg „Akkord“) getippt; nach dem ersten `|` erscheint „Den Zusatz nach dem
        Grundton verstehe ich nicht“. Untersuchung im Chat: kein neuer Fehler (Lesart unverändert gegen
        `main`), das Feld nimmt einen Akkord; aber die Meldung führt in die Irre
  - [x] Befund 1 behoben (Claude Code, 22.12.2026, `istFolgeText`, `Akkordfolge.uebernimmText`; Edge automatisch geprüft), noch in PR #17 (Entscheidung Chat und Andreas, 22.12.2026; Auftrag
        freigegeben 22.12.2026): Enthält die Eingabe im Feld „Akkordname“ `|` (oder mehrere durch
        Leerzeichen getrennte gültige Akkordnamen), meldet die App statt des Fehlers zum Zusatz:
        „Hier steht ein einzelner Akkord. Eine Folge mit „|“ gehört in den Einstieg „Lied /
        Akkordfolge“.“ mit Knopf **„In „Lied“ übernehmen“** (übernimmt den Text als Folge, wechselt den
        Einstieg; über die zentralen Regeln der Akkord-Eingabe). Text in `TEXTE`
  - [x] Befund 2 zu PR #17 (Andreas, 22.12.2026, Testschritt 1): Andreas tippte `f#-moll` ins Feld
        „Akkorde“ und bekam „Nicht erkannt: f#-moll“. Anlass war die Testanleitung („Feld „Tonart“:
        `Am | Dm | E7` eintippen“; „Tonart“ ist eine Auswahl, getippt wird ins Feld „Akkorde“, und die
        Tonartnamen „f♯-Moll“ der Auswahl lasen sich wie Eingaben)
  - [x] Befund 2 behoben (Claude Code, 22.12.2026, `tonartAlsAkkord`; `hilfe_pruefen.py` 43 Beispiele lesbar; Edge automatisch geprüft), noch in PR #17 (Entscheidung Chat und Andreas, 22.12.2026; Auftrag
        freigegeben 22.12.2026): Die zentralen Regeln der Akkord-Eingabe verstehen die Zusätze
        „-moll“, „moll“, „-dur“, „dur“ (jede Groß- und Kleinschreibung, auch `a-Moll`, `C-Dur`,
        `fis-moll`) und korrigieren sichtbar mit dem vorhandenen „korrigiert … rückgängig“, mit
        Erklärung: „korrigiert: f#-moll → F♯m (Tonartname; als Akkord schreibt man m)“. Gilt in
        beiden Feldern („Akkorde“ und „Akkordname“); Text in `TEXTE`; Beispiel in die Hilfe „?“
        (`hilfe_pruefen.py` deckt es dann ab)
  - **Hinweis für Testanleitungen (Chat, 22.12.2026, gilt ab jetzt):** Jeder Schritt nennt das
    Bedienelement so, wie es in der App heißt, und die Art der Bedienung (tippen in …, wählen in …,
    tippen auf …). Erwartete Anzeigen stehen getrennt von Eingaben, damit man sie nicht für
    Eingaben hält
  - [x] Test PR #17 durch Andreas am Laptop (22.12.2026): abgeschlossen; Befunde 1 und 2, sonst in
        Ordnung
  - [x] Testanleitung im PR #17 neu nach dem „Hinweis für Testanleitungen“ (22.12.2026): Schritte 6 und 7 neu, Schritt 1 klargestellt
  - [x] Befund 3 zu PR #17 (Andreas, 22.12.2026): „Nicht erkannt“ erscheint schon beim Tippen, bei
        jeder unfertigen Eingabe (z. B. `fis-mo`). Prüfung im Chat am Code von Branch `tonartnamen`:
        Beim Tippen prüft `app.gueltig` nur mit `parseChordName`, ohne die Regeln der Akkord-Eingabe
        (`einheitlicherName`, `tonartAlsAkkord`); erst beim Bestätigen gelten sie. `fis-moll` fertig
        getippt bleibt deshalb ohne Enter als „Nicht erkannt“ stehen, obwohl Enter es zu `Fism`
        korrigiert. Die App wertet beim Tippen also anders aus als beim Bestätigen
  - [x] Befund 3 behoben (Claude Code, 22.12.2026, `lesbarerAkkord` für Tippen, `app.gueltig` und
        `app.tonartAus`; Meldungen über `tipppause`, `TIPPPAUSE_MS` = 1 s; Edge automatisch mit
        Wartezeiten, 28 Prüfungen; Testanleitung Schritt 8), noch in PR #17 (Entscheidung Chat und
        Andreas, 22.12.2026, Auftrag freigegeben):
        - **Eine Auswertung:** Beim Tippen gelten dieselben Regeln wie beim Bestätigen (gültig ist,
          was nach `einheitlicherName` lesbar ist), in beiden Feldern. `fis-moll` zeigt schon beim
          Tippen den Akkord Fism; die sichtbare Korrektur „korrigiert … rückgängig“ bleibt beim
          Bestätigen
        - **Meldung verzögert:** Gültige Eingaben werden weiter sofort übernommen (Reihe, Griffbild).
          Die Fehlermeldung („Nicht erkannt“, „Zusatz … verstehe ich nicht“, Hinweis Folge im Feld
          „Akkordname“) erscheint erst nach Enter, beim Verlassen des Feldes oder nach etwa einer
          Sekunde Tipppause; tippt man weiter, verschwindet sie wieder bis zur nächsten Pause
        - Begründung: Die App geht auch an Einsteiger; die halten ein „verstehe ich nicht“ mitten
          im Tippen für ihren eigenen Fehler
        - Testanleitung: Schritt „fis-moll vollständig tippen und warten, ohne Enter“ (erwartet: Fism,
          keine Meldung), dazu eine unfertige Eingabe (Meldung erst nach der Pause)
  - [x] Nachtest PR #17 am Laptop durch Andreas (22.12.2026, Schritte 6–8): in Ordnung
  - [x] Artikel 8 eingebettet (Claude Code, 22.12.2026, `987a968`; Edge automatisch: acht Artikel in der
        Reihenfolge der README, Artikel 8 öffnet sich, Links auflösbar; Testanleitung Schritt 9), PR #17
        gemergt (22.12.2026, `c408894`; Pages-Stand gleich `main`) (Freigabe Chat, 22.12.2026: nur Text, kein Eingriff in
        die Bedienung, darum kein eigener PR); dann mergen, iPad (Schritte 1–3, 6–8, dazu
        „Nachschlagen“ zeigt acht Artikel, Artikel 8 öffnet sich)
  - [x] Befund 4 (Andreas, 22.12.2026, beim Lesen von Artikel 8 in der App): Der Artikel verweist auf
        `docs/theorie.md` – eine interne Datei, die es in der App nicht gibt. Durchsicht aller Artikel
        im Chat: weitere interne oder veraltete Stellen gefunden und korrigiert (Chat, 22.12.2026):
        Artikel 8 (Verweis auf `theorie.md` durch kurze Erklärung und Link ersetzt, Datum der
        Entdeckung entfernt), Artikel 1 (`docs/skalen.md`, „noch nicht geschrieben“), Artikel 2, 3, 4,
        6 („(geplant)“ bei inzwischen vorhandenen Artikeln, jetzt als Link), Artikel 3 und 5
        („sobald das Metronom in der App ist“). Regel dazu in `docs/wissen/README.md`
  - [x] iPad-Test PR #17 durch Andreas (22.12.2026): in Ordnung
  - [x] Befund 4, Nachtrag (Andreas, 22.12.2026): In allen acht Artikeln steht kein „Chat“ mehr –
        Kopfzeile jetzt „Stand: TT.MM.JJJJ · mit Quellen“, Unbelegtes als „nicht eigens belegt“ (Chat,
        22.12.2026). Die Übersicht in „Nachschlagen“ liest den Stand weiter aus „Stand: …“ und zeigt
        damit Datum und Art
  - [ ] Alle acht Artikel neu einbetten (`werkzeuge/akkordtypen_einbauen.py`), eigener
        kleiner Branch und PR; dabei prüfen, ob irgendein Artikel noch `docs/`, `.py`, `STAND` oder
        einen Link auf eine nicht eingebettete Datei enthält (am besten als Prüfung im Werkzeug)
- **Nächster Handgriff:** Claude Code: alle acht Artikel neu einbetten (Befund 4, eigener PR); Andreas: PR kurz prüfen; dann Block ins Archiv und Teilstufe 5a
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #17 gemergt am 22.12.2026, Branch `tonartnamen` besteht noch); PR #16 gemergt, Branch `eingabe-hilfe` besteht noch; `pentatonik/index.html`, `README.md`, `werkzeuge/hilfe_pruefen.py`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 22.12.2026) Befund 4: alle acht Artikel neu einbetten, mit Prüfung auf
  interne Verweise im Einbau-Werkzeug (Treffer = Fehlermeldung), eigener kleiner Branch und PR mit
  Testanleitung (Artikel 8, Abschnitt 1: kein `docs/theorie.md`, Link „Intervalle“ öffnet den Artikel;
  Kopfzeilen der Artikel 1–4, 6 zeigen Links statt „(geplant)“; kein Artikel enthält „Chat“; die
  Übersicht zeigt „Stand: Datum · mit Quellen“)
- **Fragen an den Chat:**
  1. **Tonart-Namen an drei Stellen, uneinheitlich** (Durchsicht Befund 2): Das Feld „Tonart“ der
     Folge schreibt „A-Moll“ (`TEXTE.folge.tonartName`). „Skala erklärt“ schreibt bei „Deutsch“
     Moll klein, „a-Moll“ (eigene `tonartName` und Kleinschreibung im Code), die Rückfrage zum
     Kleinbuchstaben ebenfalls „a-Moll“. Soll es eine Stelle mit einer Regel geben, und welche:
     Moll klein (a-Moll, fis-Moll) wie im Deutschen üblich, oder überall groß?
  2. **Akkordtypen → Töne an zwei Stellen:** `parseChordSuffix` (Name → Intervalle) und
     `builderIntervals` (Baukasten: Terz und Quinte je Grundform, Septime, Optionstöne) legen
     beide fest, welche Terz und Quinte zu Dur, Moll, vermindert, übermäßig, sus gehören;
     `analyzeChord` geht den umgekehrten Weg (Töne → Name). Zusammenführen, z. B. eine Tabelle der
     Grundformen, die alle drei lesen? Das berührt die Akkorderkennung und braucht eigene Tests
  3. **Maskieren für HTML zweimal:** global `esc`, im Baustein Akkordfolge eine eigene Funktion `e`
     (der Baustein berührt die App nur über `app`). So lassen, oder `app.esc` übergeben?
  4. **Rückfall-Taktart „4/4“** steht an etwa 15 Stellen als Text (Metronom, Folge, Umrechnung
     alter Folgen). Eine Konstante dafür? Ändert nichts am Verhalten
  5. **`app.setzeTempo` verwirft** ein Tempo außerhalb 40–300 (eine geladene Folge mit Tempo 20
     behält das bisherige Tempo); Tap, Zahlenfeld und Taktartwechsel setzen dagegen auf die Grenze.
     Einheitlich auf die Grenze setzen?
  6. **Hinweis:** Die Schreibweisen in der Hilfe „?“ zum Akkordnamen (`TEXTE.hilfe`) sind von Hand
     geschrieben; was `parseChordSuffix` versteht, steht nur im Code. Bei neuen Schreibweisen
     beide nachziehen
