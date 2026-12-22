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
wahrscheinliche Lösungen, nicht *die* Lösung. Vertiefung: Artikel 10 „Melodie und Akkord:
harmonisieren“ (`docs/wissen/melodie-und-akkord.md`, 22.12.2026).

### Warum gibt es zwischen E und F (und H und C) keinen Zwischenton – und woher kommen Quinte, sieben Töne und Terzschichtung? (17.12.2026)

**Zuerst die Physik, dann die Namen.** Eine schwingende Saite klingt nicht nur mit ihrer
Grundfrequenz f, sondern zugleich mit den Obertönen 2f, 3f, 4f, 5f, 6f … Daraus ergeben sich die
einfachsten Frequenzverhältnisse: 2:1 (Oktave), 3:2 (Quinte), 4:3 (Quarte), 5:4 (große Terz),
6:5 (kleine Terz). Töne in solchen Verhältnissen teilen viele Obertöne und erzeugen kaum
Schwebungen – sie klingen konsonant (Erklärung nach Helmholtz; neuere Studien zeigen, dass auch
Klangfarbe und Gewohnheit mitspielen).

**Das Verhältnis 3:2 ist Physik, nur der Name „Quinte“ ist Konvention:** Er zählt die Stufen der
siebenstufigen Tonleiter (5. Ton). In einem System mit 53 Tönen hieße dasselbe Intervall anders, es
wäre aber immer noch 3:2.

**Warum 7 und 12 Töne:** Stapelt man reine Quinten (3:2), kommt man nie exakt auf eine Oktave
zurück, weil Potenzen von 3 nie Potenzen von 2 sind. Es gibt aber Stellen, an denen sich der Kreis
fast schließt: nach 5 Quinten (Pentatonik), nach 7 (die sieben Stammtöne, F–C–G–D–A–E–H), nach
12 (12 Quinten ≈ 7 Oktaven, Rest: das pythagoreische Komma, ca. 23,5 Cent), dann erst wieder nach
41 und 53 (53 Quinten ≈ 31 Oktaven, schon vom chinesischen Theoretiker Jing Fang im 1. Jh. v. Chr.
bemerkt). 12 ist der beste Kompromiss aus „Quinten fast rein“ und „Anzahl noch spielbar“. Aus den
12 Tönen nimmt eine Tonleiter 7 – mit ungleichen Schritten (Ganz- und Halbtöne), sodass jeder Ton
eine eigene Lage hat und man ein „Zuhause“ hört (Deutung des Chats). 7 und 12 sind nicht universal:
Andere Musikkulturen teilen anders (z. B. arabische Maqam-Musik mit Vierteltönen).

**Darum E–F und H–C:** Die Tonbuchstaben (seit etwa dem Jahr 1000: A B C D E F G) wurden für
die siebenstufige Leiter vergeben, die aus dem Quintenstapel entsteht und von Natur aus zwei
Halbtonschritte hat. Die übrigen fünf Töne kamen später als „abgeleitete“ Töne dazu (Cis, Es …,
schwarze Tasten). Auf der Gitarre gibt es diese Unterscheidung nicht: Jeder Bund ist ein Halbton.

**Warum Terzschichtung:** Der Dur-Dreiklang steckt in der Obertonreihe: der 4., 5. und 6. Oberton
stehen im Verhältnis 4:5:6 – Grundton, große Terz, Quinte. In der pythagoreischen Stimmung (nur
Quinten) war die große Terz aber 81:64 und galt als dissonant; erst als man sie als 5:4 stimmte
(spätes Mittelalter, Renaissance), wurde sie konsonant, und die Harmonie baute sich aus Terzen auf.
Terzschichtung ist dennoch nur eine Möglichkeit: Im Jazz gibt es Akkorde aus Quarten, in moderner
Musik Cluster.

**Ausprobieren auf der Gitarre (Flageolett):** Den Finger leicht über den Bund legen, nicht
drücken, anschlagen. 12. Bund = 2. Oberton (Oktave), 7. Bund = 3. Oberton (Oktave + Quinte),
5. Bund = 4. Oberton (zwei Oktaven), knapp vor dem 4. Bund = 5. Oberton (zwei Oktaven + große Terz).
Der Ton am 4. Bund klingt etwas tiefer als die gegriffene Terz: Die gleichstufige Stimmung macht die
große Terz 400 Cent breit, die reine Terz hat 386 Cent (Vertiefung: Artikel 11 „Stimmung
und Klang“, `docs/wissen/stimmung-und-klang.md`).

Quellen: Wikipedia (Pythagorean comma; 53 equal temperament; Major third), J. Baez (Tuning-
Notizen, Jing Fang), Plomp/Levelt 1965 und SFU Handbook for Acoustic Ecology (Konsonanz nach
Helmholtz), Nature Communications 2024 (Klangfarbe und Konsonanz), Bayerische Akademie der
Wissenschaften (Buchstabenreihe um 1000), Univ. of Connecticut (Terz 81:64 und 5:4).

### Warum nimmt man nicht sechs Töne statt sieben? (22.12.2026)

**Kurz:** Man hat es getan – rund 700 Jahre lang. Aber sechs Töne haben entweder eine Lücke und keinen
Leitton (Hexachord) oder keine reine Quinte und kein Zuhause (Ganztonleiter).

