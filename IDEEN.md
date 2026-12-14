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
  Üben ausreichend. Andreas will das angehen (14.12.2026).
- **14.12.2026 – Ansichtsstufen (Anfänger / Fortgeschritten / Experte).** Anlass: Die Seite ist
  ziemlich voll; die App soll auch Bekannten helfen, die eher Anfänger sind, und Andreas selbst
  braucht oft nur den Standard. Skizze: eine Einstellung für den Umfang der Oberfläche. Anfänger:
  nur das Nötigste (Akkord wählen, Griff sehen, anhören, Skala sehen); Fortgeschritten: dazu
  Positionen, Überlagerung, Erklärungen; Experte: alles (Baukasten mit Optionstönen, Basston,
  Griffeingabe, Regeln …). Welche Funktion in welche Stufe gehört, im Chat festlegen. Auch im Blick
  auf eine mögliche spätere kommerzielle Nutzung (Andreas will sich den Weg nicht verbauen).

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
