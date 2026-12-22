# Wie ein Akkord gebaut ist

*Nachschlagewerk Musiktheorie · Artikel 8 · Stand: 22.12.2026 · mit Quellen*

**Fachwörter** erklärt das [Kleine Wörterbuch](kleines-woerterbuch.md).
**Vorher hilfreich:** [Intervalle](intervalle.md) (Terzen, Quinte, Septime, die Zahlen 9, 11, 13),
[Tonleitern und Tonarten](tonleitern-und-tonarten.md).
**Danach passt:** [Wie Akkorde zusammenspielen](wie-akkorde-zusammenspielen.md), [Melodie und Akkord:
harmonisieren](melodie-und-akkord.md). In der App: Einstieg „Akkord“, Knopf „Akkordlehre“.

---

## Worum es geht

Hinter fast jedem Akkordnamen steckt **ein einziges Bauprinzip**: Man stapelt Terzen. Wer das
verstanden hat, muss Akkorde nicht auswendig lernen, sondern kann sie **lesen**: `F♯m7♭5` ist dann
kein Rätsel, sondern eine Bauanleitung in fünf Teilen.

Dieser Artikel erklärt das Bauprinzip, die wichtigsten Akkordtypen, Umkehrungen und
Slash-Akkorde, was auf der Gitarre davon übrig bleibt, und zum Schluss, wie man ein Akkordsymbol
Schritt für Schritt liest – auch, warum manche Zusätze gar nichts ändern.

---

## 1. Das Bauprinzip: Terzen stapeln

Ein Akkord entsteht, indem man auf einen **Grundton** eine Terz setzt und auf diese noch eine
Terz. Das nennt man **Terzschichtung**. Heraus kommen drei Töne:

| Stockwerk | Name | in C-Dur |
|---|---|---|
| Grundton | 1 | C |
| eine Terz darüber | 3 | E |
| noch eine Terz darüber | 5 (Quinte über dem Grundton) | G |

Stapelt man weiter, kommen die **Septime** (7), dann die **None** (9), **Undezime** (11) und
**Tredezime** (13) dazu. Bei der nächsten Terz wäre man wieder beim Grundton, zwei Oktaven höher –
mehr als sieben verschiedene Töne gibt es auf diesem Weg also nicht.

Warum gerade Terzen und nicht zum Beispiel Quarten? Grundton, große Terz und Quinte schwingen im
Verhältnis **4 : 5 : 6**. Genau diese Verhältnisse haben auch der 4., 5. und 6. Oberton, die in
jedem einzelnen Ton mitklingen. Der Dur-Dreiklang steckt also schon im Klang eines einzigen Tons,
und deshalb verschmelzen seine Töne so gut. Stapelt man stattdessen Quarten (C – F – B), entsteht
ein offener, schwebender Klang, den man vor allem aus dem modernen Jazz kennt. Mehr zu Terz und
Quinte steht im Artikel [Intervalle](intervalle.md), mehr zu Obertönen im Artikel
[Stimmung und Klang](stimmung-und-klang.md).

**Ein Stück Geschichte:** Dass ein Akkord derselbe bleibt, egal welcher seiner Töne unten liegt,
und dass man ihn auf seinen Grundton zurückführen kann, hat der französische Komponist
**Jean-Philippe Rameau** in seinem *Traité de l'harmonie* von **1722** ausgearbeitet. Darauf baut
die Harmonielehre bis heute auf – und auch die Art, wie die App Akkorde erkennt.

---

## 2. Die vier Dreiklänge

Weil es zwei Terzen gibt (kleine Terz = 3 Halbtöne, große Terz = 4 Halbtöne), gibt es genau vier
Möglichkeiten, zwei Terzen zu stapeln:

| Unten | Oben | Dreiklang | Symbol | in C | Halbtöne über dem Grundton | Klang |
|---|---|---|---|---|---|---|
| groß | klein | **Dur** | `C` | C – E – G | 0, 4, 7 | hell, stabil |
| klein | groß | **Moll** | `Cm` | C – Es – G | 0, 3, 7 | weich, dunkler |
| klein | klein | **vermindert** | `C°` (`Cdim`) | C – Es – Ges | 0, 3, 6 | eng, unruhig |
| groß | groß | **übermäßig** | `C+` (`Caug`) | C – E – Gis | 0, 4, 8 | schwebend, ungelöst |

