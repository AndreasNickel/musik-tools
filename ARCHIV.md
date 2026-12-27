# Archiv musik-tools

Erledigte, zurückgestellte und verworfene Aufgaben. Format wie die Blöcke unter
„Unterbrochen“ in `STAND.md` (siehe `cad_tools/docs/sitzungsende.md`). Hervorholen: Block nach
`STAND.md` verschieben und den Zustand ändern.

### Skalen & Akkorde – Skala erklärt
- **Zustand:** erledigt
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
- **Nächster Handgriff:** – (erledigt, abgelegt am 09.12.2026 auf Wunsch von Andreas)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #4 gemergt, Branch `skala-erklaert` besteht noch); `pentatonik/index.html`, `docs/skalen.md`,
  `werkzeuge/akkordtypen_einbauen.py`, `README.md`, `pentatonik/README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Töne abspielen
- **Zustand:** erledigt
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
  - [x] Auftrag des Chats (09.12.2026): umsetzen wie unter „Fertig, wenn“; Klang, Versatz beim
        Anschlag, Aussehen von Knöpfen und Mitleuchten entscheidet die Umsetzung (iPad-tauglich,
        Knöpfe mindestens 36 px). Klärung vor dem Start (Andreas bestätigt): Antippen nur auf
        angezeigten Punkten; bei „Griff eingeben“ klingt ein gesetzter Ton, Entfernen bleibt still;
        Stummschalter-Ergebnis kommt nach dem iPad-Test ins README
  - [x] Umgesetzt und in Edge getestet (09.12.2026, Claude Code, Branch `toene-abspielen`, PR #5):
        Schalter „Ton an“ (gemeinsame Einstellungen), „▶ Skala“ mit Tempo-Regler 60–200 bpm (beides
        gespeichert), „▶ Anschlag“ (35 ms versetzt) und „▶ Arpeggio“ neben ◀ ▶ ★ ✕, Mitleuchten als
        gelber Ring. Tonfolgen, Zeitabstände und Mitleuchten automatisch geprüft; Tonhöhe der
        erzeugten Saite gemessen, E2–E6 höchstens 2,4 Cent daneben; 106 Prüfungen grün, Griffbrett
        und Griffliste gleich wie `main`. **Umsetzung entschieden:** Box, die sich weiter oben
        wiederholt: nur der erste Bundbereich; ohne Saitenangabe („Alle“, „ganzer Hals“) leuchten
        alle Punkte gleicher Tonhöhe; Arpeggio nutzt das Tempo des Reglers; Reiterwechsel hält an;
        „ganzer Hals“: Grundton zwischen C3 und H3, Optionstöne eine Oktave höher, Slash-Bass
        darunter. Nicht geprüft: der Klang selbst (am Laptop ohne Hören)
  - [x] Test am Laptop (Andreas, 09.12.2026, Testanleitung PR #5): passt
  - [x] PR #5 gemergt (09.12.2026, auf Wunsch von Andreas, Merge-Commit `9f210fb`); GitHub Pages neu
        gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] iPad-Test (Andreas, 09.12.2026, Testanleitung PR #5 Punkt 13): passt; im Stumm-Modus bleibt
        die App still. Ergebnis im README (Claude Code, 09.12.2026). Möglich wäre, den Ton auch im
        Stumm-Modus zu erzwingen (`navigator.audioSession.type = 'playback'`, neuere iPadOS);
        nicht gebaut, nur auf Wunsch
- **Nächster Handgriff:** – (erledigt, abgelegt am 09.12.2026 auf Wunsch von Andreas)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #5 gemergt, Branch `toene-abspielen` besteht noch); `pentatonik/index.html`, `README.md`,
  `pentatonik/README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Skala über Akkord nach Position
