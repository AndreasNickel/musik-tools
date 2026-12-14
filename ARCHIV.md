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
