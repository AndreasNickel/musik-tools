# musik-tools

Kleine Werkzeuge rund ums Musikmachen – reines HTML/CSS/JavaScript, kein Build, offline-fähig.

Veröffentlicht über GitHub Pages: https://andreasnickel.github.io/musik-tools/

## Skalen & Akkorde – Griffbrett (`pentatonik/`)

Skalen (u. a. Pentatonik mit Positionen/Boxen) und Akkorde auf dem Gitarrengriffbrett,
Akkorderkennung aus Griff oder Name. Einstellungen werden im Browser gespeichert (localStorage).

- App: https://andreasnickel.github.io/musik-tools/pentatonik/

### Töne abspielen

Schalter **„Ton an“** in den gemeinsamen Einstellungen (gespeichert). Die App erzeugt den Klang
selbst: gezupfte Saite nach Karplus-Strong über die Web Audio API, keine Audiodateien, keine
Bibliothek, offline. Die Tonhöhe ergibt sich aus Stimmung und Bund.

- **Klang „Gitarre | Klavier“:** Umschalter in beiden Reitern rechts neben dem Tempo-Regler
  (derselbe Zustand, gespeichert); gilt für alles, was klingt (Antippen, Skala, Anschlag,
  Arpeggio). Ein Wechsel hält eine laufende Wiedergabe an. Der Klavierklang ist ebenfalls selbst
  erzeugt (additive Synthese): je Ton zwei leicht verstimmte Saiten, Teiltöne mit
  Inharmonizität wie bei Klaviersaiten, Stärke nach dem Anschlagpunkt des Hammers, zweistufiges
  Abklingen (hohe Teiltöne und hohe Töne schneller), kurzer Anschlag mit leisem Hammergeräusch.
  Jeder Ton wird beim ersten Spielen berechnet und dann zwischengespeichert.
- **Ein Tempo:** Der Tempo-Regler (60–200 bpm, ein Ton je Achtel) gilt für „▶ Skala“ und
  „▶ Arpeggio“ und steht in beiden Reitern; eine Änderung in einem Reiter gilt auch im anderen.

- **Antippen:** Ein Tipp auf einen angezeigten Punkt spielt diesen Ton, in beiden Reitern. Bei
  „Griff eingeben“ setzt ein Tipp wie bisher den Ton und spielt ihn; Entfernen bleibt still.
- **Reiter „Skalen“:** „▶ Skala“ spielt auf- und abwärts, ein Ton je Achtel, Tempo-Regler 60–200
  bpm (gespeichert). Mit gewählter Position bzw. Box deren Töne von der tiefen zur hohen Saite
  (nur der erste Bundbereich, falls sich die Box weiter oben wiederholt), bei „ganze Skala“ eine Oktave ab
  dem tiefsten Grundton auf dem Griffbrett. Nochmal tippen („■ Stopp“) hält an, ein Reiterwechsel
  ebenso.
- **Reiter „Akkorde“:** „▶ Anschlag“ spielt den gewählten Griff (Griffliste oder „Griff eingeben“)
  als Abschlag, die Saiten 35 ms versetzt (mit Klavier: alle Töne zugleich); „▶ Arpeggio“ die
  Saiten einzeln im Tempo des Reglers (rechts neben „▶ Arpeggio“).
  Gedämpfte Saiten bleiben stumm. Bei „alle Akkordtöne“ erklingt der Akkord eng in Grundstellung
  (Grundton zwischen C3 und H3, Optionstöne eine Oktave höher, ein Slash-Bass darunter).
- **Mitleuchten:** Der klingende Ton bekommt auf dem Griffbrett kurz einen gelben Ring; ohne
  Saitenangabe (Skala bei „ganze Skala“, Akkord bei „alle Akkordtöne“) leuchten alle Punkte dieser Tonhöhe.
- **iPad:** Safari gibt Ton erst nach der ersten Berührung frei. **Im Stumm-Modus (Stummschalter
  bzw. Glocke im Kontrollzentrum) bleibt die App still** (getestet 09.12.2026); zum Üben den
  Stumm-Modus ausschalten.

### Reiter „Skalen“

