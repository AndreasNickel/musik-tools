# Stand musik-tools

Stand: 17.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop und iPad getestet; Nacharbeit Stufe 1 und Umbau Stufe 2 „Akkord Einfach“ (gängige Akkorde, senkrechtes Griffbild, Fingersatz, Ansichtsstufen) gemergt (PR #12, #13, 15.12.2026), Laptop und iPad getestet; Umbau Stufe 3 „Lied“ (Griffbilder, Kapo, Zieltöne, Tonart korrigieren) gemergt (PR #14, 17.12.2026), Laptop und iPad getestet; Umbau Stufe 4 „Metronom und Taktarten“ gemergt (PR #15, 17.12.2026), Laptop getestet | Andreas: iPad-Test Umbau Stufe 4 „Metronom“ (PR #15, siehe Block); danach „Eingabe der Folge: Korrektur und Hilfe“, dann Stufe 5 | `pentatonik/` |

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

### Skalen & Akkorde – Eingabe der Folge: Korrektur und Hilfe
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 17.12.2026 · **Zuletzt:** 17.12.2026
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
  - [ ] Umsetzen (Claude Code), nach Stufe 4
  - [ ] Test durch Andreas am Laptop und auf dem iPad, danach mergen
- **Nächster Handgriff:** Claude Code: nach dem Merge von Stufe 4 umsetzen
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`, `README.md`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 17.12.2026) wie unter „Fertig, wenn“, nach Stufe 4 und vor Stufe 5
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
  - **Erst nach Stufe 4** und dem Block „Eingabe der Folge: Korrektur und Hilfe“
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
  - [ ] Umsetzen (Claude Code), nach Stufe 4
  - [ ] Probeaufnahme mit drei Tönen (Andreas)
  - [ ] Test durch Andreas am Laptop (lokaler Server) und auf dem iPad, danach mergen
- **Nächster Handgriff:** Claude Code: nach Stufe 4 umsetzen; Andreas: Probeaufnahme nach
  `docs/eigene-samples.md`, sobald das Werkzeug steht
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/`, `samples-roh/`, `werkzeuge/`, `README.md`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 17.12.2026) Stufe 5 wie unter „Fertig, wenn“, erst nach dem Merge von Stufe 4.
  Bei Lizenzzweifeln oder wenn eine Quelle nicht passt: unten fragen statt selbst wählen
- **Fragen an den Chat:**

## Unterbrochen

### Skalen & Akkorde – Umbau Stufe 4 – Metronom und Taktarten
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 17.12.2026 · **Zuletzt:** 17.12.2026
- **Schlagworte:** Umbau, Metronom, Tempo, Vorzähler, Tap, Taktart, Taktwechsel, Rhythmus
- **Ziel:** Metronom überall (A-02), ein Tempo für alles (A-03) und Rhythmus in der Akkordfolge
  (A-05, Teil 2: Dauer per Punkt-Schreibweise, beliebige Taktarten, Taktwechsel im Stück)
