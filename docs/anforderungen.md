# Skalen & Akkorde – Anforderungen (Neuordnung)

Arbeitsdokument für die Neuordnung der App nach Anforderungen statt nach Funktionen (Idee
„Neuordnung nach Anforderungen“ in `IDEEN.md`, 15.12.2026). Geschrieben im Chat mit Andreas.

**Vorgehen:** (1) Personen → (2) Anforderungen „Ich möchte …, damit …“ → (3) Abgleich mit dem
Ist-Stand → (4) neue Ordnung als Skizze → (5) Umbau in Schritten, die App bleibt benutzbar.

**Stand:** Schritt 1 (Personen) und Rahmen bestätigt am 15.12.2026; Schritt 2 abgeschlossen (P1, P2, P3 bestätigt); Schritt 3 (Abgleich mit dem Ist-Stand) abgeschlossen (von Andreas bestätigt 15.12.2026); Schritt 4 (Skizze) abgeschlossen; Schritt 5 (Umbau in Stufen) läuft, siehe `STAND.md` und Abschnitt 7 (Stand der Umsetzung, zuletzt 25.12.2026).

---

## 1. Personen

In den Worten von Andreas (15.12.2026), ergänzt um die Beschreibung aus dem Chat.

### P1 – Der Umsteiger von Akustik- auf E-Gitarre
Will sich das ganze Griffbrett erarbeiten und die Theorie verstehen. Braucht Anleitungen und
Beispiele für das Solospiel.
*Aus dem Chat:* spielt bisher akustische Gitarre zur Begleitung, übt Solospiel und
Improvisation; will den Hals verstehen statt Griffe auswendig zu lernen; nutzt die App am Laptop
beim Üben und auf dem iPad neben der Gitarre. (Andreas selbst ist so jemand.)

### P2 – Der Anfänger
Will mit einer einfachen Oberfläche die einfachen Akkorde nachschlagen können. Rhythmus-Beispiele
wären „cool“.
*Aus dem Chat:* kennt ein paar offene Akkorde, will Lieder begleiten (Lagerfeuer,
Familienfeier); braucht Griffbilder zum sofortigen Nachgreifen und Klang zum Vergleichen;
Fachbegriffe und viele Knöpfe stören. (Bekannte von Andreas.)

### P3 – Der Fortgeschrittene / Bandgitarrist
Braucht keine Theorie, sondern schnelle, praktische Antworten.
*Aus dem Chat:* spielt in einer Band (Rock, Funk, Pop), oft E-Gitarre; braucht einen Griff, der
in der Band gut klingt (Lage, hell oder voll, ohne tiefen Grundton, weil der Bass ihn spielt) und
Ideen fürs Solo über wechselnde Akkorde; nutzt die App beim Vorbereiten und im Probenraum – es
muss schnell gehen.

### P4 – Der Erklärer (vorgesehen, nicht ausgearbeitet)
Jemand, der einem anderen etwas zeigt (z. B. Andreas seinen Bekannten): vorführen (großes
Griffbrett ohne Bedienelemente), eine kleine Übungseinheit vorbereiten, sie als Link mitgeben.
Andreas (15.12.2026): „wirklich weit weg, aber nicht unmöglich“ – wird nicht ausgearbeitet, aber
durch zwei Weichen offengehalten (siehe Rahmen).

### Personen sind Rollen, keine festen Nutzer
Andreas (15.12.2026): Wer sich etwas erarbeitet, will **fließend umschalten** können, z. B. von P1
nach P3, wenn er die Theorie gerade nicht braucht. Daraus folgt die übergreifende Anforderung
A-01 (Abschnitt 4).

### Bewusst nicht berücksichtigt
- Klavierspielerin im Haus: klassisch ausgebildet, spielt nach sehr gutem Gehör, braucht die App
  nicht.

---

## 2. Rahmen