- **Zustand:** erledigt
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
  - [x] Test iPad (Andreas, 14.12.2026, Testanleitung PR #6, Schritt 18): passt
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
- **Nächster Handgriff:** –
- **Ungeprüft / unsicher:** `file://` nicht eigens geprüft
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #6 gemergt; Branch `skala-ueber-akkord` besteht noch); `pentatonik/index.html`,
  `README.md`, `pentatonik/README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Klavierklang und gemeinsames Tempo
- **Zustand:** erledigt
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
  - [x] Umgesetzt (14.12.2026, Claude Code, Branch `klavierklang`, PR #9): Umschalter „Gitarre |
        Klavier“ in beiden Reitern (gespeichert, gilt für Antippen, Skala, Anschlag, Arpeggio; ein
        Wechsel hält die Wiedergabe an); Tempo-Regler auch im Reiter „Akkorde“ rechts neben
        „▶ Arpeggio“ (intern war es schon ein Wert, gespeicherter Wert bleibt); Klavier-Anschlag
        alle Töne zugleich. **Klang entschieden:** additive Synthese, je Ton zwei um ca. ±1 Cent
        verstimmte Saiten, bis 18 Teiltöne mit Inharmonizität, Stärke nach Hammer bei 1/8 der Saite
        und Abfall 1/n^(1,6…2,3) (Grundton trägt, tiefe Töne obertonreicher), zweistufiges
        Abklingen, 2 ms Anschlag, leises Hammergeräusch (12 ms); je Ton berechnet und
        zwischengespeichert. In Edge geprüft (Tempo, Umschalter, Speichern, Anschlag gleichzeitig,
        Teiltonstärken gemessen), keine Fehler
  - [x] **Fehler beim ersten Test** (Andreas, 14.12.2026, Edge): Jeder Ton erklingt **doppelt**, mit
        deutlichem zeitlichem Abstand. Klavier: die zwei leicht verstimmten Teiltöne kommen
        nacheinander statt gleichzeitig. Gitarre: jetzt ebenfalls zwei Töne, mit noch größerem
        Abstand (vorher nicht). Tritt bei „▶ Anschlag“ im Reiter „Akkorde“ und bei „▶ Skala“ auf;
        **unabhängig vom Tempo-Regler**. Vermutung des Chats: doppelt ausgelöst (zwei Ereignisse je
        Tipp) oder ein Versatz in falscher Einheit (ms als s); beides prüfen. Nachtrag: der
        wiederholte Ton war höher
  - [x] Kein Fehler der App (14.12.2026): Andreas hat die Ursache beim eigenen Test gefunden.
        Gegenprobe Claude Code in Edge mit echten Klicks: jeder Ton startet genau einmal,
        Abspielrate unverändert (Gitarre ca. 1,0, Klavier 1), Klavier-Anschlag alle Töne
        gleichzeitig; nichts zu beheben, Code unverändert
  - [x] Test Edge, Klang beurteilen (Andreas, 14.12.2026): passt; PR #9 gemergt (14.12.2026,
        46c2d00), GitHub Pages geprüft (veröffentlichte Datei gleich `main`)
  - [x] Test iPad (Andreas, 14.12.2026, Testanleitung PR #9, Schritt 10): passt
- **Nächster Handgriff:** –
- **Ungeprüft / unsicher:** `file://` nicht eigens geprüft
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #9 gemergt; Branch `klavierklang` besteht noch); `pentatonik/index.html`, `README.md`,
  `pentatonik/README.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Akkordfolge (Backing Tracks, Stufe 1)
- **Zustand:** erledigt
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 14.12.2026 · **Zuletzt:** 15.12.2026
- **Schlagworte:** Akkordfolge, Progression, Backing Track, Üben, Vorlagen, Blues
- **Ziel:** Eine Akkordfolge eingeben oder aus Vorlagen wählen, Akkord für Akkord durchschalten oder
  im Tempo abspielen; Griffbrett, Griff und Überlagerung wechseln mit. Erste Stufe der Idee
  „Backing Tracks“ (`IDEEN.md`), für sich allein nützlich (auch für Anfänger)
- **Fertig, wenn:**
  - **Ort:** aufklappbarer Bereich „Akkordfolge“ im Reiter „Akkorde“ über dem Griffbrett,
    zugeklappt nur eine Zeile („Akkordfolge ▸“); Zustand gespeichert
  - **Eingabe als Text**, z. B. `Am | F | C G | E7`: `|` trennt Takte, mehrere Akkorde in einem Takt
    teilen ihn gleichmäßig; Namen über die vorhandene Namenserkennung; unbekannte Namen werden
    gekennzeichnet, nicht stillschweigend übergangen. Danach erscheint die Folge als Reihe
    antippbarer Akkorde, nach Takten gruppiert
  - **Vorlagen** zum Antippen, auf dem gewählten Grundton: 12-Takt-Blues (I7 IV7 I7 I7 | IV7 IV7 I7
    I7 | V7 IV7 I7 V7), Pop I – V – VI – IV, Jazz II – V – I, Moll-Kadenz I – IV – V7 – I,
    Flamenco (Andalusische Kadenz) Am – G – F – E (in Moll-Tonarten entsprechend)
  - **Durchschalten** mit ◀ ▶ oder Antippen eines Akkords; der gewählte Akkord wird zum aktuellen
    Akkord (Griff, Überlagerung, „Akkord erklärt“); der aktive Akkord ist in der Reihe hervorgehoben
  - **Griffwahl beim Wechsel:** Ist die Überlagerung an und eine Box/Position gewählt, nimmt die App
    für jeden Akkord den Griff in dieser Box (wie die Kopplung z)); sonst den Griff, der dem
    vorigen am nächsten liegt (geringster Abstand der Lage); beim ersten Akkord gilt w)
  - **„▶ Folge abspielen“:** ein Anschlag pro Takt bzw. pro Akkord im gemeinsamen Tempo (Schläge pro
    Minute, 4/4: ein Akkord pro Takt = 4 Schläge), Instrument laut Umschalter; Akkord, Griffbrett und
    Hervorhebung wechseln mit; Wiederholen am Ende (Schalter „Wiederholen“); erneuter Tipp hält an
  - **Speichern:** mehrere Folgen unter einem Namen (z. B. „Blues in A“), mit Grundton und Tempo;
    laden, umbenennen, löschen
  - **Zukunftssicher (ausdrücklich verlangt):** Die Akkordfolge ist ein **eigenständiges
    Datenformat** (Name, Tonart/Grundton, Taktart, Tempo, Takte mit Akkorden), getrennt gespeichert
    und so beschrieben (README), dass ein späterer Reiter „Begleitung“, ein Export oder eine
    Teilen-Funktion es ohne Umbau lesen kann. Eingabe, Speichern und Abspielen sind ein **eigener
    Code-Baustein**, der ohne Umbau in einen eigenen Reiter umziehen kann
  - Funktioniert in Edge und iPad-Safari, offline; README beschreibt die Funktion
- **Grenzen:** eine Datei ohne Bibliotheken; Reiter „Akkorde“ ohne geöffnete Akkordfolge unverändert;
  noch keine Stile, kein Schlagzeug (Stufen 2–5 der Idee)
- **Punkte:**
  - [x] Entscheidung im Chat (14.12.2026, Andreas): Akkordfolge als aufklappbarer Bereich im Reiter
        „Akkorde“, kein eigener Reiter (der kommt frühestens bei Stufe 3 mit Stilen); Datenformat
        und Code so, dass ein späterer Umzug ohne Umbau geht. Grund: Andreas will sich eine
        spätere kommerzielle Nutzung und die Weitergabe an Anfänger nicht verbauen, aber keinen
        überdimensionierten Reiter, falls es bei Stufe 1 bleibt
  - [x] Umgesetzt (Claude Code, PR der Akkordfolge; Einzelheiten im PR)
  - [x] Test durch Andreas am Laptop (14./15.12.2026), Befunde:
        - Optik: die Schaltfläche „Akkordfolge“ sitzt oben ungünstig (später)
        - Beim Durchschalten stehen alle Griffe im 5.–8. Bund: Ursache ist die vom Chat
          festgelegte Regel „Überlagerung an + Box gewählt → Griff in der Box“ (Box 1
          A-Moll-Pentatonik, E-Form); für reines Durchschalten nicht, was man erwartet (Denkfehler
          im Auftrag, nicht in der Umsetzung)
        - Klick auf „offen–4.“ zeigt alle Akkordtöne statt des ersten Griffs – widerspricht w)
  - [x] Entscheidung im Chat (15.12.2026, Andreas): **PR nicht mergen, liegen lassen.** Andreas will
        weg vom Denken in Funktionen hin zum Denken in Anforderungen (z. B. „Wie greife ich F2?“ ≠
        „Die Band spielt F2, was kann ich solieren?“; Lagerfeuer-Akustik ≠ Funk-Band mit Strat;
        Backing Tracks zeigen die üblichen Griffe je Niveau). Erst die Anforderungen klären (Idee
        „Neuordnung nach Anforderungen“ in `IDEEN.md`), dann entscheiden, wie die Griffwahl der
        Akkordfolge aussieht und was aus dem PR übernommen wird
  - [x] Anforderungen geklärt (`docs/anforderungen.md`, 15.12.2026). Entscheidung im Chat
        (15.12.2026, Andreas): Der PR wird im Umbau Stufe 1 „Neuer Rahmen“ gemergt, die
        Akkordfolge wird zum Einstieg „Lied / Akkordfolge“, **ohne Box-Kopplung**; Griffwahl „nah am
        vorigen Griff“. Weiter im Block „Umbau Stufe 1 – Neuer Rahmen“
- **Nächster Handgriff:** – (mit PR #11 gemergt 15.12.2026, iPad getestet; weiter im archivierten
  Block „Umbau Stufe 1 – Neuer Rahmen“)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #10 über PR #11 gemergt; Branch `akkordfolge` besteht noch); `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Umbau Stufe 1 – Neuer Rahmen
- **Zustand:** erledigt
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 15.12.2026 · **Zuletzt:** 15.12.2026
- **Schlagworte:** Umbau, Neuordnung, Anforderungen, Einstiege, Ansichtsstufe, Einstellungen, Akkordfolge
- **Ziel:** Die App bekommt die neue Ordnung aus `docs/anforderungen.md` (Abschnitt 6, Grundgerüst),
  **ohne neue Funktionen**: Sie kann danach alles wie bisher, ist aber nach Aufgaben geordnet und hat
  die Weichen für die späteren Stufen. Skizze: https://claude.ai/artifact/6RtvUEwqQXit24FZnwotMS
  (zeigt schon spätere Stufen; für Stufe 1 gilt nur die Ordnung, nicht die neuen Inhalte)
- **Fertig, wenn:**
  - **Vorher:** PR der Akkordfolge auf den aktuellen Stand bringen und mit diesem Umbau mergen
    (ein PR oder zwei nacheinander, wie es für Claude Code einfacher ist)
  - **Kopfzeile** auf jedem Bildschirm: App-Name, vier Einstiege „Akkord“, „Lied / Akkordfolge“,
    „Griffbrett lernen“, „Nachschlagen“, rechts die **Ansichtsstufe** „Einfach | Mehr | Alles“ und das
    **Zahnrad** (Einstellungen). Gewählter Einstieg und Stufe werden gespeichert
  - **Akkord** = heutiger Reiter „Akkorde“ mit allem, was er hat (Eingabearten, Griffe, Filter,
    Bewertung, Überlagerung, Erklär-Knöpfe), aber **ohne** den Bereich „Akkordfolge“
  - **Lied / Akkordfolge** = die Akkordfolge aus dem PR als eigener Einstieg: Eingabe, Vorlagen,
    Speichern, Durchschalten, Abspielen oben; darunter Akkordname, Griffbrett und Griff des aktuellen
    Akkords wie im Einstieg „Akkord“ (derselbe Code, nicht kopiert). Änderungen gegenüber dem PR:
    - **keine Box-Kopplung**: Griffwahl beim Wechsel immer „nah am vorigen Griff“ (geringster
      Abstand der Lage), beim ersten Akkord gilt w); keine Überlagerung in diesem Einstieg
    - Befund aus dem Test: Ein Tipp auf „offen–4.“ zeigt alle Akkordtöne statt des ersten Griffs –
      richten, so dass w) gilt
    - Datenformat und Code-Baustein der Akkordfolge bleiben wie im PR beschrieben
  - **Griffbrett lernen** = heutiger Reiter „Skalen“ mit allem, was er hat (inkl. Skala erklärt,
    Positionen, CAGED-Namen). Die Kopplung Box → Griff bleibt, wo sie heute ist (Überlagerung im
    Einstieg „Akkord“); sie gehört laut Anforderungen künftig nach „Griffbrett lernen“, das kommt
    in Stufe 5
  - **Nachschlagen**: zeigt die Artikel aus `docs/wissen/` (heute zwei) lesbar in der App, offline,
    eingebettet per Skript wie `docs/akkordtypen.md`; Übersicht mit den Titeln, Tipp öffnet den
    Artikel. Der Stand-Vermerk des Artikels („mit Quellen“) darf sichtbar sein
  - **Fußleiste** auf jedem Bildschirm: Abspielen (spielt, was im Einstieg gerade abspielbar ist:
    Akkord, Skala bzw. Folge), der heutige Temporegler, Umschalter Gitarre/Klavier. Platz für das
    spätere Metronom vorsehen (Stufe 4), noch nicht bauen
  - **Zahnrad** öffnet die Einstellungen: Stimmung, Bundzahl, deutsche Tonnamen, Beschriftung
    Töne/Intervalle (alles, was heute als Einstellung über die Reiter verteilt ist)
  - **Ansichtsstufe**: Schalter funktioniert und wird gespeichert, **zeigt aber in Stufe 1 überall
    alles**. Technisch so angelegt, dass spätere Stufen einzelne Bedienelemente per Kennzeichnung
    (z. B. „ab Mehr“, „nur Alles“) ein- und ausblenden, ohne Umbau
  - **Weichen** (aus `docs/anforderungen.md`, Rahmen; nur anlegen, nicht nutzen):
    - Saiten und Stimmung als Daten, nirgends fest 6 Saiten im Code
    - Oberflächentexte an einer Stelle gesammelt (spätere Übersetzung)
    - eine einzige Funktion rechnet Saite/Bund in Bildschirm-Koordinaten (später Linkshänder)
    - der Anzeigezustand (Einstieg, Akkord, Skala, Folge, Stufe) ist als Daten lesbar und
      schreibbar (später Teilen per Link)
    - Bedienung und Anzeige getrennt (später Vorführmodus)
    - Layout so, dass es sich für schmale Bildschirme zusammenschieben lässt (Handy später; kein
      Handy-Layout bauen)
  - Gespeicherte Daten (Bewertungen ★/✕, gespeicherte Folgen, Einstellungen) gehen beim Update
    nicht verloren
  - Funktioniert in Edge und iPad-Safari, offline; README neu nach Einstiegen gegliedert