Grundton und Skala wählen (Pentatonik und Blues, Dur und die Moll-Arten, Kirchentonarten,
Phrygisch-Dominant), dazu Box bzw. Position, Blue Note und Charakterton. Unter dem Griffbrett zwei
Knöpfe; es ist höchstens einer offen:

- **Positionen:** wie die Boxen bzw. Positionen aufgebaut sind (nur der Text zur gewählten Skala).
- **Skala erklärt:** die gewählte Skala für Leser ohne Vorwissen. Name mit anderen Namen („Dur ·
  auch: Ionisch, Dur-Tonleiter“), ein Satz zur Skala, die Töne auf dem gewählten Grundton
  (berechnet), dann aus `docs/skalen.md` Herkunft, Aufbau, Charakterton (mit dem Ton auf dem
  Grundton), Klang, Verwendung, „Über ganze Stücke“, „Über einzelne Akkorde“, „Verwandt“. Unter
  „Über ganze Stücke“ die Dreiklänge der Tonart, berechnet: bei 7-Ton-Skalen die der Skala selbst,
  bei Moll-Pentatonik und Moll-Blues die von natürlichem Moll, bei Dur-Pentatonik und Dur-Blues die
  von Dur auf dem Grundton. Akkorde sind Links in den Reiter „Akkorde“ (Modus „Akkordname“),
  verwandte Skalen Links mit berechnetem Grundton (Dorisch auf D → „Dur auf C“). Aufklappbar:
  „Was sind Kirchentonarten?“ (bei Dur, natürlichem Moll und den Modi) und „Grundbegriffe“.
  `R` in den Texten wird durch den Grundton ersetzt.

**Boxen mit CAGED-Namen:** In Standardstimmung tragen die 5 Boxen von Dur- und Moll-Pentatonik
sowie Dur- und Moll-Blues unter der Nummer den Namen der CAGED-Form des Grundton-Akkords (Dur bzw.
Moll), die in der Box liegt: Box 1–5 = E-, D-, C-, A-, G-Form (z. B. „Box 1 · E-Form“). Berechnet,
nicht hinterlegt: die Form, deren Bünde samt Leersaiten ganz im Bundbereich der Box liegen (Vorlagen
wie bei den Griffen, siehe „CAGED-Formen“). Andere Stimmungen und 7-Ton-Skalen: nur die Nummer.

**Box bzw. Position nur teilweise sichtbar:** Passt sie nicht ganz auf die eingestellten Bünde, zeigt
die App den sichtbaren Teil (bei mehreren Oktaven den mit den meisten Tönen) und darunter einen
Hinweis, z. B. „Position 4 reicht bis Bund 16 – für die ganze Position mehr Bünde einstellen“
(A-Dur, 15 Bünde). Passt eine Oktave ganz, gilt wie bisher nur diese. Gilt auch für die
Überlagerung im Reiter „Akkorde“ und für die Kopplung Box → Griff.

Anzeigenamen „Dur“, „Natürliches Moll“, „Melodisch Moll“, „Phrygisch-Dominant“ (früher mit
Zusatz in Klammern); die Skalen-Links in `docs/akkordtypen.md` dürfen noch die alten Namen nutzen.
Grundton und Skalenname stehen überall mit Bindestrich: A-Dur, A-Moll-Pentatonik,
Fis-Phrygisch-Dominant. Bei den drei Moll-Arten steht das Adjektiv vorne: natürliches A-Moll,
harmonisches A-Moll, melodisches A-Moll (nach „von“ im Dativ: „5. Modus von harmonischem
D-Moll“); in der Skalenauswahl ohne Grundton bleiben die Namen wie bisher.

### Reiter „Akkorde“

Eingabe auf vier Arten: **Baukasten**, **Akkordname**, **Töne eingeben**, **Griff eingeben**.