| Thema | Entscheidung (15.12.2026) | Weiche, die jetzt gestellt wird |
|---|---|---|
| **Instrumente** | nur sechssaitige Gitarre; andere Instrumente (Bass, Ukulele …) erst bei Bedarf | Saitenzahl und Stimmung sind Daten, nicht fest „6“ im neuen Code, damit es später ohne Umbau geht |
| **Sprache** | Deutsch; Englisch erst bei Bedarf | Alle Oberflächentexte (Knöpfe, Überschriften, Hinweise) stehen an einer Stelle (Texttabelle), nicht verstreut im Code; Inhalte liegen schon in `docs/*.md` |
| **Geräte** | Laptop und iPad; Handy später für schnelles Nachschlagen eines Akkords | Die Skizze der neuen Ordnung berücksichtigt schmale Bildschirme mindestens für das Nachschlagen; keine eigene Handy-App, dieselbe Web-App |
| **Linkshänder** | vorsehen, noch nicht umsetzen (Andreas kann es selbst nicht im Gebrauch testen) | Das Griffbrett wird über **eine** Umrechnung „Bund/Saite → Bildschirmposition“ gezeichnet, ohne feste Annahme „links ist der Sattel“; dann ist die Spiegelung später eine Einstellung. Ob die Spiegelung *richtig aussieht*, kann jeder prüfen; ob sie *gut zu bedienen* ist, nur ein Linkshänder |
| **Klang** | heute synthetisch (Karplus-Strong, Klavier selbst erzeugt); Samples für Gitarre und Klavier in einer eigenen Umbau-Stufe (entschieden 15.12.2026). Samples sind mehrere MB groß, dafür wird die App auf mehrere Dateien umgestellt (getrennt entwickeln, mit Samples ausliefern, offline über den Service Worker); freie Lizenz mit Namensnennung in der App; synthetischer Klang bleibt als Rückfall | Die gesamte Klangerzeugung läuft über **eine** Stelle (ein „Instrument“, das Töne mit Zeitpunkt, Dauer und Lautstärke spielt); Abspielen, Mitleuchten, Tempo, Akkordfolge und später Metronom und Begleitung sprechen nur mit ihr. Ob dahinter der synthetische Klang oder Samples stecken, merkt der Rest der App nicht |
| **P4 Erklärer** | vorsehen, nicht ausarbeiten | (1) Der Zustand der Ansicht (Akkord, Griff, Skala, Position, Akkordfolge, Ansichtsstufe) lässt sich als kurze Beschreibung speichern und wiederherstellen – Grundlage für einen späteren Link zum Weitergeben; nützt sofort, weil die App nach dem Neuladen dort weitermacht. (2) Die Oberfläche trennt Bedienung und Anzeige, damit ein späterer Vorführmodus die Bedienung einfach ausblenden kann |

Begründung der Weichen: Später nachziehen ist billig, wenn diese drei Dinge beim Umbau der
Oberfläche gleich richtig angelegt werden; nachträglich wären sie mühsam (Suche nach jedem
festen Text und jeder festen „6“ im Code, Layout ein zweites Mal umbauen).

---

## 3. Offene Fragen

- (keine)

---

## 4. Anforderungen

### Übergreifend

- **A-01 Fließend umschalten.** Ich möchte jederzeit mit einem Tipp zwischen einfacher,
  praktischer und ausführlicher Darstellung wechseln (Anfänger / ohne Theorie / mit Theorie),
  ohne dass mein Akkord, mein Griff, meine Skala oder meine Akkordfolge verloren gehen – damit
  ich die Theorie nur dann sehe, wenn ich sie gerade brauche. (Andreas, 15.12.2026)
- **A-02 Metronom überall (Soll).** Ich möchte in jeder Ansicht ein Metronom einschalten können
  (Klick im gemeinsamen Tempo, Betonung auf der Eins), damit ich zu jeder Übung im Takt üben
  kann. (Andreas, 15.12.2026)
- **A-03 Ein Tempo für alles (Muss).** Ich möchte, dass der vorhandene gemeinsame Tempo-Regler für
  alles gilt, was im Takt läuft – Skala, Arpeggio, Akkordfolge, Backing Tracks, Begleitfiguren
  und Metronom –, damit ich mein Übungstempo nur einmal einstelle. (Andreas, 15.12.2026)
- **A-04 Natürlicher Klang (Soll).** Ich möchte, dass Gitarre und Klavier natürlich klingen, damit
  Üben mit Begleitung Spaß macht. (Andreas, 15.12.2026; Umsetzung mit Samples, siehe Rahmen „Klang“)
- **A-05 Rhythmus in der Akkordfolge (Muss, spätestens für Backing Tracks).** Ich möchte festlegen,
  wie lange ein Akkord im Takt dauert (z. B. nur die erste Viertel), andere Taktarten (3/4, 6/8)
  nutzen und ein Lied in Teile (Strophe, Refrain) mit Wiederholungen und Stopps gliedern, damit
  Begleitung und Backing Tracks zum Lied passen. (Andreas, 15.12.2026) Stufen: Dauer je Akkord im
  Datenformat sofort (Umbau Stufe 3); Punkt-Schreibweise `| C . . G |` und 3/4, 6/8 mit dem
  Metronom (Stufe 4); Teile, Wiederholungen, Stopps mit den Backing Tracks

### Je Person

Einstufung: **Muss** = ohne das taugt die Ansicht für diese Person nicht; **Soll** = wichtig,
aber nicht für den ersten Schritt; **Später** = vorgemerkt.

