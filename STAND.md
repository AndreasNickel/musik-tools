# Stand musik-tools

Stand: 15.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop getestet | Andreas: iPad-Test Umbau Stufe 1 (siehe Block) | `pentatonik/` |

## Geplant

## Unterbrochen

### Skalen & Akkorde – Umbau Stufe 1 – Neuer Rahmen
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 15.12.2026 · **Zuletzt:** 15.12.2026
- **Schlagworte:** Umbau, Neuordnung, Anforderungen, Einstiege, Ansichtsstufe, Einstellungen, Akkordfolge
- **Ziel:** Die App bekommt die neue Ordnung aus `docs/anforderungen.md` (Abschnitt 6, Grundgerüst),
  **ohne neue Funktionen**: Sie kann danach alles wie bisher, ist aber nach Aufgaben geordnet und hat
  die Weichen für die späteren Stufen. Skizze: https://claude.ai/artifact/6RtvUEwqQXit24FZnwotMS
  (zeigt schon spätere Stufen; für Stufe 1 gilt nur die Ordnung, nicht die neuen Inhalte)
- **Fertig, wenn:**
  - **Vorher:** PR der Akkordfolge auf den aktuellen Stand bringen und mit diesem Umbau mergen
    (ein PR oder zwei nacheinander, wie es für Claude Code einfacher ist)
  - **Kopfzeile** auf jedem Bildschirm: App-Name, vier Einstiege „Akkord“, „Lied / Akkordfolge“,
    „Griffbrett lernen“, „Nachschlagen“, rechts die **Ansichtsstufe** „Einfach | Mehr | Alles“ und das
    **Zahnrad** (Einstellungen). Gewählter Einstieg und Stufe werden gespeichert
  - **Akkord** = heutiger Reiter „Akkorde“ mit allem, was er hat (Eingabearten, Griffe, Filter,
    Bewertung, Überlagerung, Erklär-Knöpfe), aber **ohne** den Bereich „Akkordfolge“
  - **Lied / Akkordfolge** = die Akkordfolge aus dem PR als eigener Einstieg: Eingabe, Vorlagen,
    Speichern, Durchschalten, Abspielen oben; darunter Akkordname, Griffbrett und Griff des aktuellen
    Akkords wie im Einstieg „Akkord“ (derselbe Code, nicht kopiert). Änderungen gegenüber dem PR:
    - **keine Box-Kopplung**: Griffwahl beim Wechsel immer „nah am vorigen Griff“ (geringster
      Abstand der Lage), beim ersten Akkord gilt w); keine Überlagerung in diesem Einstieg
    - Befund aus dem Test: Ein Tipp auf „offen–4.“ zeigt alle Akkordtöne statt des ersten Griffs –
      richten, so dass w) gilt
    - Datenformat und Code-Baustein der Akkordfolge bleiben wie im PR beschrieben
  - **Griffbrett lernen** = heutiger Reiter „Skalen“ mit allem, was er hat (inkl. Skala erklärt,
    Positionen, CAGED-Namen). Die Kopplung Box → Griff bleibt, wo sie heute ist (Überlagerung im
    Einstieg „Akkord“); sie gehört laut Anforderungen künftig nach „Griffbrett lernen“, das kommt
    in Stufe 5
  - **Nachschlagen**: zeigt die Artikel aus `docs/wissen/` (heute zwei) lesbar in der App, offline,
    eingebettet per Skript wie `docs/akkordtypen.md`; Übersicht mit den Titeln, Tipp öffnet den
    Artikel. Der Stand-Vermerk des Artikels („mit Quellen“) darf sichtbar sein
  - **Fußleiste** auf jedem Bildschirm: Abspielen (spielt, was im Einstieg gerade abspielbar ist:
    Akkord, Skala bzw. Folge), der heutige Temporegler, Umschalter Gitarre/Klavier. Platz für das
    spätere Metronom vorsehen (Stufe 4), noch nicht bauen
  - **Zahnrad** öffnet die Einstellungen: Stimmung, Bundzahl, deutsche Tonnamen, Beschriftung
    Töne/Intervalle (alles, was heute als Einstellung über die Reiter verteilt ist)
  - **Ansichtsstufe**: Schalter funktioniert und wird gespeichert, **zeigt aber in Stufe 1 überall
    alles**. Technisch so angelegt, dass spätere Stufen einzelne Bedienelemente per Kennzeichnung
    (z. B. „ab Mehr“, „nur Alles“) ein- und ausblenden, ohne Umbau
  - **Weichen** (aus `docs/anforderungen.md`, Rahmen; nur anlegen, nicht nutzen):
    - Saiten und Stimmung als Daten, nirgends fest 6 Saiten im Code
    - Oberflächentexte an einer Stelle gesammelt (spätere Übersetzung)
    - eine einzige Funktion rechnet Saite/Bund in Bildschirm-Koordinaten (später Linkshänder)
    - der Anzeigezustand (Einstieg, Akkord, Skala, Folge, Stufe) ist als Daten lesbar und
      schreibbar (später Teilen per Link)
    - Bedienung und Anzeige getrennt (später Vorführmodus)
    - Layout so, dass es sich für schmale Bildschirme zusammenschieben lässt (Handy später; kein
      Handy-Layout bauen)
  - Gespeicherte Daten (Bewertungen ★/✕, gespeicherte Folgen, Einstellungen) gehen beim Update
    nicht verloren
  - Funktioniert in Edge und iPad-Safari, offline; README neu nach Einstiegen gegliedert
- **Grenzen:** keine neuen Funktionen (kein senkrechtes Griffbild, kein Fingersatz, kein Metronom,
  kein Kapo, keine Zieltöne, keine Tab) – die kommen in Stufe 2–6. Eine Datei ohne Bibliotheken.
  Optik darf sich an der Skizze orientieren, muss aber nicht