**Merke:** Dur und Moll haben beide eine **reine Quinte** (7 Halbtöne). Der Unterschied liegt
allein in der **Terz** – deshalb heißt die Terz auch der Ton, der das Tongeschlecht entscheidet.
In der App sieht man das, wenn man im Griffbild auf „Ton“ umschaltet: Bei C und Cm wechselt nur
der blaue Punkt (die Terz).

### Zwei Verwandte ohne Terz

- **sus4 und sus2** (`Csus4` = C – F – G, `Csus2` = C – D – G): Die Terz wird durch die Quarte bzw.
  die Sekunde **ersetzt**. „sus“ kommt von *suspended*, also „vorgehalten“: Der Akkord klingt, als
  wolle er sich noch zu Dur oder Moll entscheiden. Weil die Terz fehlt, ist er **weder Dur noch
  Moll**.
- **Powerchord** (`C5` = C – G): nur Grundton und Quinte, oft mit Oktave. Auch er ist weder Dur
  noch Moll – deshalb passt er über verzerrte Gitarren, wo eine Terz schnell matschig klingt.

---

## 3. Septakkorde: das vierte Stockwerk

Setzt man auf einen Dreiklang noch eine Terz, kommt die **Septime** dazu. Für Gitarristen und im
Jazz sind fünf Septakkorde die wichtigsten:

Die Spalte rechts nennt die **Stufe**: die wievielte Note der Tonleiter der Grundton des Akkords ist
(I = 1. Ton, in C-Dur C; V = 5. Ton, G). Mehr dazu in [Wie Akkorde zusammenspielen](wie-akkorde-zusammenspielen.md).

| Akkord | Symbol | in C | Bauplan | Wo er typisch vorkommt |
|---|---|---|---|---|
| großer Septakkord | `Cmaj7` (`CΔ`, `Cj7`) | C – E – G – H | Dur + große Septime | Stufe I und IV in Dur, weich, „jazzig“ |
| Dominantseptakkord | `C7` | C – E – G – B | Dur + kleine Septime | Stufe V, drängt zur Auflösung; Blues |
| Moll-Septakkord | `Cm7` | C – Es – G – B | Moll + kleine Septime | Stufe II, III, VI in Dur |
| halbvermindert | `Cm7♭5` (`Cø`) | C – Es – Ges – B | vermindert + kleine Septime | Stufe VII in Dur, Stufe II in Moll |
| vermindert | `C°7` (`Cdim7`) | C – Es – Ges – Heses (klingt A) | vermindert + verminderte Septime | Durchgang, Ersatz für die Dominante (den Akkord auf der V. Stufe) |

**Die wichtigste Leseregel:** Eine **7 allein bedeutet immer die kleine Septime**. Die große
Septime muss eigens gekennzeichnet werden – mit `maj7`, `Δ` oder in deutscher Jazz-Schreibweise
`j7`. `C7` und `Cmaj7` unterscheiden sich also nur in diesem einen Ton (B oder H), klingen aber
völlig verschieden.

Seltener, aber in der App ebenfalls vorhanden: `Cm(maj7)` (Moll mit großer Septime, der „James-Bond-Akkord“
am Ende vieler Filmthemen), `C7sus4` (Dominante mit Quarte statt Terz) und `C7♯5` (übermäßig mit
kleiner Septime).

### Warum der °7 so besonders ist

Beim verminderten Septakkord sind **alle** Abstände kleine Terzen. Stapelt man noch eine, ist man
wieder beim Grundton. Deshalb enthalten `C°7`, `Es°7`, `Ges°7` und `A°7` **dieselben vier Töne** –
es gibt klanglich nur drei verschiedene verminderte Septakkorde. Auf der Gitarre heißt das: Ein
°7-Griff lässt sich um drei Bünde verschieben und bleibt derselbe Akkord.

---

## 4. Über die Septime hinaus: 9, 11, 13 und die Zusätze

Im Jazz wird weiter geschichtet. Die Töne über der Septime heißen **Optionstöne** (englisch
*tensions*):