#### P2 – Anfänger (vom Chat vorgeschlagen, von Andreas am 15.12.2026 bestätigt)

*Akkorde nachschlagen und greifen*
- **B-01 Muss:** Ich möchte einen Akkord über seinen Namen finden (eintippen oder aus einer Liste
  der gängigen Akkorde antippen), damit ich ihn sofort greifen kann.
- **B-02 Muss:** Ich möchte zuerst nur einfache Griffe sehen (offene Akkorde ohne Barré),
  schwerere Varianten nur auf Wunsch, damit ich nicht überfordert werde.
- **B-03 Muss:** Ich möchte sehen, welcher Finger wohin gehört und welche Saiten nicht gespielt
  werden, damit ich den Griff richtig lerne.
- **B-04 Soll:** Ich möchte den Griff als senkrechtes Griffbild wie in Liederbüchern sehen, damit
  ich ihn wiedererkenne (die App zeigt das Griffbrett heute quer).
- **B-05 Soll:** Ich möchte bei schweren Akkorden eine leichtere Ersatzform angeboten bekommen
  (z. B. „kleines F“ statt Barré-F), damit ich das Lied trotzdem spielen kann.

*Hören und vergleichen*
- **B-06 Muss:** Ich möchte den Akkord anhören, damit ich vergleichen kann, ob mein Griff richtig
  klingt. (vorhanden)

*Lieder begleiten*
- **B-07 Muss:** Ich möchte die Akkorde eines Liedes eintippen (z. B. „Am F C G“ vom Liedblatt) und
  alle Griffbilder nebeneinander sehen, damit ich das Lied üben kann.
- **B-08 Soll:** Ich möchte schwierige Lieder mit dem Kapodaster in leichte Griffe umrechnen
  lassen, damit ich in der Tonart spielen kann, die zu meiner Stimme passt.
- **B-09 Soll:** Ich möchte einen Akkordwechsel üben (zwei Akkorde langsam im Wechsel
  vorgespielt, Tempo steigerbar), damit die Wechsel flüssig werden.
- **B-10 Soll:** Ich möchte einfache Schlagmuster sehen und hören (wann ab-, wann aufgeschlagen
  wird), damit ich nicht nur greifen, sondern auch begleiten kann.

*Bedienung*
- **B-11 Muss:** Ich möchte wenige, große Bedienelemente und keine Fachbegriffe ohne Erklärung,
  damit ich mich ohne Vorwissen zurechtfinde.
- **B-12 Soll:** Ich möchte einen Akkord auch schnell auf dem Handy nachschlagen können (nicht
  jetzt gebaut, aber die Ansicht muss dafür taugen, siehe Rahmen).

*Bewusst draußen*
- **B-13 Später:** Stimmgerät (ginge im Browser über das Mikrofon; es gibt gute kostenlose
  Stimm-Apps).

#### P3 – Fortgeschrittener / Bandgitarrist (vom Chat vorgeschlagen, von Andreas am 15.12.2026 bestätigt: „Es wird sich nachher in der Praxis zeigen.“)

*Griffe, die in der Band funktionieren*
- **C-01 Muss:** Ich möchte zu jedem Akkord (auch F9, E7♯9, D/F♯) schnell einen Griff finden,
  damit ich im Probenraum nicht suchen muss.
- **C-02 Muss:** Ich möchte Griffe nach Klang und Lage auswählen (hell auf den hohen Saiten, voll,
  ohne tiefen Grundton, weil der Bass ihn spielt), damit der Griff in den Bandsound passt.
- **C-03 Muss:** Ich möchte beim Akkordwechsel den Griff angeboten bekommen, der nah an meinem
  vorigen liegt, damit ich nicht über den Hals springen muss.
- **C-04 Soll:** Ich möchte einen Griff, den mir jemand zeigt, eingeben und benennen lassen, damit
  ich weiß, was ich spiele. (vorhanden)

*Solo über die Akkorde*
- **C-05 Muss:** Ich möchte zu jedem Akkord sehen, welche Töne in meiner Lage gut klingen
  (Zieltöne hervorgehoben), ohne Skalennamen lernen zu müssen, damit ich über wechselnde Akkorde
  solieren kann.
- **C-06 Soll:** Ich möchte zu einer Akkordfolge einen Backing Track abspielen lassen, damit ich
  das Solo üben kann.

*Songs vorbereiten*
- **C-07 Muss:** Ich möchte die Akkordfolge eines Songs eingeben und die Griffe in einer Lage
  durchschalten, damit ich den Song vorbereiten kann.
- **C-08 Soll:** Ich möchte die ganze Folge mit einem Tipp transponieren (z. B. wenn die Sängerin
  höher singen will), damit ich nicht umrechnen muss.
