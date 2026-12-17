# Musiktheorie – Fragen und Antworten

Gesammelte Theoriefragen aus dem Chat (Wendung „Theorie:“, siehe
`cad_tools/docs/sitzungsende.md`). Je Frage: Datum, Frage, Kurzantwort. Nach Themen sortiert.

## Akkorde

### Was ist ein D°-Akkord? (06.12.2026)

Ein verminderter Dreiklang: **D – F – As** (Grundton, kleine Terz, verminderte Quinte).
Klingt angespannt und will sich auflösen. Manche Leadsheets meinen mit „°“ allerdings den
verminderten Septakkord **D°7**: D – F – As – Ces (klingt wie H). Welcher gemeint ist, ergibt
sich im Zweifel aus dem Zusammenhang im Song.

### Was ist der Unterschied zwischen Csus4 und F2? (06.12.2026)

Das hängt davon ab, was „F2“ meint, denn die Schreibweise ist nicht eindeutig:

- **Csus4** = C – F – G
- **F2 als Fsus2** = F – G – C: **dieselben drei Töne** wie Csus4. Der Unterschied liegt nur
  darin, welcher Ton als Grundton gilt und im Bass liegt.
- **F2 als Fadd2 / Fadd9** = F – A – C – G: mit Terz (A), klingt eindeutig nach Dur und hat mit
  Csus4 wenig zu tun.

Im Pop werden „F2“ und „Fsus2“ oft gleich verwendet. Im Skalen-Programm unter „Töne eingeben“
`C F G` eingeben: Es schlägt beide Namen vor.

### Was ersetzt ein sus-Akkord? (07.12.2026)

Frage: Ersetzt ein sus-Akkord den nächsthöheren Ton der Tonleiter durch den angegebenen Ton,
sus2 also die Terz durch die Sekunde?

Fast: Ein sus-Akkord ersetzt **immer die Terz**, nicht den „nächsthöheren“ Ton. Die Zahl sagt,
womit sie ersetzt wird:

- **sus2:** Terz → große Sekunde (liegt **unter** der Terz). Csus2 = C – D – G
- **sus4:** Terz → reine Quarte (liegt **über** der Terz). Csus4 = C – F – G

Ohne Terz ist der Akkord weder Dur noch Moll, er klingt offen bzw. „schwebend“ (sus =
*suspended*, vorgehalten). Klassisch ist die Quarte ein Vorhalt, der sich in die Terz auflöst
(Csus4 → C).

Abgrenzung: Bei **add** bleibt die Terz erhalten und der Ton kommt dazu (Cadd9 = C – E – G – D).
Nebenbei: Csus2 (C – D – G) hat dieselben Töne wie Gsus4 (G – C – D).

### C9 oder Cadd9 – ist die Septime dabei? (07.12.2026)

Ja, bei C9 ist die Septime dabei, bei Cadd9 nicht:

- **C9** = C – E – G – B – D (Dur-Dreiklang, **kleine** Septime, None)
- **Cadd9** = C – E – G – D (ohne Septime)
- **Cmaj9** = C – E – G – H – D (**große** Septime)
- **Cm9** = C – Es – G – B – D

Logik: Akkorde werden in Terzen geschichtet (1, 3, 5, 7, 9, 11, 13). Steht eine Zahl ab 9 allein,
sind die Töne darunter mitgemeint (C13 enthält auch Septime und meist None). „add“ heißt: nur
dieser eine Ton kommt dazu. Auf der Gitarre fällt bei C9 oft die Quinte weg, Terz und Septime
bleiben.

### Wenn „maj“ Dur ist, was ist dann die große Septime? (07.12.2026)

„maj“ heißt im Akkordsymbol **nicht** „Dur“. Dur ist der Buchstabe allein: **C** = C-Dur.
„maj“ (auch `Δ`, `M`) bezieht sich immer auf die **Septime**: maj7 = große Septime.

Grund für die Verwirrung: Englisch *major* heißt beides, „Dur“ und „groß“ (*major third* = große
Terz, *major seventh* = große Septime). Der Dur-Dreiklang heißt *major*, weil er die große Terz hat.