1. **Sechs Töne aus der Quintenreihe** (F – C – G – D – A – E = C D E F G A) sind der **Hexachord** des
   Mittelalters: Guido von Arezzo beschrieb ihn um 1030 als Merkhilfe, Ganztöne bis auf den Halbton
   mi – fa, Silben ut re mi fa sol la (daher „do re mi“); die Silbe si für den siebten Ton kam erst im
   18. Jahrhundert. Dem Hexachord fehlt das H: kein Leitton zum C, kein G-Dur (G – H – D), also keine
   Dominante; zwischen A und C bleibt eine Lücke von drei Halbtönen. Man behalf sich mit mehreren
   verschobenen Hexachorden (auf G, C, F), bis ins 17. Jahrhundert. Erst mit dem siebten Ton ist die
   Leiter lückenlos (nur Ganz- und Halbtöne), und fast jede Stufe trägt einen vollständigen Dreiklang.
2. **Sechs gleich große Schritte** sind die **Ganztonleiter** (C – D – E – Fis – Gis – Ais): keine reine
   Quinte, also weder Dur noch Moll, nur übermäßige Dreiklänge; kein Ton klingt nach Zuhause. Klingt
   schwebend; Debussy nutzt sie bewusst („Voiles“, Préludes Band 1, fast ganz in einer Ganztonleiter).
3. **Auf der Gitarre:** Die Blues-Tonleiter (Moll-Pentatonik + ♭5) hat sechs Töne; sie funktioniert über
   Akkorden aus dem siebenstufigen System.

Quellen: Wikipedia (Hexachord; Diatonic hexachord; Ut queant laxis – si im 18. Jh.), University of
Notre Dame (The Gamut/Hexachords: drei Hexachorde auf G, C, F, Aufbau wie die unteren sechs Töne der
Dur-Tonleiter), Encyclopedia.com (Hexachord bis ins 17. Jh. verbreitet), Wikipedia (Whole tone scale:
Debussy, „Voiles“). Die Folgerungen zu Leitton, Dominante und Lücke: abgeleitet.

### Was unterscheidet das A einer Flöte vom A einer Oboe – was ist Klangfarbe? (17.12.2026)

**Kurz:** Gleiche Grundfrequenz, aber andere Obertöne in anderer Stärke – und vor allem ein anderer
**Verlauf** dieser Obertöne über die Zeit. Klangfarbe ist das Spektrum **in Bewegung**, nicht ein
Standbild.

1. **Obertonspektrum.** Welche Obertöne kräftig sind, bestimmen die Form des Klangkörpers und die
   Art der Anregung. Rohrform: offener Zylinder (Flöte) und Kegel (Oboe) haben gerade und ungerade
   Obertöne, der geschlossene Zylinder (Klarinette) im tiefen Register fast nur ungerade – daher
   ihr hohler Klang. Anregung: Die Flöte (Luftstrahl gegen eine Kante) hat schwache höhere
   Obertöne und Atemrauschen, also weich; die Oboe (Doppelrohrblatt) viele kräftige höhere, also
   hell und näselnd.
2. **Feste Resonanzen des Instruments** (Korpus, Resonanzboden, Rohr): Sie verstärken bestimmte
   Frequenzbereiche bei **jedem** Ton gleich. Darum klingt jeder Ton einer Gitarre nach Gitarre,
   egal welche Tonhöhe.
3. **Zeitlicher Verlauf.** Wie sich die Obertöne aufbauen und wieder abklingen (jeder Oberton auf
   seine Weise). Ältere Versuche: Ohne den Anfang erkennen Hörer Instrumente deutlich schlechter.
   Neuere Studie (Siedenburg 2019): Ohne die schnellen Einschwinganteile nur 6 % schlechter, mit
   einem Ausschnitt aus der Mitte statt vom Anfang 25 % – wichtig ist vor allem der Aufbau der
   Obertöne in den ersten Momenten.
4. **Dazu:** Geräuschanteile (Luft, Bogen, Hammer), Vibrato, Raum.

**Warum aus der Gitarre kein Klavier wird, egal wie man anschlägt:** Anregung (Zupfen statt
Hammer) und Resonanzkörper legen fest, welche Obertöne möglich sind und wie sie verlaufen; der
Anschlag verschiebt das nur innerhalb dieses Rahmens. Das Klavier hat außerdem Eigenheiten, die die
Gitarre nicht hat: Hammerschlag, Dämpfer, mitschwingende Saiten und Obertöne, die wegen der steifen
Saiten leicht zu hoch liegen (Inharmonizität). Umgekehrt gilt: Wer Obertöne samt Verlauf und
Geräusch exakt nachbildet (additive Synthese, Samples), kann jedes Instrument nachahmen – es steckt
also tatsächlich alles im Spektrum und seinem Verlauf.

**Auf der Gitarre ausprobieren:** Anschlagen oder Abnehmen nahe am Steg = mehr hohe Obertöne,
hell; nahe am Hals = warm; genau über dem 12. Bund (Saitenmitte) fehlen die geraden Obertöne fast,
der Ton klingt hohl wie eine Klarinette. Gleiche Tonhöhe, andere Farbe.

Quellen: UNSW Music Acoustics (Rohrformen Flöte, Oboe, Klarinette), Wikipedia „Bore (wind
instruments)“ (geschlossener Zylinder: ungerade Obertöne), Siedenburg 2019 (JASA 145, 1078),
Saldanha/Corso 1964 und Berger 1964 (Einschwingvorgang), zitiert nach Perception & Psychophysics.
Anregung Flöte/Oboe, Resonanzkörper, Inharmonizität beim Klavier und Anschlagort auf der Gitarre:
allgemeines Lehrbuchwissen, nicht eigens belegt.

