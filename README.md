# musik-tools

Kleine Werkzeuge rund ums Musikmachen – reines HTML/CSS/JavaScript, kein Build, offline-fähig.

Veröffentlicht über GitHub Pages: https://andreasnickel.github.io/musik-tools/

## Skalen & Akkorde – Griffbrett (`pentatonik/`)

Skalen (u. a. Pentatonik mit Positionen/Boxen) und Akkorde auf dem Gitarrengriffbrett,
Akkorderkennung aus Griff oder Name, Akkordfolgen, Nachschlagewerk. Einstellungen werden im
Browser gespeichert (localStorage).

- App: https://andreasnickel.github.io/musik-tools/pentatonik/

### Aufbau der Oberfläche

Seit dem Umbau Stufe 1 (Dezember 2026) ist die App nach Aufgaben geordnet statt nach den früheren
Reitern „Skalen“ und „Akkorde“ (Anforderungen und Grundgerüst: `docs/anforderungen.md`,
Abschnitte 5 und 6). Sie kann dasselbe wie vorher.

- **Kopfzeile** auf jedem Bildschirm: App-Name, die vier **Einstiege** „Akkord“, „Lied /
  Akkordfolge“, „Griffbrett lernen“, „Nachschlagen“, rechts die **Ansichtsstufe** und das
  **Zahnrad**. Der gewählte Einstieg wird gespeichert.
- **Ansichtsstufe „Einfach | Mehr | Alles“:** gilt für die ganze App und wird gespeichert. Seit
  dem Umbau Stufe 2 wirkt sie im Einstieg „Akkord“, seit Stufe 3 im Lied (siehe dort); die übrigen
  Einstiege zeigen in jeder Stufe alles, das kommt mit den nächsten Stufen des Umbaus. Wechsel der Stufe verliert
  keinen Zustand. **Neue Nutzer** (nichts gespeichert) starten im Einstieg „Akkord“ mit „Einfach“
  und dem Akkord C; wer schon eine Stufe gespeichert hat, behält sie. Technisch: Ein Element mit
  `data-ab="mehr"` bzw. `data-ab="alles"` erscheint erst ab dieser Stufe (CSS über
  `body[data-stufe]`); `data-ab-akkord` bzw. `data-ab-lied` dasselbe nur im Einstieg „Akkord“ bzw.
  im Lied (für gemeinsame Teile wie Griffbrett und Griffliste, die in den beiden Einstiegen ab
  verschiedenen Stufen erscheinen; CSS über `body[data-tab]`); `data-nur="einfach"` nur in „Einfach“.
- **Zahnrad (Einstellungen):** Stimmung (11), Bundzahl, Beschriftung Tonnamen/Intervalle, deutsche
  Tonnamen. Gelten für alle Einstiege; ein zweiter Tipp klappt sie wieder zu.
- **Fußleiste** auf jedem Bildschirm (bleibt beim Blättern unten stehen): Abspielen für das, was im
  Einstieg abspielbar ist („▶ Anschlag“ und „▶ Arpeggio“ im Einstieg „Akkord“ und im Lied; im
  Einstieg „Akkord“ in „Einfach“ heißt das Arpeggio „▶ Ton für Ton“; „▶ Folge
  abspielen“ im Lied, „▶ Skala“ in „Griffbrett lernen“), daneben „Wiederholen“ (und im Lied
  „Vorzähler“), der Tempo-Regler mit „Tap“, das Metronom mit Taktart und Schlaganzeige (seit Umbau
  Stufe 4), der Klang „Akustik | E-Gitarre | Klavier“ und „Ton an“. Details unter „Töne abspielen“.
- Ein Wechsel des Einstiegs hält Skala, Arpeggio und Anschlag an; eine laufende **Akkordfolge spielt
  weiter** (Block „Folge läuft beim Wechsel des Einstiegs weiter“, 27.12.2026), damit man z. B. in
  „Griffbrett lernen“ die Skala einblenden und dazu spielen kann. Gespeicherte Daten von vorher
  (Bewertungen ★/✕, gespeicherte Folgen, Einstellungen, Tempo, Klang) bleiben erhalten; der
  frühere Reiter wird in den passenden Einstieg übersetzt.

### Einstieg „Akkord“ (früher Reiter „Akkorde“)

Eingabe auf vier Arten: **Baukasten**, **Akkordname**, **Töne eingeben**, **Griff eingeben**.

**Ansichtsstufen** (Umbau Stufe 2, Anforderungen B-01 bis B-06 und B-11, Entscheidung in
`docs/anforderungen.md`, Abschnitt 6):

| Ansicht | zeigt |
|---|---|
| Einfach | Akkordname eintippen, Liste „Gängige Akkorde“, Griffstil, senkrechtes Griffbild mit „Finger \| Ton“, leichte Form, andere Fingersätze, Anhören („▶ Anschlag“, „▶ Ton für Ton“), „Weitere Griffe“ |
| Mehr | dazu Griffbrett mit Legende, Deutungen, Griffliste mit Lage-Filter, ◀ ▶, ★/✕, Überlagerung, „Akkord erklärt“ |
| Alles | dazu Eingabearten Baukasten, Töne eingeben, Griff eingeben, Basston-Filter, „Akkordlehre“, „Regeln“ |

In „Einfach“ und „Mehr“ gilt immer der Akkordname; die in „Alles“ gewählte Eingabeart bleibt
gespeichert und gilt dort wieder.

- **Gängige Akkorde** (unter dem Namensfeld, große Knöpfe): die Akkorde mit ★ aus
  `docs/griffe-gaengig.md`, in der Reihenfolge der Datei, Schreibweise nach „Deutsch“ (H7 bzw. B7).
  Ein Tipp setzt den Namen.
- **Griffstil „Lagerfeuer | Standard“** (gespeichert, Start „Lagerfeuer“): Bei „Lagerfeuer“ wählt
  ein neuer Akkord, der in `docs/griffe-gaengig.md` steht, dessen Griff (auch in der Griffliste von
  „Mehr“, die Lage springt mit); steht er nicht darin (oder ist die Stimmung nicht Standard), der
  erste Griff wie bei „Standard“, mit Hinweis. „Standard“ wählt wie bisher den ersten berechneten
  Griff. Ein Wechsel des Griffstils wählt neu wie bei einem neuen Akkord. Die Griffliste in „Mehr“
  zeigt in beiden Griffstilen alle berechneten Griffe.
- **Senkrechtes Griffbild** wie im Liederbuch: Saiten senkrecht, tiefe E-Saite links, Sattel oben,
  4–5 Bünde; reicht der Griff über den 5. Bund hinaus, beginnt das Bild beim tiefsten gegriffenen
  Bund mit der Bundangabe („4.“) rechts daneben. Über den Saiten × (nicht anschlagen) und ○ (leer).
  Gezeigt wird der gewählte Griff. Saitennamen unten. Punkte antippen spielt den Ton.
- **„Im Griffbild zeigen: Finger | Ton“** (gespeichert):
  - **Finger:** Fingerzahl im Punkt, Barré (derselbe Finger im selben Bund auf mehreren Saiten) als
    Balken mit der Zahl; Legende 1 Zeigefinger … 4 kleiner Finger, ○ leer anschlagen, × nicht
    anschlagen. Den Fingersatz gibt es nur für den Griff aus der Tabelle; sonst Punkte ohne Zahl und
    der Hinweis „Fingersatz nur für gängige Griffe“.
  - **Ton:** Punkt nach der Rolle des Tons gefärbt und mit dem Intervall beschriftet: 1 Grundton
    orange, 3 Terz blau, 5 Quinte grün, 7 Septime violett, übrige (2, 4, 6, 9, 11, 13) dunkelgrau;
    Leersaiten als Ring in der Farbe mit Zahl. Die Farben sind deutlich verschieden hell (relative
    Helligkeit 0,52 / 0,13 / 0,32 / 0,07 / 0,04) und stehen als `--r1` … `--rx` im CSS; sie gelten
    künftig überall für Akkordtöne. Legende nur mit den vorkommenden Rollen.
- **Weitere Griffbilder** rechts neben der vollen Form, in dieser Reihenfolge (Andreas, 15.12.2026):
  „Volle Form“, je ein „Anderer Fingersatz“ (derselbe Griff mit den Fingern aus dem Hinweis
  „Andere Fingersätze: …“, darunter die Erläuterung aus der Klammer, z. B. bei G „praktisch, wenn
  danach C kommt“), „Leichte Form von C“ (nie „C/E“). Unter der vollen und der leichten Form die
  Zeile aus dem Hinweis („volle Form: …; leichte Form: …“). „Finger | Ton“ gilt für alle Bilder; bei
  „Ton“ zeigen volle Form und andere Fingersätze dasselbe. Die Reihe bricht bei wenig Platz um. Nur
  die volle Form leuchtet beim Abspielen mit; die Punkte aller Bilder lassen sich antippen.
- **Weitere Griffe** (nur „Einfach“): ◀ „Griff 2 von 7“ ▶ blättert durch die Griffe des Griffstils
  (bei „Lagerfeuer“ mit Tabellengriff nur dieser, daher ausgeblendet; sonst die sichtbaren Griffe
  der Griffliste, ★ zuerst, über alle Lagen; die Lage springt mit). Am Laptop auch ← →.
- **Mitleuchten** im senkrechten Griffbild wie auf dem Griffbrett.

- **Skala über dem Akkord (Überlagerung):** Schalter „Skala aus ‚Griffbrett lernen‘ einblenden“ neben
  der Eingabe, wirkt in allen vier Eingabearten und mit gewähltem Griff (gespeichert).
  - Die Skala aus „Griffbrett lernen“ (Grundton, Skala, Blue Note wie dort) erscheint als Ringe (die
    Blue Note gestrichelt in Blau, mit Legende „Blue Note – Spannungston, kurz anspielen oder ziehen“),
    nur in der gewählten **Box bzw. Position** („ganze Skala“ = ganzer Hals) und nur, wo kein Akkordton
    steht. Mit gewähltem Griff: Griff kräftig, übrige Akkordtöne blass, Skala als Ringe.
  - Bei aktiver Überlagerung stehen die Box- bzw. Positionsknöpfe auch hier, mit der Überschrift
    „Skala A-Moll-Pentatonik (aus ‚Griffbrett lernen‘) · Box“ bzw. „… · Position“; derselbe Zustand
    wie in „Griffbrett lernen“. Die Überlagerung gibt es nur hier, nicht im Einstieg „Lied / Akkordfolge“.
  - **Kopplung in eine Richtung:** Ein Tipp auf eine Box wählt den Griff des Akkords, der in dieser
    Box liegt (alle gegriffenen Bünde im Bundbereich der Box, Leersaiten zählen nicht), und die
    Lage springt mit. Bei Pentatonik und Blues zuerst die CAGED-Form der Box (A-Moll-Pentatonik
    Box 1 → Am „5. Bund · E-Form“), sonst der erste passende sichtbare Griff der Liste (★ zuerst).
    Danach eine andere Lage oder einen anderen Griff wählen ändert die Box nicht („Griff hier, Skala
    dort“). Liegt kein Griff in der Box, oder bei „ganze Skala“, bleiben Griff und Lage. Eine Box in
    „Griffbrett lernen“ koppelt nicht (die Kopplung zieht laut `docs/anforderungen.md` in Stufe 5 dorthin um).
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
  **Lage-Knopf:** Nach einem Tipp auf einen Lage-Knopf ist immer ein Griff gewählt, sofern es im
  gewählten Bereich einen gibt: Liegt der bisherige Griff nicht mehr darin oder war „alle
  Akkordtöne“ aktiv, ist es der erste Griff der Liste (wie bei einem neuen Akkord, w). Befund
  aus dem Test der Akkordfolge 15.12.2026: vorher zeigte z. B. „offen–4.“ alle Akkordtöne.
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
  bleibt sichtbar, der Zustand wird gespeichert). Im Einstieg „Akkord“ ist höchstens ein Bereich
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
    Tipp öffnet „Griffbrett lernen“ mit Skala und Grundton (z. B. E7♯9 → E-Moll-Pentatonik); eine
    Skala, die es in der App nicht gibt, bleibt Text. Zum gewählten Griff (bzw. bei „Griff eingeben“
    zum eingegebenen): Basston, CAGED-Form, fehlende Töne, Dopplungen, Leersaiten, Barré, Daumen.
  - **Akkordlehre:** die Kurztexte aus `docs/akkordtypen.md`; angezeigt wird nur, was zum Akkord
    passt (Bedingung in der Klammer der Überschrift, z. B. „Symmetrische Akkorde (°7, +)“), darunter
    der Knopf „alle Abschnitte zeigen“. Abschnitte mit „(Grundlage)“ erscheinen nur dort.
  - **Regeln:** die Texte zu Namensfindung und Griffen; in „Griffbrett lernen“ entsprechend **Positionen**
    (Schrift wie im übrigen Erklärtext), dort nur der Text zur gewählten Skala: bei Pentatonik und
    Blues die 5 Boxen, bei 7-Ton-Skalen die 7 Positionen.
  Zuordnung Akkord → Eintrag über die Intervalle, nicht über die Schreibweise: Varianten treffen
  denselben Eintrag (C9 ohne Quinte, C9/E, C/D, Cø = Cm7♭5, C9sus4 = C11 ohne Terz). Akkorde ohne
  Eintrag (z. B. C7(♭9,♯11), Cadd11) zeigen nur die berechneten Angaben und den Hinweis aus der Datei.
  `R` in den Texten wird durch den Grundton ersetzt. Ungewohnte Tonnamen (Doppelvorzeichen, Ces, Fes,
  Eis, His) stehen in der Tonliste und in „Akkord erklärt“ mit dem klingenden Ton, z. B. bei E7♯9
  „Fisis (klingend G)“; auf dem Griffbrett nur der Name (zu wenig Platz im Kreis).

### Einstieg „Lied / Akkordfolge“

Eine Akkordfolge eingeben oder aus Vorlagen wählen, Akkord für Akkord durchschalten oder im Tempo
abspielen. Erste Stufe der Idee „Backing Tracks“ (`IDEEN.md`); bis zum Umbau Stufe 1 ein
aufklappbarer Bereich im Reiter „Akkorde“.

