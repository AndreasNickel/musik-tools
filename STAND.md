# Stand musik-tools

Stand: 26.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop und iPad getestet; Nacharbeit Stufe 1 und Umbau Stufe 2 „Akkord Einfach“ (gängige Akkorde, senkrechtes Griffbild, Fingersatz, Ansichtsstufen) gemergt (PR #12, #13, 15.12.2026), Laptop und iPad getestet; Umbau Stufe 3 „Lied“ (Griffbilder, Kapo, Zieltöne, Tonart korrigieren) gemergt (PR #14, 17.12.2026), Laptop und iPad getestet; Umbau Stufe 4 „Metronom und Taktarten“ gemergt (PR #15, 17.12.2026), Laptop und iPad getestet; Eingabe der Folge (Vereinheitlichen, Kleinbuchstaben, Hilfe „?“, Rücksprung aus Artikeln) gemergt (PR #16, 17.12.2026), Laptop und iPad getestet (21.12.2026); Antworten 1, 3–6 der Durchsicht (Tonartnamen, Rückfall-Taktart, Tempo-Grenze, Prüfwerkzeug Hilfe) mit Befunden 1–3 (Folge im Feld „Akkordname“, Tonartnamen als Akkord, Auswertung beim Tippen) und Artikel 8 gemergt (PR #17, 22.12.2026), Laptop und iPad getestet; Artikel ohne interne Verweise, Prüfung im Einbau-Werkzeug gemergt (PR #18, 22.12.2026), Laptop und iPad getestet; Umbau Stufe 5a „Samples“ als PR #19 (22.12.2026); 5a–5c gemergt (PR #19–#22); Begleitfigur Boogie als PR #24 (26.12.2026) | Andreas: Test PR #23 (Wörterbuch als Tabelle) und PR #24 (Begleitfigur Boogie, mit Ton) | `pentatonik/` |

## Geplant

### Skalen & Akkorde – Texte in akkordtypen.md durchsehen
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 07.12.2026 · **Zuletzt:** 17.12.2026
- **Schlagworte:** Texte, akkordtypen, Einsteiger, Erklärung
- **Ziel:** Die übrigen Texte in `docs/akkordtypen.md` (Akkordtypen, Akkordlehre) sind nach
  Entscheidung r) vom 07.12.2026 für Einsteiger verständlich: Fachbegriffe erklärt statt
  vorausgesetzt (Funktionen sind schon erledigt)
- **Fertig, wenn:** Der Chat hat alle Abschnitte durchgesehen und überarbeitet, Andreas hat
  stichprobenartig gelesen; Claude Code hat die Texte mit `werkzeuge/akkordtypen_einbauen.py`
  eingebaut
- **Punkte:**
  - [ ] Texte überarbeiten (Chat)
  - [ ] Einbauen (Claude Code)
- **Nächster Handgriff:** Chat: bei Gelegenheit, nicht dringend (aus dem Block „Griffe nach Lage
  und Eingabe per Akkordname“ übernommen)
- **Wartet auf Andreas:** –
- **Wo:** `docs/akkordtypen.md`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Begleitfigur Boogie
- **Zustand:** in Arbeit
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 22.12.2026 · **Zuletzt:** 26.12.2026
- **Schlagworte:** Begleitfigur, Boogie, Rock'n'Roll, Blues, Shuffle, Quinte, Sexte, Septime, Chuck Berry
- **Ziel:** Im Einstieg „Lied“ lässt sich die Folge mit der klassischen Blues- und Rock'n'Roll-Begleitung
  spielen: Grundton liegt, darüber wechseln Quinte und Sexte (bzw. Quinte – Sexte – kleine Septime –
  Sexte), und die Figur wandert bei jedem Akkordwechsel mit (Wunsch Andreas, 22.12.2026). Erste
  Begleitfigur der App; weitere (z. B. Walking Bass) sollen sich später als Daten anhängen lassen