- **Skala über dem Akkord (Überlagerung):** Schalter „Skala aus Reiter ‚Skalen‘ einblenden“ neben
  der Eingabe, wirkt in allen vier Eingabearten und mit gewähltem Griff (gespeichert).
  - Die Skala aus dem Reiter „Skalen“ (Grundton, Skala, Blue Note wie dort) erscheint als Ringe,
    nur in der gewählten **Box bzw. Position** („ganze Skala“ = ganzer Hals) und nur, wo kein Akkordton
    steht. Mit gewähltem Griff: Griff kräftig, übrige Akkordtöne blass, Skala als Ringe.
  - Bei aktiver Überlagerung stehen die Box- bzw. Positionsknöpfe auch hier, mit der Überschrift
    „Skala A-Moll-Pentatonik (aus Reiter ‚Skalen‘) · Box“ bzw. „… · Position“; derselbe Zustand wie
    im Reiter „Skalen“.
  - **Kopplung in eine Richtung:** Ein Tipp auf eine Box wählt den Griff des Akkords, der in dieser
    Box liegt (alle gegriffenen Bünde im Bundbereich der Box, Leersaiten zählen nicht), und die
    Lage springt mit. Bei Pentatonik und Blues zuerst die CAGED-Form der Box (A-Moll-Pentatonik
    Box 1 → Am „5. Bund · E-Form“), sonst der erste passende sichtbare Griff der Liste (★ zuerst).
    Danach eine andere Lage oder einen anderen Griff wählen ändert die Box nicht („Griff hier, Skala
    dort“). Liegt kein Griff in der Box, oder bei „ganze Skala“, bleiben Griff und Lage. Eine Box im Reiter
    „Skalen“ koppelt nicht.
  - **Akkordtöne außerhalb der Skala** (kräftig gezeichnete) bekommen einen gestrichelten violetten
    Ring, Legende „nicht in der Skala“ (E7 über A-Moll-Pentatonik: Gis und H).

- **Akkordname:** z. B. `F2`, `Csus4`, `D°`, `D°7`, `Am7`, `Cmaj7` (auch `Cj7`, `CΔ7`, `CM7`), `G7`, `C/E`,
  `C6/9`, `Cm7b5`, `C7(♭9)`, `C+7` (= C7♯5; `C7+` wird bewusst nicht verstanden, weil mehrdeutig).
  `F2` gilt als Fsus2, Fadd9 steht als zweite Deutung daneben. `°` = verminderter Dreiklang,
  `°7` = verminderter Septakkord (symmetrisch: D°7 zeigt die Deutungen D°7, F°7, As°7, H°7, ohne
  Schrägstrich; Töne ohne Ces/Eses, die verminderte Septime heißt „°7“), `13` = 7, 9 und 13 (ohne 11), `Cmaj`/`CM` = Dur, `CΔ` = Cmaj7.
  Mit dem Schalter „Deutsch“ gilt `H` = h und `B` = b (B♭); `Fis`, `Es`, `As` gehen immer.
  Der Name wird über dieselbe Akkorderkennung wie die anderen Eingaben gedeutet; angezeigt wird
  deren Schreibweise (z. B. `C-7` → Cm7). Was nicht verstanden wird, gibt eine Meldung.