- **Punkte:**
  - [x] Personen, Anforderungen, Abgleich und Grundgerüst im Chat mit Andreas geklärt
        (15.12.2026, `docs/anforderungen.md`)
  - [x] Reihenfolge des Umbaus entschieden (Chat, 15.12.2026): 1 Neuer Rahmen · 2 Akkord Einfach
        (senkrechtes Griffbild, Finger/Ton, Fingersatz, gängige Akkorde, Griffstil Lagerfeuer) ·
        3 Lied (Griffwahl, Kapo, Transponieren, Zieltöne) · 4 Metronom · 5 Griffbrett lernen
        (Dreiklänge, Töne finden, Licks mit Tab) · 6 Nachschlagewerk ausbauen
  - [x] Umgesetzt (15.12.2026, Claude Code, Branch `umbau-stufe1`, PR #11; enthält die Akkordfolge
        aus PR #10, auf den Stand von `main` gebracht): Kopfzeile mit vier Einstiegen, Ansichtsstufe
        (gespeichert, zeigt überall alles; Kennzeichnung `data-ab`) und Zahnrad; Fußleiste mit
        Abspielen je Einstieg, Tempo, Gitarre/Klavier, „Ton an“ (auch der fehlte im Auftrag, gehört
        zum Abspielen) und Platz für das Metronom; „Lied / Akkordfolge“ mit eigenem Akkord-Zustand
        (`state.lied`, überschreibt den Einstieg „Akkord“ nicht), ohne Box-Kopplung und Überlagerung,
        Griff nah am vorigen; Befund „offen–4.“: ein Lage-Knopf wählt immer einen Griff (bisheriger,
        sonst erster der Liste; in beiden Einstiegen); „Nachschlagen“ mit den Artikeln aus
        `docs/wissen/` (eingebettet per `werkzeuge/akkordtypen_einbauen.py`, Reihenfolge nach
        `docs/wissen/README.md`); Weichen: `saiten()`, `koord()`, `TEXTE`, `anzeigeZustand()`,
        Klassen `bedienung`/`anzeige`, umbrechendes Layout; README nach Einstiegen. **Entschieden
        (Auslegung, von Andreas bestätigt 15.12.2026):** Abspielknöpfe des jeweiligen Einstiegs in
        der Fußleiste (im Lied auch Anschlag und Arpeggio); im Lied Name, Lage, Griffliste, ★/✕ und
        Griffbrett, keine Eingabearten und Erklär-Knöpfe; Erklärtexte gelten als Inhalt (nicht in
        `TEXTE`). Geprüft in Edge: Kern gegen vorher unverändert (8 800 Fälle), Einstiege, Lied,
        Abspielen, Migration gespeicherter Daten, Nachschlagen, `file://`, Bilder 1280/820 px
  - [x] Test durch Andreas am Laptop (15.12.2026): alles funktioniert bis auf zwei Befunde:
        1. **Schalter „Deutsch“ wirkt in „Lied / Akkordfolge“ nicht:** Bei ausgeschaltetem „Deutsch“
           erzeugt die Vorlage 12-Takt-Blues auf B die Folge `H7 | E7 | … | Fis7`, der Akkordname
           darunter heißt aber B7 (D♯, F♯). Die Folge (Eingabefeld, Akkordreihe, Vorlagen-Grundton)
           muss sich nach dem Schalter richten wie der Rest der App; beim Umschalten stellt sich eine
           schon eingegebene Folge mit um
        2. **Grundton der Vorlage wirkt erst nach erneutem Tipp auf die Vorlage** – wenig intuitiv
  - [x] Entscheidung im Chat (15.12.2026, Andreas) zu Befund 2: **Transponieren wird aus Stufe 3 in
        Stufe 1 vorgezogen.** Das Auswahlfeld „Vorlagen auf“ wird zur **Tonart der Folge**: ein
        Wechsel verschiebt die ganze Folge (auch eine selbst eingetippte) sofort um das Intervall,
        Akkordtypen und Bass (`C/E`) bleiben erhalten; Vorlagen erscheinen auf der eingestellten
        Tonart. Dazu zwei Knöpfe „− / +“ (Halbton tiefer/höher) wie in der Skizze. Schreibweise der
        neuen Grundtöne nach dem Schalter „Deutsch“ und so, wie die App sie sonst wählt (keine
        Doppelvorzeichen). Die Tonart wird mit der Folge gespeichert (Datenformat hat schon
        Tonart/Grundton). Kapo bleibt in Stufe 3
  - [x] Befunde 1 und 2 umgesetzt (15.12.2026, Claude Code, Branch `umbau-stufe1`, PR #11): Folge
        immer in der Schreibweise des Schalters „Deutsch“, beim Umschalten umgeschrieben (samt
        Vorlagen-Name und gezeigtem Akkord); Auswahlfeld „Tonart“ mit „− / +“ verschiebt die ganze
        Folge (Akkordtypen, Bass bleiben; Unlesbares bleibt stehen; Vorlagen-Name und gezeigter Akkord
        gehen mit; während des Abspielens hält ein Wechsel an). Gespeichert werden zusätzlich `moll`
        und `deutsch`. **Entschieden (Auslegung, von Andreas bestätigt 15.12.2026):** auf demselben
        Branch/PR; die Tonart einer eingetippten Folge wird nicht geraten (Feld = Bezug); Folgen ohne
        Angabe der Schreibweise (von vorher) gelten als in der Schreibweise der App und werden einmal
        sauber geschrieben (`H7` → `B7` ohne „Deutsch“). **Selbst entschieden:** Schreibweise beim
        Verschieben nach der Stufe in der Tonart, Moll-Tonart nur für eine unveränderte Moll-Vorlage
        (eine Änderung von Hand schaltet auf Dur, sonst stünde in Des z. B. `Cis/Eis`). Geprüft in
        Edge: Befund-Fall, Verschieben in viele Tonarten, Speichern/Laden, Kern unverändert
  - [x] Zweiter Test durch Andreas am Laptop (15.12.2026): passt bis auf Befund 3:
        3. **Tonart der Folge stimmt nicht:** Die Liste hat nur Dur-Tonarten, und beim Eintippen
           bleibt sie auf der zuletzt eingestellten Tonart (`Am | F | C G | E7` zeigte „G“).
           Ein Wechsel verschiebt dann von einer falschen Tonart aus. Entscheidung (Chat,
           15.12.2026, Andreas):
           - Die Liste enthält **Dur- und Moll-Tonarten**, angezeigt mit Tongeschlecht
             („C-Dur“, „A-Moll“; Schreibweise nach „Deutsch“)
           - **Beim Eintippen** leitet die App die Tonart aus dem **ersten Akkord** ab: Moll-Akkord
             (Akkordtyp mit kleiner Terz, z. B. m, m7, m7♭5) → Moll auf seinem Grundton, sonst Dur.
             Sofort angezeigt. Bei Vorlagen gilt die Tonart der Vorlage
           - **Die Liste bleibt im Tongeschlecht der Folge:** eine Moll-Folge bietet nur
             Moll-Tonarten an, eine Dur-Folge nur Dur-Tonarten. Wechsel in der Liste und „− / +“
             verschieben die Folge wie bisher
           - **Tonart korrigieren, ohne zu verschieben** (für Lieder, die nicht auf dem
             Grundakkord beginnen): erst in Stufe 3, wenn die Zieltöne die richtige Tonart brauchen
  - [x] Entscheidung im Chat (15.12.2026, Andreas): **Samples bekommen eine eigene Umbau-Stufe
        „Klang“** (mehrere Dateien, Samples für Gitarre und Klavier, offline über den Service
        Worker, synthetischer Klang als Rückfall), neue Reihenfolge: 1 Neuer Rahmen · 2 Akkord
        Einfach · 3 Lied · 4 Metronom · **5 Klang** · 6 Griffbrett lernen · 7 Nachschlagewerk.
        Dazu jetzt in Stufe 1 eine **weitere Weiche:** die gesamte Klangerzeugung läuft über eine
        Stelle („Instrument“: spielt Töne mit Zeitpunkt, Dauer, Lautstärke; heute Gitarre und
        Klavier synthetisch). Abspielen, Mitleuchten, Tempo, Akkordfolge und später Metronom und
        Begleitung sprechen nur mit dieser Stelle; ein späteres Sample-Instrument ersetzt sie, ohne
        dass der Rest der App geändert wird. Anforderung A-04 und Rahmen „Klang“ in
        `docs/anforderungen.md`
  - [x] Befund 3 und die Weiche „Klang“ umgesetzt (15.12.2026, Claude Code, Branch `umbau-stufe1`,
        PR #11): Liste „Tonart“ mit Tongeschlecht („C-Dur“, „A-Moll“), Tonart beim Eintippen aus
        dem ersten Akkord, Liste mit Akkorden nur im Tongeschlecht der Folge; Klang nur noch über
        `INSTRUMENTE` (`spiele(midi, wann, laut, dauer)`, `anschlag(n)`), Mitleuchten steuert die
        App. **Entschieden (Auslegung, von Andreas bestätigt 15.12.2026):** ohne Akkorde zeigt die
        Liste alle 24 Tonarten (Wahl setzt nur die Tonart); Vorlagen auf dem Grundton der
        eingestellten Tonart (Moll-Kadenz bei „C-Dur“ → C-Moll); erster Akkord unlesbar → Tonart
        bleibt; gespeicherte Folgen ohne `moll` bekommen die Tonart beim Laden aus dem ersten Akkord.
        Geprüft in Edge: Befund-Fall und Varianten; Klang mit aufgezeichneter Audio-Schnittstelle
        vor/nach gleich (154 Töne, Stopps, Mitleuchten); Kern unverändert (8 800 Fälle). Verlorene
        Chat-Einträge: Ursache war die alte `STAND.md` auf dem Branch (der Chat liest die
        ausgecheckte Datei); `main` ist jetzt in den Branch gemergt und wird nach jeder Änderung an
        `STAND.md` wieder gemergt
  - [x] Test PR #11 durch Andreas am Laptop (15.12.2026): alles in Ordnung bis auf Befund 4:
        4. **Vorlage „Moll-Blues“ fehlt.** Entscheidung (Chat, 15.12.2026, Andreas): neue Vorlage
           „Moll-Blues“, Schema `Im7 | IVm7 | Im7 | Im7 | IVm7 | IVm7 | Im7 | Im7 | ♭VI7 | V7 | Im7 | V7`
           (in A-Moll: `Am7 | Dm7 | Am7 | Am7 | Dm7 | Dm7 | Am7 | Am7 | F7 | E7 | Am7 | E7`);
           Knopf neben „12-Takt-Blues“; Grundton wie bei den anderen Vorlagen (Tonart der Folge,
           Tongeschlecht Moll). README ergänzen
  - [x] Fragen an den Chat beantwortet (Chat, 15.12.2026):
        - Artikel und Kopfzeilen auf die Einstiege umgestellt: `docs/wissen/typische-akkordfolgen.md`
          (Abschnitt 9 neu, nennt jetzt die Vorlagen und „Tonart“/„− / +“),
          `docs/wissen/wie-akkorde-zusammenspielen.md`, `docs/akkordtypen.md`, `docs/skalen.md`.
          Bitte `python werkzeuge/akkordtypen_einbauen.py` ausführen (und für die Artikel das
          Einbau-Skript des Nachschlagewerks, falls getrennt)
        - Stufen auf den Vorlagen-Knöpfen mit „m“ („Pop I–V–VIm–IV“ usw.): **passt**, ist die
          vereinbarte Schreibweise
        - Start neuer Nutzer: vorerst „Alles“ lassen. Mit Stufe 2 (wenn „Einfach“ wirklich etwas
          ausblendet) im Chat entscheiden; Empfehlung des Chats: dann „Einfach“
  - [x] Befund 4 umgesetzt und Texte eingebaut (15.12.2026, Claude Code, PR #11): Vorlage
        „Moll-Blues“ nach „12-Takt-Blues“ (Name „Moll-Blues in Am“; bei Tonart „C-Dur“ → C-Moll wie
        die Moll-Kadenz); Artikel und Kopfzeilen per `werkzeuge/akkordtypen_einbauen.py` (ein Skript
        für alles). Geprüft in Edge: Moll-Blues in A-Moll, verschoben, international; keine „Reiter“
        mehr im Artikel; Kern und bisherige Tests unverändert
  - [x] Kurzer Test durch Andreas am Laptop: passt (15.12.2026); PR #11 gemergt (15.12.2026,
        Merge-Commit 40f71b2, enthält PR #10, den GitHub damit ebenfalls als gemergt zeigt);
        GitHub Pages gebaut, veröffentlichte Datei gleich `main`
  - [ ] Test auf dem iPad (nach dem Merge)
- **Nächster Handgriff:** Andreas: iPad-Test (App einmal mit Internet starten, dann ein zweites Mal;
  Schritte 1, 6, 7, 8 und 11 der Testanleitung in PR #11, Fußleiste im Hoch- und Querformat); danach
  diesen Block und „Akkordfolge“ archivieren
- **Ungeprüft / unsicher:** iPad (Fußleiste unten im Hoch- und Querformat, Bildschirmtastatur im Lied);
  wie sich die Ordnung im Alltag anfühlt
- **Wartet auf Andreas:** iPad-Test
- **Wo:** `main` (PR #11 gemergt; Branch `umbau-stufe1` bleibt stehen); `pentatonik/index.html`, `README.md`,
  `pentatonik/README.md`, `werkzeuge/akkordtypen_einbauen.py`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:** (die vorigen sind beantwortet, siehe Punkte)
  - `docs/wissen/typische-akkordfolgen.md`, Abschnitt 9: Punkt 2 zählt die Vorlagen auf, der
    neue „Moll-Blues“ fehlt dort. Punkt 3 sagt „die A-Moll-Pentatonik aus „Griffbrett lernen“
    einblenden“; über einem Akkord blendet man die Skala aber im Einstieg „Akkord“ mit
    „Überlagerung“ ein (die Box-Kopplung kommt laut Anforderungen erst in Stufe 6 nach
    „Griffbrett lernen“). Bitte anpassen, danach `python werkzeuge/akkordtypen_einbauen.py`
  - Moll-Blues in Es-Moll schreibt die App `Esm7 | Asm7 | … | Ces7 | B7` (♭VI von es-Moll ist Ces,
    richtig, aber ungewohnt). Passt das, oder lieber die übliche Schreibweise des Tons (H7)?

### Skalen & Akkorde – Griffe nach Lage und Eingabe per Akkordname
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 14.12.2026
- **Schlagworte:** Akkorde, Griffe, Lagen, Voicings, Akkordsymbol
- **Ziel:** Im Reiter „Akkorde“ sieht man spielbare Griffe eines Akkords nach Lage statt aller
  Akkordtöne auf einmal, und man kann einen Akkord direkt über seinen Namen eingeben
  (z. B. `F2`, `D°`, `C/E`)
- **Fertig, wenn:**
  - Neuer Eingabemodus „Akkordname“ neben Baukasten, Töne eingeben, Griff eingeben
  - Testfälle Akkordname: `F2` → Fsus2, Fadd9 als zweiter Vorschlag; `Csus4`; `D°` →
    verminderter Dreiklang; `D°7` → verminderter Septakkord; `C/E` → Basston E; `Am7`,
    `Cmaj7`, `G7`; mit Schalter „Deutsch“: `H7` = H-Dur mit Septime, `B` = B♭, `Fism` bzw.
    `F#m` = Fis-Moll; Unsinn wie `X9` gibt eine verständliche Meldung statt eines Fehlers
  - Griffliste für den aktuellen Akkord (aus jedem Eingabemodus außer „Griff eingeben“),
    sortiert nach Lage (tiefster gegriffener Bund), Bezeichnung z. B. „offen“, „1. Bund“,
    „5. Bund“; Klick zeigt genau diesen Griff auf dem Griffbrett, die übrigen Akkordtöne
    bleiben blass sichtbar
  - Plausibel geprüft: C-Dur zeigt den offenen C-Griff, F-Dur den Barré-Griff im 1. Bund,
    Fsus2 und Csus4 liefern spielbare Griffe; kein Griff überschreitet die Spannweite
  - Funktioniert in Chromium (Windows) und iPad-Safari; Offline-Betrieb bleibt erhalten (neue
    Version in `sw.js` übernommen); README beschreibt die neuen Funktionen
- **Grenzen:** App bleibt eine einzelne Datei ohne externe Bibliotheken; Reiter „Skalen“ und
  die bestehenden Eingabemodi verhalten sich unverändert; gespeicherte Einstellungen
  (localStorage) dürfen nicht verloren gehen
- **Punkte:**
  - [x] Entscheidungen im Chat (07.12.2026): eigener Modus „Akkordname“ (kein gemeinsames Feld
        mit „Töne eingeben“, weil z. B. `E` sonst mehrdeutig ist); `F2` primär als sus2, add9 als
        Alternative; `°` = verminderter Dreiklang, `°7` = verminderter Septakkord;
        Slash-Akkorde unterstützt; deutsche Namen folgen dem vorhandenen Schalter
  - [x] Entscheidung im Chat (07.12.2026): Lagen als **konkrete Griffe** (Variante B), nicht
        als bloßes Bundfenster; übrige Akkordtöne blass im Hintergrund
  - [x] Gebaut und in Edge (Windows) getestet (07.12.2026, Claude Code), Branch
        `akkordname-griffe`: Modus „Akkordname“, Griffliste nach Lage, Klick zeigt den Griff,
        übrige Akkordtöne blass; alle Testfälle aus „Fertig, wenn“ bestanden (automatisch über
        eine Testseite); 471 Griffe aus 18 Akkorden in Standard und Drop D ohne Regelverstoß;
        Reiter „Skalen“ und die alten Eingabemodi zeichnen genau wie auf `main`; gespeicherte
        Einstellungen bleiben. `sw.js` unverändert: Die Update-Prüfung vergleicht den Inhalt aller
        Dateien, die geänderte `index.html` wird also erkannt; neue Dateien gibt es nicht.
        Regeln ergänzt (Umsetzung): höchstens 4 Finger, Barré nur über den tiefsten Bund und ohne
        Leersaite darunter, gleicher Bund mit höherem dazwischen nur als Teilbarré; je Lage
        höchstens zwei Griffe, der zweite nicht bloß der erste mit weniger Saiten
  - [x] Entscheidungen im Chat zu den Griffregeln (07.12.2026, Antworten auf die Fragen an den
        Chat und zwei Ergänzungen von Andreas):
        a) **Daumen:** Ein Ton auf der tiefen E-Saite darf mit dem Daumen gegriffen werden und
           zählt nicht als Finger. Solche Griffe tragen in der Liste den Zusatz „Daumen“; ob sie
           spielbar sind, entscheidet Andreas selbst
        b) **Flacher Finger auf Nachbarsaiten:** Direkt benachbarte Saiten im selben Bund dürfen
           in jedem Bund mit einem flachen Finger gegriffen werden und zählen als ein Finger.
           Testfall: `2 2 4 4 5 5` (drei Finger) muss erscheinen. Liegt eine Saite mit anderem
           Bund dazwischen, gilt weiter die bestehende Teilbarré-Regel
        c) **Optionstöne:** Pflicht ist immer der Ton, der im Namen steht (add9 → 9, 11 → 11,
           13 → 13), dazu Grundton, Terz (bzw. 2/4 bei sus) und Septime. Bei 13er-Akkorden
           dürfen 9, 11 und Quinte fehlen (die 11 ist dort üblicherweise weggelassen), bei
           11er-Akkorden die 9 und die Quinte
        d) **Sortierung:** Ungewohnte Griffe nicht löschen, sondern nach hinten: zuerst die
           gebräuchlichen Griffe nach Lage, dahinter die ungewohnten (z. B. F `1 0 3 2 x x`,
           Daumen-Griffe, Exoten aus b)), optisch abgesetzt. Was als ungewohnt gilt, ergibt sich
           aus der Bewertung (Umsetzung); der Barré-Griff für F muss vor `1 0 3 2 x x` stehen
  - [x] Regeln a) bis d) umgesetzt und in Edge getestet (07.12.2026, Claude Code): `2 2 4 4 5 5`
        erscheint bei F♯m11 (so benennt „Griff eingeben“ ihn) unter „ungewohnt“; F-Barré vorn,
        Daumen-Griff hinten; C13 (20 Griffe) und Cmaj9 (20) haben mehrere; Fadd9 enthält in jedem
        Griff das G; 754 Griffe ohne Regelverstoß; alte Modi und Reiter „Skalen“ wie auf `main`.
        Abweichung: F `1 0 3 2 1 x` erscheint als `1 0 3 2 1 1 · Daumen` (gleiche Handform mit
        hoher e-Saite; die Variante mit einer Saite weniger entfällt nach der Regel gegen bloße
        Teilmengen); `1 0 3 2 x x` entfällt aus demselben Grund. Umsetzung: ungewohnt = nur mit
        Daumen oder flachem Finger spielbar oder ≥ 2 gedämpfte hohe Saiten; je Lage 2 gebräuchliche
        und 3 ungewohnte; in der Bewertung zählt der Daumen wie ein Finger, zwei Nachbarsaiten im
        tiefsten Bund gelten nicht als Barré, bei 11er/13er-Akkorden kein Bonus für die Quinte
  - [x] Entscheidungen im Chat (07.12.2026): Abweichung `1 0 3 2 1 1 · Daumen` statt
        `1 0 3 2 x x` akzeptiert. Griffliste: gebräuchliche Griffe immer sichtbar, ungewohnte
        eingeklappt hinter einer Zeile „weitere Griffe (n)“, keine Bundgrenze. Blättern: Knöpfe
        ◀ ▶ neben dem Akkordnamen für vorigen/nächsten Griff, am Laptop zusätzlich Pfeiltasten
        links/rechts; geblättert wird durch die sichtbaren Griffe (ungewohnte nur, wenn
        aufgeklappt). Klick auf einen Listeneintrag bleibt wie gebaut
  - [x] Eingeklappte Liste und Blättern umgesetzt und in Edge getestet (07.12.2026, Claude Code):
        G zeigt 18 gebräuchliche Griffe, „weitere Griffe (10)“ klappt auf (28) und zu; ◀ ▶ und
        Pfeiltasten wechseln den Griff und markieren den Eintrag; Reihenfolge „alle Töne“, dann
        die sichtbaren Griffe, kein Umlauf (am Anfang/Ende Knopf ausgegraut, Pfeiltaste ohne
        Wirkung); Pfeiltasten wirken nicht in Eingabe- und Auswahlfeldern, nicht mit Umschalt/Strg,
        nicht im Reiter „Skalen“ und nicht bei „Griff eingeben“; Zuklappen mit gewähltem
        ungewohntem Griff springt auf „alle Töne“; Auf/Zu wird gespeichert; ◀ ▶ 44 × 44 px,
        Listenknöpfe 36 px hoch; bisherige Tests weiter grün
  - [x] Test durch Andreas (07.12.2026): Auswahl der Griffe verbesserungswürdig, manche schwer zu
        greifen, gute fehlen. Beispiel C13: `8 5 8 5 5 5` erscheint, `6 5 5 5 5 5` nicht (Grund:
        B im Bass, also Umkehrung C13/B). Eine echte Spielbarkeitsprüfung ist zu aufwendig und
        wird nicht gebaut
  - [x] Entscheidungen im Chat (07.12.2026), drei Ergänzungen:
        e) **Schalter „Umkehrungen“** (Standard aus): an = jeder Akkordton darf im Bass liegen.
           Solche Griffe heißen mit Bass, z. B. „C13/B“, und tragen bei Terz, Quinte, Septime im
           Bass den Zusatz „1. / 2. / 3. Umkehrung“ (bei 9, 11, 13 im Bass nur der Slash-Name).
           Slash-Akkorde aus dem Akkordnamen (`C/E`) gelten weiter fest
        f) **Eigene Bewertung:** An jedem Griff „★“ (gut) und „✕“ (ausblenden). Gute Griffe stehen
           vorn, ausgeblendete verschwinden; eine Möglichkeit, Ausgeblendete wieder zu zeigen und
           zurückzuholen, gehört dazu. Gilt für genau diesen Akkord und Griff, gespeichert im
           Browser (je Gerät getrennt, kein Abgleich)
        g) **CAGED-Formen benennen:** In Standardstimmung werden Dur- und Moll-Griffe, die einer
           der fünf CAGED-Formen entsprechen, mit der Form bezeichnet, z. B. „2. Bund · D-Form“.
           Eine CAGED-Form ist **keine Umkehrung** (der Grundton liegt im Bass), sondern eine
           andere Griffform desselben Akkords. Vorlagen sind die offenen Griffe, verschoben, der
           Sattel wird zum Barré bzw. Zeigefinger:
           Dur: C `x 3 2 0 1 0`, A `x 0 2 2 2 0`, G `3 2 0 0 0 3`, E `0 2 2 1 0 0`, D `x x 0 2 3 2`;
           Moll: C `x 3 1 0 1 x`, A `x 0 2 2 1 0`, G `3 1 0 0 3 3`, E `0 2 2 0 0 0`,
           D `x x 0 2 3 1`.
           Ein Griff gilt als Form, wenn jede klingende Saite dem verschobenen Vorbild entspricht
           (Teilgriffe mit mindestens 4 Saiten zählen) und der tiefste Ton der Grundton ist.
           Fehlt eine Form in der Liste, wird sie ergänzt, sofern sie die Griffregeln erfüllt
           (die volle C- und G-Form sind oft schwer; dann reicht ein Teilgriff). CAGED-Formen
           gelten als gebräuchlich. Andere Stimmungen und Septakkorde: keine Formnamen
        h) **Blättern:** ▶ klappt die ungewohnten Griffe nicht automatisch auf; sie kommen erst
           nach „weitere Griffe“ dazu (bleibt wie gebaut)
  - [x] e) bis g) umgesetzt und in Edge getestet (07.12.2026, Claude Code): E, C, Am zeigen alle
        fünf CAGED-Formen (G-Form voll), in Drop D und bei C7/Cmaj7/C/E keine Formnamen; C13 mit
        Umkehrungen zeigt `6 5 5 5 5 5` als „C13/B · 3. Umkehrung“ (ohne Schalter nicht), C zeigt
        `0 3 2 0 1 0` als „C/E · 1. Umkehrung“; ★ und ✕ (44 px, neben ◀ ▶, wie entschieden statt an
        jedem Griff) überstehen ein Neuladen, „ausgeblendet (n)“ zeigt und ✕ holt zurück, ◀ ▶ folgt
        der Reihenfolge. **Abweichung:** Die D-Form (`x x 2 4 5 4`) verstieß gegen die Fingerregel
        „gleicher Bund mit höherem dazwischen nur als Barré“; für CAGED-Formen gilt sie deshalb nicht.
        Umkehrungen: Auswahl je Lage und Basston (sonst verdrängen sie sich gegenseitig). Bisherige
        Tests weiter grün
  - [x] Erste Tests durch Andreas (07.12.2026): (1) D°7 listet „Cesbb7“: Fehler in der
        Benennung, richtig wäre H°7 (dim7 ist symmetrisch: D°7 = F°7 = As°7 = H°7; Ces → H, nie
        „bb7“ im Namen); (2) Einklang-Dopplungen wie `0 3 2 0 5 0` bei C/E (E auf H5 und leerer
        e-Saite) sollen grundsätzlich herausfallen; (3) mit Umkehrungen wird die Liste
        unüberschaubar (H7: über 70 Griffe), es braucht Filter
  - [x] **Entscheidung (07.12.2026, Andreas: „erst einmal so machen“, Ergebnis wird geprüft):**
        (1) als Fehlerbehebung; (2) Filter „keine Einklang-Dopplung“, immer aktiv, ohne Schalter
        (Oktaven bleiben erlaubt); (3a) Basston-Auswahl statt Schalter „Umkehrungen“: Knöpfe
        Grundton, Terz, Quinte, Septime (bei Optionsakkorden auch 9, 11, 13), mehrfach wählbar,
        Standard nur Grundton; (3b) Lage-Filter mit Knöpfen alle, offen–4., 5.–8., 9.–12.,
        ab 12. Bund, mehrfach wählbar. Damit ist auch die Frage an den Chat beantwortet
  - [x] (1) bis (3b) umgesetzt und in Edge getestet (07.12.2026, Claude Code): (1) „Cesbb7“ war
        die Tonliste (Ces mit Intervall ♭♭7); jetzt D°7 | F°7 | As°7 | H°7 ohne Schrägstrich (en:
        A♭°7, B°7), Töne D F As H, Intervall „°7“ statt „♭♭7“ (auch auf dem Griffbrett bei
        „Intervalle“); (2) Einklang-Filter wirkt stark: G 21 → 11 gebräuchliche Griffe, vor allem
        fallen Griffe mit Leersaite und gleichem gegriffenem Ton weg (z. B. `3 2 5 0 0 x`); (3a)
        Basston-Knöpfe nur für vorhandene Töne, sus „Vorhalt“, Optionstöne mit Intervall, letzter
        wirksamer Knopf bleibt an, bei C/E keine Knöpfe; H7: Grundton 12 (15 mit weiteren), Terz 9
        (nur H7/Dis), beide 21; (3b) „5.–8.“ zeigt nur Lagen 5–8, kombinierbar, gilt auch für ★;
        Auswahl übersteht Neuladen; ◀ ▶ nur durch gefilterte Griffe. Standardfilter: H7 12 Griffe
        (15 mit „weitere Griffe“), C13 7 (19). Alter Schalter „Umkehrungen“ wird verworfen,
        Bewertungen bleiben. Bisherige Tests weiter grün
  - [x] iPad-Safari: von Andreas erfolgreich getestet (07.12.2026)
  - [x] Entscheidung (07.12.2026): Lage-Bereiche „9.–11.“ und „ab 12.“ (statt „9.–12.“), damit jeder
        Griff genau einem Bereich angehört; ab dem 12. Bund wiederholen sich die offenen Griffe
  - [x] Entscheidung (07.12.2026): Erklärteile unter dem Griffbrett werden zu **Knöpfen**, die je
        einen aufklappbaren Bereich unter dem Griffbrett öffnen (kein Fenster darüber, Griffbrett
        bleibt sichtbar):
        i) **„Akkord erklärt“** (Reiter „Akkorde“): zum angezeigten Akkord und Griff. Aus der
           Rechnung: ausgeschriebener Name, Töne mit Rolle (z. B. H Grundton, Dis große Terz …),
           Aufbau als Terzen und Halbtonschritte, andere Namen für dieselben Töne (inkl. der
           Deutungen der Namensfindung), Tonarten, in denen der Akkord leitereigen vorkommt, mit
           Stufe (Dur und natürliches Moll), wohin er sich auflöst (bei Dominanten: Quintfall);
           zum gewählten Griff: Basston/Umkehrung, CAGED-Form, fehlende Töne, Dopplungen,
           Leersaiten/Barré/Daumen. Aus `docs/akkordtypen.md` (je Akkordtyp): Ausgeschrieben,
           Klang, Stil, Gebräuchlichkeit (Alltag/Stilmittel/Exot), Verwendung, Skalen; Skalen als
           Link, der in den Reiter „Skalen“ wechselt und Skala und Grundton einstellt
        j) **„Akkordlehre“**: feste Kurztexte aus `docs/akkordtypen.md`, der zum Akkord passende
           Abschnitt hervorgehoben
        k) **„Regeln“**: die bisherigen Texte „Namensfindung“ und „Griffe“; im Reiter „Skalen“
           entsprechend ein Knopf „Positionen“ mit dem bisherigen Text
        Die Inhalte je Akkordtyp hat der Chat geschrieben (`docs/akkordtypen.md`); Andreas liest
        mit, Korrekturen laufen über den Chat
  - [x] Lage-Bereich „9.–11.“/„ab 12.“ geändert (07.12.2026, PR #2)
  - [x] Knöpfe i) bis k) umgesetzt (07.12.2026, Branch `akkord-erklaert`, PR #2). Texte aus
        `docs/akkordtypen.md` unverändert als Block in `index.html`, eingebaut mit
        `werkzeuge/akkordtypen_einbauen.py` (nach Korrekturen erneut ausführen). Zuordnung über
        Intervalle (Varianten, Umkehrungen, Slash treffen denselben Eintrag; C9sus4 = C11 ohne
        Terz). Alle Testfälle aus dem Auftrag in Edge bestanden, bisherige Tests weiter grün.
        Abweichung: Die bisherigen Hinweistexte sind jetzt eingeklappt (Knöpfe „Regeln“ bzw.
        „Positionen“) statt immer sichtbar
  - [x] Entscheidungen im Chat zu den Fragen 1–4 (07.12.2026, Empfehlungen des Chats von Andreas
        übernommen):
        1) Abschnitte „Terzschichtung“ und „Stufen und Funktion“ werden immer angezeigt, aber **nie
           hervorgehoben**; in `docs/akkordtypen.md` heißen sie jetzt „(Grundlage)“ statt „(immer)“
        2) C7♯11: kein eigener Skalen-Eintrag mehr; der Text nennt Lydisch-Dominant als anderen Namen
           derselben Tonleiter (in `docs/akkordtypen.md` geändert)
        3) `Cj7` (deutsche Jazz-Schreibweise, eindeutig) wird in der Namenseingabe verstanden.
           `C7+` wird **nicht** aufgenommen: mehrdeutig (Jazz meist C7♯5, französische und
           lateinamerikanische Notation Cmaj7); in `docs/akkordtypen.md` ersetzt durch `C+7`
        4) ♯9 bleibt als übermäßige None geschrieben (Fisis bei E7♯9: große Terz und ♯9 klingen
           gleichzeitig, das ist der Witz des Akkords), mit klingendem Ton daneben: „Fisis (klingend G)“
  - [x] Entscheidungen 1–4 umgesetzt (07.12.2026, PR #2): „(Grundlage)“ nie hervorgehoben (C: nur
        „Die vier Dreiklänge“ und „CAGED“); Texte neu eingebaut; `Cj7`/`Cj9`/`Cj13` = maj, `C+7` =
        C7♯5 ging schon, `C7+` bleibt unverstanden; „Fisis (klingend G)“ in Tonliste und „Akkord
        erklärt“, auf dem Griffbrett nur „Fisis“. Gilt für alle ungewohnten Namen (Doppelvorzeichen,
        Ces, Fes, Eis, His), z. B. As-Moll: „Ces (klingend H)“. Alle Tests in Edge grün
  - [x] Test durch Andreas (07.12.2026, Testanleitung PR #2, Edge): 2, 3, 5–7, 10–12, 14–17 passen;
        Wünsche zu 1, 4, 8, 9/14 und zur Schriftgröße bei „Regeln“; 13 (iPad) noch offen
  - [x] Entscheidungen im Chat (07.12.2026) zum Test:
        l) **Knöpfe exklusiv:** Es ist höchstens ein Bereich offen. Ein Knopf öffnet seinen Bereich
           und schließt einen anderen offenen; ein zweiter Tipp auf den aktiven Knopf schließt ihn.
           Gespeichert wird, welcher Knopf offen ist
        m) **Tonarten verständlicher** („Akkord erklärt“): Einleitungssatz, z. B. „C kommt in diesen
           Tonarten als leitereigener Akkord vor:“; je Tonart Stufe **und** Funktionsname mit kurzer
           Erklärung in Klammern, z. B. „C-Dur: I · Tonika (Grundakkord, Zuhause)“, „F-Dur: V ·
           Dominante (führt zurück zum F)“, „G-Dur: IV · Subdominante (entfernt sich vom G)“, in Moll
           z. B. „a-Moll: III · Durparallele“. Übrige Stufen mit den deutschen Funktionsnamen
           (Tonikaparallele, Subdominantparallele, Dominantparallele …). Sortierung: zuerst die
           Tonart, in der der Akkord Tonika ist, dann die übrigen
        n) **Gleichwertige Namen als Link** (z. B. D°7 → F°7, As°7, H°7, ebenso bei übermäßigen
           Dreiklängen und anderen Mehrfachdeutungen): Ein Tipp öffnet diesen Akkord im Modus
           „Akkordname“, damit man sieht, dass die Töne gleich bleiben und der Griff wandert. Kein
           Link ins Internet (App läuft offline)
        o) **Akkordlehre nur passende Abschnitte:** Angezeigt werden nur die Abschnitte, die zum
           Akkord passen, darunter ein Knopf „alle Abschnitte zeigen“ (dort ohne Hervorhebung).
           Die Abschnitte „(Grundlage)“ erscheinen nur noch unter „alle“; das **ersetzt
           Entscheidung 1)** von vorhin
        p) **Schrift bei „Regeln“ und „Positionen“** so groß wie der übrige Erklärtext
        q) **„klingend“ bleibt bei allen ungewohnten Namen** (Doppelvorzeichen, Ces, Fes, Eis, His),
           wie gebaut: Die App ist für einen Gitarristen, dort sind diese Namen ungewohnt. Damit ist
           die Frage an den Chat beantwortet
  - [x] l) bis p) umgesetzt (07.12.2026): Knöpfe im Reiter „Akkorde“ exklusiv; Tonarten mit
        Einleitungssatz, Stufe und Funktion (Tonika zuerst, Tonartname passend zur Schreibweise:
        Fis ist IV in Cis-Dur); andere und gleichwertige Namen als Links (bei °7 und + ohne
        Bassangabe: C+ = E+ = As+); Akkordlehre nur passende Abschnitte mit „alle Abschnitte
        zeigen“; Schrift in „Regeln“ und „Positionen“ 15 px wie der übrige Text. Testanleitung in
        PR #2 angepasst, alle Tests in Edge grün
  - [x] Test durch Andreas (07.12.2026, Edge): Testanleitung PR #2, Punkte 1–12 und 14–20 passen
  - [x] Entscheidungen im Chat (07.12.2026) zu den Fragen nach dem zweiten Test:
        r) **Zielgruppe erweitert:** Das Tool ist zuerst für Andreas, soll aber auch an andere
           weitergegeben werden, die weniger Grundwissen haben. Erklärtexte deshalb ausführlicher
           und ohne Fachwissen verständlich (Fachbegriffe erklären statt voraussetzen)
        s) **Funktionstexte nach `docs/akkordtypen.md`:** Die Kurzerklärungen der Funktionen
           (Konstante `FUNKTION`) wandern als eigener Abschnitt in die Datei und werden dort vom
           Chat nach r) ausführlicher geschrieben; die App bekommt sie über
           `werkzeuge/akkordtypen_einbauen.py`
        t) **D°7 zeigt „Septakkorde“ und „Symmetrische Akkorde“:** bleibt so, beides trifft zu
        Reihenfolge (Andreas): erst Merge und iPad-Test, dann s)
  - [x] iPad-Safari (07.12.2026, Andreas): nur flüchtig getestet, sah gut aus; gründlich wurde am
        Laptop getestet. Andreas belässt es dabei (Punkt 13 gilt als erledigt)
  - [x] Beobachtung auf dem iPad und Entscheidung im Chat (07.12.2026):
        u) **„Positionen“ (Reiter „Skalen“) zeigt nur den Text zur gewählten Skala:** bei
           Pentatonik und Blues die 5 Boxen (2 Töne pro Saite, Blue Note), bei 7-Ton-Skalen die
           7 Positionen (3 Töne pro Saite). Bisher stand bei Dur auch der Pentatonik-/Blues-Text da.
           Hinweis zu offenen und Drop-Stimmungen bleibt bei beiden
        Eine Erklärung je Skala („Skala erklärt“) ist eine eigene Aufgabe, siehe Block „Skala erklärt“
  - [x] u) umgesetzt (07.12.2026, Branch `positionen-funktionen`, PR #3): „Positionen“ zeigt bei
        Pentatonik und Blues nur die 5 Boxen, bei 7-Ton-Skalen nur die 7 Positionen (dazu der Satz
        zum Charakterton); Hinweis zu offenen und Drop-Stimmungen bei beiden; Wechsel tauscht den Text
  - [x] s) umgesetzt (07.12.2026, PR #3): Abschnitt „Funktionen“ am Ende von
        `docs/akkordtypen.md`, je Stufe „### Dur, Stufe V“ bzw. „### Moll, Stufe V“ mit Feldern
        `Funktion` und `Erklärung`; **T** = Grundton der Tonart (bisher `§` im Code). Texte
        unverändert; Anzeige in Edge gegen `main` verglichen (19 Akkorde, deutsch und englisch: gleich)
  - [x] PR #3 getestet (Andreas, Testanleitung im PR): passt (Rückmeldung im Chat 09.12.2026)
  - [x] PR #3 gemergt (09.12.2026, auf Wunsch von Andreas über den Auftrag, Merge-Commit `3001616`);
        GitHub Pages neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`. Chat-Änderungen
        (`docs/akkordtypen.md` Kopf, `docs/skalen.md`) direkt danach auf `main` gesichert, damit der
        Branch für „Skala erklärt“ sie schon enthält
  - [x] Frage von Claude Code beantwortet (Chat, 09.12.2026): Einleitung zu „## Akkordlehre“ in
        `docs/akkordtypen.md` auf das Verhalten nach o) angepasst (nur Doku, keine Anzeige)
  - [x] Funktionstexte ausführlicher geschrieben (Chat, 14.12.2026): Abschnitt „Funktionen“ in
        `docs/akkordtypen.md`, je Stufe neues Feld **Ausführlich** (Einsteiger, feste Beispiele in
        C-Dur bzw. a-Moll); Feld `Erklärung` bleibt als Kurztext für die Zeile „Tonarten“; neu am
        Ende „### Grundbegriffe der Funktionen“ (Stufe, Funktion, Hauptfunktionen, Parallele,
        Kadenz, Leitton). Kurztexte unverändert
  - [x] Ergänzt (Chat, 14.12.2026, Wunsch von Andreas: „In C-Dur wird gerne D-Dur als
        Übergangsakkord nach G-Dur verwendet“): Einträge „### Doppeldominante“ und
        „### Zwischendominante“ (mit Herkunft der Namen und englischen Bezeichnungen) sowie
        Grundbegriff „Funktionstheorie und Stufentheorie“
  - [x] Entscheidungen im Chat (14.12.2026, Andreas):
        ae) **„T“ ausgeschrieben:** In den Kurztexten steht jetzt „Grundton der Tonart“ statt des
            Platzhalters T (Wunsch von Andreas, obwohl die App dort bisher den Ton zeigte; Chat hat
            darauf hingewiesen). Die App zeigt den Text, wie er in der Datei steht
        af) **Ausführliche Texte** in „Akkord erklärt“: unter der Zeile „Tonarten“ aufklappbar „Was
            bedeuten die Funktionen?“ mit den ausführlichen Texten der Funktionen, die in der Zeile
            vorkommen (je Funktion einmal), darunter „Grundbegriffe der Funktionen“
        ag) **Doppeldominante und Zwischendominanten** erscheinen in der Zeile „Tonarten“, nach den
            leitereigenen Einträgen, nur bei Dur-Dreiklängen und Septakkorden und nur in Tonarten,
            in denen der Akkord **nicht** leitereigen ist. In Dur-Tonarten als Dominante zur II., IV.,
            V. und VI. Stufe (V/V heißt „Doppeldominante“, die übrigen „Zwischendominante zu …“);
            in Moll-Tonarten nur die Doppeldominante (H7 in a-Moll). Beispiele: D → „C-Dur:
            Doppeldominante (führt zur Dominante G)“, „F-Dur: Zwischendominante zu Gm“, „B-Dur:
            Zwischendominante zu Gm“; E7 → „C-Dur: Zwischendominante zu Am“; C7 → „C-Dur:
            Zwischendominante zu F“, C (ohne 7) dort nicht
  - [x] Chat-Texte auf `main` gesichert und gepusht (14.12.2026, Claude Code, Commit `e0b93aa`):
        `docs/wissen/wie-akkorde-zusammenspielen.md` (neu, auf GitHub lesbar),
        `docs/akkordtypen.md` (Abschnitt „Funktionen“), `IDEEN.md`, `STAND.md`
  - [x] ae) bis ag) umgesetzt (14.12.2026, Claude Code, Branch `dominanten`, PR #7): Kurztexte wie
        in der Datei; Doppeldominante und Zwischendominanten nach den leitereigenen Einträgen unter
        „Außerhalb der Tonart, als Dominante zu einem ihrer Akkorde:“; „Was bedeuten die
        Funktionen?“ aufklappbar mit den ausführlichen Texten (je Funktion einmal) und den
        Grundbegriffen. Alle Fälle aus dem Auftrag in Edge bestanden (D, E7, C7, C, H7, Cmaj7,
        Moll-Akkorde); leitereigene Einträge in 18 Akkorden gleich wie `main`. **Umsetzung
        entschieden:** Reihenfolge Doppeldominante zuerst (Dur vor Moll), dann Zwischendominanten
        zur II., IV., VI. Stufe; nach der Regel ag) erscheinen auch Moll-Doppeldominanten bei
        Dur-Dreiklängen (D → „c-Moll: Doppeldominante“) und z. B. „E-Dur: Zwischendominante zu A“
        bei E7. Nebenbei: Klasse `.teil` aus PR #6 doppelt vergeben, Griff-Abschnitt in „Akkord
        erklärt“ war seit PR #6 grau und schmal – in PR #7 behoben (`.teilhinweis`)
  - [x] Test PR #7 durch Andreas am Laptop (14.12.2026): passt
  - [x] PR #7 gemergt (14.12.2026, auf Wunsch von Andreas, Merge-Commit `e229977`); GitHub Pages
        neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] Test iPad (Andreas, 14.12.2026, Testanleitung PR #7, Schritt 9): passt
  - [x] Frage von Claude Code beantwortet (Chat, 14.12.2026, Andreas bestätigt): Der Hinweis
        „a-Moll-Einträge wie bisher“ bei E7 im Auftrag war falsch (E7 hatte nie einen).
        aj) **Dur-Dominante in Moll:** Die Zeile „Tonarten“ zeigt bei E und E7 (allgemein: Dur-Dreiklang
            und Septakkord auf der 5. Stufe einer Moll-Tonart) „a-Moll: V · Dur-Dominante (aus Harmonisch
            Moll, führt stark zurück zum Grundton der Tonart)“, bei den
            leitereigenen Einträgen. Text: neuer Eintrag „### Moll, Dur-Dominante“ in
            `docs/akkordtypen.md` (Chat, 14.12.2026); erscheint auch in „Was bedeuten die Funktionen?“
  - [x] aj) umgesetzt (14.12.2026, Claude Code, Branch `moll-dominante-skalennamen`, PR #8, zusammen
        mit ak)): E, E7 → „a-Moll: V · Dur-Dominante (…)“, H7 in e-Moll, A7 in d-Moll; Em weiter
        Moll-Dominante; Doppeldominante H7 in a-Moll unverändert; „Was bedeuten die Funktionen?“ mit
        dem neuen Text. Regel: Dur-Dreiklang oder Dominantseptakkord auf der 5. Stufe einer
        Moll-Tonart, alle Töne in Harmonisch Moll (deshalb auch z. B. C in f-Moll, G7 in c-Moll).
        Übrige Einträge in 18 Akkorden gleich wie `main`
  - [x] Test PR #8 durch Andreas am Laptop (14.12.2026): passt
  - [x] PR #8 gemergt (14.12.2026, auf Wunsch von Andreas, Merge-Commit `cede196`); GitHub Pages
        neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] Test iPad (Andreas, 14.12.2026, Testanleitung PR #8, Schritt 11): passt
  - [ ] Übrige Texte in `docs/akkordtypen.md` nach r) durchsehen (Chat)
  - [x] PR #2 gemergt (07.12.2026, auf Wunsch von Andreas über den Auftrag, Merge-Commit `dd645c1`);
        GitHub Pages neu gebaut, veröffentlichte `pentatonik/index.html` gleich `main`
  - [x] PR #1 gemergt (07.12.2026, auf Wunsch von Andreas, Merge-Commit `5795a15`)
- **Nächster Handgriff:** Chat: übrige Texte in `docs/akkordtypen.md` durchsehen
- **Ungeprüft / unsicher:** iPad-Safari (Touch, Breite der Griffliste); welche Griffe „die
  besten“ und welche „ungewohnt“ sind, ist eine Bewertung (Formel in `findGrips`); Daumen-Griffe
  nur grob begrenzt (Daumen höchstens 2 Bünde vom Zeigefinger entfernt); per Doppelklick
  (`file://`) nur geprüft, dass die App lädt und zeichnet (Tests liefen über einen lokalen Server)
- **Wartet auf Andreas:** –
- **Wo:** `main` (PR #1–#3, #7 und #8 gemergt; Branches `dominanten`, `moll-dominante-skalennamen` bestehen noch; Branches `akkordname-griffe`, `akkord-erklaert`,
  `positionen-funktionen` bestehen noch); `pentatonik/index.html`, `pentatonik/README.md`,
  `README.md`, `docs/akkordtypen.md`, `werkzeuge/akkordtypen_einbauen.py`
- **Nicht gesichert:** –
- **Chats:** https://claude.ai/chat/f6239a54-6cce-4100-a2ce-972dac427489
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Akkordfolge (Backing Tracks, Stufe 1)
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 14.12.2026 · **Zuletzt:** 15.12.2026
- **Schlagworte:** Akkordfolge, Progression, Backing Track, Üben, Vorlagen, Blues
- **Ziel:** Eine Akkordfolge eingeben oder aus Vorlagen wählen, Akkord für Akkord durchschalten oder
  im Tempo abspielen; Griffbrett, Griff und Überlagerung wechseln mit. Erste Stufe der Idee
  „Backing Tracks“ (`IDEEN.md`), für sich allein nützlich (auch für Anfänger)
- **Fertig, wenn:**
  - **Ort:** aufklappbarer Bereich „Akkordfolge“ im Reiter „Akkorde“ über dem Griffbrett,
    zugeklappt nur eine Zeile („Akkordfolge ▸“); Zustand gespeichert
  - **Eingabe als Text**, z. B. `Am | F | C G | E7`: `|` trennt Takte, mehrere Akkorde in einem Takt
    teilen ihn gleichmäßig; Namen über die vorhandene Namenserkennung; unbekannte Namen werden
    gekennzeichnet, nicht stillschweigend übergangen. Danach erscheint die Folge als Reihe
    antippbarer Akkorde, nach Takten gruppiert
  - **Vorlagen** zum Antippen, auf dem gewählten Grundton: 12-Takt-Blues (I7 IV7 I7 I7 | IV7 IV7 I7
    I7 | V7 IV7 I7 V7), Pop I – V – VI – IV, Jazz II – V – I, Moll-Kadenz I – IV – V7 – I,
    Flamenco (Andalusische Kadenz) Am – G – F – E (in Moll-Tonarten entsprechend)
  - **Durchschalten** mit ◀ ▶ oder Antippen eines Akkords; der gewählte Akkord wird zum aktuellen
    Akkord (Griff, Überlagerung, „Akkord erklärt“); der aktive Akkord ist in der Reihe hervorgehoben
  - **Griffwahl beim Wechsel:** Ist die Überlagerung an und eine Box/Position gewählt, nimmt die App
    für jeden Akkord den Griff in dieser Box (wie die Kopplung z)); sonst den Griff, der dem
    vorigen am nächsten liegt (geringster Abstand der Lage); beim ersten Akkord gilt w)
  - **„▶ Folge abspielen“:** ein Anschlag pro Takt bzw. pro Akkord im gemeinsamen Tempo (Schläge pro
    Minute, 4/4: ein Akkord pro Takt = 4 Schläge), Instrument laut Umschalter; Akkord, Griffbrett und
    Hervorhebung wechseln mit; Wiederholen am Ende (Schalter „Wiederholen“); erneuter Tipp hält an
  - **Speichern:** mehrere Folgen unter einem Namen (z. B. „Blues in A“), mit Grundton und Tempo;
    laden, umbenennen, löschen
  - **Zukunftssicher (ausdrücklich verlangt):** Die Akkordfolge ist ein **eigenständiges
    Datenformat** (Name, Tonart/Grundton, Taktart, Tempo, Takte mit Akkorden), getrennt gespeichert
    und so beschrieben (README), dass ein späterer Reiter „Begleitung“, ein Export oder eine
    Teilen-Funktion es ohne Umbau lesen kann. Eingabe, Speichern und Abspielen sind ein **eigener
    Code-Baustein**, der ohne Umbau in einen eigenen Reiter umziehen kann
  - Funktioniert in Edge und iPad-Safari, offline; README beschreibt die Funktion