- **C-09 Soll:** Ich möchte typische Begleitfiguren eines Stils (Funk, Rock, Reggae …) sehen und
  hören, damit ich stilecht begleite.

*Bedienung*
- **C-10 Muss:** Ich möchte mit wenigen Tipps zum Ergebnis kommen, ohne Scrollen, auf dem iPad gut
  lesbar, weil es im Probenraum schnell gehen muss.

*Später*
- **C-11 Später:** Ich möchte die Akkordfolgen meiner Songs mit meiner Setlist verknüpfen, damit
  ich auf der Bühne zu jedem Song die Griffe habe (Verbindung zum Setlist-Tool).

#### P1 – Umsteiger von Akustik- auf E-Gitarre (vom Chat vorgeschlagen, von Andreas am 15.12.2026 bestätigt und ergänzt)

*Das Griffbrett erarbeiten*
- **D-01 Muss:** Ich möchte eine Skala über den ganzen Hals und in einzelnen Positionen
  (CAGED-Boxen, 3 Töne pro Saite) sehen und anhören, damit ich mir den Hals Stück für Stück
  erschließe. (vorhanden)
- **D-02 Muss:** Ich möchte sehen, wie Akkordgriffe und Skalenboxen zusammenhängen, damit ich
  Akkorde und Solo als ein System verstehe. (vorhanden)
- **D-03 Soll:** Ich möchte Töne auf dem Griffbrett finden üben („Wo liegt das C auf der
  G-Saite?“, antippen, Rückmeldung), damit ich den Hals wirklich kenne. (neu; Andreas: „Gute Idee!“)
- **D-04 Soll:** Ich möchte Dreiklänge über den ganzen Hals sehen, auf je drei benachbarten
  Saiten und in allen Umkehrungen, **farblich voneinander getrennt**, damit ich die einzelnen
  Formen leicht auseinanderhalte und Akkorde überall spielen kann. (neu; Farbe: Wunsch von Andreas)

*Solospiel*
- **D-05 Muss:** Ich möchte über eine Akkordfolge solieren und zu jedem Akkord die Zieltöne in
  meiner Box sehen, während die Folge läuft, damit ich die Akkordwechsel hörbar machen lerne.
  (teilweise: Überlagerung vorhanden, Akkordfolge im PR)
- **D-06 Muss:** Ich möchte Licks und Phrasen als Beispiele sehen und hören, nach Stilen geordnet,
  im Tempo und auf dem Griffbrett mitleuchtend, damit ich Material zum Nachspielen und Abwandeln
  habe – und die Sammlung soll nach und nach wachsen (Vorschlag dazu im Chat 15.12.2026, siehe
  Idee „Licks und Begleitfiguren“). (neu)
- **D-07 Soll:** Ich möchte E-Gitarren-Techniken erklärt bekommen (Bending, Vibrato, Slides,
  Hammer-on, Pull-off, Dämpfen) mit Beispiel, damit meine Töne wie E-Gitarre klingen. (neu,
  Nachschlagewerk)
- **D-08 Soll:** Ich möchte zu einer Akkordfolge einen Backing Track abspielen, damit ich das
  Solospiel unter echten Bedingungen übe. (wie C-06)

*Theorie verstehen*
- **D-09 Muss:** Ich möchte zu jedem Akkord und jeder Skala erklärt bekommen, warum sie
  zusammenpassen, damit ich nicht nur Muster auswendig lerne. (vorhanden)
- **D-10 Muss:** Ich möchte aus der App direkt ins Nachschlagewerk springen („mehr dazu“), damit
  ich Hintergründe vertiefen kann, ohne zu suchen. (Verknüpfung fehlt)
- **D-11 Soll:** Ich möchte Intervalle und Stufen auf dem Griffbrett sehen statt Tonnamen.
  (vorhanden; Andreas: „gut, so wie es ist“)

*Üben organisieren*
- **D-12 Soll:** Ich möchte **mehrere Übungen** (Akkordfolge, Skala, Position, Tempo) unter einem
  Namen speichern und jede später genau so wieder aufrufen, weil ich oft an mehreren Stücken
  parallel übe. (Andreas: mehrere, nicht nur eine)
- **D-13 Später:** Gehörbildung (Intervalle, Akkordtypen am Klang erkennen).
- **D-14 Später:** Übungsplan oder Fortschritt.

#### Andreas' erste Beispiele (aus `IDEEN.md`) und wo sie stehen