| Zahl | Name | = Oktave + | in C | Beispiel |
|---|---|---|---|---|
| 9 | None | große Sekunde | D | `C9` = C – E – G – B – D |
| 11 | Undezime | Quarte | F | `Cm11` = C – Es – G – B – D – F |
| 13 | Tredezime | große Sexte | A | `C13` = C – E – G – B – D – A |

**Zweite Leseregel: Die höchste Zahl schließt die darunter ein.** `C9` enthält auch die Septime,
`C13` auch Septime und None. Bei `C13` lässt man die 11 meist weg, weil sie sich mit der Terz
reibt. In der Praxis spielt kaum jemand alle Töne gleichzeitig – mehr dazu in Abschnitt 6.

### 9 oder add9 oder 2 – und 6 oder 13

Hier stolpern viele, weil dieselben Töne verschieden heißen, je nachdem, **ob eine Septime dabei
ist**:

| Symbol | Töne in C | Septime? | Bedeutung |
|---|---|---|---|
| `C9` | C – E – G – B – D | ja (klein) | Septnonakkord |
| `Cmaj9` | C – E – G – H – D | ja (groß) | großer Septnonakkord |
| `Cadd9` | C – E – G – D | **nein** | Dur plus None |
| `Csus2` (oft auch `C2`) | C – D – G | nein, **ohne Terz** | Sekunde statt Terz |
| `C6` | C – E – G – A | nein | Dur plus Sexte |
| `C13` | C – E – G – B – D – A | ja | Septakkord mit 9 und 13 |

Faustregel: **Ohne Septime** schreibt man 2, 4, 6 oder „add“; **mit Septime** 9, 11, 13. Die App
zeigt bei `F2` deshalb zwei Deutungen an: Fsus2 und Fadd9.

### Veränderte Töne: ♭ und ♯

Ein ♭ oder ♯ vor einer Zahl **verschiebt diesen einen Ton** um einen Halbton: `C7♭9` hat Des statt
D, `C7♯9` Dis statt D, `Cmaj7♯11` Fis statt F, `C7♭5` Ges statt G. Solche veränderten Töne
(*Alterationen*) kommen fast nur über Dominantseptakkorden vor; sie verstärken den Drang zur
Auflösung. Der berühmteste ist der **Hendrix-Akkord** `E7♯9`: Er enthält die große Terz Gis **und**
als ♯9 das G – große und kleine Terz zugleich, das macht seinen rauen Klang.

### Wenn ein Zusatz gar nichts ändert

Manche Zusätze fügen **keinen neuen Ton** hinzu, weil der Ton schon im Akkord ist – nur unter
anderem Namen. Ein Beispiel:

`Am7♭5` besteht aus A – C – Es – G. Hängt man ♯9, ♯11 oder ♯13 an, entsteht jedes Mal wieder
derselbe Akkord:

| Zusatz | Ton über A | gleiche Taste wie | schon im Akkord als |
|---|---|---|---|
| ♯9 | His | C | kleine Terz |
| ♯11 | Dis | Es | verminderte Quinte |
| ♯13 | Fisis | G | kleine Septime |

Allgemein gilt: **♯9 über einem Moll-Akkord ist die kleine Terz selbst**, ♯11 neben einer ♭5 ist
die ♭5 selbst. Deshalb schreibt man solche Akkorde nicht; Jazz-Lehrbücher nennen solche
Schreibweisen *redundant* und raten davon ab. Sinnvoll ist ♯9 nur, wo die Terz **groß** ist – wie
beim Hendrix-Akkord.

---

## 5. Umkehrungen und Slash-Akkorde

### Was „Umkehrung“ heißt

Die Töne eines Akkords dürfen in beliebiger Reihenfolge und Oktave liegen – es bleibt derselbe
Akkord. Entscheidend für die **Umkehrung** ist allein der **tiefste Ton**, der Basston:

| tiefster Ton | Name | klassischer Name | C-Dur, von unten |
|---|---|---|---|
| Grundton | Grundstellung | – | C – E – G |
| Terz | 1. Umkehrung | Sextakkord | E – G – C |
| Quinte | 2. Umkehrung | Quartsextakkord | G – C – E |

