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