- **Griffe:** Unter dem Akkord (außer bei „Griff eingeben“) stehen spielbare Griffe, nach Lage
  sortiert („offen“, „1. Bund“ …). Ein Klick zeigt nur diesen Griff, die übrigen Akkordtöne
  bleiben blass sichtbar; „alle Akkordtöne“ (rechts neben den Lage-Knöpfen) oder ein zweiter Klick
  zeigt wieder alle Akkordtöne. **Neuer Akkord** (andere Töne oder anderer Bass, aus jeder Eingabe
  außer „Griff eingeben“, auch über Links): Lage „offen–4.“ und der erste Griff sind gewählt; gibt
  es dort keinen Griff, der erste Bereich mit einem Griff. Die ungewohnten
  Griffe (siehe unten) sind eingeklappt hinter „weitere Griffe (n)“; der Zustand wird gespeichert.
  **Blättern:** ◀ ▶ neben dem Akkordnamen, am Laptop auch die Pfeiltasten ← → (nicht, solange ein
  Eingabe- oder Auswahlfeld aktiv ist). Reihenfolge: „alle Akkordtöne“, dann die sichtbaren Griffe der
  Liste; kein Umlauf, am Anfang bzw. Ende ist der Knopf ausgegraut. Wird beim Zuklappen ein
  ungewohnter Griff unsichtbar, springt die Anzeige auf „alle Akkordtöne“.
  **Filter** (beide gespeichert, gelten auch für ★-Griffe und für ◀ ▶; die Lage setzt ein neuer
  Akkord zurück, siehe oben):
  - **Basston:** Knöpfe Grundton, Terz (bei sus „Vorhalt“), Quinte, Septime und die Optionstöne
    des Akkords, mehrfach wählbar, Standard nur Grundton. Die Auswahl gilt für alle Akkorde; fehlt
    ein gewählter Ton im Akkord, bleibt er ohne Wirkung; der letzte wirksame Knopf lässt sich nicht
    abwählen. Griffe mit anderem Bass heißen mit Bass, z. B. „C/E · 1. Umkehrung“ (Terz 1.,
    Quinte 2., Septime 3.; bei 9, 11, 13 im Bass nur der Slash-Name). Bei einem vorgegebenen Bass
    (`C/E`, Fremdbass im Baukasten) gibt es die Knöpfe nicht.
  - **Lage:** alle Lagen, offen–4., 5.–8., 9.–11., ab 12. Bund, mehrfach wählbar; „alle Lagen“ hebt die
    Bereiche auf, ohne Bereich gilt „alle Lagen“. Jeder Griff gehört zu genau einem Bereich (ab dem
    12. Bund wiederholen sich die offenen Griffe).
  **Eigene Bewertung:** Für den gewählten Griff ★ (gut, steht vorn und ist immer sichtbar) oder ✕
  (ausblenden; „ausgeblendet (n)“ zeigt sie wieder, ✕ holt einen zurück). Nochmal tippen hebt die
  Bewertung auf. Sie gilt je Akkord (Stimmung, Grundton, Töne, Bass, nicht die Schreibweise) und
  Griff und liegt im localStorage, also je Gerät und Browser getrennt.
  **CAGED-Formen:** In Standardstimmung tragen Dur- und Moll-Griffe den Formnamen (z. B.
  „2. Bund · D-Form“), wenn jede klingende Saite zur verschobenen offenen Vorlage passt
  (Teilgriffe ab 4 Saiten). Vorlagen Dur `x 3 2 0 1 0`, `x 0 2 2 2 0`, `3 2 0 0 0 3`, `0 2 2 1 0 0`,
  `x x 0 2 3 2`; Moll `x 3 1 0 1 x`, `x 0 2 2 1 0`, `3 1 0 0 3 3`, `0 2 2 0 0 0`, `x x 0 2 3 1`.
  CAGED-Formen gelten als gebräuchlich; fehlt eine in der Auswahl, wird sie ergänzt. Für sie gilt
  die Fingerregel „gleicher Bund mit höherem dazwischen nur als Barré“ nicht (sonst fiele die
  D-Form `x x 2 4 5 4` heraus).
  Regeln:
  - ein Ton pro Saite, kein Ton doppelt im Einklang (Oktaven erlaubt), gedämpfte Saiten nur am Rand, höchstens 4 Bünde Spannweite (Leersaiten
    zählen nicht), mindestens 4 klingende Saiten, der tiefste Ton ist der Basston
  - höchstens 4 Finger: ein Barré über den tiefsten Bund zählt als einer (darunter keine
    Leersaite); gleicher Bund mit einem höheren Bund dazwischen geht nur so
  - Pflicht sind Grundton, Terz (bzw. 2/4 bei sus), Septime und der Ton aus dem Namen (add9 → 9);
    weglassen darf man die reine Quinte, bei 13er-Akkorden auch 9 und 11, bei 11er-Akkorden die 9
  - **ungewohnte Griffe** stehen hinten, gestrichelt, hinter „weitere Griffe (n)“: Griffe, die nur mit dem
    **Daumen** auf der tiefen E-Saite gehen (Zusatz „Daumen“, zählt nicht als Finger), nur mit einem
    **flachen Finger** über benachbarte Saiten im selben Bund (z. B. `2 2 4 4 5 5`), oder mit zwei
    und mehr gedämpften hohen Saiten
  - je Lage (und Basston) höchstens zwei gebräuchliche und drei ungewohnte Griffe; ein Griff, der nur ein
    gezeigter mit weniger Saiten ist, entfällt (deshalb erscheint F `1 0 3 2 1 x` als
    `1 0 3 2 1 1 · Daumen`)

  „offen“ = mit Leersaiten, gegriffen höchstens bis zum 4. Bund; sonst ist die Lage der tiefste
  gegriffene Bund. Die Griffe richten sich nach der gewählten Stimmung und Bundzahl.