- **Grenzen:** eine Datei ohne Bibliotheken; Reiter „Akkorde“ ohne geöffnete Akkordfolge unverändert;
  noch keine Stile, kein Schlagzeug (Stufen 2–5 der Idee)
- **Punkte:**
  - [x] Entscheidung im Chat (14.12.2026, Andreas): Akkordfolge als aufklappbarer Bereich im Reiter
        „Akkorde“, kein eigener Reiter (der kommt frühestens bei Stufe 3 mit Stilen); Datenformat
        und Code so, dass ein späterer Umzug ohne Umbau geht. Grund: Andreas will sich eine
        spätere kommerzielle Nutzung und die Weitergabe an Anfänger nicht verbauen, aber keinen
        überdimensionierten Reiter, falls es bei Stufe 1 bleibt
  - [x] Umgesetzt (Claude Code, PR der Akkordfolge; Einzelheiten im PR)
  - [x] Test durch Andreas am Laptop (14./15.12.2026), Befunde:
        - Optik: die Schaltfläche „Akkordfolge“ sitzt oben ungünstig (später)
        - Beim Durchschalten stehen alle Griffe im 5.–8. Bund: Ursache ist die vom Chat
          festgelegte Regel „Überlagerung an + Box gewählt → Griff in der Box“ (Box 1
          A-Moll-Pentatonik, E-Form); für reines Durchschalten nicht, was man erwartet (Denkfehler
          im Auftrag, nicht in der Umsetzung)
        - Klick auf „offen–4.“ zeigt alle Akkordtöne statt des ersten Griffs – widerspricht w)
  - [x] Entscheidung im Chat (15.12.2026, Andreas): **PR nicht mergen, liegen lassen.** Andreas will
        weg vom Denken in Funktionen hin zum Denken in Anforderungen (z. B. „Wie greife ich F2?“ ≠
        „Die Band spielt F2, was kann ich solieren?“; Lagerfeuer-Akustik ≠ Funk-Band mit Strat;
        Backing Tracks zeigen die üblichen Griffe je Niveau). Erst die Anforderungen klären (Idee
        „Neuordnung nach Anforderungen“ in `IDEEN.md`), dann entscheiden, wie die Griffwahl der
        Akkordfolge aussieht und was aus dem PR übernommen wird
  - [x] Anforderungen geklärt (`docs/anforderungen.md`, 15.12.2026). Entscheidung im Chat
        (15.12.2026, Andreas): Der PR wird im Umbau Stufe 1 „Neuer Rahmen“ gemergt, die
        Akkordfolge wird zum Einstieg „Lied / Akkordfolge“, **ohne Box-Kopplung**; Griffwahl „nah am
        vorigen Griff“. Weiter im Block „Umbau Stufe 1 – Neuer Rahmen“
- **Nächster Handgriff:** im Block „Umbau Stufe 1 – Neuer Rahmen“ weiter (PR #11 mit diesem PR gemergt 15.12.2026);
  dieser Block wird mit dessen Abschluss archiviert
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**