- **Fertig, wenn:**
  - **Reihenfolge:** nach 5c, **vor** dem Block „Akkordtypen: eine Tabelle der Grundformen“
    (Andreas, 22.12.2026)
  - **Figur als Daten:** je Achtel (bzw. Sechzehntel) eine Stufe über dem Grundton des Akkords, gespielt
    als Zweiklang Grundton + Stufe auf den zwei tiefsten passenden Saiten; Raster und Zeichen wie bei
    den Schlagmustern aus 5b (Luftschlag, `x`, `>` gelten auch hier)
  - **Zwei Vorlagen:** „Boogie 5–6“ (`5 5 6 6 5 5 6 6`) und „Boogie 5–6–♭7–6“ (`5 5 6 6 ♭7 ♭7 6 6`);
    als Auswahl neben den Schlagmustern; spielt im Takt der Folge, **gerade und Shuffle** (Schalter
    aus 5b; Chuck Berry spielte oft gerade Achtel über einem Shuffle)
  - **Lage:** Grundton als leere Saite, wo möglich (A, D, E in Standardstimmung), sonst verschiebbar mit
    gegriffenem Grundton auf der E- bzw. A-Saite (Tabelle in Artikel 5, Abschnitt 6). Bei Moll-Akkorden
    gleich (Quinte, Sexte, kleine Septime über dem Grundton); bei Kapo klingend wie die übrigen Töne
  - **Anzeige:** die Töne der Figur leuchten im Griffbild/Griffbrett mit; im Einstieg „Lied“ ein kurzer
    Hinweis mit Link auf Artikel 5, Abschnitt 6
  - Funktioniert mit allen Instrumenten aus 5a (Klavier: Zweiklang in der linken Hand), offline; eigener
    Branch und PR mit Testanleitung; README ergänzt