- **Erklär-Knöpfe** unter dem Griffbrett; jeder klappt einen eigenen Bereich auf (das Griffbrett
  bleibt sichtbar, der Zustand wird gespeichert). Im Reiter „Akkorde“ ist höchstens ein Bereich
  offen: Ein Knopf schließt den anderen, ein zweiter Tipp auf den aktiven Knopf schließt ihn.
  - **Akkord erklärt:** zum angezeigten Akkord berechnet: Töne mit Rolle, Aufbau (Halbtonschritte
    in Terzschichtung), Bass/Umkehrung, andere Namen (Deutungen der Namensfindung; °7 und +: gleichwertige
    Namen; jeder Name ist ein Link und öffnet den Akkord im Modus „Akkordname“), Tonarten, in denen
    er leitereigen ist, mit Stufe und Funktion (z. B. „F-Dur: V · Dominante“; Dur und natürliches
    Moll; die Tonart, in der er Tonika ist, zuerst; Funktionstexte aus `docs/akkordtypen.md`,
    Abschnitt „Funktionen“, so wie sie dort stehen). Dazu bei Dur-Dreiklängen und
    Dominantseptakkorden die Moll-Tonart, in der sie Dur-Dominante sind (alle Töne in Harmonisch
    Moll), z. B. E7: „a-Moll: V · Dur-Dominante (aus Harmonisch Moll, …)“; Text aus dem Eintrag
    „Moll, Dur-Dominante“. Danach bei Dur-Dreiklängen und
    Dominantseptakkorden die Tonarten, in denen der Akkord nicht leitereigen ist, aber als
    **Doppeldominante** oder **Zwischendominante** vorkommt: in Dur als Dominante zur II., IV., V.
    und VI. Stufe, in Moll nur als Doppeldominante (z. B. D: „C-Dur: Doppeldominante (führt zur
    Dominante G)“, „F-Dur: Zwischendominante zu Gm“; H7: „a-Moll: Doppeldominante“). Darunter
    aufklappbar „Was bedeuten die Funktionen?“: der ausführliche Text jeder Funktion, die in der
    Zeile vorkommt (je einmal), dann die „Grundbegriffe der Funktionen“. Bei
    Dominantseptakkorden die Auflösung (Quintfall). Aus `docs/akkordtypen.md` je Akkordtyp:
    Ausgeschrieben, Klang, Stil, Gebräuchlichkeit, Verwendung, Skalen. Die Skalen sind Links: ein
    Tipp stellt den Reiter „Skalen“ auf Skala und Grundton (z. B. E7♯9 → E-Moll-Pentatonik); eine
    Skala, die es in der App nicht gibt, bleibt Text. Zum gewählten Griff (bzw. bei „Griff eingeben“
    zum eingegebenen): Basston, CAGED-Form, fehlende Töne, Dopplungen, Leersaiten, Barré, Daumen.
  - **Akkordlehre:** die Kurztexte aus `docs/akkordtypen.md`; angezeigt wird nur, was zum Akkord
    passt (Bedingung in der Klammer der Überschrift, z. B. „Symmetrische Akkorde (°7, +)“), darunter
    der Knopf „alle Abschnitte zeigen“. Abschnitte mit „(Grundlage)“ erscheinen nur dort.
  - **Regeln:** die Texte zu Namensfindung und Griffen; im Reiter „Skalen“ entsprechend **Positionen**
    (Schrift wie im übrigen Erklärtext), dort nur der Text zur gewählten Skala: bei Pentatonik und
    Blues die 5 Boxen, bei 7-Ton-Skalen die 7 Positionen.
  Zuordnung Akkord → Eintrag über die Intervalle, nicht über die Schreibweise: Varianten treffen
  denselben Eintrag (C9 ohne Quinte, C9/E, C/D, Cø = Cm7♭5, C9sus4 = C11 ohne Terz). Akkorde ohne
  Eintrag (z. B. C7(♭9,♯11), Cadd11) zeigen nur die berechneten Angaben und den Hinweis aus der Datei.
  `R` in den Texten wird durch den Grundton ersetzt. Ungewohnte Tonnamen (Doppelvorzeichen, Ces, Fes,
  Eis, His) stehen in der Tonliste und in „Akkord erklärt“ mit dem klingenden Ton, z. B. bei E7♯9
  „Fisis (klingend G)“; auf dem Griffbrett nur der Name (zu wenig Platz im Kreis).

