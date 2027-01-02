# Ideen – musik-tools

Ideen, die noch nicht umgesetzt werden sollen. Neue Einträge kommen über die Chat-Wendung
„Idee: …“ (siehe `cad_tools/docs/sitzungsende.md`). Was umgesetzt oder verworfen ist, wird
gestrichen oder mit Datum markiert.

## Skalen & Akkorde – Griffbrett (`pentatonik/`)

Die beiden Ideen vom 06.12.2026 sind seit 07.12.2026 eine Aufgabe in `STAND.md`
(„Griffe nach Lage und Eingabe per Akkordname“).

- **06.12.2026 – Akkorddarstellung nach Lagen filtern.** Aufgefallen beim Ansehen eines
  F2-Akkords: Die Akkordtöne über das ganze Griffbrett sind zu unübersichtlich. Gewünscht ist
  ein Filter nach Lagen (Bundbereich), sodass man einzelne spielbare Griffe sieht.
- **06.12.2026 – Akkorde per Akkordsymbol eingeben.** Bisher gibt es Baukasten, Eingabe von
  Tönen (z. B. `F G C`) und Eingabe per Griff, aber keine Eingabe eines Akkordnamens wie
  `F2`, `D°` oder `Csus4`. Offen: wie mehrdeutige Symbole wie `F2` behandelt werden
  (sus2 oder add9).
- **07.12.2026 – Akkordfolge durchschalten.** Anlass: Solospiel über Songs üben. Eine Akkordfolge
  hinterlegen (z. B. Am – F – C – G) und per Knopf bzw. Pfeiltaste zum nächsten Akkord wechseln;
  Skala und Position bleiben, die Zieltöne (Akkordtöne in der Skala) wandern mit. Baut auf der
  Aufgabe „Skala über Akkord nach Position“ in `STAND.md` auf.
- **07.12.2026 – Weitere Positionssysteme.** Anlass: künftig deutlich mehr E-Gitarre. (a)
  3NPS-Pentatonik: drei Pentatoniktöne pro Saite, lange diagonale Formen für schnelle Läufe; (b)
  CAGED-Positionen (5 Boxen) auch für 7-Ton-Skalen, ergänzend zu den vorhandenen 7
  3NPS-Positionen. Bewusst später: „nicht zu viel auf einmal“.
- **07.12.2026 – Töne abspielen.** *Seit 09.12.2026 Aufgabe in `STAND.md` („Töne abspielen“).* Anlass: einen gewählten Akkord hören. Die App erzeugt die Töne
  selbst (Web Audio API, gezupfte Saite nach Karplus-Strong, keine Bibliothek, offline). Gespielt
  wird genau der gewählte Griff (jede Saite mit ihrer Tonhöhe aus Stimmung und Bund), als Anschlag
  (leicht versetzt, ab-/aufwärts) oder Arpeggio; Tipp auf einen Ton spielt ihn; im Reiter
  „Skalen“ die Tonleiter auf- und abwärts. Auf dem iPad prüfen, ob Stummschalter bzw.
  Stumm-Modus den Ton unterdrückt.
- **14.12.2026 – Passende Skala zum Akkord.** Anlass: Test PR #6 – bei Am mit Skala A-Dur im
  Reiter „Skalen“ ist das C gepunktet, und um die Skala zu wechseln, muss man den Reiter wechseln.
  Skizze aus dem Chat: Passt die eingeblendete Skala nicht zum Akkord, zeigt der Reiter „Akkorde“
  einen Hinweis (z. B. „C liegt nicht in A-Dur“) und Schnellknöpfe für passende Skalen auf
  demselben Grundton (bei Am: Moll-Pentatonik, Natürliches Moll, Dorisch …), die die Skala direkt
  umstellen. Nach dem Merge von PR #6 im Chat festlegen (welche Skalen zu welchem Akkord, wo der
  Hinweis steht), dann geplante Aufgabe.