- **Fertig, wenn:**
  - **Erst nach Stufe 3** (PR #14 gemergt; baut auf der Dauer je Akkord aus Befund 5 auf)
  - **Taktart als Daten:** Zähler (2–15), Notenwert (4 oder 8) und Gruppierung der Betonungen,
    z. B. `4/4`, `3/4`, `6/8`, `5/4 (3+2)`, `7/4`, `7/8 (2+2+3)`, `9/8 (2+2+2+3)`, `12/8`. Ohne
    Gruppierung gilt: x/4 jeder Schlag einzeln, 6/8 · 9/8 · 12/8 in Dreiergruppen, übrige x/8 in
    Zweiergruppen mit einer Dreiergruppe am Ende (5/8 = 2+3, 7/8 = 2+2+3). Eine Stelle im Code
    rechnet daraus Schläge, Betonungen und Dauer in Sekunden; Abspielen, Metronom und Mitleuchten
    nutzen nur sie
  - **Tempo zählt** (Regel, entschieden 17.12.2026): x/4 → Viertel; 6/8, 9/8, 12/8 → punktierte
    Viertel (die gefühlten Schläge); übrige x/8 (5/8, 7/8 …) → Achtel. Die Tempoanzeige nennt den
    Notenwert („100 ♩“, „60 ♩.“, „180 ♪“)
  - **Metronom in der Fußleiste** auf jedem Bildschirm und in jeder Ansichtsstufe: an/aus, Taktart
    (Auswahl der üblichen plus freie Eingabe), Schlaganzeige (● ○ ○ ○, Gruppenanfänge betont).
    Klick über die Weiche „Instrument“: kräftig auf der 1, mittel auf Gruppenanfängen, leise auf den
    übrigen Schlägen (bei 6/8 usw. leise auf jeder Achtel). Gemeinsamer Temporegler. Läuft beim
    Abspielen (Folge, Skala, Arpeggio, Akkord) im selben Takt mit, sonst frei. Einstellungen gespeichert
  - **Tempo tippen:** Knopf „Tap“ neben dem Temporegler; aus den letzten Tipps (mindestens 3, Abstand
    unter 2 s) wird das Tempo gemittelt und übernommen, im erlaubten Bereich
  - **Vorzähler:** vor dem Abspielen einer Folge ein Takt Klick in der Taktart des ersten Takts
    (Schlaganzeige zählt mit); Schalter „Vorzähler“ (gespeichert, Standard an). Gilt auch später
    für Backing Tracks
  - **Akkordfolge – Punkt-Schreibweise:** In einem Takt steht jedes Zeichen für einen Schlag, wenn
    Punkte vorkommen: `| C . . G |` = C drei Schläge, G einer; `| C G . . |` = C einer, G drei. Ohne
    Punkte wie bisher gleichmäßige Aufteilung. Passen die Zeichen nicht zur Zahl der Schläge, eine
    verständliche Meldung am Takt (nicht still korrigieren). Bei 6/8 usw. zählen die Punkte die
    gezählten Schläge (zwei je Takt), bei 7/8 die Achtel
  - **Akkordfolge – Taktart und Taktwechsel:** Feld „Taktart“ beim Lied (gespeichert mit der Folge,
    Standard 4/4; Vorlagen 4/4). In der Folge ändert ein Vermerk in eckigen Klammern die Taktart ab
    dem folgenden Takt bis zum nächsten Vermerk: `[3/4] Am | F | C | [4/4] G |`. Datenformat: jeder
    Takt trägt seine Taktart. Abspielen, Metronom, Vorzähler und Hervorhebung folgen dem Takt.
    Anzeige „12 Takte“ zählt weiter Takte
  - Transponieren, Kapo, Deutsch-Umschaltung und Speichern lassen Punkte und Vermerke unverändert
  - Testfälle: `Take Five`-artig `[5/4 (3+2)] Ebm . . Bbm7 . |` (Klickmuster stark-leise-leise-mittel-
    leise); `[7/4]` sieben Schläge; `[3/4] Am | Am | Am | [4/4] Am |` Wechsel hörbar und in der
    Schlaganzeige sichtbar; Tap bei ca. 90 ergibt 88–92
  - **Wiederholen** (Wunsch Andreas, 17.12.2026): Das Kästchen „Wiederholen“ der Akkordfolge
    wandert aus dem Lied-Bereich in die Fußleiste neben den Abspielknopf (im Einstieg „Lied“ also
    neben „Folge abspielen“). Der Hinweis „Tempo … (Regler unten)“ neben den Pfeilen entfällt, die
    Taktzahl („3 Takte“) bleibt bei der Folge. In anderen Einstiegen erscheint „Wiederholen“ nur, wo
    Wiederholen sinnvoll ist (Skala, Arpeggio), sonst nicht
  - **Nachschlagewerk:** neue Artikel `docs/wissen/taktarten.md` (Nr. 3) und
    `docs/wissen/geliehene-akkorde-und-modulation.md` (Nr. 4) und `docs/wissen/der-blues.md` (Nr. 5) und `docs/wissen/intervalle.md` (Nr. 6) (Chat, 17.12.2026, in
    `docs/wissen/README.md` eingetragen) per Skript einbetten; Artikel 3 sein Abschnitt 7 beschreibt
    das Ausprobieren mit dem Metronom – Schreibweisen dort bei Bedarf an die Umsetzung anpassen und
    Abweichungen unten melden
  - Funktioniert in Edge und iPad-Safari, offline; README (Bedienung und Datenformat) ergänzt
- **Grenzen:** keine Teile/Wiederholungen/Stopps (Backing Tracks), keine Schlagmuster, keine
  Triolen/Swing, keine Lautstärke-Einstellung je Klick
- **Punkte:**
  - [x] Entscheidungen im Chat (17.12.2026, Andreas): Vorzähler ja (auch für Backing Tracks), Tempo
        tippen ja, 6/8 zählt punktierte Viertel; allgemeine Taktarten statt fester Liste (Beispiele
        „Money“ 7/4, „Take Five“ 5/4) und Taktwechsel im Stück gleich mit einbauen (Beispiel „Golden
        Brown“), weil Nachrüsten teurer wäre
  - [x] Umgesetzt (Claude Code, 17.12.2026, Branch `lied-stufe4`, Commit `f0852f4`, PR #15 mit
        Testanleitung): alles unter „Fertig, wenn“. Taktart an einer Stelle (`taktart()`), Taktgeber
        `Uhr` auf der Audio-Uhr für Metronom, Vorzähler, Folge, Skala, Arpeggio; Tap; Tempo 40–300 in
        Einerschritten; Datenformat Version 3 (Taktart je Takt), Version 1 und 2 werden umgerechnet;
        Artikel 3–6 eingebettet. In `docs/wissen/taktarten.md` Abschnitt 7 Punkt 2 ein Satz ergänzt
        (Regler zählt bei 6/8 punktierte Viertel: gleich schnelle Achtel z. B. 3/4 bei 90 ♩ und 6/8
        bei 60 ♩.); sonst passen die Schreibweisen des Artikels. Edge automatisch (Klicks und
        Anschläge auf der Audio-Uhr gemessen, alle Testfälle oben erfüllt, Tap bei 90 → 88–92), alle
        Einstiege ohne Skriptfehler, Bildschirmfotos 1280/820 px; README ergänzt. Neun vorläufige
        Entscheidungen siehe „Fragen an den Chat“
  - [x] Antworten des Chats auf Fragen 1–9 (17.12.2026):
        1. Passt (Metronom im Lied nimmt die Taktart des ersten Takts). Dazu Befund A unten
        2. Passt
        3. **Ändern:** Ohne angegebene Gruppierung gilt 4/4 als 2 + 2 (kräftig – leise – mittel –
           leise), 2/4 und 3/4 nur die 1 betont (kräftig – leise …), 5/4 als 3 + 2, 7/4 als 4 + 3.
           Andere x/4 ohne Angabe: nur die 1 betont. Eine angegebene Gruppierung hat immer Vorrang.
           README (Regel) anpassen
        4. Passt
        5. Passt
        6. Passt
        7. Passt
        8. Passt (Fehler mit Meldung). `%` für „Takt wiederholen“ kommt mit den Wiederholungen der
           Backing Tracks (A-05)
        9. Passt (Taktart schon in „Einfach“)
  - [x] Laptop-Test durch Andreas (17.12.2026, läuft), Befund:
        A. **Taktart-Auswahl ohne Wirkung:** Beginnt die Folge mit einem Vermerk, z. B.
           `[7/4] Am . . . . . G`, hat die Auswahl „Taktart“ keine Wirkung mehr. Dann soll sie den
           Wert aus der Folge anzeigen (hier 7/4), ausgegraut sein und darunter kurz „festgelegt in
           der Folge“ stehen. Ohne Vermerk am Anfang bleibt sie bedienbar und gilt bis zum ersten
           Vermerk
        B. **„Kapo n:“ wirkt sofort beim Einfügen** (ohne Enter) – beim Einfügen gut. Beim
           **Eintippen** aber erst beim Bestätigen (Enter oder Verlassen des Feldes) umrechnen, sonst
           wird mitten im Tippen umgeschrieben (gleiche Regel wie im Block „Eingabe der Folge“)
        C. **Tempo direkt eingeben:** Die ausgegraute Zahl rechts neben dem Temporegler wird ein
           Eingabefeld (Zahl, 40–300, Enter oder Verlassen übernimmt; außerhalb des Bereichs auf die
           Grenze setzen). Regler und Feld zeigen immer denselben Wert
        D. **Vorzähler zu kurz:** Gerade wenn der erste Ton auf der Eins liegt, reicht ein Takt nicht
           Entscheidung (Chat, 17.12.2026, Andreas): **zwei Takte wie beim Einzählen einer Band** –
           erster Takt nur auf der 1 und auf jedem Gruppenanfang (4/4 als 2 + 2: 1 und 3; 6/8: 1 und
           4; 3/4: nur 1), zweiter Takt jeder Schlag nach den üblichen Betonungen. Während des
           Vorzählers zeigt die Schlaganzeige **große Zahlen** (gezählter Schlag, z. B. „1 … 3 …“
           dann „1 2 3 4“), gut lesbar auch auf dem iPad aus Spielabstand. Schalter bleibt
           „Vorzähler an/aus“. Taktart des Vorzählers = Taktart des ersten Takts
        Sonst passt alles (Andreas, 17.12.2026)
  - [x] Antwort 3 und Befunde A–D umgesetzt (Claude Code, 17.12.2026, Commit `108feb5`, PR #15,
        Testanleitung um „Nachtrag“ ergänzt): 3 Betonungen ohne Gruppierung 4/4 = 2+2, 5/4 = 3+2,
        7/4 = 4+3, übrige x/4 nur die 1; A Feld „Taktart“ zeigt den Vermerk am Anfang, ausgegraut,
        „festgelegt in der Folge“; B mit echten Tastendrücken geprüft: getippt wird schon bisher erst
        bei Enter bzw. Verlassen umgerechnet, beim Einfügen sofort – keine Änderung nötig; C Zahlenfeld
        neben dem Regler (40–300, Grenzen); D Vorzähler zwei Takte (erst 1 und Gruppenanfänge, dann
        jeder Klick) mit großer Zahl über der Fußleiste. Edge automatisch, alle Einstiege ohne
        Skriptfehler; README ergänzt
  - [x] Kurzer Test durch Andreas am Laptop (17.12.2026, „Nachtrag“): sonst passt alles, Befunde
        (Entscheidungen im Chat, 17.12.2026, Andreas):
        E. **Feld „Taktart“ bei Vermerk:** wirkt nicht ausgegraut, und der Hinweis darunter schiebt die
           Zeile aus der Flucht. Neu: Feld sichtbar deaktiviert (grauer Hintergrund und Text, ohne
           Pfeil); der Hinweis nicht darunter, sondern in der Beschriftung: „TAKTART · AUS DER FOLGE“.
           Die Zeile bleibt gleich hoch wie ohne Vermerk
        F. **6/8 klingt viel schneller als 3/4** bei gleicher Reglerzahl (Folge der Regel „6/8 zählt
           punktierte Viertel“: bei 90 sind es 270 statt 180 Achtel). Neu: Beim **Wechsel der
           Taktart** zwischen einer Taktart, die Viertel zählt, und einer, die punktierte Viertel oder
           Achtel zählt, rechnet die App die Tempozahl so um, dass die **Achtel gleich schnell
           bleiben** (90 ♩ in 3/4 → 60 ♩. in 6/8; 90 ♩ in 4/4 → 180 ♪ in 7/8; zurück ebenso; auf
           ganze Zahlen runden, Grenzen 40–300). Gilt für die Auswahl „Taktart“ (Metronom und Lied),
           nicht für Taktwechsel innerhalb einer Folge (dort zählt der Takt am Anfang). Falls 6/8 bei
           gleicher Zahl tatsächlich **exakt doppelt** so schnell war wie 3/4, ist das zusätzlich ein
           Fehler – bitte prüfen
        G. **Zahlen beim Vorzähler wie ein Schlagzeuger:** Klick bleibt (erster Takt auf der 1 und den
           Gruppenanfängen, zweiter jeder Schlag), aber die große Zahl zählt im ersten Takt die
           **Gruppen durch** („1“ … „2“ …), im zweiten die Schläge: 4/4 „1 – 2 – | 1 2 3 4“,
           3/4 „1 – – | 1 2 3“, 6/8 „1 – 2 – | 1 2“ (punktierte Viertel; leise Achtel-Klicks),
           7/8 (2+2+3) „1 – 2 – 3 – – | 1 2 3 4 5 6 7“ (Achtel)
  - [x] Befunde E–G umgesetzt (Claude Code, 17.12.2026, Commit `d30fa66`, PR #15, Testanleitung
        „Nachtrag 2“): E Feld grau ohne Pfeil, Beschriftung „Taktart · aus der Folge“, Zeile gleich
        hoch; F Tempo beim Wechsel über die Auswahl umgerechnet (Metronom und Lied, nicht bei
        Vermerken). Prüffrage: bei gleicher Zahl waren die Achtel in 6/8 1,5-mal so schnell wie in
        3/4 (gemessen 0,222 s statt 0,333 s), nicht doppelt – kein zusätzlicher Fehler; die Klicks kamen
        dreimal so oft (in 6/8 klickt jede Achtel); G große Zahl zählt erst die Gruppen, dann die
        gezählten Schläge (4/4, 3/4, 6/8, 7/8 geprüft). Edge automatisch, alle Einstiege ohne
        Skriptfehler; README ergänzt
  - [x] Kurzer Test durch Andreas am Laptop (17.12.2026, PR #15, „Nachtrag 2“): passt
  - [x] PR #15 gemergt (17.12.2026, auf Wunsch von Andreas, Merge-Commit `3e3fe11`); GitHub Pages
        neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [ ] Test iPad (Andreas, nach dem Merge)
- **Nächster Handgriff:** Andreas: iPad-Test (Testanleitung PR #15 mit beiden Nachträgen, quer und
  hoch); danach Block archivieren und Block „Eingabe der Folge: Korrektur und Hilfe“
- **Wartet auf Andreas:** iPad-Test PR #15
- **Wo:** `main` (PR #15 gemergt; Branch `lied-stufe4` besteht noch); `pentatonik/index.html`, `README.md`, `pentatonik/README.md`, `docs/wissen/taktarten.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:** (Claude Code, 17.12.2026; vorläufig so umgesetzt, gemergt wird erst nach
  der Antwort)
  1. **Taktart des Metronoms im Lied:** Die Fußleiste hat im Lied keine eigene Taktart; das Metronom
     nimmt die des ersten Takts der Folge (wie der Vorzähler), Anzeige „Taktart 5/4 (3+2) (Lied)“.
     Zwei Taktart-Felder auf einem Bildschirm wären verwirrend. Passt das?
  2. **Metronom an/aus nicht gespeichert:** Es startet aus (Safari gibt Ton erst nach einer
     Berührung frei, ein „an“ beim Start bliebe stumm). Gespeichert werden Taktart, Vorzähler und
     Wiederholen. Passt das?
  3. **Betonung in 4/4, 3/4:** Nach der Regel „x/4 jeder Schlag einzeln“ ist jeder Schlag ein
     Gruppenanfang: kräftig-mittel-mittel-mittel. Oder lieber kräftig-leise-mittel-leise (4/4 als
     2+2)?
  4. **Wann punktierte Viertel zählen:** nur wenn alle Gruppen Dreier sind (6/8, 9/8, 12/8, auch
     `15/8`); `9/8 (2+2+2+3)` und `3/8` zählen Achtel. Passt das?
  5. **Tempobereich 40–300** (bisher 60–200 in Fünfern): 7/8 in Achteln braucht mehr als 200, Tap
     braucht Einerschritte. Passt das?
  6. **„▶ Anschlag“** (ein einzelner Akkord) setzt das laufende Metronom nicht neu; Skala, Arpeggio
     und Folge beginnen mit einem neuen Takt. Passt das?
  7. **Wiederholen im Lied** gilt nur für die Folge; „▶ Arpeggio“ im Lied wiederholt nicht (im
     Einstieg „Akkord“ schon). Passt das?
  8. **Takt nur aus Punkten** (`| Am | . . . . |`) ist ein Fehler mit Meldung, nicht „vorigen Akkord
     weiter halten“. Passt das, oder soll das gehen (wie `%` im Leadsheet)?
  9. **Feld „Taktart“ im Lied** steht schon in „Einfach“ (Walzer sind auch für Einsteiger häufig).
     Passt das, oder erst ab „Mehr“?
