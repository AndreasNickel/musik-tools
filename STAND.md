# Stand musik-tools

Stand: 17.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop und iPad getestet; Nacharbeit Stufe 1 und Umbau Stufe 2 „Akkord Einfach“ (gängige Akkorde, senkrechtes Griffbild, Fingersatz, Ansichtsstufen) gemergt (PR #12, #13, 15.12.2026), Laptop und iPad getestet; Umbau Stufe 3 „Lied“ (Griffbilder, Kapo, Zieltöne, Tonart korrigieren) gemergt (PR #14, 17.12.2026), Laptop getestet | Andreas: iPad-Test Umbau Stufe 3 „Lied“ (PR #14); danach Umbau Stufe 4 „Metronom“ (siehe Block) | `pentatonik/` |

## Geplant

### Skalen & Akkorde – Umbau Stufe 4 – Metronom und Taktarten
- **Zustand:** geplant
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
    `docs/wissen/geliehene-akkorde-und-modulation.md` (Nr. 4) und `docs/wissen/der-blues.md` (Nr. 5) (Chat, 17.12.2026, in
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
  - [ ] Umsetzen (Claude Code), nach dem Merge von Stufe 3
  - [ ] Test durch Andreas am Laptop und auf dem iPad, danach mergen
- **Nächster Handgriff:** Claude Code: nach Stufe 3 umsetzen, Branch zum Testen ausgecheckt lassen,
  Fragen zur Umsetzung unten eintragen
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`, `README.md`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 17.12.2026) Stufe 4 wie unter „Fertig, wenn“, erst nach dem Merge von Stufe 3.
  Testanleitung mit Schritt 0. Bei Zweifeln an Musiktheorie oder Schreibweise unten fragen
- **Fragen an den Chat:**

## Unterbrochen

### Skalen & Akkorde – Umbau Stufe 3 – Lied
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 15.12.2026 · **Zuletzt:** 17.12.2026
- **Schlagworte:** Umbau, Lied, Akkordfolge, Kapo, Zieltöne, Griffbilder, Tonart, Ansichtsstufe
- **Ziel:** Der Einstieg „Lied / Akkordfolge“ dient Anfänger (Lied begleiten, Kapo), Bandgitarrist
  und Umsteiger (Zieltöne beim Solieren). Anforderungen B-07, B-08, C-05, C-07, D-05 aus
  `docs/anforderungen.md`; Skizze https://claude.ai/artifact/6RtvUEwqQXit24FZnwotMS (Bildschirm 2)
- **Fertig, wenn:**
  - **Griffbilder nebeneinander:** unter der Folge je vorkommendem Akkord (einmal, in der Reihenfolge
    des ersten Auftretens) ein senkrechtes Griffbild wie im Einstieg „Akkord“ (Griffstil, Finger/Ton,
    Fingersatz aus der Tabelle, sonst Hinweis); darunter der Name. Der aktuelle Akkord ist
    hervorgehoben (auch beim Abspielen); ein Tipp macht ihn zum aktuellen Akkord. Bei wenig Platz
    umbrechen. Griffstil und Finger/Ton gelten gemeinsam mit dem Einstieg „Akkord“
  - **Kapo (Variante A, entschieden 15.12.2026):** Eingegeben wird, **was klingt**. Auswahl „Kapo“
    (kein, 1.–9. Bund, „− / +“), gespeichert mit der Folge (Datenformat um `kapo` ergänzen,
    README). Mit Kapo zeigen Griffbilder und Griffliste die **Griffe, die man greift** (klingender
    Akkord um die Kapo-Halbtöne tiefer), Name groß als Griff, klein der klingende Akkord: „C (klingt
    D)“. Das Griffbrett zeichnet den Kapo als Balken im Bund; Griffe und Zieltöne liegen darüber an
    ihrer wirklichen Stelle. Abspielen klingt in der klingenden Tonart
  - **Kapo-Vorschlag:** Die App prüft Kapo 0 bis 7: Bei wie vielen Akkorden der Folge ist der Griff
    ein gängiger Griff aus `docs/griffe-gaengig.md` (Standardstimmung, Grundstellung)? Gibt es eine
    Kapo-Lage mit mehr gängigen Griffen als die eingestellte, steht ein antippbarer Hinweis da, z. B.
    „Mit Kapo im 2. Bund greifst du nur gängige Griffe: C, F, G“. Bei Gleichstand die niedrigste
    Lage. Ein Tipp stellt den Kapo ein
  - **Eingabe „Kapo n: …“:** Beginnt die Eingabe mit „Kapo 2:“ (auch „Capo 2:“), gelten die folgenden
    Akkorde als **Griffe**: Die App stellt Kapo 2 ein, rechnet die Folge in klingende Akkorde um
    (zwei Halbtöne höher), schreibt sie so ins Eingabefeld und zeigt kurz „umgerechnet: Kapo 2,
    klingend D | G | A“
  - **Zieltöne:** Schalter „Zieltöne“ (gespeichert). Auf dem Griffbrett für den aktuellen Akkord:
    Akkordtöne gefüllt in den Rollenfarben (1 orange, 3 blau, 5 grün, 7 violett, übrige dunkelgrau,
    mit Zahl), dazu die übrigen Töne der passenden Skala als Ring. Nur im Lage-Bereich des gezeigten
    Griffs (offen–4., 5.–8., 9.–11., ab 12.), Legende „gefüllt: Akkordton, landet sicher · Ring: passt
    dazwischen“. **Skala wählt die App:** Tonart in Dur → Dur-Pentatonik, in Moll →
    Moll-Pentatonik; **Blues** (Dur-Tonart und der Akkord auf der I. Stufe ist ein Septakkord, z. B. A7
    in A-Dur; oder Moll-Blues) → Moll-Pentatonik mit Blue Note auf dem Grundton der Tonart. Der
    Skalenname steht nur in „Alles“ („Zieltöne aus A-Moll-Pentatonik mit Blue Note“). Wechselt der
    Akkord, wechseln die Akkordtöne, die Skala bleibt (gilt für die ganze Folge)
  - **Tonart korrigieren, ohne zu verschieben:** neben „Tonart“ ein Knopf „Tonart stimmt nicht?“; er
    öffnet eine Auswahl aller 24 Tonarten, die Wahl ändert nur die Tonart (Beschriftung, Stufen,
    Zieltöne), nicht die Akkorde. Gespeichert mit der Folge. Danach verschieben Tonart-Liste und
    „− / +“ wie bisher, ausgehend von der korrigierten Tonart
  - **Ansichtsstufen im Einstieg „Lied“** (`data-ab`):
    - **Einfach:** Eingabe, Vorlagen, Tonart mit „− / +“, Kapo mit Vorschlag, Griffbilder,
      Durchschalten, Abspielen, Speichern/Laden
    - **Mehr:** dazu Griffbrett und Zieltöne, „Tonart stimmt nicht?“
    - **Alles:** dazu Griffliste mit Filtern, ★/✕, Skalenname bei den Zieltönen
  - Wechsel der Stufe verliert keinen Zustand; gespeicherte Folgen von vorher laden ohne Kapo
  - Funktioniert in Edge und iPad-Safari (quer und hoch), offline; README ergänzt
- **Grenzen:** kein Schlagmuster (kommt mit der Stufe „Klang“), keine Begleitfiguren/Tab, keine
  Skalenwahl von Hand bei den Zieltönen im Lied (dafür gibt es die Überlagerung im Einstieg
  „Akkord“), keine eigene Skala je Akkord
- **Punkte:**
  - [x] Entscheidungen im Chat (15.12.2026, Andreas): Umfang wie unter „Fertig, wenn“; Kapo nach
        Variante A (Eingabe klingend, App zeigt Griffe, Kapo-Vorschlag; „Kapo n:“ als Hilfe für
        Liederbuch-Angaben); Zieltöne mit automatischer Skala; Schlagmuster in die Stufe „Klang“
  - [x] Umgesetzt (Claude Code, 15.12.2026, Branch `lied-stufe3`, Commit `9f20115`, PR #14): alles
        unter „Fertig, wenn“. Zusätzlich: Im Lied gilt bei „Lagerfeuer“ jetzt der Tabellengriff (wie
        im Einstieg „Akkord“), sonst „nah am vorigen“; großer Akkordname im Lied erst ab „Mehr“.
        Fragen 1–3 vorläufig nach Vorschlag, Frage 4 neu (siehe unten). Edge automatisch (neuer
        Test Lied; bisherige Tests mit „Standard“ und Kern 8 800 Fälle unverändert), Bildschirmfotos
        1280/820 px; README und Steckbrief ergänzt
  - [x] Antworten des Chats auf Fragen 1–4 (15.12.2026): **alle vier passen wie vorläufig
        umgesetzt** (1 Schreibweise nach gegriffener Tonart; 2 Moll-Blues = Moll-Tonart mit Im7 und
        IVm7; 3 Akkorde ohne gängigen Griff zählen nicht mit, Hinweis nennt nur die gängigen; 4 nur
        die 17 ★-Akkorde zählen – Barré-Griffe wie Fism und Hm will der Kapo ja gerade vermeiden)
  - [x] Laptop-Test durch Andreas (15.12.2026), Befunde:
        1. **Kapo im senkrechten Griffbild** sieht aus wie ein Sattel. Gewünscht (Andreas): Balken
           deutlich breiter (etwa doppelt so dick wie der Sattel, über die äußeren Saiten hinaus, wie
           ein echter Kapo); oberhalb eine **Andeutung des Griffbretts** (kurzes Stück Saiten mit
           einem Bundstäbchen, blass, nach oben auslaufend); die **Bundzahl neben dem Kapo** (links,
           z. B. „3“). Die Bünde darunter bleiben unbeschriftet; der Satz „Bund 1 = erster Bund
           hinter dem Kapo“ entfällt dann
        2. **Blue Note kennzeichnen** (Zieltöne beim Blues): eigener Ring, z. B. gestrichelt, mit
           der Beschriftung „♭5“ (bei Beschriftung „Tonnamen“ der Tonname), dazu ein Eintrag in der
           Legende „Blue Note – Spannungston, kurz anspielen oder ziehen“. Gilt auch, wo dieselbe
           Skala sonst gezeigt wird, falls die Blue Note dort noch nicht auffällt
        3. **„Kapo n:“ + Enter:** Nach Eingabe von z. B. `Kapo 2: C F G` und Enter erscheint keine
           Meldung (und offenbar keine Umrechnung). Erwartet: Umrechnung und Meldung „umgerechnet:
           Kapo 2, klingend D | G | A“ – bei Enter genauso wie beim Verlassen des Feldes
        4. (Beobachtung Chat auf Andreas' Bild) „1 Takte“ → „1 Takt“ (Einzahl)
  - [x] Übriger Laptop-Test passt (Andreas, 15.12.2026, 23:36)
  - [x] Anmerkung Andreas (15.12.2026): Bisher nur 4/4, zwei Akkorde im Takt teilen ihn gleich – was,
        wenn der erste Akkord nur eine Viertel dauert? Entscheidung (Chat, 15.12.2026, Andreas):
        5. **Weiche jetzt (mit den Befunden):** Das Datenformat der Akkordfolge speichert je Akkord
           seine **Dauer in Schlägen** (statt nur „Akkorde im Takt“); heute ergibt sie sich weiter
           aus der gleichmäßigen Aufteilung. Gespeicherte Folgen von vorher werden beim Laden
           umgerechnet. Abspielen, Mitleuchten und Hervorhebung lesen die Dauer aus diesem Feld.
           README (Datenformat) ergänzen. Sonst keine sichtbare Änderung
        - Punkt-Schreibweise (`| C . . G |` = C drei Schläge, G einer; ein Punkt je Schlag; `/` geht
          nicht, steht schon für den Bass) und Taktarten 3/4 und 6/8: in Umbau Stufe 4 (Metronom)
        - Teile (Strophe, Refrain), Wiederholungen, Stopps („N.C.“): Anforderung für die Backing
          Tracks (A-05 in `docs/anforderungen.md`)
  - [x] Befunde 1–5 umgesetzt (Claude Code, 17.12.2026, Branch `lied-stufe3`, Commit `20087ed`,
        PR #14, Testanleitung um „Befunde 1–5“ ergänzt): 1 Kapo als breiter Balken mit Bundzahl
        links, darüber blass ein Stück Griffbrett, Satz „Bund 1 = …“ entfernt; 2 Blue Note als
        gestrichelter blauer Ring „♭5“ (Tonnamen: klingender Name, z. B. Es in A) mit Legende, auch
        in der Überlagerung im Einstieg „Akkord“ (dort bisher ein grauer Ring wie die übrigen; in
        „Griffbrett lernen“ war sie schon blau gefüllt); 3 „Kapo 2: C F G“ + Enter ließ sich mit
        echten Tastendrücken in Edge **nicht** nachstellen (Umrechnung und Meldung kamen in allen
        Stufen, mit „Deutsch“, Vorlage, `file://`). Nachstellbar war: **ohne Doppelpunkt**
        („Kapo 2 C F G“) geschah bei Enter nichts. Jetzt nachsichtig (Doppelpunkt wahlweise, auch
        „Kapo: 2 …“, „Kapo 2. Bund: …“), eine unlesbare Angabe meldet bei Enter die richtige Form;
        4 „1 Takt“; 5 Datenformat Version 2: `takte` je Akkord `{ akkord, schlaege }`, Version 1
        wird beim Laden umgerechnet, Abspielen liest die Dauer (gemessen 1200/600 ms bei Tempo 200),
        README ergänzt. Edge automatisch, alle Einstiege ohne Skriptfehler
  - [x] Kurzer Test durch Andreas am Laptop (17.12.2026, Testanleitung PR #14, „Befunde 1–5“): passt
  - [x] PR #14 gemergt (17.12.2026, auf Wunsch von Andreas, Merge-Commit `2943b2a`); GitHub Pages
        neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [ ] Test iPad (Andreas)
- **Nächster Handgriff:** Andreas: iPad-Test (Testanleitung PR #14, Schritte 1–16 und Befunde 1–5,
  quer und hoch); danach Block archivieren und Umbau Stufe 4 „Metronom und Taktarten“ (Block unter
  „Geplant“)
- **Wartet auf Andreas:** iPad-Test PR #14
- **Wo:** `main` (PR #14 gemergt; Branch `lied-stufe3` besteht noch), `pentatonik/index.html`, `README.md`, `pentatonik/README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:** (Claude Code, 15.12.2026; vorläufig nach dem Vorschlag umgesetzt, je an
  einer Stelle im Code, gemergt wird erst nach der Antwort)
  1. **Schreibweise der Griffe mit Kapo:** Klingend E mit Kapo 1 ist als Griff Dis oder Es. Vorschlag:
     Griffe heißen wie in der gegriffenen Tonart (Tonart der Folge minus Kapo), nach derselben Regel
     wie beim Transponieren (z. B. Es-Dur mit Kapo 1 → D-Dur: Griffe D, G, A; E-Dur mit Kapo 1 →
     Es-Dur: Griffe Es, As, B). Passt das?
  2. **Moll-Blues erkennen** (für die Zieltöne mit Blue Note): Aus der Vorlage „Moll-Blues“ ist es
     klar. Bei eigener Eingabe Vorschlag: Moll-Tonart und die Folge enthält Im7 und IVm7 (z. B. Am7
     und Dm7 in a-Moll). Passt das, oder anders?
  3. **Kapo-Vorschlag und Akkorde ohne gängigen Griff** (z. B. Cmaj9): Vorschlag: Sie zählen in keiner
     Kapo-Lage mit; der Hinweis nennt nur die gängigen Griffe („… greifst du gängige Griffe: C, F,
     G“). Passt das?
  4. **Was zählt beim Kapo-Vorschlag als „gängiger Griff“?** (neu beim Umsetzen) „Fertig, wenn“
     nennt `docs/griffe-gaengig.md`; die Tabelle hat aber 38 Zeilen, darunter Barré-Griffe wie Fism
     und Hm. Damit gäbe es bei `A | E | Fism | D` (Pop in A) keinen Vorschlag, weil schon ohne Kapo
     alle vier in der Tabelle stehen. Umgesetzt (vorläufig): Es zählen nur die 17 ★-Akkorde (die Liste
     „Gängige Akkorde“); dann schlägt die App Kapo 2 vor (G, D, Em, C). Passt das?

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