- **14.12.2026 – Backing Tracks zum Üben.** Anlass: Gespräch über Samples; Andreas: „wenn das die
  Basis wäre, um einfache Backing Tracks zum Üben erstellen zu können, fängt es an, interessant zu
  werden“. Begleitung in Stil-Schubladen, z. B. verträumtes Klavier (gebrochene Akkorde, langsam,
  Haltepedal), Rock'n'Roll-Piano (Boogie-Bass links, Akkordschläge rechts, Shuffle),
  Standard-Blues-Gitarre (Shuffle auf den tiefen Saiten, 12-Takt-Blues), gezupfte Akkordfolge
  (Wechselbass, Fingerpicking). Jeder Stil ist ein Muster (welche Akkordtöne wann im Takt, gerade
  oder Shuffle, Lautstärke), das der Chat schreibt und nach Gehör mit Andreas nachbessert. Stufen,
  jede für sich nutzbar: (1) Akkordfolge eingeben und durchschalten (siehe Idee vom 07.12.),
  (2) Taktgeber/Abspieler, (3) erste Stile mit dem vorhandenen Klang, (4) Samples für Klavier und
  Gitarre (Auslöser für „mehrere Dateien“), (5) einfaches Schlagzeug. Besonderheit: Während die
  Begleitung läuft, wechselt auf dem Griffbrett der Akkord mit, und die Überlagerung zeigt die
  passenden Skalentöne. Grenze: klingt wie Keyboard-Begleitautomatik, nicht wie eine Band; zum
  Üben ausreichend. Andreas will das angehen (14.12.2026). Stand 15.12.2026: Stufe (1) ist als
  Einstieg „Lied / Akkordfolge“ im Umbau, Stufe (4) Samples ist eigene Umbau-Stufe „Klang“
  (`STAND.md`, `docs/anforderungen.md`). Rhythmus (Dauer je Akkord, Taktarten, Teile,
  Wiederholungen, Stopps) ist Anforderung A-05.
- **14.12.2026 – Ansichtsstufen (Anfänger / Fortgeschritten / Experte).** Anlass: Die Seite ist
  ziemlich voll; die App soll auch Bekannten helfen, die eher Anfänger sind, und Andreas selbst
  braucht oft nur den Standard. Skizze: eine Einstellung für den Umfang der Oberfläche. Anfänger:
  nur das Nötigste (Akkord wählen, Griff sehen, anhören, Skala sehen); Fortgeschritten: dazu
  Positionen, Überlagerung, Erklärungen; Experte: alles (Baukasten mit Optionstönen, Basston,
  Griffeingabe, Regeln …). Welche Funktion in welche Stufe gehört, im Chat festlegen. Auch im Blick
  auf eine mögliche spätere kommerzielle Nutzung (Andreas will sich den Weg nicht verbauen).
- **15.12.2026 – Neuordnung nach Anforderungen (Redesign der Oberfläche).** Anlass: Test der
  Akkordfolge – Funktionen beißen sich (Box-Kopplung gegen Durchschalten). Andreas: „Ich habe bis
  jetzt nur in Funktionen gedacht … Ich sollte aber jetzt in Anforderungen denken.“ Beispiele von
  Andreas: „Wie kann ich einen F2 greifen?“ ist eine andere Anforderung als „Die Band spielt hier
  einen F2, was kann ich solotechnisch machen?“; „Ich spiele Akustikgitarre und brauche nur die
  Lagerfeuerakkorde“ ist anders als „Ich spiele in einer Funk-Band und brauche einen Griff für
  einen F9, der hell auf meiner Stratocaster klingt“; bei Backing Tracks sollen die üblicherweise
  gespielten Akkorde angezeigt werden, die bei Anfängern anders aussehen als bei Fortgeschrittenen.
  Einschätzung im Chat: Redesign der Oberfläche, nicht des Kerns (Tonberechnung, Akkorderkennung,
  Griffsuche, Skalen, Positionen, Funktionen, Klang, Texte bleiben). Zwei Achsen: Niveau
  (Anfänger/Fortgeschritten/Experte, siehe Idee „Ansichtsstufen“) und Spielsituation (Lagerfeuer,
  Band/E-Gitarre, Solo, Üben). Vorgehen: (1) Personen, (2) Anforderungen „Ich möchte …, damit …“
  (15–25), (3) Abgleich mit dem Ist-Stand, (4) neue Ordnung als Skizze, (5) Umbau in Schritten,
  App bleibt benutzbar. Begonnen wird ausgeruht im Chat; die Akkordfolge (PR) wartet darauf.
