# Stand musik-tools

Stand: 22.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop und iPad getestet; Nacharbeit Stufe 1 und Umbau Stufe 2 „Akkord Einfach“ (gängige Akkorde, senkrechtes Griffbild, Fingersatz, Ansichtsstufen) gemergt (PR #12, #13, 15.12.2026), Laptop und iPad getestet; Umbau Stufe 3 „Lied“ (Griffbilder, Kapo, Zieltöne, Tonart korrigieren) gemergt (PR #14, 17.12.2026), Laptop und iPad getestet; Umbau Stufe 4 „Metronom und Taktarten“ gemergt (PR #15, 17.12.2026), Laptop und iPad getestet; Eingabe der Folge (Vereinheitlichen, Kleinbuchstaben, Hilfe „?“, Rücksprung aus Artikeln) gemergt (PR #16, 17.12.2026), Laptop und iPad getestet (21.12.2026); Antworten 1, 3–6 der Durchsicht (Tonartnamen, Rückfall-Taktart, Tempo-Grenze, Prüfwerkzeug Hilfe) mit Befunden 1–3 (Folge im Feld „Akkordname“, Tonartnamen als Akkord, Auswertung beim Tippen) und Artikel 8 gemergt (PR #17, 22.12.2026), Laptop und iPad getestet; Artikel ohne interne Verweise, Prüfung im Einbau-Werkzeug gemergt (PR #18, 22.12.2026), Laptop und iPad getestet | Teilstufe 5a (Auftrag im Block „Umbau Stufe 5 – Klang“) | `pentatonik/` |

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
    zuerst den Klang; gebraucht erst für die Lernhinweise)
- **Punkte:**
  - [ ] Tabelle anlegen, drei Stellen umstellen (Claude Code)
  - [ ] Vergleich vorher/nachher und Prüfwerkzeuge (Claude Code)
  - [ ] Test durch Andreas
- **Nächster Handgriff:** Claude Code: nach Teilstufe 5a (Entscheidung Andreas, 22.12.2026); bis dahin nicht beginnen
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/index.html`
- **Nicht gesichert:** –
- **Auftrag:**
- **Fragen an den Chat:**

### Skalen & Akkorde – Umbau Stufe 5 – Klang
- **Zustand:** geplant
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 17.12.2026 · **Zuletzt:** 17.12.2026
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
    (seit 2022 gemeinfrei) oder die Klavier-Samples aus tonejs-instruments. Lizenz jeder Quelle vor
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
    Achtel), Vorlagen Pop, Reggae, Funk, Walzer, Shuffle; eigene Eingabe als Text (z. B.
    `↓ ↓↑ ↑↓↑` oder `D DU UDU`); Abschlag von tief nach hoch, Aufschlag umgekehrt, leicht versetzt;
    Anzeige wie in der Skizze (Bildschirm 2). Im Einstieg „Lied“ spielt die Folge mit dem Muster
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
  - [ ] 5a umsetzen (Claude Code), Test Laptop (lokaler Server) und iPad, mergen
  - [ ] 5b umsetzen (Claude Code), Test, mergen
  - [ ] Probeaufnahme mit drei Tönen (Andreas, jederzeit)
  - [ ] 5c umsetzen (Claude Code), Test, mergen
- **Nächster Handgriff:** Claude Code: nach Merge von PR #16 Teilstufe 5a; Andreas: Probeaufnahme
  nach `docs/eigene-samples.md` (drei Töne E2, E4, E5)
- **Wartet auf Andreas:** –
- **Wo:** `pentatonik/`, `samples-roh/`, `werkzeuge/`, `README.md`
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 17.12.2026) Erst Befund 1 in PR #16 (Block „Eingabe der Folge“). Nach dessen
  Merge Teilstufe 5a wie unter „Fertig, wenn“ (eigener Branch, z. B. `klang-5a`, PR mit Testanleitung
  inkl. Befehl für den lokalen Server); 5b und 5c erst nach Merge der vorigen Teilstufe.
  Bei Lizenzzweifeln oder wenn eine Quelle nicht passt: unten fragen statt selbst wählen
  Dazu (Chat, 22.12.2026): neuen Artikel `docs/wissen/rhythmus-und-groove.md` (Nr. 9) im PR von 5a mit
  `werkzeuge/akkordtypen_einbauen.py` einbetten. Sobald 5b fertig ist, passt der Chat Abschnitt 8 des
  Artikels an (Schlagmuster und Shuffle in der App)
- **Fragen an den Chat:**

## Unterbrochen