- **Eingabe als Text,** z. B. `Am | F | C G | E7`: `|` trennt Takte, mehrere Akkorde in
  einem Takt teilen ihn gleichmäßig (hier C und G je zwei Schläge). Rhythmus und Taktart (Umbau
  Stufe 4) siehe unten „Taktart, Punkte, Taktwechsel“. Die Namen gelten wie bei
  „Akkordname“ (auch „Deutsch“: H, B, Fis …). Die Folge steht immer in der Schreibweise des
  Schalters „Deutsch“: Beim Umschalten wird sie umgeschrieben (`H7 | Fis7` ↔ `B7 | F♯7`,
  `B` ↔ `B♭`), samt einem von einer Vorlage gesetzten Namen („… in H“ ↔ „… in B“). Unbekannte Namen stehen unter dem Feld („Nicht
  erkannt: Xm“) und sind in der Reihe durchgestrichen. Darunter die Folge als Reihe antippbarer
  Akkorde, nach Takten gruppiert.
  - **Vereinheitlichen** (Block „Eingabe der Folge“, 17.12.2026): Bei Enter bzw. beim Verlassen des
    Felds schreibt die App jeden erkannten Akkord einheitlich zurück: Grund- und Basston wie in der
    App geschrieben (`am` → `Am`, `FIS7` → `Fis7` bzw. `F♯7` ohne „Deutsch“, `cmaj7` → `Cmaj7`,
    `G/h` → `G/H`), der Akkordtyp bleibt, wie er getippt ist; Takte, Punkte, Vermerke und Unlesbares
    bleiben. Darunter steht „korrigiert: am → Am, …“ mit Knopf **„rückgängig“** (bis zum nächsten
    Tippen). Akkordreihe und Griffbilder zeigen schon vor dem Bestätigen die einheitlichen Namen,
    `c` und `C` sind also ein Akkord. Ändert sich dabei die Bedeutung des ersten Akkords nicht, bleibt
    eine von Hand korrigierte Tonart.
  - **Tonartname statt Akkord** (Befund 2 PR #17, 22.12.2026): `f#-moll`, `a-Moll`, `C-Dur`, `cmoll`
    (jede Groß- und Kleinschreibung, mit oder ohne Bindestrich) werden beim Bestätigen zum Akkord
    (`F♯m` bzw. `Fism`, `Am`, `C`, `Cm`), mit Erklärung in der Korrektur: „korrigiert: f#-moll → F♯m
    (Tonartname; als Akkord schreibt man m)“, bei Dur „… schreibt man nur den Grundton“. Gilt in
    beiden Feldern („Akkorde“ und „Akkordname“), Regel in `tonartAlsAkkord`.
  - **Einzelner Kleinbuchstabe** ohne Zusatz (`c`, `a`, `fis`, auch `es`, `b`): mehrdeutig, weil alte
    Liederbücher Moll klein schreiben. Beim Bestätigen fragt die App einmal je Folge: „„a“ klein
    geschrieben: [A-Dur] [a-Moll (alte Liederbuch-Schreibweise)]“. Die Wahl gilt für alle einzelnen
    Kleinbuchstaben der Folge (auch später getippte) und wird mit ihr gespeichert (`klein`); bis zur
    Antwort gilt Dur, und die Buchstaben bleiben klein im Feld. Eine Vorlage, eine geladene Folge
    oder ein geleertes Feld beginnen ohne Wahl. „rückgängig“ nimmt auch die Wahl zurück. Bei
    „Kapo 2: …“ gilt die Wahl der Folge, ohne Wahl Dur (keine Rückfrage).
  - **Hilfe:** Im leeren Feld steht `z. B. C | Am | F G`; der lange Hinweis daneben ist entfallen.
    Der Knopf **„?“** am Feld klappt darunter eine Hilfe auf (Beispiele für Takte, Punkte, Vermerke,
    „Kapo 2:“, deutsche Namen, Bass, Kleinbuchstaben; Link zum Artikel „Taktarten“ im Einstieg
    „Nachschlagen“). Dasselbe „?“ hat das Feld „Akkordname“ im Einstieg „Akkord“ (Schreibweisen der
    Akkordtypen und Kleinschreibung; ersetzt den früheren Hinweis in „Mehr“).
  - **Feld „Akkordname“** (Befund 2, 17.12.2026): dieselben Regeln wie die Folge, aus derselben Stelle
    im Code. Bei Enter bzw. Verlassen `am` → `Am` mit „korrigiert: am → Am“ und „rückgängig“; bei einem
    einzelnen Kleinbuchstaben (`a`) dieselbe Rückfrage, die Wahl gilt nur für diesen Namen und wird
    nicht gespeichert (bis zur Antwort Dur). Ein anderer Name (z. B. ein gängiger Akkord angetippt)
    blendet Korrektur und Rückfrage aus. **Folge im Feld** (Befund 1 PR #17, 22.12.2026): Steht dort
    ein `|` oder stehen mehrere lesbare Namen mit Leerzeichen (`Am | Dm`, `Am Dm`), meldet die App statt
    des Fehlers zum Zusatz „Hier steht ein einzelner Akkord. Eine Folge mit „|“ gehört in den Einstieg
    „Lied / Akkordfolge“.“ mit Knopf **„In „Lied“ übernehmen“**: Er setzt den Text als Folge in den
    Einstieg „Lied / Akkordfolge“ (ersetzt die Folge im Feld; gespeicherte bleiben) und bestätigt ihn
    wie mit Enter (vereinheitlicht, Tonart aus dem ersten Akkord). Erkennung in `istFolgeText`.
  - **Beim Tippen** (Befund 3 PR #17, 22.12.2026), beide Felder: Die App wertet beim Tippen nach
    denselben Regeln aus wie beim Bestätigen (`lesbarerAkkord`: lesbar nach `einheitlicherName`), auch
    die Tonart aus dem ersten Akkord. `fis-moll` zeigt also schon vor Enter den Akkord Fism (Reihe,
    Griffbild, Tonart fis-Moll); die sichtbare Korrektur „korrigiert … rückgängig“ kommt erst beim
    Bestätigen. Gültiges übernimmt die App sofort; **Fehlermeldungen** („Nicht erkannt“, „Zusatz …
    verstehe ich nicht“, Meldungen zu Takten, der Hinweis „Folge im Feld“, in der Reihe das
    Durchstreichen) erscheinen erst nach Enter, beim Verlassen des Felds oder nach einer Tipppause
    von einer Sekunde (`TIPPPAUSE_MS`, Baustein `tipppause`); tippt man weiter, verschwinden sie bis
    zur nächsten Pause. Grund: Einsteiger halten ein „verstehe ich nicht“ mitten im Tippen für ihren
    eigenen Fehler. Das Feld „Töne“ (Eingabeart „Text“) ist davon nicht betroffen.
- **Tonart** (Auswahlfeld mit Tongeschlecht, „C-Dur“, „a-Moll“, Schreibweise nach „Deutsch“;
  daneben „−“ / „+“ für einen Halbton tiefer/höher; Transponieren, aus Stufe 3 vorgezogen):
  - **Woher:** Beim Eintippen gilt die Tonart des **ersten Akkords**: Akkordtyp mit kleiner Terz
    (m, m7, m7♭5, °) ergibt Moll auf seinem Grundton, sonst Dur (`Am | F | C G | E7` → a-Moll,
    `Fmaj7 | G` → F-Dur, `Csus4` → C-Dur). Ist der erste Akkord nicht lesbar, bleibt die bisherige.
    Vorlagen bringen ihre Tonart mit (Grundton der eingestellten Tonart; Moll-Kadenz bei „C-Dur“ →
    C-Moll). Gespeicherte Folgen von vorher bekommen sie beim Laden aus dem ersten Akkord.
  - **Liste:** mit Akkorden nur die 12 Tonarten im Tongeschlecht der Folge; ohne Akkorde alle 24
    (Dur zuerst), eine Wahl setzt dann nur die Tonart für die nächste Vorlage.
  - **Verschieben:** Ein Wechsel in der Liste oder „− / +“ verschiebt die ganze Folge sofort, auch
    eine selbst eingetippte. Akkordtypen und Bass bleiben (`C | C/E | Am7` in D: `D | D/Fis | Hm7`),
    Unlesbares bleibt stehen. Schreibweise: Jeder Ton behält seine Stufe in der Tonart (Fis in
    A-Dur wird Gis in H-Dur, `Pop in Es`: Es B Cm As; Moll-Kadenz in a-Moll, + → `Bm Esm F7 Bm`);
    ergäbe das ein Doppelvorzeichen, gilt die übliche Schreibweise des Tons. Ein von einer Vorlage
    gesetzter Name geht mit („Pop in D“). Während des Abspielens hält ein Wechsel an.
  - **„Tonart stimmt nicht?“** (ab „Mehr“, Umbau Stufe 3): für Lieder, die nicht auf dem
    Grundakkord beginnen. Der Knopf öffnet eine Auswahl aller 24 Tonarten; die Wahl ändert nur die
    Tonart (Beschriftung, Stufen, Zieltöne, Schreibweise beim Verschieben), nicht die Akkorde. Sie
    wird mit der Folge gespeichert und bleibt beim Weitertippen; erst ein anderer erster Akkord
    bestimmt die Tonart neu. „− / +“ und die Liste verschieben danach von der korrigierten Tonart aus.
- **Kapo** (Umbau Stufe 3, Variante A, entschieden 15.12.2026): Eingegeben wird, **was klingt**.
  Auswahl „Kapo“ (kein, 1.–9. Bund) mit „− / +“, gespeichert mit der Folge. Mit Kapo zeigen
  Griffbilder, Griffliste und großer Name die **Griffe, die man greift** (klingender Akkord um die
  Kapo-Halbtöne tiefer), klein daneben der klingende Akkord: „G (klingt A)“. Schreibweise der Griffe
  nach der gegriffenen Tonart (Tonart − Kapo) wie beim Verschieben (Es-Dur mit Kapo 1 → D, G, A;
  vorläufig, Frage an den Chat). Die Akkordreihe bleibt klingend. Das Griffbrett zeichnet den Kapo
  als Balken im Bund; Griff, Akkordtöne und Zieltöne liegen darüber an ihrer wirklichen Stelle
  (Tonnamen klingend). Im senkrechten Griffbild steht der Kapo statt des Sattels als breiter Balken
  (doppelt so dick, über die äußeren Saiten hinaus), links daneben sein Bund (z. B. „2“), darüber
  blass ein Stück Griffbrett; die Bünde darunter sind die Bünde hinter dem Kapo. Abspielen und
  Antippen klingen in der klingenden Tonart; Mitleuchten auch im Griffbild.
  - **Kapo-Vorschlag:** Die App prüft Kapo 0 bis 7: Bei wie vielen Akkorden der Folge (je einmal) ist
    der Griff einer der **gängigen Akkorde** (★ in `docs/griffe-gaengig.md`, die Liste im Einstieg
    „Akkord“; Standardstimmung, Grundton im Bass)? Hat eine Lage mehr als die eingestellte, steht
    ein antippbarer Hinweis da, z. B. bei `A | E | Fism | D`: „Mit Kapo im 2. Bund greifst du nur
    gängige Griffe: G, D, Em, C“ (nicht alle: „… mehr gängige Griffe (3 von 4): …“). Bei Gleichstand
    die niedrigste Lage. Akkorde ohne gängigen Griff zählen in keiner Lage. Nur die ★-Akkorde, weil
    die übrigen Zeilen der Tabelle oft Barré-Griffe sind (Fism, Hm), die der Kapo ersparen soll
    (vorläufig, Frage an den Chat). Ein Tipp stellt den Kapo ein.
  - **„Kapo 2: C F G“** (auch „Capo“; Doppelpunkt nach der Zahl wahlweise, auch „Kapo: 2 …“ und
    „Kapo 2. Bund: …“) am Anfang der Eingabe: Die Akkorde dahinter sind **Griffe**
    (Liederbuch). Nach Enter bzw. beim Verlassen des Felds (eingefügt: sofort) stellt die App
    Kapo 2 ein, rechnet die Folge in klingende Akkorde um (Tonart aus dem ersten Griff, zwei
    Halbtöne höher), schreibt sie ins Feld und meldet „umgerechnet: Kapo 2, klingend D G A“. Bis
    dahin steht ein Hinweis unter dem Feld, die Folge bleibt. Ist die Kapo-Angabe nicht lesbar
    (z. B. „Kapo x“), meldet Enter, wie sie aussehen soll.
- **Taktart, Punkte, Taktwechsel** (Umbau Stufe 4):
  - **Feld „Taktart“** (in jeder Stufe, gespeichert mit der Folge, Standard 4/4; Vorlagen setzen
    4/4): die üblichen zur Auswahl (2/4, 3/4, 4/4, 5/4 (3+2), 6/8, 7/4, 7/8 (2+2+3), 9/8,
    9/8 (2+2+2+3), 12/8), „andere …“ öffnet ein Feld für freie Eingabe. Schreibweise
    „Zähler/Notenwert“, wahlweise mit Gruppierung der Betonungen in Klammern: Zähler 2–15,
    Notenwert 4 oder 8, z. B. `11/8 (3+3+3+2)`. Ohne Gruppierung (Antwort des Chats, 17.12.2026):
    4/4 als 2+2 (kräftig – leise – mittel – leise), 5/4 als 3+2, 7/4 als 4+3, übrige x/4 (2/4, 3/4,
    6/4 …) nur die 1 betont; 6/8, 9/8, 12/8 in Dreiergruppen; übrige x/8 in Zweiergruppen mit einer
    Dreiergruppe am Ende (5/8 = 2+3, 7/8 = 2+2+3). Eine angegebene Gruppierung hat immer Vorrang.
    Eine unlesbare Angabe meldet die richtige Form. **Beginnt die Folge mit einem Vermerk**
    (`[7/4] Am …`), zeigt das Feld dessen Taktart, sichtbar deaktiviert (grau, ohne Pfeil), und die
    Beschriftung lautet „Taktart · aus der Folge“ (Befunde A, E; die Zeile bleibt gleich hoch); sonst
    ist es bedienbar und gilt bis zum ersten Vermerk. **Tempo beim Wechsel** (Befund F): Wählt man
    hier oder beim Metronom eine Taktart, die anders zählt (Viertel, punktierte Viertel, Achtel),
    rechnet die App die Tempozahl so um, dass die Achtel gleich schnell bleiben (90 ♩ in 3/4 → 60 ♩.
    in 6/8; 90 ♩ in 4/4 → 180 ♪ in 7/8; zurück ebenso; ganzzahlig, 40–300). Taktwechsel per Vermerk
    rechnen nicht um.
  - **Was gezählt wird** (Tempo, Punkte): x/4 Viertel; x/8 aus lauter Dreiergruppen (6/8, 9/8,
    12/8) punktierte Viertel, also zwei Schläge je 6/8-Takt; übrige x/8 (5/8, 7/8,
    9/8 (2+2+2+3) …) Achtel.
  - **Punkt-Schreibweise:** Kommt in einem Takt ein Punkt vor, steht jedes Zeichen für einen
    gezählten Schlag: `| C . . G |` = C drei Schläge, G einer; `| C G . . |` = C einer, G drei; in
    6/8 `| Am . |` = ein ganzer Takt Am, `| C G |` je ein Schlag. Passt die Zahl der Zeichen nicht
    zur Taktart oder beginnt ein Takt mit einem Punkt, steht eine Meldung unter dem Feld
    („Takt 3: 3 Zeichen, 4/4 hat 4 Schläge – je Schlag ein Akkord oder „.““) und der Takt ist in
    der Reihe rot hinterlegt; die Folge wird nicht still korrigiert (gespielt wird der Takt dann
    gleichmäßig geteilt). In der Reihe zeigen kleine Punkte hinter dem Akkord die weiteren Schläge.
  - **Taktwechsel:** Ein Vermerk in eckigen Klammern ändert die Taktart ab dem Takt, vor dessen
    erstem Akkord er steht, bis zum nächsten Vermerk: `[3/4] Am | F | C | [4/4] G |`. Steht er mitten
    in einem Takt, gilt er ab dem folgenden. Ein Vermerk ohne lesbare Taktart wird gemeldet. Die
    Reihe zeigt die Taktart am Anfang (wenn nicht 4/4 oder wenn sie später wechselt) und an jedem
    Wechsel. „12 Takte“ zählt weiter Takte.
  - Verschieben, Kapo („Kapo 2: …“ eingeschlossen), Umschalten „Deutsch“ und Speichern ändern nur
    die Akkordnamen; Punkte, Vermerke, Taktstriche und Abstände bleiben, wie sie getippt sind.
- **Vorlagen** in der eingestellten Tonart: 12-Takt-Blues (I7 IV7 I7 I7 | IV7 IV7 I7 I7 |
  V7 IV7 I7 V7), Moll-Blues (Im7 IVm7 Im7 Im7 | IVm7 IVm7 Im7 Im7 | ♭VI7 V7 Im7 V7; auf A: Am7 Dm7
  … F7 E7 Am7 E7), Pop I–V–VIm–IV, Jazz IIm–V–I (IIm7 V7 Imaj7 Imaj7), Moll-Kadenz Im–IVm–V7–Im
  und Flamenco/Andalusische Kadenz (Im ♭VII ♭VI V); Moll-Blues, Moll-Kadenz und Flamenco in Moll
  (auf A: Am Dm E7 Am bzw. Am G F E; eine Moll-Vorlage bei Tonart „C-Dur“ ergibt C-Moll). Schreibweise nach der Tonart (Pop auf A: A E Fism D). Eine Vorlage setzt auch
  den Namen, z. B. „12-Takt-Blues in A“. Die Knöpfe schreiben die Stufen mit „m“ für Moll wie das
  Nachschlagewerk (VIm statt VI).
- **Griffbilder** (Umbau Stufe 3, in jeder Stufe): unter der Akkordreihe je vorkommendem Akkord
  ein senkrechtes Griffbild (einmal, in der Reihenfolge des ersten Auftretens), darunter der Name
  (mit Kapo: Griff, klein „(klingt …)“). Griffstil „Lagerfeuer | Standard“ und „Finger | Ton“ wie im
  Einstieg „Akkord“ und gemeinsam mit ihm; Fingersatz aus der Tabelle, sonst Punkte ohne Zahlen und
  ein Hinweis („Nicht unter den gängigen Griffen: Cmaj9.“). Der aktuelle Akkord ist umrandet (auch
  beim Abspielen) und zeigt den gewählten Griff (wie Griffbrett und Abspielen); nur er leuchtet mit.
  Die übrigen zeigen den Griff, den das Lied für sie wählen würde (Lagerfeuer: Tabelle; sonst nah am
  Griff des Bilds davor). Antippen macht einen Akkord zum aktuellen (sein erstes Vorkommen; ist er
  schon aktuell, bleibt die Stelle). Bei wenig Platz brechen die Bilder um.
- **Zieltöne** (ab „Mehr“, Schalter über dem Griffbrett, gespeichert als `lZiel`): auf dem
  Griffbrett für den aktuellen Akkord, nur im Lage-Bereich des gezeigten Griffs (offen–4., 5.–8.,
  9.–11., ab 12.; mit Kapo entsprechend höher): Akkordtöne gefüllt in den Rollenfarben (1 orange,
  3 blau, 5 grün, 7 violett, übrige dunkelgrau, mit Zahl), die übrigen Töne der Skala als Ring.
  Legende „gefüllt: Akkordton, landet sicher · Ring: passt dazwischen“. **Die Skala wählt die App**
  (gilt für die ganze Folge): Dur-Tonart → Dur-Pentatonik, Moll → Moll-Pentatonik der Tonart;
  **Blues** → Moll-Pentatonik mit Blue Note (♭5) auf dem Grundton der Tonart; die Blue Note hat einen
  eigenen Ring, gestrichelt in Blau, beschriftet „♭5“ (bei „Tonnamen“ der Tonname, klingend, z. B. Es
  in A), Legende „Blue Note – Spannungston, kurz anspielen oder ziehen“. Blues: Dur-Tonart und
  ein Septakkord (große Terz, kleine Septime) auf der I. Stufe (A7 in A-Dur); Moll-Tonart mit Im7
  und IVm7 (Am7 und Dm7 in a-Moll; vorläufig, Frage an den Chat). Der Skalenname steht nur in
  „Alles“ („Zieltöne aus A-Moll-Pentatonik mit Blue Note“).
- **Ansichtsstufen im Lied** (`data-ab-lied`): **Einfach:** Eingabe, Vorlagen, Tonart mit „− / +“,
  Kapo mit Vorschlag, Griffbilder, Durchschalten, Abspielen, Speichern/Laden. **Mehr:** dazu großer
  Akkordname, Griffbrett, Zieltöne, „Tonart stimmt nicht?“. **Alles:** dazu ◀ ▶ der Griffe, ★/✕,
  Deutungen, Basston- und Lage-Filter, Griffliste, Skalenname bei den Zieltönen. Wechsel der Stufe
  verliert keinen Zustand.
- **Akkord der Folge:** Unter der Folge stehen (je nach Stufe) Akkordname, ◀ ▶, ★/✕, Basston- und
  Lage-Filter, Griffliste und Griffbrett des aktuellen Akkords, derselbe Code wie im Einstieg „Akkord“. Der
  Akkord der Folge ist **getrennt** vom Einstieg „Akkord“: Durchschalten überschreibt den dort
  nachgeschlagenen Akkord nicht. Bewertungen ★/✕, Basston-Auswahl und „weitere Griffe“ gelten für
  beide. Hat der Akkordname einen ungewohnten Grund- oder Basston (Ces, Fes, Eis, His,
  Doppelvorzeichen), steht der klingende Name klein daneben, z. B. beim Moll-Blues in Es-Moll
  „Ces7 (klingend H7)“; in der Akkordreihe der Folge nur `Ces7` (zu wenig Platz). Keine
  Eingabearten, keine Überlagerung, keine Erklär-Knöpfe. Solange kein Akkord gewählt
  ist, steht unter der Folge ein Hinweis statt des Griffbretts.
- **Durchschalten** mit ◀ ▶ oder Antippen: Der Akkord wird zum aktuellen Akkord der Folge und ist in
  der Reihe hervorgehoben. **Griffstil „Lagerfeuer“** (seit Umbau Stufe 3): Steht der Akkord in
  der Tabelle der gängigen Griffe, gilt deren Griff (wie im Einstieg „Akkord“). Sonst und bei
  „Standard“ **Griffwahl nah am vorigen Griff:** der Griff, dessen Lage der des
  vorigen Griffs am nächsten liegt (bei Gleichstand der vordere der Liste); der erste Akkord der
  Folge (und jeder ohne vorigen Griff) wie ein neuer Akkord (Lage „offen–4.“ bzw. der erste
  Bereich mit Griff, w). **Keine Box-Kopplung** (bis zum Umbau: mit Überlagerung und Box der Griff
  in der Box; im Test passte das nicht zum Durchschalten).
- **„▶ Folge abspielen“** (Fußleiste): von vorn, ein Anschlag je Akkord genau auf seinem Schlag,
  Takt für Takt in seiner Taktart im gemeinsamen Tempo (4/4 bei 100 ♩: ein Akkord je Takt alle
  2,4 s), mit den eingeschalteten Begleitspuren (siehe „Begleitspuren“). Akkord, Griffbrett und Hervorhebung wechseln mit
  (kurz vor dem Schlag). **Vorzähler** (Schalter in der Fußleiste, gespeichert, Standard an; Befund
  D): davor zwei Takte wie beim Einzählen einer Band, in der Taktart des ersten Takts, auch bei
  ausgeschaltetem Metronom: im ersten Takt nur die 1 und die Gruppenanfänge (4/4: 1 und 3; 6/8: 1 und
  4; 3/4: nur 1), im zweiten jeder Klick. Dazu steht groß über der Fußleiste eine Zahl wie beim
  Einzählen eines Schlagzeugers (Befund G): im ersten Takt die Gruppen, im zweiten die gezählten
  Schläge – 4/4 „1 – 2 – | 1 2 3 4“, 3/4 „1 – – | 1 2 3“, 6/8 „1 – 2 – | 1 2“ (dazwischen leise
  Achtel-Klicks), 7/8 (2+2+3) „1 – 2 – 3 – – | 1 2 3 4 5 6 7“; lesbar aus Spielabstand. **„Wiederholen“** (Fußleiste, neben dem Abspielknopf) beginnt am Ende
  von vorn (ohne Vorzähler). Nochmal tippen („■ Stopp“) hält an, ebenso Antippen, ◀ ▶, eine
  Änderung der Folge oder der Taktart, „Ton an“ aus, „▶ Anschlag“, „▶ Arpeggio“, „▶ Skala“. Das
  Tempo kann während des Abspielens geändert werden. Ist das Metronom an, klickt es im Takt der
  Folge mit und läuft nach dem Ende weiter. Unter der Folge steht nur noch die Zahl der Takte.
- **Folge läuft weiter** (Block „Folge läuft beim Wechsel des Einstiegs weiter“, 27.12.2026): Ein
  Wechsel in „Akkord“, „Griffbrett lernen“ oder „Nachschlagen“ hält die Folge nicht an; sie bleibt im
  Takt und klingt mit ihrem Akkord, Muster und Kapo, auch wenn die Anzeige einen anderen Akkord zeigt.
  Solange sie läuft, steht ihr Knopf „■ Stopp“ in jedem Einstieg in der Fußleiste, daneben der Akkord,
  der gerade klingt, und der nächste mit anderem Namen (z. B. „A7 → D7“; am Ende ohne „Wiederholen“ nur
  der letzte). Tempo, gerade/Shuffle, Klang und Metronom wirken sofort. Auf dem Griffbrett angetippte
  Töne klingen dazu. „▶ Skala“, „▶ Arpeggio“ und „▶ Anschlag“ halten sie an (eine Wiedergabe
  zugleich). Zurück im Lied steht die Anzeige auf dem Akkord, der gerade klingt, mit dem Griff, den die
  Folge draußen gewählt hat. Im Hintergrund (App verlassen, iPad gesperrt) läuft sie nicht weiter.
- **Begleitspuren** (Backing Tracks, Teilstufe BT-3b, Auftrag Chat 02.01.2027, in jeder Ansichtsstufe): Unter „Stil“
  die Zeile **„Begleitung“** mit je einem Knopf für **Akustik, E-Gitarre, Klavier, Streicher** (an/aus, mehrere
  zugleich möglich), daneben **„Spur bearbeiten“**: Die Liste bestimmt, wessen Muster darunter steht; eine gerade
  eingeschaltete Spur wird gleich bearbeitet, ausgeschaltete tragen „(aus)“. Voreinstellung wie früher: nur die
  Akustik. **Gitarren:** je Spur eigenes Schlagmuster bzw. eigene Begleitfigur (die beiden nächsten Punkte).
  **Klavier:** Begleitarten statt Schlagmuster (`KLAVIERARTEN`, nach Gehör dort ändern): „Gehalten“ (je Akkord ein
  Anschlag), „Viertel“, „Achtel“ (rechte Hand Akkorde, linke Hand Grundton auf 1 und 3), „Arpeggio“ (Töne auf und ab,
  sie klingen bis zum Wechsel weiter), „Boogie“ (linke Hand `1 3 5 6 ♭7 6 5 3` in Achteln, rechte Hand kurz auf 2 und
  4). Raster mit zwei Zeilen, R rechte und L linke Hand. Die rechte Hand spielt in enger Lage ab G3 und wählt die
  Umkehrung mit den kleinsten Wegen zum vorigen Akkord (`engeLage`), die linke ab C2; Stufen wie beim Bass. Eigene
  Klaviermuster sind vorgesehen (Wunsch Andreas): Schreibweise `R x - … | L 1 - …` mit `klavierLesen`, die Spur
  speichert `{ id, text, taktart }`; es fehlt nur das Eingabefeld. **Streicher:** Fläche ohne Einstellungen,
  Grundton C3 … H3 und enge Lage ab A3, gehalten bis zum Akkordwechsel; gemeinsame Töne klingen durch, die übrigen
  blenden ineinander (rund 0,3 s); am Ende der Folge blenden sie aus. **Fußleiste** als Schnellschalter: Im Lied
  spielt nach einem Tipp auf „Akustik“, „E-Gitarre“ oder „Klavier“ nur diese Begleitspur (Bass und Schlagzeug
  bleiben); hat sie noch kein Muster, übernimmt sie das der bisherigen Gitarre, das Klavier die passende
  Begleitart. Im Lied sind alle Instrumente hervorgehoben, die spielen. In den anderen Einstiegen wählt der Tipp den
  Klang für Griffbrett und Akkord; das Lied folgt nur, wenn es bisher genau mit diesem einen Instrument spielte.
  Auf dem Griffbrett leuchten die Gitarren mit, das Klavier nur, wenn keine Gitarre spielt. **Code:** Liste
  `BEGLEITSPUREN` (`id`, `art`, `klang`; weitere Spuren derselben Art sind weitere Einträge, die Oberfläche zeigt
  heute eine feste Auswahl), Zustand in `Akkordfolge` (`spuren`), Spielen über `spurSchlag` und `spurAnschlag`.
- **Schlagmuster** (Umbau Stufe 5b, Anforderung B-10, in jeder Ansichtsstufe): unter der Folge die
  Vorlagen „Ein Anschlag“ (ohne Muster: ein Anschlag je Akkord auf seinem Schlag, wie bisher;
  Standard), „Viertel“, „Pop“ (`D DU UDU`), „Rock“ (Achtel, Backbeat auf 2 und 4), „Reggae“ (Skank:
  gedämpft auf jedem „und“), „Funk“ (Sechzehntel mit gedämpften Anschlägen), „Walzer“ (3/4: auf 1 die
  tiefen, auf 2 und 3 die hohen Saiten) und „Shuffle“ (Achtel, schaltet „Shuffle“ ein); die Muster
  folgen den Tabellen in Artikel 9 „Rhythmus und Groove“, Abschnitt 5. Darunter das **Raster** wie im
  Artikel: je Feld ↓, ↑, x oder – (Luftschlag), darüber `>` (betont) bzw. „tief“/„hoch“, darunter die
  Zählzeit (1 + 2 + …, bei Sechzehnteln 1 e + a); je Klick eine Gruppe, beim Abspielen leuchtet das
  klingende Feld. Mit Legende. Ab „Mehr“ **eigene Eingabe** als Text (Enter, Verlassen des Felds oder
  „Übernehmen“; Hilfe „?“ mit Beispielen und Link auf Artikel 9): je Zeichen ein Feld – `D` bzw. `↓`
  Abschlag, `U` bzw. `↑` Aufschlag, `x` gedämpft, Leerzeichen bzw. `-` Luftschlag, dahinter `>`
  (betont), `t` bzw. `h` (nur tiefe bzw. hohe Saiten); `|` gliedert nur. So wenige Felder je Klick wie
  möglich (Viertel, Achtel, Sechzehntel; bei x/8 Achtel oder Sechzehntel), fehlende Felder am Ende
  sind Luftschläge; zu viele Felder oder unbekannte Zeichen melden sich, das bisherige Muster bleibt.
  Ein Muster gilt für die Taktart, für die es geschrieben ist (Vorlagen 4/4, Walzer 3/4); in einem
  Takt anderer Länge beginnt es in jedem Takt von vorn (mit Hinweis). **Klang:** Abschlag von den
  tiefen zu den hohen Saiten, Aufschlag umgekehrt und nur die oberen vier, leicht versetzt (Gitarre
  14 ms, E-Gitarre 12 ms, höchstens so viel, dass der Anschlag ins Feld passt);
  betont lauter, Aufschlag leiser; `x` kurz (50 ms) und leise mit einem kurzen Geräusch („tschk“),
  dazu verstummt alles Klingende dieser Gitarre (die Greifhand dämpft); ein neuer Anschlag dämpft den alten nur auf
  denselben Saiten (Walzer: der Bass klingt über 2 und 3 weiter). Pendelregel: `x` auf einem „und“
  ist ein Aufschlag. Der Akkord wechselt auf seinem Schlag; liegt dort ein Luftschlag, klingt der
  alte weiter. Eine Änderung des Musters wirkt beim Abspielen ab dem nächsten Takt.
- **Begleitfigur** (Block „Begleitfigur Boogie“, in jeder Ansichtsstufe): neben den Schlagmustern die
  Vorlagen „Boogie 5–6“ (`5 5 6 6 5 5 6 6`) und „Boogie 5–6–♭7–6“ (`5 5 6 6 ♭7 ♭7 6 6`), die klassische
  Blues- und Rock'n'Roll-Begleitung nach Artikel „Der Blues“, Abschnitt 6. Je Feld eine **Stufe über dem
  Grundton** des aktuellen Akkords, gespielt als Zweiklang Grundton + Stufe; die Figur wandert bei jedem
  Akkordwechsel mit. Raster, Zählzeiten, Achtel/Sechzehntel und „gerade | Shuffle“ wie bei den
  Schlagmustern (die Vorlagen schalten Shuffle nicht um: Chuck Berry spielte oft gerade Achtel). Eigene
  Figuren im selben Feld wie die Schlagmuster: Eine Ziffer im Text macht eine Figur daraus; Felder durch
  Leerzeichen bzw. `|` getrennt, Stufen `♭3 3 4 ♭5 5 ♯5 6 ♭7 7` (`b` und `#` gehen auch), `-` Pause, `x`
  gedämpft (mit der Stufe davor, kurz), `>` dahinter betont. **Lage:** Grundton als leere Saite, wo
  möglich (A, D, E in Standardstimmung, die tiefste passende Saite), sonst gegriffen auf der E- bzw.
  A-Saite im niedrigeren Bund (G: E-Saite 3, A-Saite 5 – 7 – 8; C: A-Saite 3, D-Saite 5 – 7 – 8); die
  Stufen liegen auf der Saite darüber. Moll-Akkorde gleich. Mit Kapo gilt die Lage ab dem Kapo, die
  Figur klingt wie die Griffe. **Anzeige:** Die Töne der Figur stehen im Griffbild des aktuellen
  Akkords und auf dem Griffbrett als gestrichelter Ring mit der Stufe (wo der Griff schon einen Ton
  hat, bleibt dessen Punkt) und leuchten beim Abspielen mit; darunter ein Hinweis mit Link auf den
  Artikel. Sie gehört zu einer Gitarrenspur (das Klavier hat eigene Begleitarten). Gespeichert wie ein Schlagmuster (`muster.id`
  `boogie56`, `boogie5676` oder `eigen`).
- **Bass** (Backing Tracks, Teilstufe BT-1, in jeder Ansichtsstufe; Änderung 1: **Töne × Rhythmus**): unter
  dem Schlagmuster die Zeile „Bass“ mit zwei Auswahllisten, immer sichtbar (Befund 1 zu PR #26: kein
  Klappknopf; bei „Ohne“ ist „Rhythmus“ ausgegraut und das Raster weg): **Töne** „Ohne“ (Standard), „Grundton“ (`1`),
  „Wechselbass“ (`1 5u`), „Boogie A“ (`1 3 5 6 8 6 5 3`), „Boogie B“ (`1 3 5 6 ♭7 6 5 3`), dazu unter der
  Überschrift **„Feste Figuren“** Töne und Rhythmus zusammen in der vollen Schreibweise („Rhythmus“ zeigt
  „aus der Figur“, ausgegraut): „Grundton, Quinte auf 4“ (`1 - - 1 1 - 5u -`; Befund 4 zu PR #26, ersetzt
  „Quinte zuerst“: reihum verteilt war sie nur der umgedrehte Wechselbass; weitere feste Figuren nach Gehör
  in diese Gruppe); **Rhythmus** „Ganze“ (`x - - - - - - -`), „Halbe“ (`x - - - x - - -`), „Viertel“
  (`x - x - x - x -`), „Achtel“ (`x x x x x x x x`), „1, 2+ und 3“ (`x - - x x - - -`; Befund 3). Vorlagen, die es nicht
  mehr gibt, werden beim Laden eigene Eingabe mit ihrem Text (der Bass klingt weiter gleich). Die Töne kommen der
  Reihe nach auf die Anschläge des Rhythmus und beginnen bei jedem **Akkordwechsel** von vorn; bleibt der
  Akkord über die Taktgrenze, läuft die Tonfolge weiter (Boogie + Viertel dauert zwei Takte). Beispiele:
  Wechselbass + Halbe = Grundton auf 1, Quinte darunter auf 3; Wechselbass + Viertel = 1 – 5u – 1 – 5u;
  Boogie + Achtel = die Figur aus BT-1. Letzter Eintrag beider Listen „Eigene …“: ein Feld wie beim
  Schlagmuster (Enter, Verlassen des Felds oder „Übernehmen“, alle gleich: bei einem Fehler bleibt die Eingabe
  mit der Meldung stehen; Befund 5), dazu „Name“, „Speichern“ (gleicher Name:
  Rückfrage vor dem Überschreiben), „Umbenennen“, „Löschen“; Gespeichertes steht in der jeweiligen Liste
  unter „Gespeichert“ und wird durch Wählen geladen. Im Feld stehen nur Töne bzw. nur ein Rhythmus (`x`
  Anschlag, `-` Pause, `>` betont, je Zeichen eine Achtel, mehr Felder Sechzehntel, ohne Leerzeichen geht
  auch) oder die **volle Schreibweise** mit Stufen im Raster (`1 - - - 5u 5u - 1`, dort `x` gedämpft): Sie
  gilt als Töne und Rhythmus zugleich, die Liste „Rhythmus“ zeigt dann „aus der Figur“. Hilfe „?“ neben den
  Listen. Der Bass spielt der **E-Bass** (eigener Klangsatz, kein Knopf in der Fußleiste) als Einzeltöne
  zusätzlich zu Schlagmuster bzw. Begleitfigur der Gitarre, im selben Raster, gerade und Shuffle, und läuft
  wie die Folge in jedem Einstieg weiter. **Stufen** (Entwurf Stile und Grooves, Chat 27.12.2026; Frage 2,
  Chat 28.12.2026): Ziffern ohne Vorzeichen **folgen dem Akkord**: `1` Grundton (bei Akkord/Bass wie C/E
  der Basston), `3` Terz (bei Am also C, bei A C♯; bei sus der 4. bzw. 2. Ton; ohne Terz und Vorhalt wie
  bei A5 der Grundton), `5` Quinte (bei vermindert ♭5, bei übermäßig ♯5), `7` Septime des Akkords (maj7:
  große, °7: verminderte, ohne Septime die kleine); `2`, `4`, `6`, `8` (Oktave) und jede Stufe mit `♭`/`♯`
  (auch `b`/`#`) sind fest; angehängtes `u` eine Oktave tiefer (`5u`). **Lage:** so tief wie möglich, aber
  kein Ton der Tonfolge unter E1 (leere E-Saite): A7 mit „Boogie A“ A1 C♯2 E2 F♯2 A2, E mit „Wechselbass“
  E2 und H1. Bei Kapo klingend wie die Gitarre; ein neuer Ton beendet den vorigen. Darunter ein eigenes
  Raster mit den Tönen der Reihe nach, beim Abspielen die gespielten. Passen die Zahl der Töne und die Zahl der
  Anschläge je Takt nicht zusammen, zeigt es so viele Takte, bis beide wieder gemeinsam am Anfang stehen (Befund 8
  zu PR #26: `1 3 5 3` mit „1, 2+ und 3“ 4 Takte; höchstens 4, sonst die ersten 4 und ein Hinweis), darunter
  „Die Töne laufen über 4 Takte; bei jedem Akkordwechsel beginnen sie von vorn.“; beim Abspielen ist der
  laufende Takt markiert, nach einem Akkordwechsel wieder der erste. Die Vorlagen sind Daten
  (`BASS_TOENE`, `BASS_RHYTHMEN`): nach dem Anhören dort ändern; Walking Bass ist vorgesehen (weitere
  Einträge). Ein Stil (BT-3a) setzt beide Listen zugleich. Gespeichert mit
  der Folge (`bass`), eigene Töne und Rhythmen im Arbeitsstand (`bassEigen`).
- **Schlagzeug** (Backing Tracks, Teilstufe BT-2, Auftrag Chat 29.12.2026; Grooves als Entwurf, nach Gehör
  nachbessern): Zeile „Schlagzeug“ unter „Bass“ mit der Liste **„Groove“**: „Ohne“ (erster Eintrag, Standard),
  die Vorlagen „Pop“, „Rock“, „Rock'n'Roll / Shuffle“ (schaltet „Shuffle“ ein), „Reggae (One Drop)“, „Funk
  (Sechzehntel)“, „Walzer (3/4)“, „Country (Two-Beat)“ (Snare leiser) und „Ballade“ (Hi-Hat leise), darunter
  „Gespeichert“ und „Eigene …“ (Feld, „Übernehmen“, Name, Speichern, Umbenennen, Löschen wie beim Bass; bei einem
  Fehler bleibt die Eingabe stehen und das Schlagzeug spielt wie vorher), Hilfe „?“. **Schreibweise:** je Spur
  ihr Kürzel und ihre Felder, `HH x x x x x x x x | SD - - x - - - x - | BD x - - - x - - -` (Kleinbuchstaben
  und ohne Leerzeichen geht auch); Spuren **HH** Hi-Hat, **SD** Snare, **RS** Rimclick (Rand der Snare), **BD**
  Bassdrum; Zeichen `x` Schlag, `>` bzw. `x>` betont, `g` leise (Ghostnote), `o` Hi-Hat offen (nur HH; der
  nächste Schlag auf die Hi-Hat schließt sie), `-` Pause; „|“ gliedert nur. Raster wie beim Schlagmuster (Achtel,
  mehr Felder Sechzehntel, 3/4 mit 6 Feldern); alle Spuren gleich lang. Meldungen bei fehlendem Kürzel,
  unbekanntem Zeichen, `o` außerhalb der Hi-Hat, `g>`, doppelter Spur, ungleich langen Spuren, keinem Schlag.
  **Raster:** je Schlag ein Block mit allen Spuren untereinander (oben Hi-Hat, unten Bassdrum, vorn die Kürzel,
  Zählzeiten unter der untersten); auf schmalen Bildschirmen bricht ein Block als Ganzes um, die Spuren bleiben
  übereinander. Beim Abspielen ist das laufende Feld in allen Spuren markiert. Steht der Groove in einer anderen
  Taktart als das Lied (Walzer im 4/4-Lied), sagt ein Satz das. **Gerade/Shuffle** folgt dem Schalter in der
  Fußleiste, **Vorzähler** bleibt das Metronom. **Lautstärke** (Entwurf, `SCHLAGZEUG_LAUT`; nach dem
  ersten Anhören angehoben): Bassdrum deutlich vor Snare/Rimclick vor Hi-Hat, betont ×1,4, leise ×0,35; `laut`
  einer Vorlage gilt nur für die Vorlage selbst, nicht für eine eigene Kopie. Keine Fills, kein Becken,
  keine Zufallsschwankungen. Die Vorlagen sind Daten (`GROOVES`). Gespeichert mit der Folge (`groove`), eigene
  Grooves im Arbeitsstand (`grooveEigen`); ein Stil (BT-3a) setzt ihn mit.
- **Stil** (Backing Tracks, Teilstufe BT-3a, Auftrag Chat 30.12.2026): Liste **„Stil“** oben im Bereich
  Begleitung (über „Schlagmuster“). Ein Stil setzt Schlagmuster bzw. Begleitfigur, Bass (Töne und Rhythmus) und
  Groove zugleich und stellt gerade/Shuffle; die Mischung ändert er nicht. Stile nach „Entwurf Stile und Grooves“
  (`STILE`): Pop (Pop, Bass `1 - 1 - 5u - 1 -`, Groove Pop), Rock (Rock, Grundton in Achteln, Rock), Rock'n'Roll
  (Begleitfigur Boogie 5–6, Boogie A in Achteln, Groove Rock'n'Roll, gerade), Blues-Shuffle (Boogie 5–6–♭7–6,
  Boogie B in Achteln, Groove Rock, Shuffle), Reggae (Reggae, `1 - - - 5u - 1 -`, One Drop), Funk (Funk,
  `1 - - 1 - - 8 -` zweimal in Sechzehnteln, Funk), Walzer (3/4) (Walzer, `1 - 5u - 5u -` im 3/4-Takt, Walzer),
  Country (neues Schlagmuster „Country“, Boom-Chick `Dt-Dh-Dt-Dh-`, Wechselbass in Halben, Two-Beat), Ballade
  (Viertel, `1 - - - 5 - - -`, Ballade). Die Bassfiguren der Stile stehen als feste Figuren in der Liste „Töne“
  (`BASS_TOENE`, Walzer mit `taktart: '3/4'`). Danach lässt sich jedes einzeln ändern: Die Liste zeigt den Stil,
  solange alles zu ihm passt, sonst „eigene Auswahl“ („– wählen –“, solange nichts gewählt ist); sie wird aus
  dem Zustand bestimmt und nicht gespeichert, auch gespeicherte Lieder zeigen so ihren Stil. Seit BT-3b gilt das
  Muster des Stils für beide Gitarren, dazu kommt die Begleitart des Klaviers (Pop, Walzer, Country Viertel; Rock, Funk
  Achtel; Rock'n'Roll, Blues-Shuffle Boogie; Reggae gehalten; Ballade Arpeggio). Was spielt, bleibt an (spielt
  nichts: die Akustik); die Streicher schaltet „Ballade“ ein, jeder andere Stil aus. Ob sie an sind, zählt für
  den angezeigten Stil nicht.
- **Mischpult** (BT-3a, Auftrag Chat 30.12.2026; Vorbild übliche Mischpulte: iReal Pro, Band-in-a-Box, Moises,
  Guitar Pro 8): Knopf **„Mischpult“** in der Fußleiste öffnet eine Tafel über der Fußleiste (höchstens die
  halbe Bildschirmhöhe, sonst rollen). Je Spur eine Zeile: Name · **M** (stumm) · **S** (solo) · Regler
  **Lautstärke** · Regler **Hall**; Spuren „Akustik“, „E-Gitarre“, „Klavier“, „Streicher“ (BT-3b; bei
  einer eigenen Aufnahme mit ihrem Namen), „Bass“, „Schlagzeug“; Spuren, die im Lied nicht mitspielen, stehen blass. „Schlagzeug“ lässt sich aufklappen (▸/▾): darunter Bassdrum, Snare,
  Rimclick, Hi-Hat mit vollständigen Zeilen; die Regler der Zeile „Schlagzeug“ wirken auf alle vier, die
  Einzelzeilen zusätzlich. Unten die Zeile **„Hall“** (M, Lautstärke = wie viel Hall insgesamt zurückkommt,
  **Raum** Zimmer / Studio / Saal = 0,5 / 1,2 / 2,5 s) und der Regler **Nachhall** (0,3–4 s; ein Raum setzt ihn
  mit, ein anderer Wert zeigt „eigener Wert“). Darunter „Als Standard speichern“, „Zurücksetzen“ und klein
  „Grundeinstellung“. Das Metronom
  bleibt eigenständig (nicht im Mischpult). **Solo** wie üblich: nur die gesoloten Spuren sind zu hören, mehrere
  zugleich möglich; eine gesolote Trommel lässt das Schlagzeug offen und darin nur die gesoloten Trommeln.
  **M und S wirken sofort, aber nur, solange das Lied spielt** (Entscheidung Claude Code 30.12.2026: sonst blieben
  nach einem Solo z. B. Skala und Anschlag im Griffbrett stumm); die Lautstärke wirkt überall. **Regler** 0–100 %,
  Voreinstellung **75 %** = genau der Abgleich aus BT-2 (die Verhältnisse bleiben); 100 % = +6 dB, 50 % = −6 dB,
  25 % = −12 dB, darunter gerade bis 0 (aus). **Hall:** ein gemeinsamer Raum, Faltung mit einer selbst
  berechneten Impulsantwort (abklingendes, geglättetes Rauschen in zwei Kanälen, 10 ms Vorverzögerung; keine
  Aufnahme, keine fremde Lizenz); je Spur ein Abzweig hinter dem Regler (also mit M und S), Voreinstellung wenig
  Hall (Gitarren und Klavier 20 %, Streicher 30 %, Bass 5 %, Schlagzeug 15 %, Trommeln einzeln 0 %), Raum „Studio“. Vorverzögerung und
  Höhendämpfung sind vorgesehen, nicht gebaut. **Speichern:** Die Mischung gehört zum Lied (`mischung` in der
  Folge und im Arbeitsstand); „Als Standard speichern“ (`mischung-standard-v1`) gilt für neue Lieder und für
  Lieder ohne gespeicherte Mischung; „Zurücksetzen“ geht auf den eigenen Standard, ohne ihn auf die
  Grundeinstellung; „Grundeinstellung“ (Andreas, 30.12.2026) setzt immer alle Spuren auf 75 %, M und S aus, Hall und
  Raum wie voreingestellt, der eigene Standard bleibt gespeichert. Ein Stil ändert die Mischung nicht. **Später vorsehen, nicht gebaut:** Klangregelung (EQ) und
  Panorama je Spur; die Spalten der Zeile stehen in `--mp-spalten`, ein Knopf „⋯“ für Einzelheiten kommt hinten dazu.
  **Kette (Code):** Jeder Klang läuft über einen Kanal (`akustik`, `egitarre`, `klavier`, `streicher`, `bass`, `schlagzeug` mit `BD`, `SD`, `RS`,
  `HH`, `metronom`) in `gesamt`, dann über einen Begrenzer und eine weiche Kappe (bis 0,9 unverändert, höchstens
  1) an den Ausgang; der Hall-Rücklauf geht in `gesamt`. Je Kanal der feste Abgleich `MISCHPULT_ABGLEICH`
  (Schlagzeug kurz vor dem Übersteuern, Begleitspuren, Bass und Metronom 6 dB darunter, BT-2) mal der Regler
  (`reglerFaktor`). Gemessen bei voller Besetzung mit Hall: höchstens 0,94 am Ausgang.
- **Lied speichern** (Befund 2 zu PR #26: direkt unter dem Feld „Akkorde“, vor Tonart, Taktart und Kapo;
  die Überschrift nennt, was gespeichert wird): Name eingeben, „Speichern“ (gleicher Name: Rückfrage vor dem
  Überschreiben); mit Tonart, Schreibweise, Kapo, Taktart, Tempo, Begleitspuren mit ihren Mustern, Bass, Schlagzeug und Mischung
  (als Kopie: eine spätere Wahl ändert das gespeicherte Lied nicht). „Gespeicherte Lieder“ wählt ein Lied:
  „Laden“ (setzt auch das Tempo), „Umbenennen“ (neuer Name ins Feld „Name“), „Löschen“ (mit Rückfrage).
- **Eigene Schlagmuster speichern** (Auftrag zu Befund 2, PR #26; ab Ansicht „Mehr“, wie das Feld): unter dem
  Feld des Schlagmusters „Name“, „Speichern“ (gleicher Name: Rückfrage vor dem Überschreiben; Enter im Namen
  speichert nicht, Befund 6: das legte beim Umbenennen eine Kopie an), „Umbenennen“, „Löschen“ (mit Rückfrage;
  das Muster bleibt als eigene Eingabe gewählt). Das gilt für Schlagmuster und Begleitfiguren. Gespeicherte
  stehen in der Auswahlliste „Gespeichert“ hinter den Vorlagen (Befund 7; die Vorlagen bleiben Knöpfe; „– wählen
  –“, solange kein gespeichertes gewählt ist), Wählen lädt sie. Unabhängig vom Lied im Arbeitsstand (`musterEigen`:
  `[{ name, text, taktart }]`); ein Lied speichert die Muster seiner Spuren weiterhin selbst (`spuren`, mit `name`).
- **Datenformat** (für Backing Tracks, Export oder Teilen), getrennt vom übrigen Zustand im
  Speicher des Browsers unter `akkordfolgen-v1`:

  ```json
  { "format": "akkordfolge", "version": 3, "name": "Golden Brown", "grundton": 9,
    "taktart": "3/4", "tempo": 160,
    "takte": [{ "taktart": "3/4", "akkorde": [{ "akkord": "Am", "schlaege": 3 }] },
              { "taktart": "3/4", "akkorde": [{ "akkord": "Am", "schlaege": 2 }, { "akkord": "G", "schlaege": 1 }] },
              { "taktart": "4/4", "akkorde": [{ "akkord": "C", "schlaege": 4 }] }],
    "moll": true, "deutsch": true, "kapo": 0, "klein": "moll",
    "spuren": [{ "id": "akustik", "art": "gitarre", "klang": "gitarre", "an": true,
                 "muster": { "id": "walzer", "text": "DtDhDh", "taktart": "3/4" } },
               { "id": "streicher", "art": "streicher", "klang": "streicher", "an": true, "muster": null }] }
  ```

  `grundton` 0–11 (C = 0, Tonart der Folge), `taktart` die Taktart des Felds „Taktart“ (gilt bis zum
  ersten Vermerk), `tempo` in gezählten Schlägen pro Minute, `takte` je Takt seine **Taktart** und
  die Akkorde mit ihrer **Dauer in gezählten Schlägen** (`schlaege`; 6/8: punktierte Viertel, 7/8:
  Achtel; ohne Punkte gleichmäßig geteilt, z. B. drei Akkorde in 4/4 je 4/3). Abspielen, Mitleuchten
  und Hervorhebung lesen nur diese Felder. Beim Laden entsteht der Text daraus wieder: ein Vermerk,
  wo die Taktart wechselt, Punkte, wo die Dauer ungleich verteilt ist. **Ältere Versionen** werden
  beim Laden umgerechnet (alle Takte 4/4): Version 2 (17.12.2026, `"takte": [[{ "akkord": "A7",
  "schlaege": 4 }], …]`, ohne Taktart je Takt) und Version 1 (`"takte": [["A7"], ["C", "G"]]`, nur
  Namen, gleichmäßig geteilt, wie sie bisher klangen), `moll` Tongeschlecht der Tonart (Moll bzw. Dur; fehlt es, gilt der erste Akkord), `deutsch` die
  Schreibweise der Namen (`true`: H, B = B♭, Fis; `false`: B, B♭, F♯), `kapo` Bund des
  Kapodasters (0 = ohne, 1–9; die Akkorde stehen immer klingend; Folgen ohne `kapo`, von vor
  Stufe 3, laden ohne Kapo), `klein` (wahlweise, `"dur"` oder `"moll"`): Antwort auf die Rückfrage,
  was ein einzelner Kleinbuchstabe heißt; fehlt = noch nicht gefragt (Dur), `spuren` (seit BT-3b):
  Begleitspuren `{ id, art, klang, an, muster }` (`klang` `gitarre`, `egitarre`, `klavier`, `streicher` oder eine eigene
  Aufnahme `eigen-…`; `muster` `null` = noch nichts gewählt; beim Klavier `gehalten`, `viertel`, `achtel`, `arpeggio`,
  `boogie` oder `eigen`; was fehlt, ist aus). Lieder von vorher ohne `spuren` haben ein `muster` und kein Instrument:
  Es spielt die Spur zum Klang der Fußleiste mit diesem Muster. `muster` einer Gitarre: Vorlage (`id`: `viertel`, `pop`, `rock`, `reggae`, `funk`,
  `walzer`, `shuffle`, die Begleitfiguren `boogie56`, `boogie5676` oder `eigen`), `text` in der Schreibweise der Eingabe und `taktart`, für die es
  geschrieben ist; fehlt = „Ein Anschlag“ (auch bei Folgen von vorher), `bass` (wahlweise, seit BT-1):
  Bass `{ toene: { id, text, name? }, rhythmus: { id, text, name? }, taktart }` (`id` eine Vorlage, bei den Tönen
  auch `ohne`, oder `eigen`, mit `name` gespeichert; `taktart`, für die die Texte geschrieben sind); fehlt = ohne Bass;
  die Form aus dem ersten Test von PR #26 (`{ id, text, taktart }`) wird als eigene Töne mit einem Anschlag je Feld gelesen;
  `groove` (wahlweise, seit BT-2): Schlagzeug `{ id, text, taktart, name? }` (`id` eine Vorlage oder `eigen`, mit
  `name` gespeichert); fehlt = ohne Schlagzeug; eine Vorlage, die es nicht mehr gibt, wird eigene Eingabe;
  `mischung` (wahlweise, seit BT-3a): `{ spuren: { akustik, egitarre, klavier, streicher, bass, schlagzeug, BD, SD, RS, HH: { laut, hall, m, s } },
  hall: { laut, m, raum, nachhall } }` (Regler 0–1, `raum` `zimmer`, `studio`, `saal` oder `frei`, `nachhall` in
  Sekunden 0,3–4); fehlt = Standard; die frühere gemeinsame Zeile `begleitung` gilt für Gitarren und Klavier. Folgen ohne `deutsch` (von
  vor dieser Version) gelten als in der Schreibweise der App und werden beim Laden einmal sauber
  geschrieben. Der Eintrag `akkordfolgen-v1` enthält dazu den Arbeitsstand (`text`, `grundton`,
  `moll`, `deutsch`, `kapo`, `taktart`, `klein`, `muster`, `erster` (erster Akkord, aus dem die Tonart zuletzt bestimmt wurde), `name`,
  `wiederholen`, `index`) und `gespeichert` (Liste solcher Folgen); das frühere Feld `offen`
  (Bereich aufgeklappt) entfällt.
- **Code:** eigener Baustein `Akkordfolge` im Skript (Eingabe, Vorlagen, Abspielen, Speichern,
  eigene Bedienelemente). Er berührt die App nur über das Objekt, das `Akkordfolge.einbauen()`
  bekommt (Akkord wählen, anschlagen, Tempo, Ton an, Namen prüfen, Tonnamen, Schreibweise
  „Deutsch“, Akkordnamen umschreiben bzw. verschieben, Texte, wahlweise der Abspielknopf der
  Fußleiste; seit Stufe 3 `istGaengig`, `kapoPruefbar`, der Block der Griffbilder `bilder` und
  `zeichneBilder`; seit Stufe 4 `taktart` (Taktart lesen), `taktarten` (Auswahl), `spieleTakte` und
  `stoppeTakte` (Abspielen über den Taktgeber der App); seit Stufe 5b `schlagmuster` (Vorlagen),
  `musterLesen`, `jeKlickIn`, `zaehlNamen` und `setzeShuffle`; seit BT-3b `begleitspuren`, `klavierarten`,
  `klavierLesen`, `spurSchlag`, `spurAnschlag`, `spurAus`, und `spieleTakte` nimmt `spuren`: je Spur `muster`, `schlag`
  und `feld`). Vor jedem Zeichnen ruft die App `Akkordfolge.abgleichen()` auf (Schreibweise). Der Akkord der Folge steht in `state.lied`.

### Einstieg „Griffbrett lernen“ (früher Reiter „Skalen“)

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
  von Dur auf dem Grundton. Akkorde sind Links in den Einstieg „Akkord“ (Modus „Akkordname“),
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
Überlagerung im Einstieg „Akkord“ und für die Kopplung Box → Griff.

Anzeigenamen „Dur“, „Natürliches Moll“, „Melodisch Moll“, „Phrygisch-Dominant“ (früher mit
Zusatz in Klammern); die Skalen-Links in `docs/akkordtypen.md` dürfen noch die alten Namen nutzen.
Grundton und Skalenname stehen überall mit Bindestrich: A-Dur, A-Moll-Pentatonik,
Fis-Phrygisch-Dominant. Bei den drei Moll-Arten steht das Adjektiv vorne: natürliches a-Moll,
harmonisches a-Moll, melodisches a-Moll (nach „von“ im Dativ: „5. Modus von harmonischem
d-Moll“); in der Skalenauswahl ohne Grundton bleiben die Namen wie bisher.

**Tonartnamen** (Antwort 1 des Chats, 21.12.2026) nach der deutschen Regel: Dur groß, Moll klein
(A-Dur, a-Moll, fis-Moll; ohne „Deutsch“ f♯-Moll). Das gilt unabhängig vom Schalter „Deutsch“, der
nur H/B und is/es im Grundton bestimmt, und überall, wo eine Tonart genannt wird: Feld „Tonart“ der
Folge, „Akkord erklärt“ (Tonarten, Doppel- und Zwischendominanten, Auflösung), „Skala erklärt“
(„Akkorde von a-Moll“), Titel der Moll-Skalen (natürliches a-Moll) und Rückfrage zum
Kleinbuchstaben. Skalennamen mit Grundton bleiben groß (A-Moll-Pentatonik, A-Moll-Blues): Sie
nennen eine Skala, keine Tonart. Die Regel steht nur in `tonartName(ton, moll)`.

### Einstieg „Nachschlagen“

Das Nachschlagewerk Musiktheorie aus `docs/wissen/` in der App, offline: Übersicht mit Titel und
Stand jedes Artikels, ein Tipp öffnet den Artikel, „← Übersicht“ führt zurück. Links auf andere
Artikel öffnen diese in der App, Quellen-Links öffnen ein neues Fenster. Angezeigt werden
Überschriften, Absätze, Listen, Tabellen, Kästen (Zitatblöcke), fett, kursiv und Code. **Codeblöcke**
zwischen zwei Zeilen mit ``` (Tabulaturen; Befund 1 zu PR #22) erscheinen als Block in
Festbreitenschrift, etwas kleiner, mit Zeilen und Leerzeichen wie in der Datei; auf schmalem
Bildschirm waagerecht scrollbar statt umgebrochen. Der
geöffnete Artikel wird gespeichert. **Rücksprung als Kette** (Befund 1, Block „Eingabe der Folge“;
Befund 1 zu PR #23): Jeder Sprung über einen Link der App (z. B. aus der Hilfe „?“) in einen Artikel
und jeder Link von einem Artikel in einen anderen (im Text oder in einer Tabelle, z. B. im
Wörterbuch) ist ein Schritt. Oben und am Ende des Artikels steht dann neben „← Übersicht“ der Knopf
„← zurück zu „Kleines Wörterbuch““ (Titel des vorigen Artikels) bzw. „← zurück zu Lied /
Akkordfolge“ (Einstieg, aus dem der erste Sprung kam). Zurück heißt: dorthin an dieselbe
Scrollposition, mehrere Sprünge Schritt für Schritt (Wörterbuch → Artikel → Artikel: zweimal zurück
ist wieder das Wörterbuch; aus der App über zwei Artikel: am Ende derselbe Einstieg mit seinem
Zustand, aufgeklappte Hilfe bleibt offen). Je Schritt ein Eintrag im Verlauf, die Zurück-Taste des
Browsers (Alt+←, Wischgeste) tut dasselbe; als Home-Bildschirm-App auf dem iPad zählt der Knopf.
Aus der Übersicht geöffnet ist ein Artikel kein Schritt. „← Übersicht“ und ein Wechsel des Einstiegs
über die Leiste beenden die Kette und räumen ihre Einträge im Verlauf weg. Nicht gespeichert; im
Skript `zuArtikel(datei)` (aus der App) und `sprungZuArtikel(datei)` (zwischen Artikeln), Kette
`rueckweg`. Reihenfolge wie in der Tabelle „Inhalt“ in
`docs/wissen/README.md`. Neue oder geänderte Artikel kommen mit
`python werkzeuge/akkordtypen_einbauen.py` in die App.

### Töne abspielen (Fußleiste)

Schalter **„Ton an“** in der Fußleiste (gespeichert). Seit Umbau Stufe 5a (22.12.2026) klingen
Gitarre, E-Gitarre und Klavier nach Aufnahmen echter Instrumente (**Samples**, siehe „Klänge und
Urheber“); der früher allein genutzte, selbst erzeugte Klang (gezupfte Saite nach Karplus-Strong,
Klavier per additiver Synthese, Web Audio API, keine Bibliothek) bleibt als **Rückfall**. Alles
läuft über die Instrumente (siehe „Weichen“). Die Tonhöhe ergibt sich aus Stimmung und Bund.

- **Klang „Akustik | E-Gitarre | Klavier“:** Umschalter in der Fußleiste (gespeichert); gilt für
  Antippen, Skala, Anschlag und Arpeggio, im Lied als Schnellschalter der Begleitspur (siehe „Begleitspuren“). Ein Wechsel hält eine laufende
  Wiedergabe an. „E-Gitarre“ ist mit Stufe 5a dazugekommen (clean, wie die Gitarre angeschlagen).
  Eigene Aufnahmen (Stufe 5c) erscheinen als weitere Knöpfe dahinter, mit ihrem Namen (z. B.
  „Strat clean“); auf schmalen Bildschirmen bricht die Reihe um. Ist ein gespeicherter eigener Klang
  nicht mehr in der Liste, nimmt die App wieder „Akustik“.
- **Samples (Stufe 5a, „sparsam“):** ein Ton je kleiner Terz, eine Lautstärkestufe, MP3 (spielen
  iPad-Safari und Edge); andere Töne spielt die App vom nächstgelegenen Sample höher bzw. tiefer ab
  (höchstens 1,5 Halbtöne im Bereich, darüber und darunter vom äußersten Ton). Die Klangsätze
  stehen als Daten in `pentatonik/klang/klangsaetze.json` (Instrument, Stufe, Töne → Datei, Größe,
  Quelle, Lizenz), die Töne in `pentatonik/klang/<Satz>/` (Dateiname mit Prüfsumme des Inhalts).
  Geladen werden nur die Sätze des gewählten Instruments und der eingeschalteten Spuren. Das Auspacken braucht
  die Audio-Schnittstelle, die Safari erst nach einer Berührung erlaubt; die App legt sie deshalb
  bei der ersten Berührung irgendwo an, damit schon der erste Ton ein Sample ist. Beim Auspacken
  wird jeder Ton mono, die Stille am Anfang übersprungen, auf höchstens 3,2 s (Klavier 4 s) mit
  Ausklingen gekürzt und auf Spitze 0,9 gebracht (Speicher auf dem iPad: rund 1 MB je Ton statt
  bis zu 4 MB). Gleiche Spitze ist nicht gleich laut: Für die **E-Gitarre** steht deshalb je Ton ein Ausgleich in dB
  in den Daten (`ausgleichDb`, Befund 1 zu PR #29; gemessen mit K-Bewertung über die ersten 0,4 s, Werte und
  Begründung in `werkzeuge/klang_holen.py`). Boogie 5–6 über E, F♯, G, A, H, C, D: vorher −11,6 bis −12,8 dB
  (D am lautesten), nachher −12,1 bis −12,7 dB. Lautstärke gegenüber dem selbst erzeugten Klang je Instrument abgeglichen
  (`mitSamples`). **Rückfall:** Bis ein Ton geladen ist, wenn die Liste oder ein Ton fehlt (z. B.
  `file://`, ohne Netz beim allerersten Start) spielt der selbst erzeugte Klang.
  **Klangqualität:** Die Daten kennen Stufen; geliefert wird nur „sparsam“ (`KLANG_STUFE`). Ein
  Satz mit `stufe: 'hoch'` und eine Einstellung „Klangqualität: sparsam | hoch“ sind vorgesehen,
  aber noch nicht gebaut.

  | Instrument | Töne | Größe | Samples | Aufnahmen |
  |---|---|---|---|---|
  | Gitarre (Akustik, Stahlsaiten) | 12, E2 … Cis5 | 2,15 MB | tonejs-instruments | University of Iowa |
  | E-Gitarre | 15, Fis2 … C6 | 1,54 MB | tonejs-instruments | Karoryfer |
  | Klavier | 22, A1 … C7 | 4,38 MB | tonejs-instruments | Versilian Studios (VSCO 2 CE) |
  | Schlagzeug (BT-2) | 5 Klänge: Bassdrum, Rimclick, Snare, Hi-Hat zu und offen | 0,08 MB | VCSL | Versilian Studios |
  | Streicher (BT-3b) | 11, C3 … G5 | 0,69 MB | VSCO 2 CE | Versilian Studios |

  **Speicher** mit allen sechs Sätzen (ausgepackt, gemessen in Edge am 02.01.2027): zusammen 47,4 MB – Akustik 7,4,
  E-Gitarre 9,2, Klavier 16,1, Streicher 8,4, Bass 5,0, Schlagzeug 1,3. Der Wert der geladenen Sätze steht unter
  „Klänge und Urheber“ (`klangSpeicher`), auch zum Ablesen am iPad.

- **Klänge und Urheber** (Einstellungen, aufklappbar): je Instrument Zahl der Töne, Größe, Stand
  des Ladens („geladen“, „wird geladen …“, „noch nicht geladen“, „nicht verfügbar“) und die
  Namensnennung mit Links (Samples, Aufnahmen, Lizenz), aus `klangsaetze.json`. Lizenzen, geprüft
  am 22.12.2026:
  - **tonejs-instruments** von Nicholaus P. Brosowsky (https://github.com/nbrosowsky/tonejs-instruments,
    Commit `622c2f1`): Samples unter **CC BY 3.0** (README des Repos, Abschnitt „LICENSE“; Code MIT).
    Die MP3-Dateien sind unverändert übernommen; Namensnennung in der App.
  - Herkunft laut `sample-source-info.txt` der Quelle: Akustikgitarre **University of Iowa**
    Electronic Music Studios, Musical Instrument Samples („freely available … without any
    restrictions“, https://theremin.music.uiowa.edu/MIS.html); E-Gitarre **Karoryfer** (welche
    Bibliothek, nennt die Quelle nicht; die freien Karoryfer-Bibliotheken stehen unter CC0 bzw.
    CC BY 3.0, beide erlauben die Nutzung mit Namensnennung; **offen:** genaue Bibliothek, Frage an
    Andreas im PR); Klavier **Versilian Studios**, VSCO 2 Community Edition; E-Bass (BT-1, Ordner
    `bass-electric`, E1 … G3, geprüft am 27.12.2026) ebenfalls **Karoryfer**, wie die E-Gitarre.
  - **Schlagzeug** (BT-2, geprüft am 29.12.2026): **Versilian Community Sample Library (VCSL)** von Versilian
    Studios (https://github.com/sgossner/VCSL, Commit `7f9e4b5`), **CC0 1.0** (README und LICENSE des Repos:
    gemeinfrei, keine Namensnennung nötig; die App nennt sie trotzdem). Je Klang eine Aufnahme: „Bass Drum 1“
    (gemessen: Schwerpunkt um 87 Hz, nach 0,18 s um 20 dB leiser, also ein Schlagzeug und keine
    Konzerttrommel), „Snare Drum, Modern 2“ mit Teppich und als Cross-Stick (Rimclick), „Hi-Hat Cymbal“ zu und
    offen. `klang_holen.py` holt die WAV-Dateien und macht mit **ffmpeg** Mono-MP3 daraus (auf 1,6 s gekürzt,
    am Ende ausgeblendet, Spitze auf −3 dB wie die Bass-Samples, 96 kbit/s); die App spielt sie ohne Tonhöhenänderung (Schlüssel: General-MIDI-Nummern
    36, 37, 38, 42, 46). Bis sie geladen sind bzw. über `file://` spielt ein selbst erzeugter Ersatzklang.
  - **Streicher** (BT-3b, geprüft am 02.01.2027): **VSCO 2 Community Edition** von Versilian Studios
    (https://github.com/sgossner/VSCO-2-CE, Commit `52ceb82`), **CC0 1.0** (LICENSE des Repos). Die Readme erlaubt jeden
    Zweck, auch kommerziell, bittet um Nennung (steht in der App) und darum, die Samples nicht direkt zu verkaufen.
    Genutzt: „Viola Section“, gehalten mit Vibrato, leise Stufe. `klang_holen.py` nimmt den gehaltenen Teil (ab 1 s, 5,2 s),
    gleicht den Verlauf aus und macht mit ffmpeg Mono-MP3 daraus; die App baut beim Laden eine Schleife von 4 s mit
    1 s Überblendung (`schleifenSample`). Lautheit rund 4 dB unter der Akustik mit „Pop“ (`STREICHER_LAUT`). Ohne
    Samples spielt ein selbst erzeugter Flächenklang.
  - Nicht genutzt: Salamander Grand Piano. Anders als im Block „Umbau Stufe 5“ notiert ist es
    nicht gemeinfrei, sondern steht unter CC BY 3.0 (https://sfzinstruments.github.io/pianos/salamander);
    die Klavier-Samples aus tonejs-instruments genügen für „sparsam“.
- **Eigene Aufnahmen (Stufe 5c):** Ablauf in `docs/eigene-samples.md`. Andreas legt die Aufnahme
  eines Klangs (alle Töne am Stück in einer WAV-Datei) in `samples-roh/`; der Ordner steht in
  `.gitignore` und wird nicht veröffentlicht. `python werkzeuge/eigene_klaenge.py samples-roh/<klang>.wav`
  (für den Probeeinbau mit `--toene E2,E4,E5`) findet die Töne an der Stille dazwischen, prüft
  Anzahl und Tonhöhe (falsche Reihenfolge bricht ab, Verstimmung ab 30 Cent wird gemeldet), schneidet
  jeden Ton ab dem Anschlag auf höchstens 4,5 s mit Ausblenden, normalisiert auf −3 dBFS und wandelt
  ihn mit **ffmpeg** in MP3 um (mono, 44,1 kHz, 96 kbit/s, etwa 50 kB je Ton). Ergebnis wie bei den
  mitgelieferten: `pentatonik/klang/eigen-<name>/<Ton>-<Prüfsumme>.mp3` und ein Satz in
  `klangsaetze.json` mit `eigen: true`, `name` (Knopf), `art` (gespielt wie `gitarre`, `egitarre` –
  Standard – oder `klavier`: Anschlag, Versatz, Rückfall-Klang) und `quelle` (Notiz aus `--notiz`).
  Ein zweiter Lauf ersetzt den Satz; `klang_holen.py` lässt eigene Sätze stehen. Offline wie die
  übrigen (Stufe „sparsam“). In „Klänge und Urheber“ steht „Eigene Aufnahme“ mit der Notiz.
  Voraussetzungen: ffmpeg (`winget install Gyan.FFmpeg`, auf dem Laptop seit 22.12.2026) und numpy.
- **Klavier (Rückfall):** selbst erzeugt (additive Synthese): je Ton zwei leicht
  verstimmte Saiten, Teiltöne mit Inharmonizität wie bei Klaviersaiten, Stärke nach dem
  Anschlagpunkt des Hammers, zweistufiges Abklingen (hohe Teiltöne und hohe Töne schneller),
  kurzer Anschlag mit leisem Hammergeräusch. Jeder Ton wird beim ersten Spielen berechnet und dann
  zwischengespeichert.
- **Ein Tempo:** Der Tempo-Regler in der Fußleiste (40–300, in Schritten von 1; bis Stufe 4 60–200
  in Fünfern) mit einem Zahlenfeld daneben (Befund C: Enter oder Verlassen übernimmt, Werte außerhalb
  werden auf 40 bzw. 300 gesetzt, ebenso beim Laden einer Folge und beim Start mit einem
  gespeicherten Tempo außerhalb, Antwort 5 des Chats, 21.12.2026; Regler und Feld zeigen immer denselben Wert) gilt für alles, was im Takt läuft: Metronom, „▶ Skala“ und „▶ Arpeggio“ (ein Ton je
  Achtel) und „▶ Folge abspielen“. Er zählt die **gezählten Schläge** der Taktart, die Anzeige nennt
  den Notenwert: „100 ♩“ (x/4: Viertel), „60 ♩.“ (6/8, 9/8, 12/8: punktierte Viertel), „180 ♪“
  (übrige x/8: Achtel). Maßgeblich ist die Taktart des Metronoms (im Lied die des ersten Takts,
  beim Abspielen die des laufenden Takts).
- **„Tap“** neben dem Regler: im Takt mindestens dreimal antippen; aus den letzten Tipps (bis zu
  acht, Abstand unter 2 s, sonst beginnt das Zählen neu) wird das Tempo gemittelt und übernommen,
  begrenzt auf 40–300.
- **Metronom** (Umbau Stufe 4, auf jedem Bildschirm und in jeder Ansichtsstufe): Knopf „Metronom“
  (an/aus; beim Start der App aus, weil Safari Ton erst nach einer Berührung erlaubt), Taktart
  (Auswahl wie im Lied, „andere …“ für freie Eingabe; gespeichert; im Lied steht hier „Taktart … (Lied)“,
  dort gilt die Taktart der Folge) und die **Schlaganzeige**: ein Kreis je Klick, Gruppenanfänge
  groß, die 1 rot umrandet, der laufende Klick gefüllt. Klick (selbst erzeugt, über die Weiche
  „Instrument“): kräftig auf der 1, mittel auf Gruppenanfängen, leise auf den übrigen Klicks; ein
  Klick je Zählzeit des Notenwerts (6/8: sechs Klicks, kräftig auf 1, mittel auf 4; 4/4: kräftig,
  leise, mittel, leise). An läuft es
  frei; „▶ Skala“, „▶ Arpeggio“ und „▶ Folge abspielen“ beginnen mit einem neuen Takt, das
  Metronom klickt im selben Takt mit und läuft danach weiter. „▶ Anschlag“ (ein einzelner Akkord)
  ändert am Metronom nichts.
- **„gerade | Shuffle“** (Umbau Stufe 5b, auf jedem Bildschirm, gespeichert, Standard „gerade“):
  Shuffle spielt Achtel lang – kurz im Verhältnis einer Triole (das „und“ auf dem letzten Drittel des
  Schlags; bei Sechzehnteln je Achtel ebenso). Gilt bei x/4 für Schlagmuster, „▶ Skala“, „▶ Arpeggio“
  und das Metronom (dazu ein leiser Klick auf dem „a“ der Triole, damit man den Shuffle hört); bei
  6/8, 9/8, 12/8 steckt der Dreier schon im Takt, dort ändert der Schalter nichts. Der Vorzähler
  bleibt gerade. Die Vorlage „Shuffle“ schaltet ihn ein.
- **„Wiederholen“** neben dem Abspielknopf: im Lied für die Folge (wie bisher, gespeichert mit dem
  Arbeitsstand), in „Griffbrett lernen“ für die Skala, im Einstieg „Akkord“ für das Arpeggio (beide
  gespeichert, Standard aus); in „Nachschlagen“ nicht. Skala und Arpeggio beginnen jeden Durchgang
  auf einer neuen 1.
- **Antippen:** Ein Tipp auf einen angezeigten Punkt spielt diesen Ton. Bei „Griff eingeben“ setzt
  ein Tipp wie bisher den Ton und spielt ihn; Entfernen bleibt still.
- **„▶ Skala“** (in „Griffbrett lernen“) spielt auf- und abwärts, ein Ton je Achtel, beginnend auf
  einer 1 (Taktart des Metronoms). Mit gewählter
  Position bzw. Box deren Töne von der tiefen zur hohen Saite (nur der erste Bundbereich, falls sich
  die Box weiter oben wiederholt), bei „ganze Skala“ eine Oktave ab dem tiefsten Grundton auf dem
  Griffbrett. Nochmal tippen („■ Stopp“) hält an, ein Wechsel des Einstiegs ebenso; eine laufende
  Akkordfolge hält sie an.
- **„▶ Anschlag“** (im Einstieg „Akkord“ und im Lied) spielt den gewählten Griff (Griffliste oder
  „Griff eingeben“) als Abschlag, die Saiten 35 ms versetzt (mit Klavier: alle Töne zugleich);
  **„▶ Arpeggio“** die Saiten einzeln im Tempo. Gedämpfte Saiten bleiben stumm. Bei „alle
  Akkordtöne“ erklingt der Akkord eng in Grundstellung (Grundton zwischen C3 und H3, Optionstöne
  eine Oktave höher, ein Slash-Bass darunter). Ohne Akkord sind beide Knöpfe ausgegraut.
- **Mitleuchten:** Der klingende Ton bekommt auf dem Griffbrett kurz einen gelben Ring; ohne
  Saitenangabe (Skala bei „ganze Skala“, Akkord bei „alle Akkordtöne“) leuchten alle Punkte dieser
  Tonhöhe.
- **iPad:** Safari gibt Ton erst nach der ersten Berührung frei. **Im Stumm-Modus (Stummschalter
  bzw. Glocke im Kontrollzentrum) bleibt die App still** (getestet 09.12.2026); zum Üben den
  Stumm-Modus ausschalten.

### Weichen für spätere Stufen (Code)

Im Umbau Stufe 1 angelegt, noch nicht genutzt (Rahmen in `docs/anforderungen.md`):

- **Eine Stelle je Regel** (Befund 2, 17.12.2026): Akkordnamen zerlegt nur `zerlegeAkkord`
  (Grundton, Akkordtyp, Basston; `parseChordName` und `akkordTeile` lesen ihr Ergebnis), Tonnamen
  liest nur `parseNoteSpelled` (auch die Namen der Stimmungen, dort international), die Regeln der
  Akkord-Eingabe (einheitliche Schreibweise, einzelner Kleinbuchstabe) stehen nur in
  `einheitlicherName` / `vereinheitlicheEingabe` (beim Tippen über `lesbarerAkkord`, auch
  `app.gueltig` und `app.tonartAus`; Befund 3 PR #17), Korrektur und Rückfrage zeigt nur
  `korrekturBaustein`, die Tipppause für Fehlermeldungen nur `tipppause` mit `TIPPPAUSE_MS`; Tempo-Grenzen nur `TEMPO_MIN` / `TEMPO_MAX` mit `tempoInGrenzen` (auch Regler,
  Zahlenfeld, `app.setzeTempo` und das gespeicherte Tempo beim Start). Jedes künftige Eingabefeld für
  Akkordnamen nutzt diese Stellen. Dazu (Antworten 1, 4 des Chats, 21.12.2026): Tonartnamen nur
  `tonartName`; die Rückfall-Taktart (fehlt oder unlesbar) nur `TAKTART_RUECKFALL`, im Baustein
  Akkordfolge `RUECKFALL` mit demselben Wert (der Baustein lädt seinen Zustand vor `einbauen` und
  kennt die App nur über `app`; Antwort 3: er bleibt unabhängig, auch mit eigener Funktion `e` zum
  Maskieren). Dass alte Folgen (Version 1, 2) und die Vorlagen im 4/4-Takt stehen, ist eine
  Tatsache der Daten und bleibt dort als `'4/4'` stehen.
- **Saiten und Stimmung als Daten:** Die Saitenzahl kommt aus der Stimmung (`saiten()`), keine
  feste 6 in Griffsuche, Positionen, Griffbrett und Abspielen.
- **Texte an einer Stelle:** alle Texte der Bedienung in `TEXTE` im Skript; im HTML nur Schlüssel
  (`data-t`, `data-t-title`, `data-t-aria`, `data-t-ph`). Erklärtexte sind Inhalt und stehen in
  `docs/`.
- **Eine Umrechnung Saite/Bund → Bildschirm:** `koord(s, b, dx)`; das ganze Griffbrett wird darüber
  gezeichnet (später Linkshänder). Für das senkrechte Griffbild ebenso `koordSenk(s, b)`.
- **Anzeigezustand als Daten:** `anzeigeZustand()` liefert Einstieg, Stufe, Einstellungen, Akkord,
  Skala, Lied und Folge als Objekt, `setzeAnzeigeZustand()` stellt ihn her (später Teilen per Link).
- **Bedienung und Anzeige getrennt:** Bedienelemente tragen die Klasse `bedienung`, Griffbrett,
  Namen und Artikel `anzeige` (später Vorführmodus).
- **Schmale Bildschirme:** Kopfzeile, Fußleiste und Bedienreihen brechen um; ein eigenes
  Handy-Layout gibt es nicht.
- **Taktart an einer Stelle** (Umbau Stufe 4): `taktart(text)` rechnet aus einer Taktart Klicks je
  Takt, Betonungen, gezählte Schläge, Notenwert und Dauer eines Klicks im Tempo; Metronom,
  Vorzähler, Abspielen und Akkordfolge nutzen nur sie. Ein **Taktgeber** (`Uhr`) plant Klicks und
  Töne kurz voraus auf der Uhr der Audio-Schnittstelle (genauer als Zeitgeber, das Tempo wird je
  Klick gelesen); eine Quelle (Akkordfolge, Skala, Arpeggio) sagt Takt für Takt, welche Taktart gilt
  und was erklingt. Spätere Schlagmuster und Backing Tracks hängen sich als Quelle an.
- **Schlagmuster an einer Stelle** (Umbau Stufe 5b): Muster liest nur `musterLesen` (Vorlagen
  `SCHLAGMUSTER`, auch die Hilfe und gespeicherte Folgen), Felder je Klick in einer anderen Taktart
  nur `jeKlickIn`, Zählzeiten nur `zaehlNamen`, Zeitpunkte im Shuffle nur `zellAnteil` mit
  `swingAn` (auch Skala, Arpeggio, Metronom); ein Feld schlägt nur `schlage` an (über `ton()` und das
  Instrument; `klingend` merkt je Saite den letzten Ton zum Dämpfen, `schlagProtokoll` für Tests).
  Begleitfiguren (Block „Begleitfigur Boogie“) sind Muster mit Ziffern: `musterLesen` gibt sie an
  `figurLesen` (Stufen `FIGUR_STUFEN`), `schlage` an `figurSchlag`; die Lage zum Grundton bestimmt nur
  `figurLage`, die Punkte für Griffbild und Griffbrett nur `figurPunkte`. Weitere Figuren (z. B. Walking
  Bass) sind weitere Einträge in `SCHLAGMUSTER` mit `figur: true`.
  `ton()` liefert den Ton mit `stopp(wann, weich)`, der jetzt auch später ausblenden kann.
- **Klang über eine Stelle** (für Samples in der Umbau-Stufe „Klang“, Anforderung A-04): Nur die
  Instrumente in `INSTRUMENTE` (`gitarre`, `egitarre`, `klavier` mit Samples und Rückfall über
  `mitSamples`, dazu `klick` für das Metronom, synthetisch) erzeugen Klang. Der Ton, den `spiele`
  liefert, nennt seine `quelle` (`sample` bzw. `synth`, auch im `tonProtokoll` für Tests).
  Ein Instrument hat `spiele(midi, wann, laut, dauer)` (liefert einen Ton mit `stopp()`) und
  `anschlag(n)` (wie ein Akkord aus n Tönen angeschlagen wird: je Ton Zeitversatz und Lautstärke).
  Abspielen, Mitleuchten, Tempo und Akkordfolge spielen nur über `ton()` bzw. `instrument()`; das
  Mitleuchten steuert die App zur selben Zeit, das Instrument weiß nichts vom Griffbrett. Ein
  Sample-Instrument ersetzt einen Eintrag, ohne dass sich der Rest ändert. Geprüft: Mit
  aufgezeichneter Audio-Schnittstelle sind alle Töne (Puffer, Tonhöhe, Lautstärke, Zeitpunkt),
  Stopps und das Mitleuchten vor und nach dem Umbau gleich.

### iPad einrichten

1. Den App-Link in **Safari** öffnen.
2. Teilen-Symbol → „Zum Home-Bildschirm“.
3. Die App einmal vom Home-Bildschirm starten (mit Internet) – danach läuft sie offline.

Neue Versionen lädt die App bei Internetverbindung im Hintergrund und übernimmt sie beim
**nächsten** Start. Die Home-Bildschirm-App hat einen eigenen Speicher, getrennt von Safari.

### Aufbau

| Datei | Zweck |
|---|---|
| `index.html` | die App (Code und Texte in einer Datei) |
| `klang/klangsaetze.json` | Klangsätze als Daten (Instrument, Stufe, Töne → Datei, Größe, Quelle, Lizenz); erzeugt von `werkzeuge/klang_holen.py`, eigene Aufnahmen von `werkzeuge/eigene_klaenge.py` |
| `klang/<Satz>/*.mp3` | die Samples (Umbau Stufe 5a), Dateiname mit Prüfsumme des Inhalts |
| `manifest.webmanifest` | Name, Icon, Vollbild-Start für den Home-Bildschirm |
| `sw.js` | Service Worker: Offline-Betrieb, Updates beim nächsten Start (Aufbau wie Setlist-Tool); speichert die Töne aller Sätze der Stufe „sparsam“ aus `klangsaetze.json` mit und übernimmt bei der Update-Prüfung gleichnamige Töne aus dem Speicher statt sie neu zu laden |
| `icons/` | App-Icons (192, 512, maskable 512, apple-touch 180) |
| `../docs/akkordtypen.md` | Texte für „Akkord erklärt“ (Akkordtypen, Funktionen) und „Akkordlehre“ (im Chat gepflegt) |
| `../docs/skalen.md` | Texte für „Skala erklärt“ (je Skala, Kirchentonarten, Grundbegriffe; im Chat gepflegt) |
| `../docs/wissen/*.md` | Artikel des Nachschlagewerks für den Einstieg „Nachschlagen“ (im Chat gepflegt) |
| `../docs/griffe-gaengig.md` | gängige Griffe mit Fingersatz, leichter Form und Liste ★ für den Einstieg „Akkord“ (im Chat gepflegt, von Andreas bestätigt) |
| `../docs/anforderungen.md` | Personen, Anforderungen und Grundgerüst der Oberfläche (Umbau in Stufen) |
| `../werkzeuge/akkordtypen_einbauen.py` | kopiert `docs/akkordtypen.md`, `docs/skalen.md`, `docs/griffe-gaengig.md` und `docs/wissen/*.md` unverändert in `index.html` (Blöcke `mdAkkordtypen`, `mdSkalen`, `mdGriffe`, `mdWissen`); prüft vorher die Artikel auf interne Verweise (`docs/`, `.py`, `STAND`, „Chat“, `.md`-Dateien, die kein Artikel sind; Adressen ausgenommen) und meldet sie mit Datei und Zeile (Exitcode 1, eingebettet wird trotzdem; Befund 4); ebenso ``` mitten in einer Zeile und Codeblöcke ohne schließendes ``` (Befund 1 zu PR #22); `--pruefen` prüft nur |
| `../werkzeuge/hilfe_pruefen.py` | prüft die Beispiele der Hilfe „?“ (`TEXTE.hilfe`) gegen die App selbst: öffnet `index.html` unsichtbar in Edge, gibt jedes Beispiel in das echte Feld ein (Folge: ganze Zeile; Akkordname: jedes Beispiel einzeln; Schlagmuster: jedes Beispiel ganz, gelesen mit `musterLesen`; Bass: jedes Beispiel ganz, gelesen mit `bassEingabe`), bestätigt mit Enter und meldet, was die App nicht lesen kann (Exitcode 1); stellt außerdem jeden Artikel dar wie die App und meldet ``` im Ergebnis bzw. Codeblöcke, die nicht als Block erscheinen (Befund 1 zu PR #22); nach jeder Änderung an der Hilfe oder an der Akkorderkennung ausführen (Antwort 6 des Chats, 21.12.2026) |
| `../werkzeuge/abspielen_pruefen.py` | prüft die Abspielknöpfe mit echten Mausklicks: öffnet `index.html` unsichtbar in Edge und klickt je Klang (Gitarre, E-Gitarre, Klavier) „▶ Anschlag“, „▶ Ton für Ton“, „▶ Skala“, einen Punkt auf dem Griffbrett und „▶ Folge abspielen“ (Vorlage „12-Takt-Blues“, einmal mit „Ein Anschlag“, einmal mit dem Schlagmuster „Pop“: Ab- und Aufschläge, einmal mit der Begleitfigur „Boogie 5–6–♭7–6“: Zweiklänge A + E …, Töne der Figur im Griffbild, einmal mit dem Bass „Boogie A · Achtel“ (beide Listen der Zeile „Bass“ gewählt): Basstöne A1 C♯2 E2 F♯2 A2, über einen Server als Sample) an; geprüft wird, dass Töne mit dem gewählten Klang im Protokoll der App landen und kein Skriptfehler auftritt (wie es klingt, prüft es nicht); Exitcode 1, wenn ein Knopf nicht spielt. Statt des Pfads geht eine Adresse (`http://localhost:8080/pentatonik/`): dann prüft es auch die eigenen Klänge der Fußleiste |
| `../werkzeuge/eigene_klaenge.py` | baut eigene Aufnahmen aus `samples-roh/` als Klangsatz ein (Töne finden, Anzahl und Tonhöhe prüfen, schneiden, normalisieren, mit ffmpeg in MP3; Satz in `klangsaetze.json`); `--toene E2,E4,E5` für den Probeeinbau, `--name`, `--art`, `--notiz`, `--nur-pruefen` (nichts schreiben); löscht nichts; `--selbsttest` prüft das Werkzeug mit erzeugten Test-Aufnahmen (Tonnamen, drei und 16 Töne, falsche Anzahl, falsche Reihenfolge, Verstimmung, Tonhöhe nach MP3) |
| `../werkzeuge/klang_holen.py` | holt die Samples von tonejs-instruments (fester Commit), ein Ton je kleiner Terz je Instrument, prüft MP3 und legt sie mit Prüfsumme im Namen in `pentatonik/klang/<Satz>/` ab; schreibt `klangsaetze.json` (eigene Sätze bleiben stehen); holt nur Fehlendes, löscht nichts (meldet überzählige Dateien); `--pruefen` prüft JSON und Dateien (Exitcode 1) |
| `../werkzeuge/griffe_pruefen.py` | prüft `docs/griffe-gaengig.md` (jeder Griff ergibt die Töne seines Akkords, weggelassene reine Quinte erlaubt; Finger passen zu den Bünden, auch bei den anderen Fingersätzen im Hinweis; Barré ohne Leersaite darunter); läuft beim Einbauen mit, meldet statt still zu korrigieren (Exitcode 1) |

Neue Dateien der App müssen in `sw.js` (Liste `DATEIEN`) eingetragen werden; Töne nicht, die
kommen aus `klang/klangsaetze.json`. Texte lädt die App nicht nach: Texte aus `docs/` werden mit dem Skript eingebaut, nach jeder Änderung an
`docs/akkordtypen.md`, `docs/skalen.md`, `docs/griffe-gaengig.md` oder `docs/wissen/` also
`python werkzeuge/akkordtypen_einbauen.py` ausführen.
Cache-Namen in `sw.js` müssen je App eindeutig sein, weil sich alle Apps unter
`andreasnickel.github.io` einen Speicher teilen.

## Lokal starten

```
python -m http.server 8080
```

Dann `http://localhost:8080/pentatonik/` öffnen (Port 8000 belegt auf dem Laptop ein Dienst von
Autodesk Dynamo, „DynamoHelperService“; dort antwortet Windows mit „Not Found“). Auf `localhost` gilt „Netz zuerst“,
Änderungen sind also sofort sichtbar. Über `file://` (Datei doppelklicken) kann die App keine
Samples laden und spielt den selbst erzeugten Klang.

Getestet: Chromium-Browser (Windows) und iPad-Safari. Akkordname und Griffliste (07.12.2026):
Edge (Windows), automatisch über eine Testseite, und iPad-Safari (Andreas). Erklär-Knöpfe
(07.12.2026): Edge, automatisch; iPad-Safari noch nicht. Umbau Stufe 1 (15.12.2026): Edge,
automatisch (Griffe, Griffbrett und Skalen in allen Stimmungen unverändert gegenüber vorher,
8 800 Fälle), Laptop (Andreas); Schreibweise und Tonart der Akkordfolge, Weiche „Klang“,
Moll-Blues (15.12.2026): Edge, automatisch (Klang mit aufgezeichneter Audio-Schnittstelle gleich wie vorher);
iPad-Safari (Andreas, 15.12.2026). Klingender Name im Lied (15.12.2026): Edge, automatisch.
Umbau Stufe 2 „Akkord Einfach“ (15.12.2026): Edge, automatisch
(alle 38 Griffe der Tabelle als Lagerfeuer-Griff, Finger/Ton, Barré, Bundangabe, leichte Form,
andere Fingersätze als Griffbild,
Stufen ohne Zustandsverlust, Lied unverändert, Mitleuchten; Griffe und Griffbrett mit „Standard“
und „Alles“ unverändert, 8 800 Fälle); Laptop und iPad-Safari (Andreas, 15.12.2026).
Umbau Stufe 3 „Lied“ (15.12.2026): Edge, automatisch (Griffbilder, Kapo mit Vorschlag, Eingabe
„Kapo n:“, Abspielen und Mitleuchten mit Kapo, Zieltöne mit Dur, Moll und Blues, Tonart korrigieren,
Speichern mit Kapo, Stufen; mit Griffstil „Standard“ Lied und übrige Tests unverändert, Kern
8 800 Fälle gleich); Laptop (Andreas, 15.12.2026). Befunde 1–5 (17.12.2026): Edge, automatisch
(Kapo-Balken mit Bundzahl, Blue Note in Zieltönen und Überlagerung, „Kapo n:“ in fünf Schreibweisen
mit echten Tastendrücken, „1 Takt“, Dauer je Akkord, Umrechnung alter Folgen, Abspielen nach Dauer);
Laptop und iPad-Safari (Andreas, 17.12.2026). Umbau Stufe 4 „Metronom und Taktarten“ (17.12.2026):
Edge, automatisch (Taktarten lesen, Punkte, Meldungen, Taktwechsel, Umschreiben mit Punkten und
Vermerken, Datenformat 3 und Umrechnung von 1 und 2, Klickmuster und Abstände auf der Audio-Uhr
gemessen: Vorzähler 5/4 (3+2), 6/8 bei 60 ♩., Golden Brown 3/4 → 4/4, Akkorde genau auf dem
Schlag, Skala auf der 1, Wiederholen, Tap bei 90; alle Einstiege und Stufen ohne Skriptfehler);
Laptop (Andreas, 17.12.2026): Befunde A–D und Antwort 3 des Chats umgesetzt (17.12.2026, Edge
automatisch mit echten Tastendrücken: Taktart-Feld festgelegt durch Vermerk, „Kapo n:“ erst bei Enter
bzw. Verlassen, Tempo als Zahl mit Grenzen, Vorzähler zwei Takte mit großen Zahlen, neue Betonungen);
Laptop (Andreas, 17.12.2026); Befunde E–G (17.12.2026): Edge, automatisch (Feld deaktiviert ohne
Pfeil, gleiche Zeilenhöhe; Tempo-Umrechnung 3/4 ↔ 6/8, 4/4 ↔ 7/8, Grenzen, kein Umrechnen bei
Vermerken, Achtel nachgemessen gleich schnell; Zahlen des Vorzählers in 4/4, 3/4, 6/8, 7/8);
Laptop und iPad-Safari (Andreas, 17.12.2026). Eingabe der Folge: Korrektur und Hilfe (17.12.2026):
Edge, automatisch mit echten Tastendrücken (Vereinheitlichen deutsch und international, Korrektur
und „rückgängig“, `c` und `C` ein Akkord, Rückfrage Kleinbuchstabe mit Dur und Moll, Tonart folgt,
Wahl gilt weiter, gespeichert und geladen, zurückgesetzt bei Vorlage und leerem Feld, Verlassen des
Felds bestätigt, „Kapo n:“ unverändert, Unlesbares bleibt; Hilfe „?“ an beiden Feldern, Link in den
Artikel, 820 und 390 px breit; Artikel 7 eingebettet; alle Einstiege ohne Skriptfehler); Laptop
(Andreas, 17.12.2026); Befund 1 Rücksprung aus dem Artikel (17.12.2026): Edge, automatisch (Knopf
oben und unten, zurück an dieselbe Scrollposition mit offener Hilfe, Browser-Zurück, Umweg über
Übersicht und anderen Artikel, Leiste beendet den Rücksprung); Nachtest Schritt 5 (Andreas,
17.12.2026); Befund 1 zu PR #23, Rücksprung als Kette (27.12.2026): Edge, automatisch (Wörterbuch →
Artikel → Artikel, Knopf nennt den vorigen Artikel, zweimal zurück an die Scrollposition, Browser-Zurück;
aus dem Lied über zwei Artikel ganz zurück an dieselbe Scrollposition, auch zweimal Browser-Zurück;
„← Übersicht“ beendet die Kette und räumt den Verlauf auf; `hilfe_pruefen.py` 63/63,
`abspielen_pruefen.py` 18/18); Befund 2 Akkordname (17.12.2026): Edge, automatisch (acht Eingaben in beiden
Schreibweisen ergeben in Folge und Akkordname dasselbe; Korrektur, rückgängig, Rückfrage, Verlassen
bestätigt; gemeinsame Zerlegung in 22 680 Fällen gleich wie vorher; Saitennamen aller Stimmungen
unverändert; alle Einstiege ohne Skriptfehler); Nachtest „Akkordname“ (Andreas, 17.12.2026);
iPad-Safari (Andreas, 21.12.2026). Antworten 1, 3–6 des Chats (21.12.2026): Edge, automatisch
(Tonartnamen Moll klein mit und ohne „Deutsch“ in Feld „Tonart“, „Akkord erklärt“, „Skala erklärt“,
Skalentitel und Rückfrage; Folge mit Tempo 20 bzw. 999 geladen → 40 bzw. 300; gespeichertes Tempo 12
und unlesbare Taktarten beim Start → 40 und 4/4; `werkzeuge/hilfe_pruefen.py`: 40 Beispiele lesbar,
absichtlich falsche Beispiele erkannt; frühere Prüfungen ohne neue Fehler); Laptop (Andreas,
22.12.2026) mit Befunden 1 und 2. Befunde 1 und 2 zu PR #17 (22.12.2026): Edge, automatisch mit
echten Tastendrücken (Hinweis und Knopf bei `|` und mehreren Namen, nicht bei einem Namen oder
Unlesbarem; Übernahme in „Lied“ vereinheitlicht, Tonart a-Moll; Tonartnamen in Folge und Akkordname
deutsch und international mit Erklärung und „rückgängig“, `A-`, `Cdim`, `a` unverändert;
`hilfe_pruefen.py` 43 Beispiele lesbar; frühere Prüfungen ohne neue Fehler). Befund 3 zu PR #17
(22.12.2026): Edge, automatisch mit echten Tastendrücken und Wartezeiten (`fis-mo` ohne Meldung,
nach 1 s Pause „verstehe ich nicht“ bzw. „Nicht erkannt“ und durchgestrichen; `fis-moll` ohne Enter
als Fism in beiden Feldern, Tonart fis-Moll; Meldung sofort nach Enter und Verlassen, weg beim
Weitertippen; Hinweis „Folge im Feld“ erst nach der Pause; frühere Prüfungen ohne neue Fehler, die
Prüfung der Taktmeldung wartet jetzt die Pause ab); Nachtest Schritte 6–8 (Andreas, 22.12.2026).
Artikel 8 „Wie ein Akkord gebaut ist“ eingebettet (22.12.2026): Edge, automatisch (acht Artikel in
der Reihenfolge von `docs/wissen/README.md`, Artikel 8 öffnet sich ohne rohes Markdown, Links auf
andere Artikel aller Artikel auflösbar; frühere Prüfungen ohne neue Fehler); iPad-Safari (Andreas,
22.12.2026). Befund 4, Artikel ohne interne Verweise (22.12.2026): Prüfung im Einbau-Werkzeug mit
absichtlich falscher Kopie (fünf Arten von Treffern gemeldet, Adressen und Artikel-Links still,
Exitcode 1); Edge, automatisch (Übersicht „Stand: Datum · mit Quellen“ bei allen acht Artikeln, kein
„Chat“, `docs/`, `.py`, `STAND` im Text, Kopfzeilen der Artikel 1–4 und 6 mit Links, kein „(geplant)“
bei vorhandenen Artikeln, Artikel 8 ohne `theorie.md`, Link „Intervalle“ öffnet den Artikel; frühere
Prüfungen ohne neue Fehler); Laptop und iPad-Safari (Andreas, 22.12.2026). Umbau Stufe 5a „Mehrere
Dateien und Samples“ (22.12.2026): Edge, automatisch über einen lokalen Server (Klangsätze geladen,
nur das gewählte Instrument; vor der ersten Berührung heruntergeladen, danach ausgepackt, mono,
höchstens 3,2 s, Stille am Anfang weg; Töne als Sample, Tonhöhe vom nächstgelegenen Ton; beim
Wechsel erst Rückfall, dann Sample, für Klavier und E-Gitarre; Akkord ganz als Sample; „Klänge und
Urheber“ mit drei Instrumenten, Lizenz und neun Links; Service Worker speichert alle 49 Töne,
neu laden ohne Netz spielt Samples aus dem Speicher; Update-Prüfung lädt die App-Dateien, aber
keinen Ton neu; `file://` spielt den Rückfall und meldet es; Lautstärke Sample gegen Rückfall
gemessen; Knopf „E-Gitarre“ passt bei 390, 820 und 1280 px; frühere Prüfungen ohne neue Fehler);
Laptop (Andreas, 22.12.2026) mit Befund 1. Befund 1 zu PR #19, Knopf „▶ Anschlag“ spielt nichts
(22.12.2026; der Fehler war schon vor PR #19 da, die Prüfungen hatten `anschlag()` direkt aufgerufen):
`werkzeuge/abspielen_pruefen.py` mit echten Mausklicks, vor dem Fix 3 von 15 Knöpfen ohne Ton
(„▶ Anschlag“ bei allen drei Klängen), danach 15 von 15; frühere Prüfungen ohne neue Fehler;
Laptop (Andreas, 22.12.2026), iPad (Andreas, 22.12.2026). Umbau Stufe 5b „Schlagmuster und Shuffle“
(22.12.2026): Edge, automatisch über einen lokalen Server (Lesen: Kurzform `D DU UDU`, Pfeile,
Walzer mit t/h, Funk in Sechzehnteln, Auffüllen, Meldungen bei unbekanntem Zeichen, `>` vorn, zu
vielen Feldern, nur Luftschlägen, 6/8; Beispiele der Hilfe und Vorlagen lesbar; Zählzeiten;
Oberfläche: acht Vorlagen, Raster, Legende, eigene Eingabe erst ab „Mehr“ mit Fehlermeldung und
Hilfe; Abspielen bei Tempo 120: Pop D D U U D U auf 0 / 0,5 / 0,75 / 1,25 / 1,5 / 1,75 s,
Abschlag tief → hoch, Aufschlag hoch → tief mit höchstens vier Saiten, das klingende Feld leuchtet;
Shuffle: „und“ auf 2/3 des Schlags, Metronom mit leisem Klick auf dem „a“, Skala lang – kurz 2 : 1;
Rock betont 2 und 4, Reggae nur gedämpft auf den „und“ als Aufschlag, Funk in Sechzehnteln, Walzer
tief/hoch mit weiterklingendem Bass, Pop im 3/4-Takt mit Hinweis; Speichern, Laden und Neuladen
mit Muster und Shuffle; Vorlage „Shuffle“ schaltet Shuffle ein; Klavier und E-Gitarre; „Ein
Anschlag“ wie bisher; nichts ragt bei 390, 820 und 1280 px heraus); `abspielen_pruefen.py` 18 von 18,
`hilfe_pruefen.py` 50 Beispiele lesbar (dazu die sieben der Muster-Hilfe); frühere Prüfungen ohne
neue Fehler. Laptop (mit Ton) und iPad am 22.12.2026 in Ordnung.

Eigene Aufnahmen, Stufe 5c (22.12.2026, Edge automatisch): `eigene_klaenge.py --selbsttest` in
Ordnung (Tonnamen; erzeugte Aufnahme 24 Bit/48 kHz mit drei und mit 16 Tönen gefunden, Tonhöhe auf
wenige Cent, auch nach MP3; falsche Anzahl und vertauschte Reihenfolge brechen ab, 40 Cent Verstimmung
wird gemeldet; zweiter Lauf ersetzt). In einer Kopie der App mit erzeugtem Probeklang „Strat clean“
(E2, E4, E5): Knopf hinter „Klavier“, Klick wählt ihn, Töne laden und spielen als Sample (dazwischen
höher bzw. tiefer), „▶ Anschlag“ und Folge mit „Pop“ im eigenen Klang, „Klänge und Urheber“ mit
Notiz und „Gespielt wie: E-Gitarre“, Service Worker speichert die Töne, Klang bleibt nach Neuladen,
unbekannter eigener Klang wird zu „Gitarre“; drei eigene Knöpfe brechen bei 390 px um, bei 820 und
1280 px eine Reihe; `abspielen_pruefen.py` über die Adresse 24 von 24, über die Datei 18 von 18;
`klang_holen.py` behält den eigenen Satz; frühere Prüfungen ohne neue Fehler. Echte Aufnahme offen.

Begleitfigur Boogie (26.12.2026, Edge automatisch): Vorlagen lesbar (8 Felder, Achtel), eigene Eingabe
mit `x`, `>`, `-`, `b7`, `#5`, Meldungen bei unbekannter Stufe, zu vielen Feldern und nur Pausen; Lage
A7/Am auf der leeren A-Saite (D-Saite 2 – 4 – 5), D7 auf der leeren D-Saite, E7 auf der leeren E-Saite,
G und F gegriffen auf der E-Saite, C, B♭, Hm auf der A-Saite; 12-Takt-Blues bei Tempo 120: Zweiklänge
A2 + E3, F♯3, G3 im Achtelabstand 0,25 s, im Shuffle 2 : 1; Kapo 2 mit „G | C | D“: Griff F, Figur
klingt G; Töne der Figur im Griffbild (auch in „Einfach“) und auf dem Griffbrett; Raster, Legende,
Hinweis mit Link bei 390 und 1280 px; `abspielen_pruefen.py` 21 von 21 (über die Datei und über den
lokalen Server mit Samples), `hilfe_pruefen.py` alle Beispiele lesbar (zwei neue der Muster-Hilfe).

Folge läuft beim Wechsel des Einstiegs weiter (27.12.2026, Edge automatisch, echte Mausklicks):
12-Takt-Blues in A bei Tempo 200 läuft im Einstieg „Akkord“ weiter, der Einstieg bleibt, alle Töne sind
Töne von A7, D7, E7, die Anzeige zeigt weiter C; „■ Stopp“ und „A7 → D7“ in der Fußleiste, die Anzeige
wechselt mit; in „Griffbrett lernen“ und „Nachschlagen“ läuft sie weiter, ein angetippter Ton klingt
dazu; zurück im Lied steht der klingende Akkord mit demselben Griff wie draußen (Lagerfeuer und
Lage); „▶ Skala“ und „▶ Anschlag“ halten sie an (Anschlag spielt dann den Akkord der Anzeige),
„■ Stopp“ und „Ton an“ aus im anderen Einstieg ebenso; Boogie 5–6–♭7–6 mit Shuffle und Kapo 2
draußen: Zweiklänge mit Saite und Bund; Ende ohne „Wiederholen“ draußen blendet „■ Stopp“ aus;
Fußleiste bei 390 und 1280 px; keine Skriptfehler; `abspielen_pruefen.py` 21 von 21,
`hilfe_pruefen.py` alle Beispiele lesbar.

Bass BT-1 (27.12.2026, Edge automatisch, echte Mausklicks): fünf Knöpfe „Ohne … Boogie B“; 12-Takt-Blues
in A bei Tempo 120: „Boogie A“ A1 C♯2 E2 F♯2 A2 F♯2 E2 C♯2 im Achtelabstand 0,25 s, „Boogie B“ mit G2 als
♭7, „Grundton“ Viertel, „Wechselbass“ A1 und E1 als Halbe; Stufen nach dem Akkord (Am: 3 = C, A: 3 = C♯,
H°: 5 = F, Amaj7: 7 = G♯, H°7: 7 = A♭, 6 fest); E-Wechselbass E2 und H1, C/E mit E als 1; Shuffle 2 : 1,
Kapo 2 klingt wie die Folge; zusammen mit dem Schlagmuster „Pop“; läuft in „Griffbrett lernen“ weiter;
bleibt nach Neuladen und wird mit der Folge gespeichert; Raster bei 390 und 1280 px, in „Einfach“;
über den lokalen Server spielt der Bass als Sample (Klänge und Urheber: „E-Bass … geladen“);
`abspielen_pruefen.py` 24 von 24 (Datei und Server), `klang_holen.py --pruefen` ohne Fehler,
`hilfe_pruefen.py` alle Beispiele lesbar; keine Skriptfehler.

Bass Änderung 1, Töne × Rhythmus (28.12.2026, Edge automatisch, echte Mausklicks, 390 und 1280 px, Datei und
Server): Folge „A7 | A7 | D7 | E7“ bei Tempo 120: Wechselbass + Halbe
A1 und E1 auf 1 und 3, Wechselbass + Viertel 1 – 5u – 1 – 5u, Grundton und Quinte zuerst + „1, 3 doppelt“
auf 1, 3 und „und“, Boogie A + Achtel wie BT-1, Boogie A + Viertel über zwei Takte A7 und mit D7 wieder von
vorn, „A7 D7“ in einem Takt: D7 beginnt mit 1; Shuffle 2 : 1; 3 bei A5 = Grundton, sus = Vorhalt, C/E: 1 = E;
eigene Töne eingeben, speichern, aus der Liste laden, umbenennen, löschen; eigener Rhythmus gespeichert;
Meldungen bei Rhythmus im Feld „Töne“, Tönen im Feld „Rhythmus“ und unbekannter Stufe; volle Schreibweise
aus beiden Feldern („aus der Figur“); `waehleBass`/`setzeBass` für BT-3; gespeichert mit der Folge, nach
Neuladen da; alte Form aus dem ersten Test klingt wie vorher; keine Skriptfehler; `abspielen_pruefen.py`
24 von 24 (Datei und Server, Bass als Sample), `hilfe_pruefen.py` alle Beispiele lesbar (sieben neue).

Befunde 1 und 2 zu PR #26 (28.12.2026, Edge automatisch, 390 und 1280 px, Datei und Server, 72 Prüfungen):
kein Klappknopf, „Töne“ und „Rhythmus“ sichtbar in der Zeile „Bass“, bei „Ohne“ Rhythmus ausgegraut und kein
Raster; alle Prüfungen von Änderung 1 weiter grün; „Lied speichern“ zwischen „Akkorde“ und „Tonart“, Lied
speichern, laden (Akkorde, Bass, Muster zurück), umbenennen, löschen; eigenes Schlagmuster eingeben,
speichern (Hinweis ohne Namen und bei „Ein Anschlag“), als Knopf wählen, Begleitfigur speichern, umbenennen, löschen, nach Neuladen da; gespeichertes Lied behält sein Muster, auch wenn das
gespeicherte Muster gelöscht wird; `abspielen_pruefen.py` 24 von 24 (Datei und Server),
`hilfe_pruefen.py` 72 lesbar; keine Skriptfehler.

Befunde 3–7 zu PR #26 (29.12.2026, Edge automatisch, 390 und 1280 px, Datei und Server, 84 Prüfungen; für
Befunde 5 und 6 echtes Tippen und Mausklicks): „1, 2+ und 3“ auf 1, 2+ und 3; „Feste Figuren“ als eigene
Gruppe in „Töne“, „Grundton, Quinte auf 4“ klingt 1 auf 1, 2+ und 3, 5u auf 4, „Rhythmus“ „aus der Figur“;
alte Vorlagen „Quinte zuerst“/„1, 3 doppelt“ werden eigene Eingabe; „Übernehmen“ mit Fehler (Bass und
Schlagmuster): Meldung, Eingabe bleibt, nichts geändert; ohne Fehler übernommen mit Raster; Enter gleich;
Umbenennen bei Lied, Schlagmuster und Bass (Tippen, Enter, Klick) ohne Kopie; Enter im Namen des Musters
speichert nicht; eigene Muster in der Liste „Gespeichert“; alle früheren Prüfungen weiter grün (Zeitprüfungen
mit 20 ms Spielraum, über den Server weichen einzelne Zeitpunkte beim Laden der Samples um wenige ms ab);
`abspielen_pruefen.py` 24 von 24 (Datei und Server), `hilfe_pruefen.py` 72 lesbar; keine Skriptfehler.

Befund 8 zu PR #26 (29.12.2026, Edge automatisch, 390 und 1280 px, Datei und Server, 15 Prüfungen):
`1 3 5 3` mit „1, 2+ und 3“ 4 Takte `1 – – 3 5` · `3 – – 1 3` · `5 – – 3 1` · `3 – – 5 3` und der Satz darunter;
beim Abspielen gespielt 1 3 5 3 …, die Markierung wandert durch alle 4 Takte und wieder an den Anfang, die
markierten Felder zeigen die gespielten Töne; bei A7 | A7 | D7 | E7 nach dem Wechsel wieder Takt 1;
Wechselbass mit „1, 2+ und 3“ 2 Takte; Grundton + Viertel, Wechselbass + Halbe, feste Figur 1 Takt ohne Satz;
5 Töne auf 4 Vierteln: 4 Takte und Hinweis „über 5 Takte; das Raster zeigt die ersten 4“; die 84 Prüfungen
der Befunde 1–7 weiter grün (Erwartung „Boogie · Viertel“ jetzt 2 Takte); `abspielen_pruefen.py` 24 von 24,
`hilfe_pruefen.py` 72 lesbar; keine Skriptfehler.

Artikel 14 „Kirchentonarten in der Praxis“ (28.12.2026, Edge automatisch, echte Mausklicks, 390 und
1280 px): Übersicht mit 14 Artikeln, Artikel 14 zuletzt mit Stand; alle 9 Tabellen mit gleich vielen
Zellen je Zeile, kein rohes Markdown, Kästen; keine toten Links in allen Artikeln, kein „(geplant)“ mehr;
Wörterbuch mit den drei neuen Begriffen in alphabetischer Reihenfolge; Artikel 14 → Wörterbuch →
Artikel 14 und zweimal zurück, Sprung aus Artikel 4 und 7 und zurück; `hilfe_pruefen.py` alle
Beispiele lesbar. Ergänzung „Finalis“ (02.01.2027): Tabelle der ursprünglichen Grundtöne (7 Modi) und
Wörterbuch-Zeile „Finalis“ alphabetisch an ihrem Platz; 28 Prüfungen bei 390 und 1280 px.

Schlagzeug BT-2 (29.12.2026, Edge automatisch, echte Mausklicks und echtes Tippen, 390 und 1280 px, Datei und
Server, 57 Prüfungen): Liste „Groove“ mit „Ohne“ voreingestellt (kein Raster, kein Schlag) und den acht Vorlagen;
Zeile unter „Bass“, Hilfe „?“; gespielt bei Tempo 120: Pop HH in Achteln, SD auf 2 und 4, BD auf 1 und 3; Rock SD
betont (×1,4), BD auf 1, 3 und 3+; Rock'n'Roll schaltet Shuffle ein, Hi-Hat-Achtel im Verhältnis 2 : 1; Reggae RS
und BD nur auf 3; Funk HH in Sechzehnteln, SD betont auf 2 und 4 und leise (×0,35) auf 2a und 3e, BD auf 1 und 3+;
Walzer im 4/4-Lied mit Satz zur Taktart, im 3/4-Lied BD auf 1 und HH auf 2 und 3; Country Snare ×0,6, Ballade
Hi-Hat ×0,55; Schlagzeug, Bass und Gitarre beginnen zusammen; Markierung wandert durch alle Felder, in allen
Spuren zugleich; sieben Fehleingaben mit Meldung, die Eingabe bleibt; eigener Groove mit offener Hi-Hat, Enter
übernimmt; speichern, wieder wählen, umbenennen (Enter im Namen, keine Kopie), löschen; Lied speichert und lädt den
Groove, Lieder von vorher ohne Schlagzeug, unbekannte Vorlage wird eigene Eingabe; nach Neuladen alles da; über
den Server als Sample, „Klänge und Urheber“ mit VCSL und CC0; Raster bei 390 px mit umbrechenden Blöcken, Spuren
übereinander. Erster Schlag über die Datei lag zunächst 11 ms zu spät (Ersatzklang wird beim ersten Mal erzeugt),
behoben. Alte Prüfungen weiter grün: Bass 84 + 15, `abspielen_pruefen.py` 27 von 27 (neu: Folge mit Schlagzeug
„Pop“, Datei und Server), `hilfe_pruefen.py` 79 lesbar (neu: 6 Beispiele zum Groove), `klang_holen.py --pruefen`
5 Klangsätze; keine Skriptfehler.

Stil und Mischpult BT-3a (30.12.2026, Edge automatisch, echte Mausklicks, Regler über input/change, 390 und
1280 px, Datei und Server, 52 Prüfungen): Knopf „Mischpult“, Tafel zu und auf; Zeilen Begleitung (Name nach dem
Klang), Bass, Schlagzeug, Hall; aufgeklappt Bassdrum, Snare, Rimclick, Hi-Hat mit M, S, Lautstärke, Hall;
Voreinstellung 75 % überall = Abgleich aus BT-2, Hall 20/5/15 %, Studio 1,2 s; Regler 100/50/25/0 % = +6/−6/−12 dB/aus,
wirkt sofort; während der Wiedergabe S Bass (gemessen: Begleitung und Schlagzeug still), zwei S, S Bassdrum (nur
BD im offenen Schlagzeug), M Begleitung, M Hi-Hat, Hall kommt zurück, M Hall; Raum Saal tauscht die Faltung
(2,5 s), Nachhall 3,3 s zeigt „eigener Wert“, Zimmer 0,5 s; nach dem Stopp ruhen M und S; Lied speichert und lädt
die Mischung, Zurücksetzen (Grundeinstellung bzw. eigener Standard), Als Standard speichern gilt für Lieder ohne
Mischung, nach Neuladen alles da; jeder der neun Stile setzt Schlagmuster bzw. Begleitfigur, Bass, Groove und
gerade/Shuffle (Walzer-Bass im 3/4-Takt), spielt Gitarre, Bass und Schlagzeug, Ausgang mit Hall unter 1
(höchstens 0,94); Stil ändert die Mischung nicht; geänderter Groove zeigt „eigene Auswahl“, zurück wieder den
Stil; Schlagmuster „Country“ als Knopf; bei 390 px nichts breiter als das Fenster, Namen ungekürzt. Dazu weiter
grün: Schlagzeug 57, Bass 84 (Liste „Töne“ mit den neuen festen Figuren) und 15, `abspielen_pruefen.py` 27,
`hilfe_pruefen.py` 79 lesbar. Nachtrag 02.01.2027 („Grundeinstellung“, Ausgleich der E-Gitarre): 13 neue Prüfungen
(390 und 1280 px über den Server, 10 davon über die Datei): mit und ohne eigenen Standard, Standard bleibt, im Lied
gemerkt, Ausgleich je Ton im Puffer, Klavier unverändert, Rock'n'Roll am Ausgang höchstens 0,94; die übrigen wieder grün.

Begleitspuren BT-3b (02.01.2027, Edge automatisch, echte Mausklicks, 390 und 1280 px über den Server je 39 Prüfungen,
über die Datei 38): Start nur mit Akustik; Schnellschalter mit Übernahme des Musters; Akustik mit Pop und E-Gitarre mit
Boogie zugleich; alle sechs Spuren klingen zusammen, Ausgang unter 1; Streicher über C | C | Am (gleicher Akkord klingt
durch, gemeinsame Töne bleiben), Solo, Ausschalten beim Spielen, Ende der Folge; Klavier-Begleitarten mit Zahl der
Anschläge je Hand, Boogie in Moll mit kleiner Terz; Mischpult mit sechs Zeilen; Speichern und Laden; altes Lied ohne
`spuren` und alte Mischung mit `begleitung`; Griffbrett lässt ein mehrspuriges Lied unverändert; Stile. Weiter grün:
Stil und Mischpult 52, Schlagzeug 57, Bass 84 und 15 (Erwartungen an die neuen Namen angepasst), `abspielen_pruefen.py`
29 (neu: fünf Begleitarten statt der Schlagmuster beim Klavier), `hilfe_pruefen.py` 79 lesbar,
`klang_holen.py --pruefen` 6 Klangsätze. Klang nach Gehör und Speicher am iPad: Test durch Andreas.