| Symbol | Dreiklang | Septime | Töne |
|---|---|---|---|
| C7 | Dur | klein | C – E – G – B |
| Cmaj7 (CΔ7, CM7) | Dur | **groß** | C – E – G – H |
| Cm7 (Cmin7, C-7) | Moll | klein | C – Es – G – B |
| Cm(maj7) | Moll | **groß** | C – Es – G – H |

Merkregel: Steht nichts dabei, ist die Septime **klein**. „maj“ macht sie groß, „m“ (klein
geschrieben) macht den Dreiklang zu Moll. Achtung: `CM7` (großes M) = Cmaj7, `Cm7` (kleines m) =
C-Moll mit kleiner Septime.

Deutsch/Englisch: Englisch B♭ = deutsch **B**, englisch B = deutsch **H**.

### Sind in einem C13 alle Töne der C-Dur-Tonleiter enthalten? (07.12.2026)

Theoretisch sind alle sieben Töne einer Tonleiter enthalten, aber **nicht die von C-Dur**:

| Stufe | 1 | 3 | 5 | ♭7 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|---|
| C13 | C | E | G | **B** | D | F | A |

C13 hat die **kleine** Septime B (wie C7). Die sieben Töne sind damit **C-Mixolydisch** (= die
Töne von F-Dur), nicht C-Dur. Alle Töne von C-Dur (mit H) hätte **Cmaj13**: C – E – G – H – D – F – A.

Praxis: Die **11 (F) wird bei C13 weggelassen**, weil sie einen Halbton über der Terz E liegt
und sich mit ihr reibt (kleine None). Auch Quinte und oft die None fallen auf der Gitarre weg.
Wichtig sind Grundton, Terz, kleine Septime und die 13: C – E – B – A. Aus demselben Grund
nimmt man bei Cmaj13 statt F lieber Fis (♯11, lydisch).

Gegenprobe zur Terzschichtung: 1–3–5–7–9–11–13 ergibt alle sieben Buchstaben genau einmal,
deshalb ist ein vollständiger 13er-Akkord immer eine komplette Tonleiter.

### Gibt es eine eindeutige Regel von der Melodie zur Akkordfolge? (17.12.2026)

Anlass: In „Rhinestone Cowboy“ spielt Andreas an einer Stelle F – Dm – G, andere spielen
F – D – G. Beides klingt, aber anders.

**Kurz:** Es gibt Regeln, aber keine eindeutige Lösung.

1. **Der Melodieton soll zum Akkord passen, vor allem auf betonten Zählzeiten.** Ein Ton steckt in
   mehreren Akkorden (C ist in C, Am, F, Dm7 …), deshalb lässt schon ein einziger Ton mehrere
   Akkorde zu. Eine Melodie führt also nicht zwingend auf genau eine Akkordfolge.
2. **Nicht jeder Ton muss im Akkord stehen:** Töne auf unbetonten Zählzeiten sind oft
   Durchgänge; ein „falscher“ Ton auf der Eins, der sich auflöst, ist ein Vorhalt.
3. **Unter den passenden Akkorden entscheiden Funktion, Bass und Stil** – hier beginnt die
   künstlerische Freiheit.

**Das Beispiel** (angenommen in C-Dur): F ist IV, G ist V. **Dm** (IIm, leitereigen) führt weich
zum G. **D-Dur** ist die **Doppeldominante** (Dominante der Dominante): Sein Fis zieht als Leitton
stark zum G – deshalb klingt es heller und drängender. Beides geht, solange die Melodie dort kein
F auf einer betonten Zählzeit singt (es würde sich mit dem Fis reiben). Welche Fassung im Original
steht, ist nicht geprüft.

Harmonisierungsprogramme (regelbasiert oder mit maschinellem Lernen) liefern ebenfalls nur
wahrscheinliche Lösungen, nicht *die* Lösung. Vertiefung geplant: Artikel „Melodie und Akkord:
harmonisieren“ (`docs/wissen/README.md`).