| Beispiel | Anforderung |
|---|---|
| „Wie kann ich einen F2 greifen?“ | B-01, C-01 |
| „Die Band spielt hier einen F2, was kann ich solotechnisch machen?“ | C-05 |
| „Ich spiele Akustikgitarre und brauche nur die Lagerfeuerakkorde.“ | B-02 |
| „… Griff für einen F9, der hell auf meiner Stratocaster klingt.“ | C-02 |
| Backing Tracks mit den üblichen Akkorden je Niveau | C-06, B-02/B-05 (Anfänger), C-03 (Fortgeschrittene) |
| Typische Begleitfiguren eines Stils lernen | C-09 |

---

## 5. Abgleich mit dem Ist-Stand (Schritt 3)

Vom Chat vorbereitet am 15.12.2026 aus Code und README (Stand: Branch mit der Akkordfolge, PR
offen). Zeichen: ✅ vorhanden · ◐ teilweise · ✗ fehlt · ⚠ steht im Weg (heutige Lösung
widerspricht der Anforderung).

### Übergreifend

| Nr. | Kurz | Stand | Bemerkung |
|---|---|---|---|
| A-01 | fließend umschalten | ✗ | Es gibt keine Ansichtsstufen; alles ist immer sichtbar. Nur die Erklär-Bereiche sind aufklappbar |
| A-02 | Metronom überall | ✗ | |
| A-03 | ein Tempo für alles | ◐ | Skala, Arpeggio, Akkordfolge teilen das Tempo; Metronom und Backing Tracks gibt es noch nicht |

### P2 – Anfänger

| Nr. | Kurz | Stand | Bemerkung |
|---|---|---|---|
| B-01 | Akkord über Namen finden | ◐ | Eingabe per Name vorhanden (sehr mächtig); **Liste gängiger Akkorde zum Antippen fehlt** |
| B-02 | zuerst einfache Griffe | ◐ | neuer Akkord startet bei „offen–4.“ mit dem ersten Griff; ungewohnte Griffe eingeklappt. Es fehlt eine Auswahl „nur Lagerfeuergriffe“ |
| B-03 | welcher Finger wohin | ✗ | Die App zeigt Bünde, keine Fingernummern |
| B-04 | senkrechtes Griffbild | ✗ | nur das quer liegende Griffbrett |
| B-05 | leichtere Ersatzform | ✗ | |
| B-06 | anhören | ✅ | Anschlag, Arpeggio, Gitarre/Klavier |
| B-07 | Lied eintippen, Griffbilder nebeneinander | ◐ | Akkordfolge (PR): Eingabe und Durchschalten ja, aber Akkordnamen statt Griffbilder nebeneinander |
| B-08 | Kapodaster | ✗ | 11 Stimmungen, aber kein Kapo |
| B-09 | Akkordwechsel üben | ◐ | mit der Akkordfolge (zwei Akkorde, Tempo) möglich, aber kein eigener Übungsmodus |
| B-10 | Schlagmuster | ✗ | |
| B-11 | wenige große Elemente, keine Fachbegriffe | ⚠ | Die heutige Oberfläche ist dicht und fachsprachlich (Baukasten, Basston, Optionstöne, Überlagerung …) |
| B-12 | Handy-tauglich | ✗ | Oberfläche nicht für schmale Bildschirme angelegt |
| B-13 | Stimmgerät | – | Später |

### P3 – Fortgeschrittener / Bandgitarrist

| Nr. | Kurz | Stand | Bemerkung |
|---|---|---|---|
| C-01 | Griff zu jedem Akkord | ✅ | Namenserkennung und Griffsuche sind die Stärke der App |
| C-02 | Griffe nach Klang/Lage | ◐ ⚠ | Lage und Basston filterbar. **Aber:** Die Griffregeln verlangen den Grundton und mindestens 4 Saiten, der tiefste Ton ist der Bass – Griffe ohne Grundton („der Bass spielt ihn“) und kleine Griffe auf 3 hohen Saiten sind damit ausgeschlossen |
| C-03 | Griff nah am vorigen | ◐ ⚠ | in der Akkordfolge vorgesehen, aber die Box-Kopplung hat Vorrang (Befund beim Test 14./15.12.) |
| C-04 | Griff benennen | ✅ | „Griff eingeben“ mit Deutungen |
| C-05 | Zieltöne pro Akkord in meiner Lage, ohne Skalennamen | ◐ ⚠ | Überlagerung zeigt Skala und Akkordtöne. **Aber:** Man muss im anderen Reiter eine Skala mit Namen wählen – das ist genau die Theorie, die P3 nicht will |
| C-06 | Backing Track | ◐ | Akkordfolge spielt einen Anschlag je Akkord; Stile fehlen |
| C-07 | Folge eingeben, in einer Lage durchschalten | ◐ ⚠ | Akkordfolge (PR); Griffwahl siehe C-03 |
| C-08 | ganze Folge transponieren | ✗ | nur Vorlagen auf einen Grundton setzen |
| C-09 | Begleitfiguren eines Stils | ✗ | Idee „Licks und Begleitfiguren“ |
| C-10 | wenige Tipps, ohne Scrollen | ⚠ | wie B-11 |
| C-11 | Setlist | – | Später |