Die klassischen Namen zählen vom Basston aus: In der 1. Umkehrung liegt vom E zum C eine Sexte,
in der 2. Umkehrung vom G zum C eine Quarte und zum E eine Sexte. Septakkorde haben eine dritte
Umkehrung mit der Septime im Bass; klassisch heißen sie **Quintsextakkord**, **Terzquartakkord**
und **Sekundakkord**. Für Gitarristen sind die Namen weniger wichtig als die Idee: Die Umkehrung
ändert die Farbe und vor allem den **Weg des Basses**.

### Slash-Akkorde: Akkord / Basston

In Akkordsymbolen schreibt man den Basston nach einem **Schrägstrich**: `C/E` heißt „C-Dur mit E
im Bass“ (gesprochen „C über E“). Vor dem Strich steht der Akkord, nach dem Strich **nur** der
tiefste Ton.

- **Ist der Basston ein Akkordton**, ist der Slash-Akkord eine Umkehrung: `C/E` (Terz im Bass),
  `C/G` (Quinte im Bass).
- **Ist er kein Akkordton**, entsteht ein neuer Klang: `C/H` ist C-Dur über einem H – typisch für
  absteigende Basslinien wie C – C/H – Am.
- **Häufiger Lesefehler:** `C/E` ist **kein E-Akkord**. Grundton und Akkordtyp stehen vor dem
  Strich.
- **Vorsicht bei Namen mit ♭5:** `Am7/b5` sieht aus wie ein Slash-Akkord, ist aber als `Am7♭5`
  gemeint. Die App liest es richtig, weil „b5“ kein Tonname ist; `Am7/B` dagegen wäre Am7 mit B
  (bzw. H) im Bass. Eindeutig ist `Am7♭5`, `Am7(♭5)` oder `Aø`.

---

## 6. Was auf der Gitarre davon übrig bleibt

Die Gitarre hat sechs Saiten, aber ein Akkord nur drei oder vier verschiedene Töne. Also passiert
in fast jedem Griff zweierlei:

**Töne werden verdoppelt.** Das offene C (`x 3 2 0 1 0`) klingt C – E – G – C – E: drei Töne, zwei
davon doppelt. Das offene G (`3 2 0 0 0 3`) hat sogar dreimal G.

**Töne werden weggelassen.** Bei Septakkorden und erst recht bei 9, 11, 13 reichen die Finger
nicht für alles. Dann gilt eine Rangfolge, was am ehesten entbehrlich ist:

1. **Die Quinte** – sie ist in Dur und Moll gleich und sagt wenig über den Akkord. Sie fällt
   zuerst weg (außer sie ist verändert, wie bei ♭5 oder ♯5).
2. **Der Grundton** – wenn ein Bassist ihn spielt, darf die Gitarre ihn auslassen.
3. **Terz und Septime bleiben fast immer** – sie bestimmen, ob Dur oder Moll, ob maj7 oder 7.
   Gitarrengriffe, die nur aus Grundton, Terz und Septime bestehen, heißen **Shell Voicings**
   („Gerüst-Griffe“); sie sind im Jazz und in der Begleitung einer Band sehr verbreitet.

Ein Beispiel: `G7` mit Grundton auf der E-Saite als `3 x 3 4 x x` – das sind G, F, H: Grundton,
Septime, Terz. Keine Quinte, und trotzdem klingt es eindeutig nach G7.

Die App ist dabei etwas strenger: In ihrer Griffliste sind Grundton, Terz (bzw. 2 oder 4 bei
sus) und Septime Pflicht; die reine Quinte darf fehlen, bei 13er-Akkorden auch 9 und 11. Verdoppelte
Töne spielen beim Benennen keine Rolle.

---

## 7. Ein Akkordsymbol lesen – Schritt für Schritt

Akkordsymbole sind **weltweit nicht einheitlich genormt**; es gibt viele Schreibweisen für
dasselbe. Mit dieser Reihenfolge lässt sich trotzdem fast jedes lesen:

| Schritt | Frage | Mögliche Zeichen |
|---|---|---|
| 1 | Welcher **Grundton**? | C, D, E, F, G, A, H/B mit ♯/♭ oder is/es (deutsch: H = englisch B, B = englisch B♭) |
| 2 | Welches **Tongeschlecht** bzw. welcher Dreiklang? | nichts = Dur; `m`, `min`, `-` = Moll; `°`, `dim` = vermindert; `+`, `aug` = übermäßig; `ø` = halbvermindert |
| 3 | Welche **Septime** oder Zahl? | `7` = kleine Septime; `maj7`, `Δ`, `j7` = große; `6`; `9`, `11`, `13` schließen die Septime ein |
| 4 | Welche **Änderungen**? | `sus4`, `sus2` (Terz ersetzt); `add9` (ohne Septime dazu); `♭5`, `♯5`, `♭9`, `♯9`, `♯11`, `♭13` (einzelner Ton verschoben) |
| 5 | Welcher **Basston**? | nach `/`, sonst der Grundton |

**Beispiele:**

| Symbol | Schritt 1–5 | Töne |
|---|---|---|
| `F♯m7♭5` | Fis · Moll · kleine Septime · Quinte erniedrigt · – | Fis – A – C – E |
| `Dm9` | D · Moll · 9 (mit kleiner Septime) · – · – | D – F – A – C – E |
| `E7♯9` | E · Dur · kleine Septime · None erhöht · – | E – Gis – H – D – G (Fisis) |
| `Asus4` | A · (Terz ersetzt) · – · Quarte statt Terz · – | A – D – E |
| `G/H` | G · Dur · – · – · H im Bass | H – D – G (1. Umkehrung) |
| `Cmaj7/E` | C · Dur · große Septime · – · E im Bass | E – G – H – C |

### Drei Fallen

- **Tonartname statt Akkordname:** `a-Moll` ist der Name einer **Tonart**; als Akkord schreibt man
  `Am`. Die App versteht `a-moll` oder `f#-moll` trotzdem und schreibt es mit einer kurzen
  Erklärung in `Am` bzw. `F♯m` um.
- **Kleinbuchstaben in alten Liederbüchern:** Dort steht manchmal `a` für a-Moll und `A` für A-Dur.
  Die App fragt bei einem einzelnen Kleinbuchstaben deshalb einmal nach.
- **H und B:** In deutschen Liederbüchern ist `B` der Ton B♭ und `H` der Ton, den Englischsprachige
  `B` nennen. `B7` kann also zwei verschiedene Akkorde meinen. In der App entscheidet der Schalter
  „Deutsch“, wie gelesen wird.

---

## 8. Zum Ausprobieren in der App

1. **Einstieg „Akkord“, Griffbild auf „Ton“:** Nacheinander `C`, `Cm`, `C°`, `C+` eingeben und
   beobachten, welche Punkte die Farbe wechseln (Terz blau, Quinte grün).
2. **Septakkorde vergleichen:** `C7`, `Cmaj7`, `Cm7`, `Cm7♭5` – nur jeweils ein Ton ändert sich von
   Akkord zu Akkord. Mit „Ton für Ton“ abspielen.
3. **Der °7 wiederholt sich:** `C°7` eingeben, dann `Es°7` – dieselben Töne, nur anders benannt.
4. **Ein Zusatz, der nichts ändert:** `Am7♭5` und `Am7♭5♯9` vergleichen – dieselben vier Töne.
   Gegenprobe mit `C7` und `C7♯9`: Hier kommt ein Ton dazu.
5. **Umkehrungen:** `C`, `C/E`, `C/G` – im Griffbild wandert der tiefste Ton.
6. **„Akkordlehre“ in der App** fasst die Abschnitte dieses Artikels in Kurzform zusammen.

---

## Quellen

- Westermann (Unterrichtsmaterial „Akkorde“): Dreiklang aus zwei geschichteten Terzen; 1. und 2.
  Umkehrung als Sextakkord und Quartsextakkord, der tiefste Ton bestimmt die Umkehrung.
  https://c.wgr.de/d/88f22bdb695029bc1225653de9b80120f067dc323bb9f7850d81bb2b95785ba9.pdf/MU__Akkorde.pdf