- **Grenzen:** keine neuen Funktionen (kein senkrechtes Griffbild, kein Fingersatz, kein Metronom,
  kein Kapo, keine Zieltöne, keine Tab) – die kommen in Stufe 2–6. Eine Datei ohne Bibliotheken.
  Optik darf sich an der Skizze orientieren, muss aber nicht
- **Punkte:**
  - [x] Personen, Anforderungen, Abgleich und Grundgerüst im Chat mit Andreas geklärt
        (15.12.2026, `docs/anforderungen.md`)
  - [x] Reihenfolge des Umbaus entschieden (Chat, 15.12.2026): 1 Neuer Rahmen · 2 Akkord Einfach
        (senkrechtes Griffbild, Finger/Ton, Fingersatz, gängige Akkorde, Griffstil Lagerfeuer) ·
        3 Lied (Griffwahl, Kapo, Transponieren, Zieltöne) · 4 Metronom · 5 Griffbrett lernen
        (Dreiklänge, Töne finden, Licks mit Tab) · 6 Nachschlagewerk ausbauen
  - [x] Umgesetzt (15.12.2026, Claude Code, Branch `umbau-stufe1`, PR #11; enthält die Akkordfolge
        aus PR #10, auf den Stand von `main` gebracht): Kopfzeile mit vier Einstiegen, Ansichtsstufe
        (gespeichert, zeigt überall alles; Kennzeichnung `data-ab`) und Zahnrad; Fußleiste mit
        Abspielen je Einstieg, Tempo, Gitarre/Klavier, „Ton an“ (auch der fehlte im Auftrag, gehört
        zum Abspielen) und Platz für das Metronom; „Lied / Akkordfolge“ mit eigenem Akkord-Zustand
        (`state.lied`, überschreibt den Einstieg „Akkord“ nicht), ohne Box-Kopplung und Überlagerung,
        Griff nah am vorigen; Befund „offen–4.“: ein Lage-Knopf wählt immer einen Griff (bisheriger,
        sonst erster der Liste; in beiden Einstiegen); „Nachschlagen“ mit den Artikeln aus
        `docs/wissen/` (eingebettet per `werkzeuge/akkordtypen_einbauen.py`, Reihenfolge nach
        `docs/wissen/README.md`); Weichen: `saiten()`, `koord()`, `TEXTE`, `anzeigeZustand()`,
        Klassen `bedienung`/`anzeige`, umbrechendes Layout; README nach Einstiegen. **Entschieden
        (Auslegung, von Andreas bestätigt 15.12.2026):** Abspielknöpfe des jeweiligen Einstiegs in
        der Fußleiste (im Lied auch Anschlag und Arpeggio); im Lied Name, Lage, Griffliste, ★/✕ und
        Griffbrett, keine Eingabearten und Erklär-Knöpfe; Erklärtexte gelten als Inhalt (nicht in
        `TEXTE`). Geprüft in Edge: Kern gegen vorher unverändert (8 800 Fälle), Einstiege, Lied,
        Abspielen, Migration gespeicherter Daten, Nachschlagen, `file://`, Bilder 1280/820 px
  - [x] Test durch Andreas am Laptop (15.12.2026): alles funktioniert bis auf zwei Befunde:
        1. **Schalter „Deutsch“ wirkt in „Lied / Akkordfolge“ nicht:** Bei ausgeschaltetem „Deutsch“
           erzeugt die Vorlage 12-Takt-Blues auf B die Folge `H7 | E7 | … | Fis7`, der Akkordname
           darunter heißt aber B7 (D♯, F♯). Die Folge (Eingabefeld, Akkordreihe, Vorlagen-Grundton)
           muss sich nach dem Schalter richten wie der Rest der App; beim Umschalten stellt sich eine
           schon eingegebene Folge mit um
        2. **Grundton der Vorlage wirkt erst nach erneutem Tipp auf die Vorlage** – wenig intuitiv
  - [x] Entscheidung im Chat (15.12.2026, Andreas) zu Befund 2: **Transponieren wird aus Stufe 3 in
        Stufe 1 vorgezogen.** Das Auswahlfeld „Vorlagen auf“ wird zur **Tonart der Folge**: ein
        Wechsel verschiebt die ganze Folge (auch eine selbst eingetippte) sofort um das Intervall,
        Akkordtypen und Bass (`C/E`) bleiben erhalten; Vorlagen erscheinen auf der eingestellten
        Tonart. Dazu zwei Knöpfe „− / +“ (Halbton tiefer/höher) wie in der Skizze. Schreibweise der
        neuen Grundtöne nach dem Schalter „Deutsch“ und so, wie die App sie sonst wählt (keine
        Doppelvorzeichen). Die Tonart wird mit der Folge gespeichert (Datenformat hat schon
        Tonart/Grundton). Kapo bleibt in Stufe 3
  - [x] Befunde 1 und 2 umgesetzt (15.12.2026, Claude Code, Branch `umbau-stufe1`, PR #11): Folge
        immer in der Schreibweise des Schalters „Deutsch“, beim Umschalten umgeschrieben (samt
        Vorlagen-Name und gezeigtem Akkord); Auswahlfeld „Tonart“ mit „− / +“ verschiebt die ganze
        Folge (Akkordtypen, Bass bleiben; Unlesbares bleibt stehen; Vorlagen-Name und gezeigter Akkord
        gehen mit; während des Abspielens hält ein Wechsel an). Gespeichert werden zusätzlich `moll`
        und `deutsch`. **Entschieden (Auslegung, von Andreas bestätigt 15.12.2026):** auf demselben
        Branch/PR; die Tonart einer eingetippten Folge wird nicht geraten (Feld = Bezug); Folgen ohne
        Angabe der Schreibweise (von vorher) gelten als in der Schreibweise der App und werden einmal
        sauber geschrieben (`H7` → `B7` ohne „Deutsch“). **Selbst entschieden:** Schreibweise beim
        Verschieben nach der Stufe in der Tonart, Moll-Tonart nur für eine unveränderte Moll-Vorlage
        (eine Änderung von Hand schaltet auf Dur, sonst stünde in Des z. B. `Cis/Eis`). Geprüft in
        Edge: Befund-Fall, Verschieben in viele Tonarten, Speichern/Laden, Kern unverändert
  - [x] Zweiter Test durch Andreas am Laptop (15.12.2026): passt bis auf Befund 3:
        3. **Tonart der Folge stimmt nicht:** Die Liste hat nur Dur-Tonarten, und beim Eintippen
           bleibt sie auf der zuletzt eingestellten Tonart (`Am | F | C G | E7` zeigte „G“).
           Ein Wechsel verschiebt dann von einer falschen Tonart aus. Entscheidung (Chat,
           15.12.2026, Andreas):
           - Die Liste enthält **Dur- und Moll-Tonarten**, angezeigt mit Tongeschlecht
             („C-Dur“, „A-Moll“; Schreibweise nach „Deutsch“)
           - **Beim Eintippen** leitet die App die Tonart aus dem **ersten Akkord** ab: Moll-Akkord
             (Akkordtyp mit kleiner Terz, z. B. m, m7, m7♭5) → Moll auf seinem Grundton, sonst Dur.
             Sofort angezeigt. Bei Vorlagen gilt die Tonart der Vorlage
           - **Die Liste bleibt im Tongeschlecht der Folge:** eine Moll-Folge bietet nur
             Moll-Tonarten an, eine Dur-Folge nur Dur-Tonarten. Wechsel in der Liste und „− / +“
             verschieben die Folge wie bisher
           - **Tonart korrigieren, ohne zu verschieben** (für Lieder, die nicht auf dem
             Grundakkord beginnen): erst in Stufe 3, wenn die Zieltöne die richtige Tonart brauchen
  - [x] Entscheidung im Chat (15.12.2026, Andreas): **Samples bekommen eine eigene Umbau-Stufe
        „Klang“** (mehrere Dateien, Samples für Gitarre und Klavier, offline über den Service
        Worker, synthetischer Klang als Rückfall), neue Reihenfolge: 1 Neuer Rahmen · 2 Akkord
        Einfach · 3 Lied · 4 Metronom · **5 Klang** · 6 Griffbrett lernen · 7 Nachschlagewerk.
        Dazu jetzt in Stufe 1 eine **weitere Weiche:** die gesamte Klangerzeugung läuft über eine
        Stelle („Instrument“: spielt Töne mit Zeitpunkt, Dauer, Lautstärke; heute Gitarre und
        Klavier synthetisch). Abspielen, Mitleuchten, Tempo, Akkordfolge und später Metronom und
        Begleitung sprechen nur mit dieser Stelle; ein späteres Sample-Instrument ersetzt sie, ohne
        dass der Rest der App geändert wird. Anforderung A-04 und Rahmen „Klang“ in
        `docs/anforderungen.md`
  - [x] Befund 3 und die Weiche „Klang“ umgesetzt (15.12.2026, Claude Code, Branch `umbau-stufe1`,
        PR #11): Liste „Tonart“ mit Tongeschlecht („C-Dur“, „A-Moll“), Tonart beim Eintippen aus
        dem ersten Akkord, Liste mit Akkorden nur im Tongeschlecht der Folge; Klang nur noch über
        `INSTRUMENTE` (`spiele(midi, wann, laut, dauer)`, `anschlag(n)`), Mitleuchten steuert die
        App. **Entschieden (Auslegung, von Andreas bestätigt 15.12.2026):** ohne Akkorde zeigt die
        Liste alle 24 Tonarten (Wahl setzt nur die Tonart); Vorlagen auf dem Grundton der
        eingestellten Tonart (Moll-Kadenz bei „C-Dur“ → C-Moll); erster Akkord unlesbar → Tonart
        bleibt; gespeicherte Folgen ohne `moll` bekommen die Tonart beim Laden aus dem ersten Akkord.
        Geprüft in Edge: Befund-Fall und Varianten; Klang mit aufgezeichneter Audio-Schnittstelle
        vor/nach gleich (154 Töne, Stopps, Mitleuchten); Kern unverändert (8 800 Fälle). Verlorene
        Chat-Einträge: Ursache war die alte `STAND.md` auf dem Branch (der Chat liest die
        ausgecheckte Datei); `main` ist jetzt in den Branch gemergt und wird nach jeder Änderung an
        `STAND.md` wieder gemergt
  - [x] Test PR #11 durch Andreas am Laptop (15.12.2026): alles in Ordnung bis auf Befund 4:
        4. **Vorlage „Moll-Blues“ fehlt.** Entscheidung (Chat, 15.12.2026, Andreas): neue Vorlage
           „Moll-Blues“, Schema `Im7 | IVm7 | Im7 | Im7 | IVm7 | IVm7 | Im7 | Im7 | ♭VI7 | V7 | Im7 | V7`
           (in A-Moll: `Am7 | Dm7 | Am7 | Am7 | Dm7 | Dm7 | Am7 | Am7 | F7 | E7 | Am7 | E7`);
           Knopf neben „12-Takt-Blues“; Grundton wie bei den anderen Vorlagen (Tonart der Folge,
           Tongeschlecht Moll). README ergänzen
  - [x] Fragen an den Chat beantwortet (Chat, 15.12.2026):
        - Artikel und Kopfzeilen auf die Einstiege umgestellt: `docs/wissen/typische-akkordfolgen.md`
          (Abschnitt 9 neu, nennt jetzt die Vorlagen und „Tonart“/„− / +“),
          `docs/wissen/wie-akkorde-zusammenspielen.md`, `docs/akkordtypen.md`, `docs/skalen.md`.
          Bitte `python werkzeuge/akkordtypen_einbauen.py` ausführen (und für die Artikel das
          Einbau-Skript des Nachschlagewerks, falls getrennt)
        - Stufen auf den Vorlagen-Knöpfen mit „m“ („Pop I–V–VIm–IV“ usw.): **passt**, ist die
          vereinbarte Schreibweise
        - Start neuer Nutzer: vorerst „Alles“ lassen. Mit Stufe 2 (wenn „Einfach“ wirklich etwas
          ausblendet) im Chat entscheiden; Empfehlung des Chats: dann „Einfach“
  - [x] Befund 4 umgesetzt und Texte eingebaut (15.12.2026, Claude Code, PR #11): Vorlage
        „Moll-Blues“ nach „12-Takt-Blues“ (Name „Moll-Blues in Am“; bei Tonart „C-Dur“ → C-Moll wie
        die Moll-Kadenz); Artikel und Kopfzeilen per `werkzeuge/akkordtypen_einbauen.py` (ein Skript
        für alles). Geprüft in Edge: Moll-Blues in A-Moll, verschoben, international; keine „Reiter“
        mehr im Artikel; Kern und bisherige Tests unverändert
  - [x] Kurzer Test durch Andreas am Laptop: passt (15.12.2026); PR #11 gemergt (15.12.2026,
        Merge-Commit 40f71b2, enthält PR #10, den GitHub damit ebenfalls als gemergt zeigt);
        GitHub Pages gebaut, veröffentlichte Datei gleich `main`
  - [x] Test iPad (Andreas, 15.12.2026, Testanleitung PR #11, Schritt 13): passt
- **Nächster Handgriff:** – (weiter mit Umbau Stufe 2 „Akkord Einfach“, im Chat planen)
- **Ungeprüft / unsicher:** wie sich die Ordnung im Alltag anfühlt
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #11 gemergt; Branch `umbau-stufe1` bleibt stehen); `pentatonik/index.html`, `README.md`,
  `pentatonik/README.md`, `werkzeuge/akkordtypen_einbauen.py`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:** (die vorigen sind beantwortet, siehe Punkte)
  - `docs/wissen/typische-akkordfolgen.md`, Abschnitt 9: Punkt 2 zählt die Vorlagen auf, der
    neue „Moll-Blues“ fehlt dort. Punkt 3 sagt „die A-Moll-Pentatonik aus „Griffbrett lernen“
    einblenden“; über einem Akkord blendet man die Skala aber im Einstieg „Akkord“ mit
    „Überlagerung“ ein (die Box-Kopplung kommt laut Anforderungen erst in Stufe 6 nach
    „Griffbrett lernen“). Bitte anpassen, danach `python werkzeuge/akkordtypen_einbauen.py`
  - Moll-Blues in Es-Moll schreibt die App `Esm7 | Asm7 | … | Ces7 | B7` (♭VI von es-Moll ist Ces,
    richtig, aber ungewohnt). Passt das, oder lieber die übliche Schreibweise des Tons (H7)?

### Skalen & Akkorde – Nacharbeit Umbau Stufe 1
- **Zustand:** erledigt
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
- **Nächster Handgriff:** –
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #12 gemergt; Branch `nacharbeit-stufe1` besteht noch), `pentatonik/index.html`, `docs/wissen/typische-akkordfolgen.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Umbau Stufe 2 – Akkord Einfach
- **Zustand:** erledigt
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
  - [x] Test durch Andreas auf dem iPad (15.12.2026): passt
- **Nächster Handgriff:** –
- **Wartet auf Andreas:** –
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

### Skalen & Akkorde – Umbau Stufe 3 – Lied
- **Zustand:** erledigt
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
  - [x] Test iPad durch Andreas (17.12.2026, Testanleitung PR #14, quer und hoch): passt
- **Nächster Handgriff:** – (erledigt, abgelegt am 17.12.2026; weiter mit Umbau Stufe 4
  „Metronom und Taktarten“, Block unter „Geplant“ in `STAND.md`)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #14 gemergt), `pentatonik/index.html`, `README.md`, `pentatonik/README.md`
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
- **Zustand:** erledigt
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 17.12.2026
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
  - [x] Übrige Texte in `docs/akkordtypen.md` nach r) durchsehen (Chat): ausgelagert in den eigenen
        Block „Texte in akkordtypen.md durchsehen“ unter „Geplant“ in `STAND.md` (17.12.2026)
  - [x] PR #2 gemergt (07.12.2026, auf Wunsch von Andreas über den Auftrag, Merge-Commit `dd645c1`);
        GitHub Pages neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] PR #1 gemergt (07.12.2026, auf Wunsch von Andreas, Merge-Commit `5795a15`)
- **Nächster Handgriff:** – (erledigt, abgelegt am 17.12.2026 auf Auftrag des Chats; offener Punkt im
  Block „Texte in akkordtypen.md durchsehen“)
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

### Skalen & Akkorde – Umbau Stufe 4 – Metronom und Taktarten
- **Zustand:** erledigt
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
  - [x] Test iPad durch Andreas (17.12.2026, Testanleitung PR #15, quer und hoch): passt
- **Nächster Handgriff:** – (erledigt, abgelegt am 17.12.2026; weiter mit „Eingabe der Folge: Korrektur
  und Hilfe“, Block unter „Geplant“ in `STAND.md`)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #15 gemergt); `pentatonik/index.html`, `README.md`, `pentatonik/README.md`, `docs/wissen/taktarten.md`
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

### Skalen & Akkorde – Eingabe der Folge: Korrektur und Hilfe
- **Zustand:** erledigt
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
  - [x] Alle acht Artikel neu eingebettet (Claude Code, 22.12.2026, PR #18, Branch `artikel-befund4`);
        Prüfung im Werkzeug `akkordtypen_einbauen.py`: `docs/`, `.py`, `STAND`, „Chat“, `.md`-Dateien,
        die kein Artikel sind (Adressen ausgenommen) → Meldung mit Datei und Zeile, Exitcode 1; Gegenprobe
        mit falscher Kopie, echte Artikel 0 Treffer; Edge automatisch geprüft
  - [x] Test PR #18 am Laptop durch Andreas (22.12.2026): in Ordnung; gemergt (22.12.2026, `c6ddb95`;
        Pages-Stand gleich `main`)
  - [x] iPad-Test PR #18 durch Andreas (22.12.2026): in Ordnung; Block ins Archiv (22.12.2026)
- **Nächster Handgriff:** –
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #18 gemergt am 22.12.2026, Branch `artikel-befund4` besteht noch; PR #17 gemergt am 22.12.2026, Branch `tonartnamen` besteht noch); PR #16 gemergt, Branch `eingabe-hilfe` besteht noch; `pentatonik/index.html`, `README.md`, `werkzeuge/hilfe_pruefen.py`
- **Nicht gesichert:** –
- **Auftrag:**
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

### Skalen & Akkorde – Begleitfigur Boogie
- **Zustand:** erledigt
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 22.12.2026 · **Zuletzt:** 27.12.2026
- **Schlagworte:** Begleitfigur, Boogie, Rock'n'Roll, Blues, Shuffle, Quinte, Sexte, Septime, Chuck Berry
- **Ziel:** Im Einstieg „Lied“ lässt sich die Folge mit der klassischen Blues- und Rock'n'Roll-Begleitung
  spielen: Grundton liegt, darüber wechseln Quinte und Sexte (bzw. Quinte – Sexte – kleine Septime –
  Sexte), und die Figur wandert bei jedem Akkordwechsel mit (Wunsch Andreas, 22.12.2026). Erste
  Begleitfigur der App; weitere (z. B. Walking Bass) sollen sich später als Daten anhängen lassen
- **Fertig, wenn:**
  - **Reihenfolge:** nach 5c, **vor** dem Block „Akkordtypen: eine Tabelle der Grundformen“
    (Andreas, 22.12.2026)
  - **Figur als Daten:** je Achtel (bzw. Sechzehntel) eine Stufe über dem Grundton des Akkords, gespielt
    als Zweiklang Grundton + Stufe auf den zwei tiefsten passenden Saiten; Raster und Zeichen wie bei
    den Schlagmustern aus 5b (Luftschlag, `x`, `>` gelten auch hier)
  - **Zwei Vorlagen:** „Boogie 5–6“ (`5 5 6 6 5 5 6 6`) und „Boogie 5–6–♭7–6“ (`5 5 6 6 ♭7 ♭7 6 6`);
    als Auswahl neben den Schlagmustern; spielt im Takt der Folge, **gerade und Shuffle** (Schalter
    aus 5b; Chuck Berry spielte oft gerade Achtel über einem Shuffle)
  - **Lage:** Grundton als leere Saite, wo möglich (A, D, E in Standardstimmung), sonst verschiebbar mit
    gegriffenem Grundton auf der E- bzw. A-Saite (Tabelle in Artikel 5, Abschnitt 6). Bei Moll-Akkorden
    gleich (Quinte, Sexte, kleine Septime über dem Grundton); bei Kapo klingend wie die übrigen Töne
  - **Anzeige:** die Töne der Figur leuchten im Griffbild/Griffbrett mit; im Einstieg „Lied“ ein kurzer
    Hinweis mit Link auf Artikel 5, Abschnitt 6
  - Funktioniert mit allen Instrumenten aus 5a (Klavier: Zweiklang in der linken Hand), offline; eigener
    Branch und PR mit Testanleitung; README ergänzt
- **Grenzen:** keine weiteren Figuren in diesem Block (nur vorsehen); kein Schlagzeug, kein Bass
- **Punkte:**
  - [x] Umgesetzt (Claude Code, 26.12.2026, PR #24, Branch `boogie`, `7a58b0f`): Figuren sind Muster mit Ziffern
        (`musterLesen` → `figurLesen`), Vorlagen „Boogie 5–6“ und „Boogie 5–6–♭7–6“ unter „Begleitfigur“ neben den
        Schlagmustern; Zweiklang Grundton + Stufe (`figurSchlag`), gerade und Shuffle; Lage `figurLage` (leere Saite A,
        D, E, sonst gegriffen auf E- bzw. A-Saite im niedrigeren Bund), Kapo; Töne als gestrichelter Ring mit Stufe im
        Griffbild und auf dem Griffbrett, leuchten mit; Hinweis mit Link auf Artikel 5; eigene Figuren im Feld des
        Schlagmusters (`5 x 6> -`), Hilfe „?“ mit zwei Beispielen. Edge automatisch, `abspielen_pruefen.py` 21/21
        (Datei und Server mit Samples). Arbeitsordner `D:\dev\musik-tools-boogie` (git worktree), damit
        `woerterbuch-tabelle` für den Test von PR #23 ausgecheckt bleibt
  - [x] Regel Testserver (Auftrag Chat, 27.12.2026, 11:14): in `C:\Users\andre\.claude\CLAUDE.md` (gilt in allen Repos);
        Claude Code startet und beendet die Testserver, Schritt 0 nennt nur die laufende Adresse; Testanleitungen PR #23 und
        PR #24 nachgezogen; Server laufen: 8080 = `D:\Dev\musik-tools` (PR #23, nach dem Merge beendet), 8081 = `D:\dev\musik-tools-boogie` (PR #24)
  - [x] Test PR #24 durch Andreas (Laptop mit Ton, Schritte 0–7; 27.12.2026, in Ordnung)
  - [x] Merge PR #24 (Freigabe Andreas, 27.12.2026): gemergt als `5c2b1ec`, Pages geprüft (Live-Seite mit Begleitfigur),
        Server 8081 beendet
  - [x] iPad-Test PR #24 auf der Live-Seite (Andreas, 27.12.2026, in Ordnung)
  - [x] ~~**Befund 1 zu PR #24**~~ kein Fehler: Andreas hatte den Server aus dem falschen Ordner gestartet (11:14). Ursprünglich: (Andreas, 27.12.2026, 11:10): Unter `http://localhost:8081/pentatonik/` (Firefox) fehlt
        die Begleitfigur ganz: Neben den Schlagmustern (Ein Anschlag … Shuffle) steht kein „Begleitfigur“ mit „Boogie 5–6“
        und „Boogie 5–6–♭7–6“. Laut Code auf `origin/boogie` (Zeile ~8760) stünde beides in derselben Zeile. Der Server
        auf 8081 liefert also vermutlich nicht den Stand von `D:\dev\musik-tools-boogie` (anderer Ordner, alter Stand oder
        Cache). Siehe Auftrag
- **Nächster Handgriff:** –
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #24 gemergt, `5c2b1ec`); `pentatonik/index.html`, `werkzeuge/abspielen_pruefen.py`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:** – (Frage 1 zu den Stufen am 27.12.2026 in den Block „Backing Tracks“ übernommen)

### Skalen & Akkorde – Folge läuft beim Wechsel des Einstiegs weiter
- **Zustand:** erledigt
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 27.12.2026 · **Zuletzt:** 27.12.2026
- **Schlagworte:** Akkordfolge, Wiedergabe, Einstieg wechseln, Skala, Improvisieren, Backing Track
- **Ziel:** Eine laufende Akkordfolge (später der Backing Track) spielt weiter, wenn Andreas den Einstieg wechselt,
  damit er sich z. B. in „Griffbrett lernen“ die passende Skala einblenden und dazu spielen kann (Andreas,
  27.12.2026). Heute hält jeder Wechsel des Einstiegs die Wiedergabe an (`render`: „Wechsel des Einstiegs hält die
  Wiedergabe an“, `stoppe(); Akkordfolge.stopp();`) – das war so gewollt und wird hiermit für die Folge geändert
- **Fertig, wenn:**
  - **Reihenfolge:** sofort, vor dem Block „Backing Tracks“ (dort gilt es dann genauso)
  - Die Folge läuft beim Wechsel in jeden Einstieg weiter (Akkord, Griffbrett lernen, Nachschlagen) und bleibt im
    Takt; zurück im Lied steht die Anzeige auf dem aktuellen Akkord
  - **Steuerung überall:** Solange die Folge läuft, steht ihr Knopf „■ Stopp“ in jedem Einstieg in der Fußleiste;
    daneben kurz, welcher Akkord gerade klingt und welcher als Nächstes kommt (z. B. „A7 → D7“), damit man ohne das
    Lied weiß, wo man ist. Tempo, gerade/Shuffle, Instrument und Kapo wirken weiter sofort
  - **Was die Folge weiterhin anhält:** ihr eigener Stopp, „Ton an“ aus, eine andere Folge laden oder die Folge ändern
    (wie heute). „Skala abspielen“, „Arpeggio“ und „Anschlag“ in einem anderen Einstieg halten sie ebenfalls an (eine
    Wiedergabe zugleich); Töne, die man auf dem Griffbrett antippt, klingen dagegen **dazu**, ohne zu stoppen (bitte
    prüfen, ob das heute schon so ist)
  - Skala, Arpeggio und Anschlag in den anderen Einstiegen verhalten sich ohne laufende Folge wie bisher
  - Läuft auf dem iPad als Home-Bildschirm-App; eigener Branch und PR mit Testanleitung (Server startet Claude Code)
- **Grenzen:** Die Skala in „Griffbrett lernen“ folgt nicht von selbst dem laufenden Akkord (wäre eine eigene Idee);
  kein Weiterlaufen, wenn die App in den Hintergrund geht oder das iPad gesperrt wird
- **Punkte:**
  - [x] Umgesetzt (Claude Code, 27.12.2026, PR #25, Branch `folge-weiter`, `9e0edd9`): Die Folge klingt aus `liedKlang`
        (eigener Akkord, Griff, Kapo) statt aus der Anzeige; in einem anderen Einstieg wählt `waehleAkkord` den Griff wie
        das Lied (`liedGriff`), ohne den Einstieg zu wechseln; Fußleiste „■ Stopp“ und „A7 → D7“ (nächster Akkord mit
        anderem Namen); Skala, Arpeggio und Anschlag halten die Folge an, „▶ Anschlag“ jetzt auch im Lied; getippte Töne
        klangen schon vorher dazu (geprüft). Edge automatisch 20 von 20, `abspielen_pruefen.py` 21 von 21. Arbeitsordner
        `D:\dev\musik-tools-folge` (git worktree)
  - [x] Test PR #25 durch Andreas (Laptop mit Ton, Schritte 0–10; 27.12.2026, in Ordnung)
  - [x] Merge PR #25 (Freigabe Andreas, 27.12.2026): gemergt als `180b9b7`, Pages geprüft, Server 8082 beendet
  - [x] iPad-Test PR #25 auf der Live-Seite (Andreas, 27.12.2026, in Ordnung)
- **Nächster Handgriff:** –
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #25 gemergt, `180b9b7`); `pentatonik/index.html` (`render`, Fußleiste `lPlay`, `Akkordfolge`)
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**