### Akkordfolge (Reiter „Akkorde“)

Aufklappbarer Bereich ganz oben im Reiter „Akkorde“; zugeklappt nur die Zeile „Akkordfolge ▸“
(mit dem Namen der Folge). Erste Stufe der Idee „Backing Tracks“ (`IDEEN.md`).

- **Eingabe als Text,** z. B. `Am | F | C G | E7`: `|` trennt Takte (4/4), mehrere Akkorde in
  einem Takt teilen ihn gleichmäßig (hier C und G je zwei Schläge). Die Namen gelten wie bei
  „Akkordname“ (auch „Deutsch“: H, B, Fis …). Unbekannte Namen stehen unter dem Feld („Nicht
  erkannt: Xm“) und sind in der Reihe durchgestrichen. Darunter die Folge als Reihe antippbarer
  Akkorde, nach Takten gruppiert.
- **Vorlagen** auf dem Grundton „Vorlagen auf“: 12-Takt-Blues (I7 IV7 I7 I7 | IV7 IV7 I7 I7 |
  V7 IV7 I7 V7), Pop I–V–VI–IV, Jazz II–V–I (IIm7 V7 Imaj7 Imaj7), Moll-Kadenz (Im IVm V7 Im) und
  Flamenco/Andalusische Kadenz (Im ♭VII ♭VI V); die beiden letzten in Moll (auf A: Am Dm E7 Am bzw.
  Am G F E). Schreibweise nach der Tonart (Pop auf A: A E Fism D). Eine Vorlage setzt auch den
  Namen, z. B. „12-Takt-Blues in A“.
- **Durchschalten** mit ◀ ▶ oder Antippen: Der Akkord wird zum aktuellen Akkord (Modus
  „Akkordname“: Griff, Überlagerung, „Akkord erklärt“) und ist in der Reihe hervorgehoben.
  **Griffwahl:** Mit Überlagerung und gewählter Box bzw. Position der Griff in dieser Box (wie beim
  Antippen einer Box); sonst der Griff, dessen Lage der des vorigen Griffs am nächsten liegt (bei
  Gleichstand der vordere der Liste); der erste Akkord der Folge (und jeder ohne vorigen Griff)
  wie ein neuer Akkord (Lage „offen–4.“ bzw. der erste Bereich mit Griff).
- **„▶ Folge abspielen“:** von vorn, ein Anschlag je Akkord im gemeinsamen Tempo (ein Takt = 4
  Schläge; bei 100 bpm wechselt ein Akkord je Takt alle 2,4 s), Instrument laut „Gitarre | Klavier“.
  Akkord, Griffbrett und Hervorhebung wechseln mit. „Wiederholen“ beginnt am Ende von vorn.
  Nochmal tippen („■ Stopp“) hält an, ebenso Antippen, ◀ ▶, eine Änderung der Folge, Reiterwechsel,
  „Ton an“ aus, „▶ Skala“ und „▶ Arpeggio“. Das Tempo kann während des Abspielens geändert werden.
- **Speichern:** Name eingeben, „Speichern“ (gleicher Name: Rückfrage vor dem Überschreiben); mit
  Grundton und Tempo. „Gespeichert“ wählt eine Folge: „Laden“ (setzt auch das Tempo),
  „Umbenennen“ (neuer Name ins Feld „Name“), „Löschen“ (mit Rückfrage).