- Akkord (Wikipedia-Spiegel de-academic): Dur und Moll aus zwei verschiedenen, vermindert und
  übermäßig aus zwei gleichen Terzen; Basston entscheidet über die Umkehrung.
  https://de-academic.com/dic.nsf/dewiki/42145
- Harmonielehre (Digitalisat Universität Düsseldorf): Umkehrungen des Septakkords als
  Quintsext-, Terzquart- und Sekundakkord. https://lessing.ub.uni-duesseldorf.de/download/pdf/11081689.pdf
- Thomas Christensen: Thoroughbass as Music Theory – Rameau entwickelt die Gleichsetzung von
  Akkord und Umkehrung im *Traité de l'harmonie* von 1722.
  https://music.arts.uci.edu/abauer/5.2/readings/Christensen,_Thoroughbass_Partimento_and_Continuo_Playing.pdf
- Wikipedia: Traité de l'harmonie réduite à ses principes naturels (Paris 1722).
  https://en.wikipedia.org/wiki/Trait%C3%A9_de_l%27harmonie_r%C3%A9duite_%C3%A0_ses_principes_naturels
- Lernhelfer (Duden): Terzschichtung im Jazz über die Septime hinaus bis zu sieben Tönen; in der
  Praxis selten alle gleichzeitig.
  https://www.lernhelfer.de/index.php/schuelerlexikon/musik/artikel/akkordaufbau
- Akkordsymbol (Wikipedia-Spiegel dewiki.de): nicht einheitlich genormt; Septime ohne Zusatz klein,
  Optionstöne 9, 11, 13. https://dewiki.de/Lexikon/Akkordsymbol
- bonedo.de, Harmonielehre-Workshop #3 „Akkord-Bezeichnungen verstehen“: Optionstöne, der obere
  schließt die tieferen ein.
  https://www.bonedo.de/artikel/einzelansicht/harmonielehre-workshop-3-akkord-bezeichnungen-verstehen.html
- Maricopa Open: Understanding Chord Symbols – C9 mit kleiner Septime, 11 und 13 schließen tiefere
  ein; Alterationen. https://open.maricopa.edu/app/uploads/sites/476/2023/08/Understanding-Chord-Symbols.pdf
- Richard Dobrian: List of jazz chord symbols – redundante Schreibweisen (z. B. „C-11#9“) werden
  vermieden. https://music.arts.uci.edu/dobrian/f14/music16D/dobrianchordsymbols.htm
- bonedo.de, Voicing-Workshops #1, #2 und #5: Bezeichnungen maj7, Ma7, j7, Δ7; Verzicht auf Quinte
  und Grundton; Slash-Akkorde („D über C“), C/E und C/G.
  https://www.bonedo.de/artikel/voicing-workshop-1 · https://www.bonedo.de/artikel/voicing-workshop-5
- Wikibooks: Gitarre – Shell Voicings (Verzicht auf Verdopplungen und Quinte im Zusammenspiel).
  https://de.wikibooks.org/wiki/Gitarre:_Shell_Voicings
- Wikibooks: Gitarre – C, F und G mit Quinte im Bass; Mini-Basslauf (Slash: Akkord vor, Basston
  nach dem Strich; C/H mit akkordfremdem Bass). https://de.wikibooks.org/wiki/Gitarre:_C_F_und_G_mit_Quinte_im_Bass
- University of North Carolina Wilmington: Using Shell Voicings (Quinte und/oder Grundton
  weggelassen). https://people.uncw.edu/russellr/ShellVoicings.html
- musicgurus: sus = *suspended*, vorgehaltene Quarte.

Nicht eigens belegt bzw. daraus abgeleitet: die Bezeichnung
„James-Bond-Akkord“ für m(maj7), das Verhältnis 4 : 5 : 6 und die Obertöne 4 bis 6, Quartenakkorde im
modernen Jazz, die Symmetrie des °7 (drei verschiedene Klänge), das Weglassen der
11 bei 13er-Akkorden, die Griffbeispiele (offenes C und G, G7 `3 x 3 4 x x`), die Tabelle in
Abschnitt 4 „Wenn ein Zusatz gar nichts ändert“ (nachgerechnet) und die Hinweise zur App.