### P1 – Umsteiger

| Nr. | Kurz | Stand | Bemerkung |
|---|---|---|---|
| D-01 | Skala ganzer Hals, Positionen, hören | ✅ | |
| D-02 | Griffe ↔ Boxen | ✅ | CAGED-Namen, Kopplung |
| D-03 | Töne finden üben | ✗ | |
| D-04 | Dreiklänge über den Hals, farbig getrennt | ✗ ⚠ | Basston-Filter liefert Umkehrungen, aber die Regel „mindestens 4 Saiten“ schließt Dreiklänge auf 3 Saiten aus |
| D-05 | Zieltöne beim Solieren über eine Folge | ◐ | Überlagerung + Akkordfolge (PR) |
| D-06 | Licks nach Stilen, wachsend | ✗ | |
| D-07 | E-Gitarren-Techniken | ✗ | Nachschlagewerk |
| D-08 | Backing Track | ◐ | wie C-06 |
| D-09 | erklärt, warum es passt | ✅ | Akkord erklärt, Skala erklärt, Akkordlehre |
| D-10 | Sprung ins Nachschlagewerk | ✗ | |
| D-11 | Intervalle statt Tonnamen | ✅ | |
| D-12 | mehrere Übungen speichern | ◐ | Akkordfolgen speichern (PR); Skala, Position, Tempo gehören noch nicht dazu |
| D-13, D-14 | Gehörbildung, Übungsplan | – | Später |

### Heutige Funktionen ohne eigene Anforderung

Kandidaten für die Experten-Ansicht (nicht streichen, aber nicht für alle sichtbar):
- **Baukasten** (Dreiklang, Quinte, Sexte/Septime, Optionstöne, Fremdbass) – mächtig, aber keine
  Person braucht ihn zum Nachschlagen
- **Töne eingeben** (Akkord aus Tönen bestimmen)
- **Regeln** (wie Namen und Griffe berechnet werden)
- **Akkordlehre** (dient D-09, überschneidet sich mit dem Nachschlagewerk)
- **Basston-Filter** (Umkehrungen; dient teilweise C-02 und D-04)
- Einstellungen, die in ein Einstellungsmenü gehören: **Stimmung** (11), **Bundzahl**, **deutsche
  Tonnamen**, **Beschriftung Töne/Intervalle**

Bleiben in allen Ansichten nützlich: **★/✕-Bewertung** (eigene Lieblingsgriffe), **Anhören**,
**Mitleuchten**.

### Erkenntnisse

1. **Der Kern trägt.** C-01, C-04, D-01, D-02, D-09, D-11, B-06 sind voll vorhanden – genau die
   aufwendigen Teile (Namenserkennung, Griffsuche, Skalen, Positionen, Erklärungen, Klang).
2. **Die größte Lücke ist P2.** Fast alle Anfänger-Anforderungen fehlen oder stehen im Weg
   (Fingersatz, senkrechtes Griffbild, Ersatzformen, Kapo, Schlagmuster, einfache Oberfläche).
3. **Vier Stellen stehen im Weg (⚠)** und müssen in der neuen Ordnung gelöst werden:
   - die Box-Kopplung gegen die Griffwahl in der Akkordfolge (C-03, C-07)
   - die festen Griffregeln (Grundton Pflicht, mindestens 4 Saiten) gegen Band-Griffe ohne
     Grundton (C-02) und Dreiklänge auf 3 Saiten (D-04) – Vorschlag: **Griffstile** als Daten
     (z. B. „Lagerfeuer“, „Standard“, „Band“, „Dreiklänge“), jeder mit eigenen Regeln
   - die Überlagerung mit Skalenwahl im anderen Reiter gegen „Zieltöne ohne Theorie“ (C-05)
   - die dichte Oberfläche gegen A-01, B-11, C-10
4. **Die Akkordfolge (PR)** ist als Baustein brauchbar (Eingabe, Vorlagen, Speichern,
   Datenformat); zu klären ist nur ihre Griffwahl – das ergibt sich aus Punkt 3.

---

## 6. Neue Ordnung (Schritt 4)

### Grundgerüst (von Andreas bestätigt 15.12.2026)

Vier Einstiege nach Aufgaben statt der Reiter „Skalen“ und „Akkorde“:

1. **Akkord nachschlagen** (P2, P3): Name eintippen oder aus einer Liste gängiger Akkorde
   antippen; Griffbild, Fingersatz, leichtere Ersatzform, anhören. Griffstil wählbar
   (Lagerfeuer, Standard, Band, Dreiklänge – Griffstile als Daten, je mit eigenen Regeln).