- **15.12.2026 – Licks und Begleitfiguren nach Stilen.** Anlass: Frage von Andreas, ob der Chat
  heute brauchbare Beispiele liefern kann, wie Gitarristen in einem Stil spielen (Akkorde betonen,
  was sie um die Akkorde herum spielen). Andreas: nicht nur Funk, aber Funk wäre ein Anfang.
  Skizze: Beispiele „im Stil von“ (keine Ton-für-Ton-Abschriften von Aufnahmen) als eigenes kleines
  Datenformat (Saite, Bund, Zählzeit, Technik wie gedämpft, Slide, Hammer-on), das die App im Tempo
  vorspielt und auf dem Griffbrett mitleuchten lässt, später über einer Backing-Track-Begleitung;
  der Chat schreibt die Figuren, Andreas beurteilt den Groove nach Gehör. Inhaltlich zuerst als
  Nachschlagewerk-Artikel (Reihe „Stile“, Beginn mit Funk-Gitarre). Gehört in die Neuordnung nach
  Anforderungen („Ich möchte typische Begleitfiguren eines Stils lernen, damit ich in einer Band
  mitspielen kann“).

- **17.12.2026 – Erklären statt still schlucken („Lernhinweise“).** Anlass: Andreas gab
  `Am7/b5#13`, `Am7/b5#11`, `Am7/b5#9` ein und bekam jedes Mal nur Am7♭5, ohne Hinweis, warum.
  Grund: ♯9 (His = C), ♯11 (Dis = Es) und ♯13 (Fisis = G) sind dieselben Tasten wie kleine Terz,
  ♭5 und kleine Septime, die schon im Akkord sind. Grundsatz (Andreas, 17.12.2026): **Die App soll
  beim Lernen helfen; wo sie eine Eingabe anders deutet, verwirft oder vereinfacht, sagt sie kurz,
  warum** (ein Satz mit den Tönen, ggf. Link in den passenden Artikel). Mögliche Stellen:
  - Zusatz, der keinen neuen Ton bringt (enharmonisch schon enthalten, z. B. ♯9 über Moll, ♯11
    neben ♭5, add2 neben 9), Hinweis: „♯9 ist hier dieselbe Taste wie die kleine Terz C“
  - Schrägstrich, der kein Basston ist (`Am7/b5`): „/ steht sonst für den Basston; üblich ist
    Am7♭5 oder Aø“
  - Basston, der schon im Akkord ist (C/E): „Umkehrung: die Terz liegt unten“
  - Mehrdeutige Namen und Griffe (F2, ein Griff mit mehreren Namen, D°7 = F°7 …): warum mehrere
  - Ungewohnte Namen nach Transponieren oder Kapo (Ces, Fisis): „klingend H“ gibt es schon, dazu
    ein Satz, warum die Tonart diesen Namen verlangt
  - Unübliche Schreibweisen, die die App versteht (Amin, A-, j7), mit der üblichen daneben
  Umsetzung später als eigener Block: ein Baustein „Hinweis“ (Text aus der Sammlung der
  Oberflächentexte), die Regeln an der einen Stelle für die Akkord-Eingabe (Befund 2 im Block
  „Eingabe der Folge“). Laut Andreas auch ein interessantes Merkmal für eine mögliche
  kommerzielle Version.

- **27.12.2026 – Streicher als Flächenklang.** *(Vorgezogen am 02.01.2027 in den Block „Backing Tracks“, BT-3b.)* Wunsch Andreas: ein Streicher-Sound, der einfach über die Akkorde
  gehalten wird (Fläche, englisch „Pad“), zu einer Akkordfolge oder später zum Backing Track. Skizze: eigene Spur
  „Streicher“ neben Gitarre, Bass und Schlagzeug, je Akkord ein gehaltener Akkord bis zum Wechsel, weich ein- und
  ausgeblendet; im Mischpult (BT-3) laut, leise oder stumm. Streicher-Samples aus freier Quelle, Lizenz prüfen.
  Passt frühestens zu BT-3, nicht vorher.