- **Grenzen:** keine weiteren Figuren in diesem Block (nur vorsehen); kein Schlagzeug, kein Bass
- **Punkte:**
  - [x] Umgesetzt (Claude Code, 26.12.2026, PR #24, Branch `boogie`, `7a58b0f`): Figuren sind Muster mit Ziffern
        (`musterLesen` → `figurLesen`), Vorlagen „Boogie 5–6“ und „Boogie 5–6–♭7–6“ unter „Begleitfigur“ neben den
        Schlagmustern; Zweiklang Grundton + Stufe (`figurSchlag`), gerade und Shuffle; Lage `figurLage` (leere Saite A,
        D, E, sonst gegriffen auf E- bzw. A-Saite im niedrigeren Bund), Kapo; Töne als gestrichelter Ring mit Stufe im
        Griffbild und auf dem Griffbrett, leuchten mit; Hinweis mit Link auf Artikel 5; eigene Figuren im Feld des
        Schlagmusters (`5 x 6> -`), Hilfe „?“ mit zwei Beispielen. Edge automatisch, `abspielen_pruefen.py` 21/21
        (Datei und Server mit Samples). Arbeitsordner `D:\dev\musik-tools-boogie` (git worktree), damit
        `woerterbuch-tabelle` für den Test von PR #23 ausgecheckt bleibt
  - [ ] Test PR #24 durch Andreas (Laptop mit Ton, Schritte 0–7; Server auf 8081), danach iPad
  - [x] ~~**Befund 1 zu PR #24**~~ kein Fehler: Andreas hatte den Server aus dem falschen Ordner gestartet (11:14). Ursprünglich: (Andreas, 27.12.2026, 11:10): Unter `http://localhost:8081/pentatonik/` (Firefox) fehlt
        die Begleitfigur ganz: Neben den Schlagmustern (Ein Anschlag … Shuffle) steht kein „Begleitfigur“ mit „Boogie 5–6“
        und „Boogie 5–6–♭7–6“. Laut Code auf `origin/boogie` (Zeile ~8760) stünde beides in derselben Zeile. Der Server
        auf 8081 liefert also vermutlich nicht den Stand von `D:\dev\musik-tools-boogie` (anderer Ordner, alter Stand oder
        Cache). Siehe Auftrag
- **Nächster Handgriff:** Andreas: PR #24 testen (nach oder neben PR #23)
- **Wartet auf Andreas:** Test PR #24 mit Ton
- **Wo:** Branch `boogie` (PR #24), Ordner `D:\dev\musik-tools-boogie`; `pentatonik/index.html`, `werkzeuge/abspielen_pruefen.py`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 27.12.2026, 11:14; ersetzt den Auftrag zu Befund 1, der sich erledigt hat) **Feste Regel für alle
  Tests, auch künftig:** Claude Code startet die Server für einen Test selbst (richtiger Ordner bzw. Arbeitsordner,
  richtiger Branch, eigener Port je Arbeitsordner) und beendet sie wieder, wenn der Test abgeschlossen ist oder der
  Branch gemergt wird. Andreas startet keinen Server von Hand. Die Testanleitung nennt in Schritt 0 nur noch die
  Adresse, die schon läuft, und woran man den richtigen Stand erkennt (hier: „Begleitfigur“ neben den
  Schlagmustern). Laufen mehrere Server gleichzeitig (PR #23 auf 8080, PR #24 auf 8081), steht in „Wartet auf
  Andreas“, welche Adresse zu welchem PR gehört. Die Regel bitte dauerhaft dort festhalten, wo Claude Code sie bei
  jedem Start liest (`CLAUDE.md`), und in den offenen Testanleitungen (PR #23, PR #24) nachziehen
- **Fragen an den Chat:**
  1. **Stufen für spätere Figuren** (für BT-1 Bass, Walking Bass): Die Figur kennt jetzt `♭3 3 4 ♭5 5 ♯5 6 ♭7 7`
     über dem Grundton, immer als Zweiklang mit dem Grundton. Eine Bassfigur braucht Einzeltöne, den Grundton
     selbst (`1`), die Oktave (`8`) und Töne unter dem Grundton. Bitte beim Festlegen der Grooves angeben, welche
     Stufen und ob Einzelton oder Zweiklang; das Format (je Feld eine Stufe, `-`, `x`, `>`) lässt sich erweitern

### Skalen & Akkorde – Backing Tracks: Bass, Schlagzeug, Stil
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 22.12.2026 · **Zuletzt:** 22.12.2026
- **Schlagworte:** Backing Track, Bass, Schlagzeug, Stil, Mischpult, Üben, Teile, Wiederholung
- **Ziel:** Zu einer Akkordfolge spielt die App eine einfache Band: Bass, Schlagzeug und Begleitung im
  gewählten Stil, jede Spur einzeln laut, leise oder stumm, damit Andreas dazu spielen und solieren kann
  (Anforderungen C-06, D-08, Rest von A-05; Idee „Backing Tracks“ vom 14.12.2026, dort Stufe 5
  „Schlagzeug“; Wunsch Andreas, 22.12.2026: Bass und Schlagzeug)
- **Fertig, wenn:**
  - **Reihenfolge:** nach dem Block „Begleitfigur Boogie“, vor dem Block „Tabelle der Grundformen“ und vor
    Stufe 6 „Griffbrett lernen“ (Andreas, 22.12.2026)
  - **In drei Teilstufen**, jede mit eigenem Branch, PR, Testanleitung und Test durch Andreas:
    - **BT-1 Bass:** Bassfiguren als Daten im Format der Begleitfigur Boogie (Stufen über dem Grundton je
      Zählzeit): nur Grundton, Wechselbass (Grundton – Quinte), Boogie; Walking Bass vorsehen. Bass-Samples
      aus freier Quelle, Lizenz vor dem Einbau prüfen und in „Klänge und Urheber“
    - **BT-2 Schlagzeug:** ein Groove je Stil, passend zu den Schlagmuster-Vorlagen (Pop, Rock mit
      Backbeat, Shuffle, Reggae One Drop, Funk, Walzer; siehe Artikel 9); Bassdrum, Snare, Hi-Hat;
      Schlagzeug-Samples aus freier Quelle, Lizenz prüfen
    - **BT-3 Stil und Mischpult:** Ein Stil wählt Schlagmuster, Begleitfigur, Bass und Schlagzeug zusammen;
      Lautstärke und Stumm je Spur (Gitarre, Bass, Schlagzeug); Teile, Wiederholungen und Stopps in der
      Folge (Rest von A-05)
  - Läuft mit Metronom-Tempo, Taktart, Vorzähler, gerade/Shuffle, Kapo und Transponieren; Griffbild und
    Zieltöne wechseln mit; offline; README ergänzt
- **Grenzen:** klingt wie eine Begleitautomatik, nicht wie eine Band; keine Fills und Variationen außer
  einem einfachen Übergang am Teilende (falls leicht); kein Export als Audiodatei
- **Punkte:**
  - [ ] Stile und Grooves im Chat festlegen (Tabelle wie in Artikel 9), mit Andreas nach Gehör nachbessern
  - [ ] BT-1 umsetzen (Claude Code), Test, mergen
  - [ ] BT-2 umsetzen (Claude Code), Test, mergen
  - [ ] BT-3 umsetzen (Claude Code), Test, mergen
- **Nächster Handgriff:** Chat: Stile und Grooves festlegen, sobald „Begleitfigur Boogie“ läuft; Claude Code:
  nicht vorher beginnen
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/`, `werkzeuge/`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Akkordtypen: eine Tabelle der Grundformen
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 21.12.2026 · **Zuletzt:** 21.12.2026
- **Schlagworte:** Akkorderkennung, Akkordtypen, Intervalle, eine Stelle je Regel, Tests
- **Ziel:** Welche Terz und Quinte zu Dur, Moll, vermindert, übermäßig und sus gehören, steht an
  einer Stelle (Tabelle der Grundformen). Heute legen das `parseChordSuffix` (Name → Intervalle)
  und `builderIntervals` (Baukasten) je für sich fest; `analyzeChord` geht den umgekehrten Weg
  (Töne → Name). Alle drei lesen künftig die Tabelle (Antwort 2 des Chats, 21.12.2026)
- **Fertig, wenn:**
  - Eine Tabelle der Grundformen, die `parseChordSuffix`, `builderIntervals` und `analyzeChord`
    lesen; keine zweite Festlegung im Code
  - Eigene Tests der Akkorderkennung: Vergleich vorher/nachher über alle Grundtöne, Akkordtypen und
    Schreibweisen (Name → Töne, Baukasten → Töne, Töne → Name) ohne Unterschied, dazu
    `werkzeuge/hilfe_pruefen.py` und `werkzeuge/griffe_pruefen.py` ohne Fehler
  - Eigener Branch und PR mit Testanleitung; README (Weichen, „Eine Stelle je Regel“)
  - **Vor** der Idee „Erklären statt still schlucken“ (`IDEEN.md`), die auf diese Stelle aufbaut
  - **Reihenfolge:** nach Teilstufe 5a (Andreas, 22.12.2026: reiner Umbau im Inneren, 5a bringt
    zuerst den Klang; gebraucht erst für die Lernhinweise); außerdem nach den Blöcken „Begleitfigur
    Boogie“ und „Backing Tracks“ (Andreas, 22.12.2026)
- **Punkte:**
  - [ ] Tabelle anlegen, drei Stellen umstellen (Claude Code)
  - [ ] Vergleich vorher/nachher und Prüfwerkzeuge (Claude Code)
  - [ ] Test durch Andreas
- **Nächster Handgriff:** Claude Code: nach den Blöcken Stufe 5 (5c) und „Begleitfigur Boogie“; bis dahin nicht beginnen
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

## Unterbrochen

### Skalen & Akkorde – Umbau Stufe 5 – Klang
- **Zustand:** unterbrochen
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 17.12.2026 · **Zuletzt:** 25.12.2026
- **Schlagworte:** Umbau, Klang, Samples, Service Worker, mehrere Dateien, Schlagmuster, Shuffle, eigene Aufnahmen
- **Ziel:** Gitarre und Klavier klingen natürlich (A-04), Schlagmuster (B-10) und Shuffle sind
  abspielbar, eigene Aufnahmen von Andreas lassen sich einbauen. Die App wird dafür auf mehrere
  Dateien umgestellt (Rahmen „Klang“ in `docs/anforderungen.md`)
- **Fertig, wenn:**
  - **Erst nach Stufe 4** und dem Block „Eingabe der Folge: Korrektur und Hilfe“ (PR #16 gemergt)
  - **In drei Teilstufen**, jede mit eigenem Branch, PR, Testanleitung und Test durch Andreas
    (Entscheidung Chat, 17.12.2026, damit kein Riesen-PR entsteht):
    - **5a Mehrere Dateien und Samples:** Punkte „Mehrere Dateien“, „Instrumente“, „Sparsam“,
      „Rückfall“. Die App klingt danach natürlich, sonst ändert sich nichts an der Bedienung
    - **5b Schlagmuster und Shuffle:** Punkte „Schlagmuster“ und „Shuffle“, auf dem Klang von 5a
    - **5c Eigene Aufnahmen:** Punkt „Eigene Aufnahmen“ mit Werkzeug und Probeeinbau; die
      Probeaufnahme kann Andreas schon während 5a/5b machen
  - **Mehrere Dateien:** Code, Ordner mit Samples und Service Worker, der alles für den
    Offline-Betrieb speichert; Update-Erkennung wie bisher. GitHub Pages und iPad (Home-Bildschirm)
    funktionieren offline. Testen am Laptop über einen lokalen Server (`file://` kann keine Samples
    nachladen); die Testanleitung nennt den Befehl und die Adresse
  - **Instrumente:** Akustikgitarre (Stahlsaiten), E-Gitarre, Klavier. Quellen: tonejs-instruments
    (Samples CC-BY 3.0; E-Gitarre ursprünglich Karoryfer, CC-BY 4.0), Klavier Salamander Grand Piano
    (**CC BY 3.0**, nicht gemeinfrei – berichtigt vom Chat am 22.12.2026 nach Frage 1) oder die Klavier-Samples aus tonejs-instruments. Lizenz jeder Quelle vor
    dem Einbau prüfen und in `README.md` festhalten; in den Einstellungen „Klänge und Urheber“ mit
    Namensnennung
  - **Sparsam:** ein Ton je kleiner Terz, eine Lautstärkestufe, komprimiert (Format, das
    iPad-Safari und Edge abspielen). Größe je Instrument in der README. **Qualität nachladbar:**
    Klangsätze sind als Daten beschrieben (Instrument, Stufe, Töne, Dateien); eine Einstellung
    „Klangqualität: sparsam | hoch“ lädt einen größeren Satz bei Bedarf nach und speichert ihn
    offline. In dieser Stufe nur „sparsam“ liefern, „hoch“ nur vorsehen
  - **Rückfall:** Bis die Samples geladen sind (und wenn sie fehlen), spielt der heutige
    synthetische Klang. Alles läuft weiter über die Weiche „Instrument“
  - **Eigene Aufnahmen:** Ablauf nach `docs/eigene-samples.md` (Chat, 17.12.2026): Andreas legt
    WAV-Dateien in `samples-roh/` (nicht veröffentlicht), ein Werkzeug in `werkzeuge/` schneidet die
    Töne, normalisiert, wandelt um und legt einen neuen Klangsatz an (z. B. „Strat clean“). Eigene
    Klänge erscheinen in der Klangauswahl neben den mitgelieferten. Zuerst ein Probeeinbau mit drei
    Tönen
  - **Schlagmuster (B-10):** ↓↑ im Takt-Raster (Schläge der Taktart aus Stufe 4, Unterteilung in
    Achtel **oder Sechzehntel**), Vorlagen Pop, Reggae, Funk, Walzer, Shuffle; eigene Eingabe als Text (z. B.
    `↓ ↓↑ ↑↓↑` oder `D DU UDU`); Abschlag von tief nach hoch, Aufschlag umgekehrt, leicht versetzt;
    Anzeige wie in der Skizze (Bildschirm 2). Im Einstieg „Lied“ spielt die Folge mit dem Muster.
    **Dazu (Andreas, 22.12.2026, nach Artikel 9 „Rhythmus und Groove“):** Zeichen im Raster wie im
    Artikel, Abschnitt 4 und 5: `↓`/`D`, `↑`/`U`, `–` Luftschlag, **`x` gedämpfter Anschlag** (kurzes
    „tschk“, für Funk und den kurzen Reggae-Skank), **`>` Betonung** (lauter, z. B. Backbeat);
    **tiefe und hohe Saiten getrennt** anschlagbar (Walzer: auf 1 nur die tiefen Saiten, auf 2 und
    3 die hohen). Die Vorlagen folgen den Tabellen in Abschnitt 5 des Artikels (Viertel, Pop
    `D DU UDU`, Rock mit Backbeat, Reggae-Skank, Funk in Sechzehnteln, Walzer, Shuffle)
  - **Shuffle:** Schalter „gerade | Shuffle“ für Schlagmuster, Akkordfolge und Metronom (Achtel
    lang–kurz im Triolenverhältnis)
  - Funktioniert in Edge und iPad-Safari, offline; README ergänzt
- **Grenzen:** kein Schlagzeug, kein Bass, keine Begleitfiguren (Backing Tracks); keine
  Effektkette außer ggf. einfachem Hall; Nylongitarre nicht nötig
- **Punkte:**
  - [x] Entscheidungen im Chat (17.12.2026, Andreas): Stahlsaiten, E-Gitarre und Klavier (Nylon
        vorerst nicht); erst sparsam, wenn sich höhere Qualität unkompliziert nachladen lässt;
        eigene Aufnahmen unbedingt vorsehen (Anleitung `docs/eigene-samples.md`); Schlagmuster und
        Shuffle gehören in diese Stufe
  - [x] 5a umgesetzt (Claude Code, 22.12.2026, PR #19, Branch `klang-5a`): Samples aus tonejs-instruments
        (CC BY 3.0, fester Commit), ein Ton je kleiner Terz – Gitarre 12 Töne 2,15 MB, E-Gitarre 15
        Töne 1,54 MB, Klavier 22 Töne 4,38 MB; Klangsätze als Daten in `pentatonik/klang/klangsaetze.json`
        (Werkzeug `werkzeuge/klang_holen.py`), Stufe „hoch“ vorgesehen; Rückfall auf den selbst erzeugten
        Klang; „Klänge und Urheber“ in den Einstellungen; Service Worker speichert die Töne, Update-Prüfung
        lädt sie nicht neu; neuer Knopf „E-Gitarre“. Edge automatisch geprüft, auch offline. `ffmpeg` fehlt
        auf dem Laptop: Die MP3-Dateien sind unverändert übernommen, Kürzen und Lautstärke macht die App
  - [x] Artikel 9 „Rhythmus und Groove“ in PR #19 eingebettet (Claude Code, 22.12.2026, `0500672`; alle
        Artikel neu, 9 Artikel, 0 interne Verweise; Edge automatisch; Testanleitung Schritt 6)
  - [x] Entscheidung E-Gitarre (Andreas, 22.12.2026): bleibt drin (Herkunft Karoryfer, CC0 bzw. CC BY 3.0)
  - [x] Lokaler Server auf Port 8080 (22.12.2026): 8000 belegt auf dem Laptop Autodesk Dynamo
        („DynamoHelperService“), README und Testanleitung umgestellt
  - [x] Test PR #19 am Laptop durch Andreas (22.12.2026): alles in Ordnung bis auf Befund 1. Berichtigt
        (Claude Code, 22.12.2026): PR #19 war schon gemergt (`9177c5f`, veröffentlicht), als das „stop“
        ankam; nicht zurückgenommen, Befund 1 deshalb im eigenen PR #20
  - [x] Befund 1 zu PR #19 (Andreas, 22.12.2026): Knopf „Anschlag“ spielt nichts, bei keinem
        Instrument; „Ton für Ton“ geht. Prüfung im Chat am Code (`klang-5a` und `main`): Der Knopf ist
        mit `$('cStrum').addEventListener('click', anschlag)` verbunden, `anschlag` bekommt also das
        Klick-Ereignis als `wann`. `ton()` rechnet dann `wann + …` und ruft `wann.toFixed(3)` auf –
        mit einem Ereignis statt einer Zahl bricht das mit einem Fehler ab. **Der Fehler steckt schon in
        `main`** (seit `ton()` das Protokoll führt), ist also auch in der veröffentlichten App; die
        automatischen Tests rufen `anschlag()` vermutlich direkt auf statt den Knopf zu klicken
  - [x] Befund 1 behoben (Claude Code, 22.12.2026, PR #20, Branch `anschlag-fix`, `9084b86`): Knopf mit
        `() => anschlag()`; übrige direkt verbundene Handler geprüft, alle ohne Parameter; `ton()` nimmt
        eine Zeit, die keine Zahl ist, als „sofort“; neues `werkzeuge/abspielen_pruefen.py` klickt je Klang
        „▶ Anschlag“, „▶ Ton für Ton“, „▶ Skala“, Griffbrett-Punkt, „▶ Folge abspielen“ wirklich an (ohne
        Fix 3 von 15 ohne Ton, mit Fix 15 von 15); frühere Prüfungen ohne neue Fehler; Regel in
        `pentatonik/README.md`
  - [x] Nachtest PR #20 am Laptop (Andreas, 22.12.2026) in Ordnung; gemergt (`5122bb7`), Pages
        veröffentlicht und gleich mit `main`
  - [x] iPad (Andreas, 22.12.2026) in Ordnung: Schritte 1–6 aus PR #19, offline, „▶ Anschlag“ bei allen drei Klängen
  - [x] 5b umgesetzt (Claude Code, 22.12.2026, PR #21, Branch `klang-5b`, `b868a66`): im Lied Schlagmuster
        mit Vorlagen nach Artikel 9 (Ein Anschlag, Viertel, Pop, Rock, Reggae, Funk, Walzer, Shuffle), Raster
        mit ↓ ↑ x –, Betonung, tief/hoch und Zählzeiten (Achtel und Sechzehntel), eigene Eingabe ab „Mehr“
        (D U x -, dahinter > t h; Hilfe „?“), Muster mit der Folge gespeichert; Abschlag tief → hoch,
        Aufschlag hoch → tief (obere vier Saiten), gedämpft kurz mit „tschk“, Dämpfen je Saite; Fußleiste
        „gerade | Shuffle“ für Muster, Skala, Arpeggio und Metronom (x/4). Edge automatisch geprüft (Zeitpunkte,
        Richtung, Shuffle 2 : 1, Speichern, 390/820/1280 px); `abspielen_pruefen.py` 18/18, `hilfe_pruefen.py`
        50/50. Offen für den Chat: B-10 in `docs/anforderungen.md`, Abschnitt 8 von Artikel 9
  - [x] Test PR #21 am Laptop (Andreas, 22.12.2026, in Ordnung); gemergt als `1231f76`, Pages geprüft
  - [x] iPad-Test 5b (Andreas, 22.12.2026) in Ordnung
  - [x] 5c umgesetzt (Claude Code, 22.12.2026, PR #22, Branch `klang-5c`, `f2ad727`): ffmpeg 9.1 per winget
        installiert; Werkzeug `werkzeuge/eigene_klaenge.py` (Töne an der Stille finden, Anzahl und Tonhöhe prüfen –
        falscher Ton bzw. Reihenfolge bricht ab, ab 30 Cent Warnung –, schneiden, auf −3 dBFS normalisieren, MP3
        mono 96 kbit/s, Satz `eigen-<name>` mit `eigen`, `name`, `art` in `klangsaetze.json`; `--selbsttest`); in der
        App weitere Knöpfe in der Fußleiste (Umbruch bei schmalem Bildschirm), „Klänge und Urheber“, offline;
        `klang_holen.py` behält eigene Sätze (hätte sie vorher entfernt); `samples-roh/` in `.gitignore`. Geprüft
        mit erzeugtem Probeklang in einer Kopie der App; `abspielen_pruefen.py` 24/24 (mit eigenem Klang)
  - [x] Artikel 5, 8, 9 und neu 10–12 im PR #22 eingebettet (Claude Code, 22.12.2026; 12 Artikel, 0 interne Verweise)
  - [ ] Probeaufnahme mit drei Tönen (Andreas): `samples-roh/strat-clean.wav` mit E2, E4, E5 und `LIESMICH.txt`
  - [x] Alle 13 Artikel in PR #22 neu eingebettet (Claude Code, 22.12.2026, `344c4cf`; Reihenfolge nach
        `docs/wissen/README.md`, Artikel 11 mit „Warum nicht sechs Töne?“, Wörterbuch in jedem Kopf verlinkt,
        0 interne Verweise; in Edge alle 13 ohne rohes Markdown, alle Links auflösbar); Testanleitung um Schritt
        „Nachschlagen“ ergänzt, Teil 2 in den späteren PR verschoben
  - [x] Befund 1 zu PR #22 (Andreas, 22.12.2026, Artikel 5 in der App): Tabulaturen erscheinen als
        Fließtext mit ``` davor und dahinter („gruselig“). Prüfung im Chat: `mdArtikel` kennt keine
        Codeblöcke (```…```); betroffen sind Artikel 5 (Tabulaturen), 7 und 12
  - [x] Befund 1 behoben (Claude Code, 22.12.2026, PR #22, `ff22f4e`): `mdArtikel` zeigt Codeblöcke als `<pre>`;
        Einbau-Werkzeug meldet ``` mitten in der Zeile und offene Blöcke; `hilfe_pruefen.py` prüft jeden
        dargestellten Artikel (kein ```, je Block ein `<pre>`; am alten Stand 3 Meldungen, jetzt 63/63); Edge
        390/820/1280 px: Saiten bündig, schmal waagerecht scrollbar; Testschritt 1b. Meine frühere Prüfung hatte
        nur im angezeigten Text nach ``` gesucht – die Backticks wurden als Inline-Code verschluckt. Vorgabe war
        (Entscheidung Chat, 22.12.2026): Codeblöcke zwischen ``` werden
        als Block in Festbreitenschrift gezeigt, Zeilen und Leerzeichen bleiben erhalten (`<pre>`), bei
        schmalem Bildschirm waagerecht scrollbar statt umbrechen, Schrift etwas kleiner als der Fließtext;
        heller Hintergrund wie bei den Tabellen. Prüfung im Einbau-Werkzeug: kein ``` mehr im Ergebnis.
        Testschritt: Artikel 5, Abschnitt 6 – Tabulaturen sauber untereinander, Saiten bündig
  - [x] Test PR #22 am Laptop (Andreas, 23.12.2026, in Ordnung, Schritte 0–4 mit 1, 1a, 1b); gemergt ohne
        Probeeinbau als `6123649`, Pages geprüft (Live-Seite gleich `main`)
  - [x] iPad-Test PR #22 (Andreas, 23.12.2026): alles in Ordnung. Schritt 3 („lässt sich seitlich
        schieben“) trifft auf dem iPad nicht zu – die Tabulaturen passen in die Breite, Schieben gibt es nur
        auf schmalen Bildschirmen (Handy); Testanleitungen künftig mit „nur bei schmalem Bildschirm“.
        Wunsch „echte Tabulatur-Darstellung“ als Idee in `IDEEN.md` (23.12.2026)
  - Hinweis: Test Teil 1 und Merge ohne Probeeinbau (Entscheidung Chat, 22.12.2026, auf Wunsch von
        Andreas: Die Aufnahme dauert noch und soll nichts aufhalten)
  - [x] Artikel 13 „Kleines Wörterbuch“ als Tabelle neu eingebettet (Auftrag Chat 23.12.2026; Claude Code,
        25.12.2026, PR #23, Branch `woerterbuch-tabelle`): 45 Begriffe, 43 Links geprüft; Links in Tabellenzellen
        werden nicht mehr mitten im Wort umbrochen; 820 px passt, 390 px scrollt waagerecht
  - [ ] Test PR #23 (Andreas: Schritte 0–3 am Laptop, danach iPad auf der Live-Seite)
  - [ ] **Befund 1 zu PR #23** (Andreas, 27.12.2026): Nach einem Link aus dem Wörterbuch in einen anderen Artikel
        führt „Zurück“ nicht ins Wörterbuch, sondern verlässt die Seite. Ursache (Chat, aus dem Code): Links
        zwischen Artikeln setzen nur `state.wissen` und legen keinen Eintrag in den Verlauf; den gibt es nur für
        den Sprung aus der App (`zuArtikel`). Schon vor PR #23 so, fällt aber erst mit dem Wörterbuch als
        Drehscheibe auf. Behebung im selben PR, siehe Auftrag
  - [ ] Probeeinbau später in einem eigenen kleinen PR (Claude Code, nach der Aufnahme), dann Teil 2 der
        Testanleitung (Schritte 5–8)
- **Nächster Handgriff:** Andreas: PR #23 testen (Wörterbuch als Tabelle). Probeaufnahme später (eigener PR). B-10 in `docs/anforderungen.md` erledigt (Chat, 25.12.2026, neuer Abschnitt 7 „Stand der Umsetzung“);
  Block „Begleitfigur Boogie“ als PR #24 umgesetzt (26.12.2026)
- **Wartet auf Andreas:** Test PR #23 nach Behebung von Befund 1; Probeaufnahme (ohne Eile)
- **Pause (Andreas, 23.12.2026, 00:10):** Stand zum Wiedereinstieg – 5a, 5b, 5c gemergt (PR #19, #21, #22),
  13 Artikel eingebettet (Codeblöcke jetzt als Block). Offen: (1) iPad-Test PR #22 (Andreas); (2) Probeaufnahme
  E2, E4, E5 und Probeeinbau als eigener PR (Andreas, dann Claude Code); (3) ~~B-10 in
  `docs/anforderungen.md` nachtragen~~ erledigt 25.12.2026; (4) dann Block „Begleitfigur Boogie“ (Claude
  Code), danach „Backing Tracks“ (zuerst Stile und Grooves im Chat), dann „Tabelle der Grundformen“, dann
  Stufe 6. Nebenher Chat: Artikel „Kirchentonarten in der Praxis“, später „Stile, Teil 1: Funk“, Block „Texte
  in akkordtypen.md durchsehen“. Die Fragen 1 und 2 unten sind erledigt (Salamander berichtigt, E-Gitarre
  bleibt)
- **Wo:** Branch `woerterbuch-tabelle` (PR #23, Artikel 13); sonst `main` (5c gemergt, PR #22); `werkzeuge/eigene_klaenge.py`; `werkzeuge/abspielen_pruefen.py`; `pentatonik/` (`klang/`, `sw.js`), `werkzeuge/klang_holen.py`, `README.md`; später `samples-roh/`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 27.12.2026) Befund 1 zu PR #23 beheben, im Branch `woerterbuch-tabelle`:
  - Jeder Sprung von einem Artikel in einen anderen (Link im Text oder in einer Tabelle) ist ein Schritt, zu dem man
    zurückkommt: oben und am Ende des Artikels steht „← zurück zu „<Titel des vorigen Artikels>““; er führt in den
    vorigen Artikel an dieselbe Scrollposition. Mehrere Sprünge hintereinander gehen Schritt für Schritt zurück
    (Wörterbuch → Artikel 6 → Artikel 7: zweimal zurück landet wieder im Wörterbuch)
  - Die Zurück-Taste bzw. Wischgeste des Browsers tut dasselbe (je Sprung ein Eintrag im Verlauf); als
    Home-Bildschirm-App auf dem iPad gibt es keine Browser-Taste, dort zählt der Knopf
  - Das Zusammenspiel mit dem Rücksprung in die App (`zuArtikel`, „← zurück zu <Einstieg>“) bleibt erhalten: erst die
    Artikel-Schritte zurück, am Ende zurück in den Einstieg. Am besten eine gemeinsame Kette statt zweier Mechanismen
  - „Übersicht“ und der Wechsel über die Leiste beenden die Kette (Verlaufseinträge wie bei `verlasseRueckweg` aufräumen)
  - Testanleitung ergänzen: Sprung Wörterbuch → Artikel → Artikel, zweimal „← zurück …“, einmal Browser-Taste am Laptop;
    dazu einmal aus der App in einen Artikel, von dort weiter, und ganz zurück in den Einstieg; danach iPad
- **Fragen an den Chat:**
  1. **Salamander Grand Piano nicht gemeinfrei** (Lizenzprüfung 5a, 22.12.2026): Laut SFZ Instruments
     und dem Repo der Version 3 steht es unter CC BY 3.0, nicht „seit 2022 gemeinfrei“ wie unter
     „Instrumente“ notiert. Für 5a nicht genutzt (Klavier aus tonejs-instruments, Herkunft VSCO 2).
     Für „hoch“ wäre es mit Namensnennung möglich. Bitte die Angabe unter „Instrumente“ berichtigen
  2. **E-Gitarre, Lizenz der Herkunft** (Lizenzprüfung 5a): tonejs-instruments nennt als Herkunft nur
     „Karoryfer“, nicht die Bibliothek; Karoryfers freie Bibliotheken stehen unter CC0 bzw. CC BY 3.0,
     die Samples von tonejs-instruments unter CC BY 3.0, Namensnennung steht in der App. Im PR #19 als
     Entscheidung für Andreas: so lassen oder die E-Gitarre bis 5c herausnehmen. **Entschieden
     (Andreas, 22.12.2026): bleibt drin**