2. **Lied / Akkordfolge** (alle): Folge eintippen, Griffbilder nebeneinander, durchschalten,
   Kapo, transponieren, Backing Track. Schalter „Zieltöne zeigen“: passende Töne je Akkord, die
   Skala wählt die App; der Skalenname erst in der Stufe „Alles“. Griffwahl: nah am vorigen Griff.
3. **Griffbrett lernen** (P1): Skalen, Positionen, Dreiklänge über den Hals, Töne finden üben.
   Nur hier gibt es die Kopplung Box → Griff.
4. **Nachschlagen** (alle): das Nachschlagewerk; die Erklärungen der anderen Einstiege verlinken
   dorthin.

Immer sichtbar:
- Leiste unten: Tempo, Metronom, Abspielen (A-02, A-03)
- Ansichtsstufe oben: Einfach / Mehr / Alles, gilt für die ganze App, gespeichert (A-01). In
  „Alles“: Baukasten, Töne eingeben, Basston-Filter, Regeln
- Einstellungen (Zahnrad): Stimmung, Bundzahl, deutsche Tonnamen, Beschriftung, später Linkshänder

„Akkord nachschlagen“ und „Lied / Akkordfolge“ bleiben getrennt, obwohl ein Akkord technisch eine
Folge mit einem Akkord ist: der einfachste Fall für P2 soll einfach bleiben.

Tabulatur (entschieden 15.12.2026): Licks und Begleitfiguren erscheinen zusätzlich als Tab, aus
denselben Daten wie auf dem Griffbrett (je Note Saite, Bund, Dauer, Technik h/p/slide/b/~).
Unter der Tab Rhythmus mit Notenhälsen; beim Abspielen läuft eine Markierung durch die Tab, die
Töne leuchten auf dem Griffbrett mit. Ort: „Griffbrett lernen“ (Licks) und „Lied / Akkordfolge“
(Begleitfiguren). Schlagmuster (B-10) nicht als Tab, sondern als Pfeile ↓↑ im Takt-Raster.
Licks als eigene, stiltypische Licks anlegen (keine Licks aus bestimmten Songs).

Skizze: für iPad quer und Laptop, schmal zusammenschiebbar (Handy später).

Griffbild Finger/Ton (entschieden 15.12.2026): Umschalter „Im Griffbild zeigen: Finger | Ton“. Bei
„Ton“ sind die Töne nach ihrer Rolle gefärbt und beschriftet: 1 Grundton orange, 3 Terz blau,
5 Quinte grün, 7 Septime violett. Dieselben Farben gelten für die Akkordtöne bei den Zieltönen und
für die Dreiklänge über den Hals (damit ist D-04 geklärt: Farbe je Akkordton, nicht je Form).
Die Beschriftung 1/3/5/7 steht immer mit drin, damit man die Rollen nicht nur an der Farbe erkennt.

Skizze, erster Entwurf (15.12.2026): https://claude.ai/artifact/6RtvUEwqQXit24FZnwotMS – drei
Bildschirme (Akkord · Einfach, Lied / Akkordfolge · Einfach, Griffbrett lernen · Mehr); Durchsicht
durch Andreas offen.

### Ansichtsstufen im Einstieg „Akkord“ (entschieden 15.12.2026)

| Ansicht | zeigt |
|---|---|
| Einfach | Namen eintippen, Liste der gängigen Akkorde, Griffstil (Lagerfeuer / Standard), senkrechtes Griffbild mit Finger/Ton, leichte Form, andere Fingersätze, Anhören, weitere Griffe |
| Mehr | dazu Griffbrett, Griffliste mit Lage-Filter, ★/✕, Überlagerung, Akkord erklärt |
| Alles | dazu Baukasten, Töne eingeben, Griff eingeben, Basston-Filter, Akkordlehre, Regeln |

Fingersatz fest hinterlegt in `docs/griffe-gaengig.md` (nicht berechnet). Neue Nutzer starten in
„Einfach“.

### Einstieg „Lied“ (entschieden 15.12.2026, Umbau Stufe 3)

- Kapo nach Variante A: Eingegeben wird, was klingt; die App zeigt mit Kapo die Griffe, die man
  greift, und schlägt eine Kapo-Lage mit möglichst vielen gängigen Griffen vor. „Kapo 2: C F G“ am
  Anfang der Eingabe rechnet Liederbuch-Angaben in klingende Akkorde um.
- Zieltöne: Akkordtöne in den Rollenfarben, die übrigen Töne der Skala als Ring, im Lage-Bereich des
  Griffs. Skala automatisch: Pentatonik der Tonart, beim Blues Moll-Pentatonik mit Blue Note;
  Skalenname nur in „Alles“.