- **27.12.2026 – Skala folgt der laufenden Folge.** Anlass: Block „Folge läuft beim Wechsel des Einstiegs weiter“.
  Idee: Läuft eine Akkordfolge (oder später ein Backing Track) und Andreas ist in „Griffbrett lernen“, wechselt die
  angezeigte Skala mit dem Akkord, z. B. über A7 die A-Mixolydisch, über D7 die D-Mixolydisch. **Muss einstellbar
  sein** (Andreas, 27.12.2026): z. B. „Skala fest“ (eine Skala für die ganze Folge, etwa A-Moll-Pentatonik über den
  Blues) oder „Skala je Akkord“, dazu wählbar, welche Skala zu welchem Akkordtyp gehört. Passt zu „Skala über dem
  Akkord“ im Einstieg „Lied“ und zu den Zieltönen.

- **27.12.2026 – Klavierläufe in der Ballade.** Wunsch Andreas: Im Stil „Ballade“ schlägt das Klavier nicht nur
  Akkorde an, sondern spielt typische Läufe mit ein, z. B. kurze Verbindungen zum nächsten Akkord (Tonleiterlauf,
  Durchgangston im Bass, Arpeggio nach oben am Taktende). Skizze: Läufe als kleine Muster je Übergang (Stufe nach
  Stufe), wie die Begleitfiguren als Daten; nur zum Taktende vor einem Wechsel. Frühestens nach BT-3.

## Nachschlagewerk Musiktheorie

- **07.12.2026 – Offline-Nachschlagewerk.** *Begonnen 14.12.2026: erster Artikel
  `docs/wissen/wie-akkorde-zusammenspielen.md` (Inhalte zuerst als Markdown, die eigene Seite mit
  Suche und Links in die App folgt später als Aufgabe).* Anlass: Theorie (Akkorde, Harmonielehre, weitere
  Themen) an einer Stelle finden statt online suchen; für Andreas und für andere mit weniger
  Grundwissen. Skizze aus dem Chat: Quelle `docs/wissen/`, eine Markdown-Datei je Thema
  (Intervalle, Tonleitern, Akkordaufbau, Stufen und Funktionen, Kadenzen, Modi, Rhythmus …),
  im Chat geschrieben, von Andreas gegengelesen; eigene Seite `wissen/` im Repo, offline, mit
  Inhaltsverzeichnis und Volltextsuche; Verknüpfung in beide Richtungen (Akkord- und Skalennamen
  öffnen die Griffbrett-App, „Akkord erklärt“ verweist mit „mehr dazu“ ins Nachschlagewerk);
  nach Themen geordnet, jeder Artikel nennt oben die Voraussetzungen mit Link; `docs/theorie.md`
  bleibt Eingang für Fragen, Bewährtes wandert in die Artikel.

- **23.12.2026 – Tabulaturen im Nachschlagewerk als echte Grafik.** Anlass: iPad-Test von PR #22
  (Andreas: Darstellung als Festbreitenschrift „okay“, „vielleicht später mal in echte
  Tabulatur-Darstellung“). Idee: Codeblöcke, die als Tabulatur markiert sind (z. B. ```tab), zeichnet die
  App mit derselben Tabulatur-Darstellung wie im Einstieg „Griffbrett lernen“ (Linien, Zahlen, Zählzeiten),
  mit „Abspielen“ und Mitleuchten auf dem Griffbrett. Passt gut nach der „Begleitfigur Boogie“, deren
  Figuren ohnehin als Tabulatur angezeigt werden.

- **17.12.2026 – Melodieton → passende Akkorde.** Anlass: Frage von Andreas, wie Melodie und
  Akkord zusammenhängen (Dm oder D in „Rhinestone Cowboy“). Idee: Melodieton (oder mehrere Töne
  einer Stelle) auf dem Griffbrett antippen, die App zeigt, welche Akkorde der Tonart ihn enthalten
  und welche Funktion sie hätten (leitereigen, Zwischendominante, geliehen), mit Klangbeispiel. Passt
  zum Artikel „Melodie und Akkord: harmonisieren“ (geplant).