- **Datenformat** (für einen späteren Reiter „Begleitung“, Export oder Teilen), getrennt vom übrigen
  Zustand im Speicher des Browsers unter `akkordfolgen-v1`:

  ```json
  { "format": "akkordfolge", "version": 1, "name": "Blues in A", "grundton": 9,
    "taktart": "4/4", "tempo": 100, "takte": [["A7"], ["D7"], ["A7"], ["A7"], ["C", "G"]] }
  ```

  `grundton` 0–11 (C = 0), `tempo` in Schlägen pro Minute, `takte` je Takt die Akkordnamen.
  Der Eintrag `akkordfolgen-v1` enthält dazu den Arbeitsstand (`offen`, `text`, `grundton`, `name`,
  `wiederholen`, `index`) und `gespeichert` (Liste solcher Folgen). Namen werden beim Lesen mit
  der aktuellen Einstellung „Deutsch“ gedeutet (`B` ist dort B♭, sonst H).
- **Code:** eigener Baustein `Akkordfolge` im Skript (Eingabe, Vorlagen, Abspielen, Speichern,
  eigene Bedienelemente). Er berührt die App nur über das Objekt, das `Akkordfolge.einbauen()`
  bekommt (Akkord wählen, anschlagen, Tempo, Ton an, Namen prüfen, Tonnamen); für einen eigenen
  Reiter genügt ein anderer Behälter.

### iPad einrichten

1. Den App-Link in **Safari** öffnen.
2. Teilen-Symbol → „Zum Home-Bildschirm“.
3. Die App einmal vom Home-Bildschirm starten (mit Internet) – danach läuft sie offline.

Neue Versionen lädt die App bei Internetverbindung im Hintergrund und übernimmt sie beim
**nächsten** Start. Die Home-Bildschirm-App hat einen eigenen Speicher, getrennt von Safari.

### Aufbau

| Datei | Zweck |
|---|---|
| `index.html` | die App (alles in einer Datei) |
| `manifest.webmanifest` | Name, Icon, Vollbild-Start für den Home-Bildschirm |
| `sw.js` | Service Worker: Offline-Betrieb, Updates beim nächsten Start (Aufbau wie Setlist-Tool) |
| `icons/` | App-Icons (192, 512, maskable 512, apple-touch 180) |
| `../docs/akkordtypen.md` | Texte für „Akkord erklärt“ (Akkordtypen, Funktionen) und „Akkordlehre“ (im Chat gepflegt) |
| `../docs/skalen.md` | Texte für „Skala erklärt“ (je Skala, Kirchentonarten, Grundbegriffe; im Chat gepflegt) |
| `../werkzeuge/akkordtypen_einbauen.py` | kopiert `docs/akkordtypen.md` und `docs/skalen.md` unverändert in `index.html` (Blöcke `mdAkkordtypen`, `mdSkalen`); `--pruefen` prüft nur |

Neue Dateien der App müssen in `sw.js` (Liste `DATEIEN`) eingetragen werden. Die App lädt nichts
nach: Texte aus `docs/` werden mit dem Skript eingebaut, nach jeder Änderung an
`docs/akkordtypen.md` oder `docs/skalen.md` also `python werkzeuge/akkordtypen_einbauen.py` ausführen.
Cache-Namen in `sw.js` müssen je App eindeutig sein, weil sich alle Apps unter
`andreasnickel.github.io` einen Speicher teilen.

## Lokal starten

```
python -m http.server 8000
```

Dann `http://localhost:8000/pentatonik/` öffnen. Auf `localhost` gilt „Netz zuerst“,
Änderungen sind also sofort sichtbar.

Getestet: Chromium-Browser (Windows) und iPad-Safari. Akkordname und Griffliste (07.12.2026):
Edge (Windows), automatisch über eine Testseite, und iPad-Safari (Andreas). Erklär-Knöpfe
(07.12.2026): Edge, automatisch; iPad-Safari noch nicht.