- Schlagmuster (B-10) kommt mit der Umbau-Stufe „Klang“.
- Ansichtsstufen: Einfach = Eingabe, Vorlagen, Tonart, Kapo, Griffbilder, Abspielen, Speichern;
  Mehr = dazu Griffbrett, Zieltöne, Tonart korrigieren; Alles = dazu Griffliste, Filter, Skalenname.

### Metronom und Taktarten (entschieden 17.12.2026, Umbau Stufe 4)

- Metronom in der Fußleiste überall, mit Schlaganzeige, Vorzähler (Standard an, auch für Backing
  Tracks) und „Tap“ zum Tempo-Tippen.
- Taktarten allgemein als Daten (Zähler, Notenwert, Gruppierung), nicht als feste Liste – für
  Stücke wie „Money“ (7/4) oder „Take Five“ (5/4). Taktwechsel im Stück per Vermerk `[3/4]` in der
  Folge (z. B. „Golden Brown“).
- Tempo zählt bei x/4 Viertel, bei 6/8, 9/8, 12/8 punktierte Viertel, bei übrigen x/8 Achtel.
- Dauer je Akkord in der Folge per Punkt-Schreibweise `| C . . G |`.

### Klang (entschieden 17.12.2026, Umbau Stufe 5)

- Instrumente: Akustikgitarre (Stahlsaiten), E-Gitarre, Klavier; Nylon vorerst nicht.
- Erst sparsame Klangsätze; höhere Qualität als nachladbarer Satz vorgesehen.
- Eigene Aufnahmen von Andreas (Gitarre über den Kemper) werden fester Bestandteil: Anleitung
  `docs/eigene-samples.md`, Werkzeug zum Einbauen.
- Schlagmuster (B-10) und Shuffle gehören in diese Stufe.
- Schlagmuster (B-10): Zeichen `↓`/`D`, `↑`/`U`, `–` Luftschlag, `x` gedämpft, `>` betont, tiefe und hohe
  Saiten getrennt; Raster in Achteln oder Sechzehnteln; Vorlagen nach Artikel 9 „Rhythmus und Groove“
  (Andreas, 22.12.2026).
- E-Gitarre aus tonejs-instruments bleibt (Herkunft Karoryfer nicht eindeutig; vor einer kommerziellen
  Nutzung prüfen oder durch eigene Aufnahmen ersetzen). Salamander-Klavier steht unter CC BY 3.0, nicht
  gemeinfrei.

### Danach geplant (entschieden 22.12.2026)

- **Begleitfigur Boogie:** Quinte – Sexte bzw. Quinte – Sexte – Septime – Sexte über dem Grundton, wandert
  mit der Folge, gerade oder Shuffle; Figuren als Daten (Grundlage für Bass und weitere Figuren).
- **Backing Tracks** in drei Teilstufen: Bass, Schlagzeug, Stil und Mischpult (C-06, D-08, Rest von A-05:
  Teile, Wiederholungen, Stopps).
- Danach „Akkordtypen: eine Tabelle der Grundformen“ (Umbau im Inneren), dann Stufe 6 „Griffbrett lernen“.

## 7. Stand der Umsetzung

Laufend nachgeführt vom Chat; der Abgleich in Abschnitt 5 bleibt als Stand vom 15.12.2026 stehen.
Zeichen: ✓ umgesetzt, ◐ teilweise, ✗ offen.

| Anforderung | Stand | wodurch |
|---|---|---|
| A-03 Ein Tempo für alles | ✓ | Metronom mit Taktarten, Vorzähler, Tap, Tempo 40–300 (Stufe 4, PR #15); Schlagmuster im selben Tempo (5b) |
| A-04 Natürlicher Klang | ✓ | Samples für Akustikgitarre, E-Gitarre, Klavier, offline (5a, PR #19); eigene Aufnahmen über ein Werkzeug (5c, PR #22; Probeeinbau folgt) |
| A-05 Rhythmus in der Akkordfolge | ◐ | Dauer je Akkord (Punkt-Schreibweise), Taktwechsel `[3/4]` (Stufe 4); Teile, Wiederholungen, Stopps folgen mit den Backing Tracks (BT-3) |
| B-10 Schlagmuster | ✓ | Raster ↓↑ in Achteln oder Sechzehnteln, `x`, `>`, tiefe/hohe Saiten, sieben Vorlagen, eigene Eingabe, gerade/Shuffle (5b, PR #21) |
| C-06 / D-08 Backing Track | ◐ | Folge spielt mit Schlagmuster und Shuffle (5b); Begleitfigur Boogie, Bass, Schlagzeug, Mischpult geplant |
