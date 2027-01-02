# Stand musik-tools

Stand: 27.12.2026

Arbeitsstand des Repos: was fertig ist, was als Nächstes kommt, was zurückgestellt ist.
Aufbau und Regeln wie in `cad_tools` (siehe `cad_tools/docs/sitzungsende.md`). Ideen, die noch
keine Aufgabe sind, stehen in `IDEEN.md`, Theoriefragen in `docs/theorie.md`,
erledigte Aufgaben in `ARCHIV.md`.

## Tools

| Tool | Status | Nächster Schritt | Wo |
|---|---|---|---|
| Skalen & Akkorde – Griffbrett | veröffentlicht (GitHub Pages), auf iPad als Home-Bildschirm-App im Einsatz; Akkordname und Griffliste gemergt (PR #1), iPad getestet; Erklär-Knöpfe gemergt (PR #2, 07.12.2026); Positionen-Text und Funktionstexte gemergt (PR #3, 09.12.2026); Skala erklärt gemergt (PR #4, 09.12.2026), iPad getestet; Töne abspielen gemergt (PR #5, 09.12.2026), iPad getestet; Skala über Akkord nach Position gemergt (PR #6, 14.12.2026), iPad getestet; Doppel- und Zwischendominanten gemergt (PR #7, 14.12.2026), iPad getestet; Dur-Dominante in Moll und Moll-Skalennamen gemergt (PR #8, 14.12.2026), iPad getestet; Klavierklang und gemeinsames Tempo gemergt (PR #9, 14.12.2026), iPad getestet; Umbau Stufe 1 „Neuer Rahmen“ mit Akkordfolge, Tonart/Transponieren und Moll-Blues gemergt (PR #11, enthält PR #10, 15.12.2026), Laptop und iPad getestet; Nacharbeit Stufe 1 und Umbau Stufe 2 „Akkord Einfach“ (gängige Akkorde, senkrechtes Griffbild, Fingersatz, Ansichtsstufen) gemergt (PR #12, #13, 15.12.2026), Laptop und iPad getestet; Umbau Stufe 3 „Lied“ (Griffbilder, Kapo, Zieltöne, Tonart korrigieren) gemergt (PR #14, 17.12.2026), Laptop und iPad getestet; Umbau Stufe 4 „Metronom und Taktarten“ gemergt (PR #15, 17.12.2026), Laptop und iPad getestet; Eingabe der Folge (Vereinheitlichen, Kleinbuchstaben, Hilfe „?“, Rücksprung aus Artikeln) gemergt (PR #16, 17.12.2026), Laptop und iPad getestet (21.12.2026); Antworten 1, 3–6 der Durchsicht (Tonartnamen, Rückfall-Taktart, Tempo-Grenze, Prüfwerkzeug Hilfe) mit Befunden 1–3 (Folge im Feld „Akkordname“, Tonartnamen als Akkord, Auswertung beim Tippen) und Artikel 8 gemergt (PR #17, 22.12.2026), Laptop und iPad getestet; Artikel ohne interne Verweise, Prüfung im Einbau-Werkzeug gemergt (PR #18, 22.12.2026), Laptop und iPad getestet; Umbau Stufe 5a „Samples“ als PR #19 (22.12.2026); 5a–5c gemergt (PR #19–#22); Begleitfigur Boogie gemergt (PR #24, 27.12.2026), Laptop und iPad getestet; Folge läuft beim Wechsel des Einstiegs weiter gemergt (PR #25, 27.12.2026), Laptop und iPad getestet; Kleines Wörterbuch als Tabelle gemergt (PR #23, 27.12.2026), Laptop und iPad getestet; Bass BT-1 gemergt (PR #26, 29.12.2026), Laptop getestet; Artikel 14 gemergt (PR #27, 29.12.2026), Laptop getestet; Schlagzeug BT-2 gemergt (PR #28, 30.12.2026), Laptop getestet | Andreas: Test PR #29 (Schritte 10a, 11–14; :8086) und PR #30 (Artikel 14; :8087); Probeaufnahme (ohne Eile) | `pentatonik/` |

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

### Skalen & Akkorde – Backing Tracks: Bass, Schlagzeug, Stil
- **Zustand:** in Arbeit
- **Tool:** Skalen & Akkorde – Griffbrett
- **Seit:** 22.12.2026 · **Zuletzt:** 02.01.2027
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
    - **BT-3 geteilt (Andreas, 30.12.2026; ergänzt 02.01.2027):** **BT-3a Stil und Mischpult** – ein Stil wählt
      Schlagmuster, Begleitfigur, Bass und Schlagzeug zusammen. **BT-3b Begleitspuren und Streicher** – Akustik,
      E-Gitarre, Klavier als eigene Spuren, dazu Streicher (vorgezogen). **BT-3c Teile, Ablauf und Stopps** in der
      Folge (Rest von A-05), danach
  - Läuft mit Metronom-Tempo, Taktart, Vorzähler, gerade/Shuffle, Kapo und Transponieren; Griffbild und
    Zieltöne wechseln mit; offline; README ergänzt
- **Grenzen:** klingt wie eine Begleitautomatik, nicht wie eine Band; keine Fills und Variationen außer
  einem einfachen Übergang am Teilende (falls leicht); kein Export als Audiodatei
- **Punkte:**
  - [x] Stile und Grooves als **Entwurf** festgelegt (Chat, 27.12.2026; Auswahl von Andreas bestätigt, um Country und
        Ballade ergänzt). Endgültig erst nach Gehör: Andreas kann Basslinien und Grooves nicht vom Papier entscheiden
        (27.12.2026), daher sind alle Figuren Vorlagen als Daten, die sich nach dem Anhören leicht ändern lassen;
        Tabelle unter „Entwurf Stile und Grooves“ unten
  - [x] BT-1 umgesetzt (Claude Code, 27.12.2026, PR #26, Branch `bass`, `4760b78`): Zeile „Bass“ im Lied mit „Ohne“,
        „Grundton“, „Wechselbass“, „Boogie A“, „Boogie B“ (Daten `BASSMUSTER`), Raster mit Stufen; Stufen nach dem Akkord
        (`bassIv`), Lage ab E1; E-Bass-Samples tonejs-instruments `bass-electric` (Karoryfer, CC BY 3.0), E1 … G3, 3,4 MB,
        in „Klänge und Urheber“; Edge automatisch 14 von 14, `abspielen_pruefen.py` 24 von 24 (Datei und Server).
        Arbeitsordner `D:\dev\musik-tools-bass` (git worktree)
  - [x] **Änderung 1 zu PR #26** (Andreas/Chat, 28.12.2026, 16:03): Bass aufteilen in **Töne × Rhythmus**, eigene
        Figur speichern. Umgesetzt (Claude Code, 28.12.2026, PR #26, `72ae8a7`): Knopf „<Töne> · <Rhythmus>“ klappt die
        Listen „Töne“ (Ohne, Grundton `1`, Wechselbass `1 5u`, Quinte zuerst `5u 1 1`, Boogie A, Boogie B) und
        „Rhythmus“ (Ganze, Halbe, Viertel, Achtel, „1, 3 doppelt“) auf, Daten `BASS_TOENE`, `BASS_RHYTHMEN`; Töne reihum
        auf die Anschläge, bei jedem Akkordwechsel von vorn, über Taktgrenzen weiter; „Eigene …“ mit Feld wie beim
        Schlagmuster; volle Schreibweise gilt als Töne und Rhythmus („aus der Figur“); Hilfe „?“; `Akkordfolge.setzeBass`
        für BT-3; Frage 2 umgesetzt (`3` bei A5 = Grundton). Edge automatisch 49 von 49, `abspielen_pruefen.py` 24 von
        24, `hilfe_pruefen.py` 72 lesbar. **Speichern:** Das Schlagmuster hat nur ein Feld mit „?“, Name/Speichern/
        Umbenennen/Löschen gibt es nur bei der Folge; darum Feld wie beim Schlagmuster, Speichern wie bei der Folge,
        je Liste eine Zeile; „Laden“ ist das Wählen des gespeicherten Eintrags in der Liste (kein eigener Knopf)
  - [x] **Befunde zu PR #26** (Andreas, 28.12.2026, 17:53; Einordnung Chat; 1 und 2 umgesetzt 28.12.2026, Commit `c1ca31f`):
        1. **Bass ausschalten nicht gefunden.** „Ohne“ steht zwar in der Liste „Töne“, ist aber hinter dem Klappknopf
           nicht zu finden. Der Klappknopf wirkte wie eine Auswahlliste (Andreas erwartete dort Stile)
        2. **Speichern missverständlich.** Name/Speichern/Laden unter dem Bass gehört zur ganzen Folge (Lied), wirkt
           aber wie das Speichern von Schlagmuster bzw. Bass. Das Schlagmuster hat keine eigene Speicherung (Fehler in
           der Vorgabe des Chats: „speichern wie beim Schlagmuster“ setzte etwas voraus, das es nicht gibt)
        3. Stile kommen wie geplant erst mit BT-3 (kein Fehler, Andreas erklärt)
        Umgesetzt: Listen „Töne“/„Rhythmus“ fest in der Zeile „Bass“ (bei „Ohne“ Rhythmus ausgegraut, kein Raster);
        „Lied speichern“ unter „Akkorde“ mit Umfang in der Überschrift, Liste „Gespeicherte Lieder“; eigene
        Schlagmuster und Begleitfiguren mit Name/Speichern/Umbenennen/Löschen unter dem Feld (ab Ansicht „Mehr“, wie
        das Feld), Gespeicherte als Knöpfe bei „Gespeichert“ hinter den Vorlagen. Nebenbei behoben: ein gespeichertes
        Lied hielt den Bass als Verweis, eine spätere Wahl änderte es mit; jetzt Kopie. Edge 72/72 (390/1280, Datei
        und Server), `abspielen_pruefen.py` 24/24, `hilfe_pruefen.py` 72 lesbar
  - [x] **Befunde 3–7 zu PR #26** (Andreas, Test 29.12.2026, 07:35–08:11; Einordnung Chat; umgesetzt 29.12.2026, Commit `135ca0f`). Sonst passt alles:
        3. **Rhythmus „1, 3 doppelt“ falsch vorgegeben** (Fehler in der Vorgabe des Chats): gemeint war 1, 2+ und 3,
           also `x - - x x - - -`, nicht `x - - - x x - -`. Name „1, 2+ und 3“
        4. **„Quinte zuerst“ taugt nicht:** reihum verteilt ist es nur der umgedrehte Wechselbass und landet je nach
           Rhythmus an seltsamen Stellen (`5u 1 1 5u`). Figuren mit einem Ton an fester Stelle brauchen Töne und
           Rhythmus zusammen. Beispiel Andreas: Grundton auf 1, 2+ und 3, Quinte auf 4
        5. **Schritt 14, eigene Eingabe:** „Übernehmen“ stellt das vorherige Muster wieder her, statt die Eingabe zu
           übernehmen; die Meldung erscheint nur nach Enter. Enter und „Übernehmen“ verhalten sich nicht gleich
        6. **Schritte 18 und 21, Umbenennen** legt eine Kopie an (beim Lied und beim eigenen Schlagmuster); vermutlich
           dieselbe Ursache, auch beim Bass prüfen
        7. **Eigene Schlagmuster** stehen als einzelne Knöpfe in der Zeile; sie gehören in eine Auswahlliste
           „Gespeichert“ wie beim Bass und bei den Liedern (Vorlagen bleiben Knöpfe)
        – Wunsch „Bass unabhängig vom Schlagmuster gerade/Shuffle“ von Andreas zurückgenommen (08:11), nicht umsetzen
        Umgesetzt: 3 „1, 2+ und 3“; 4 Gruppe „Feste Figuren“ in „Töne“ mit „Grundton, Quinte auf 4“, alte Vorlagen
        werden beim Laden eigene Eingabe; 5 Ursache: beim Verlassen des Felds setzte die Anzeige den vorigen Text
        wieder ein, der Klick übernahm ihn ohne Fehler – jetzt bleiben Eingabe und Meldung (Bass, Schlagmuster);
        6 Enter im Namen des Schlagmusters speicherte (Kopie) – entfernt; bei Lied und Bass mit echtem Tippen (mit
        und ohne Enter) keine Kopie erzeugbar, im Nachtest Schritt 9 beobachten; 7 Auswahlliste „Gespeichert“.
        Edge 84/84 (390/1280, Datei und Server), `abspielen_pruefen.py` 24/24, `hilfe_pruefen.py` 72 lesbar
  - [x] Test PR #26 durch Andreas, Schritte 0–24 (29.12.2026): passt bis auf Befunde 3–7
  - [x] Nachtest PR #26 durch Andreas, Befunde 3–7 (29.12.2026): passt bis auf Befund 8
  - [x] **Befund 8 zu PR #26** (Andreas, Nachtest 29.12.2026, 18:37; sonst funktioniert alles): Schritt 4, Töne
        `1 3 5 3` mit Rhythmus „1, 2+ und 3“ – im Raster fehlt die zweite 3. Einordnung Chat: kein Rechenfehler, so
        vorgegeben (die Tonfolge läuft über die Taktgrenze weiter), aber das Raster zeigt nur einen Takt und damit nicht,
        was man hört. Umgesetzt (Claude Code, 29.12.2026, `5bcdaa2`): Raster mit so vielen Takten, bis Töne und
        Anschläge wieder gemeinsam vorn stehen (höchstens 4, sonst die ersten 4 und Hinweis), Satz darunter, beim
        Abspielen der laufende Takt markiert (nach Akkordwechsel wieder der erste). Edge 15 neue + 84 alte Prüfungen
        (390/1280, Datei und Server), `abspielen_pruefen.py` 24/24, `hilfe_pruefen.py` 72 lesbar
  - [x] Nachtest Befund 8 durch Andreas (29.12.2026, 19:03): passt; **Merge freigegeben** (Andreas)
  - [x] Merge PR #26 (Claude Code, 29.12.2026, `f66a31f`), Server 8083 beendet, Live-Seite geprüft (Bassraster,
        Bass-Samples)
  - [x] iPad-Test PR #26 auf der Live-Seite durch Andreas (nach seiner Angabe erfolgreich, 02.01.2027)
  - [ ] Weitere feste
        Figuren und Daten nach Gehör
  - [x] BT-2 Schlagzeug umgesetzt (Auftrag Chat 29.12.2026; Claude Code, 29.12.2026, PR #28, Branch `schlagzeug`,
        `f7d0841`): Liste „Groove“ unter „Bass“ (Ohne, 8 Vorlagen, Gespeichert, Eigene …), Schreibweise je Spur
        (HH/SD/RS/BD; x, >, g, o, -), Raster mit Schlag-Blöcken (Spuren übereinander, auch bei 390 px), eigene Grooves
        speichern/umbenennen/löschen, mit dem Lied gespeichert; Samples VCSL (CC0 1.0, 5 Klänge, 80 KB, ffmpeg in
        `klang_holen.py`), Ersatzklang ohne Samples. Edge 57/57 (390/1280, Datei und Server), Bass 84 + 15,
        `abspielen_pruefen.py` 27/27, `hilfe_pruefen.py` 79 lesbar, `klang_holen.py --pruefen` 0 Fehler
  - [x] Test PR #28 durch Andreas (30.12.2026, 17:15): Bedienung und Anhören in Ordnung, nichts gefunden, was nicht
        geht; Klang in Ordnung (Kopfhörer besser als Laptop-Lautsprecher; beim Üben läuft der Laptop über ein Mischpult).
        **Merge freigegeben**
  - [x] Merge PR #28 (Claude Code, 30.12.2026, `a2916ca`), Server 8085 beendet. Im PR nach dem ersten Anhören
        (29.12.2026): Samples auf −3 dB Spitze, Mischpult-Kette als Grundlage für BT-3a (Kanäle begleitung, bass,
        schlagzeug mit BD/SD/RS/HH, metronom, gesamt; fester Abgleich `MISCHPULT_ABGLEICH` + Regler
        `mischpult.pegel` ab 1; Begrenzer und weiche Kappe; voll besetzt −0,5 dB Spitze, alle Regler auf 2: 0,994)
  - [x] iPad-Test PR #28 auf der Live-Seite durch Andreas (nach seiner Angabe erfolgreich, 02.01.2027); Grooves, Klänge und Lautstärken bei
        Bedarf später nach Gehör nachbessern
  - [x] **Vor BT-3: Mischpult im Chat genauer festlegen** (Andreas, 29.12.2026, 23:42; festgelegt 30.12.2026, siehe Auftrag). Zum reinen Üben wäre ein
        Mischpult überdimensioniert, aber Andreas hat einen möglichen **kommerziellen Ansatz** im Hinterkopf; das gilt
        für die ganze App und ist bei allen Entscheidungen mitzudenken (u. a. Lizenzen der Samples nur ohne
        „nicht kommerziell“, Bedienung und Aufbau so, dass sie später ausgebaut werden können). Lautstärken in BT-2:
        Schlagzeug lauter voreingestellt, Werte je Spur so anlegen, dass das Mischpult darauf aufbaut (Andreas an
        Claude Code); das Mischpult selbst (Regler, Stumm, Solo) gehört nicht in BT-2
        **Grundsatz (Andreas, 30.12.2026):** Wir bauen Andreas' eigenes Tool, mit dem er Spaß hat; eine spätere
        Kommerzialisierung wird nur nicht verbaut, es gibt keine Marktausrichtung. Der Chat schaut zwischendurch nach,
        was es auf dem Markt schon gibt, und weist darauf hin, wenn ein bestehendes Konzept etwas erleichtert oder wenn
        wir etwas ganz Neues bauen
  - [x] BT-3a Stil und Mischpult umgesetzt (Auftrag Chat 30.12.2026; Claude Code, 30.12.2026, PR #29, Branch
        `mischpult`, `a19cf2a`): Liste „Stil“ (neun Stile, setzt Schlagmuster bzw. Begleitfigur, Bass, Groove und
        gerade/Shuffle, Mischung bleibt; „eigene Auswahl“ aus dem Zustand bestimmt), neue feste Bassfiguren Pop,
        Reggae, Funk, Walzer (3/4), Ballade und Schlagmuster „Country“ (Boom-Chick); Mischpult in der Fußleiste
        (M, S, Lautstärke, Hall je Spur, Schlagzeug aufklappbar mit vier Trommeln, Zeile „Hall“ mit Raum und
        Nachhall, selbst berechnete Impulsantwort), Regler 75 % = Abgleich BT-2, Mischung mit dem Lied gespeichert,
        Standard, Zurücksetzen. Entscheidung Claude Code: M und S wirken nur, solange das Lied spielt (sonst bliebe
        z. B. die Skala im Griffbrett stumm). Edge 52/52 (390/1280, Datei und Server), Schlagzeug 57, Bass 84 + 15,
        `abspielen_pruefen.py` 27/27, `hilfe_pruefen.py` 79 lesbar; Ausgang mit Hall höchstens 0,94
  - [x] Test PR #29 Teil 1 (Bedienung Mischpult, Schritte 1–10) durch Andreas (30.12.2026, 19:17): alle passt
  - [x] **Befund 1 zu PR #29** (Andreas, 02.01.2027, geringe Dringlichkeit): Stil Rock'n'Roll, Folge `A | E | Fism | D`,
        E-Gitarre mit Boogie 5–6: Das D setzt sich zusammen mit Bass und Schlagzeug auffällig stark durch; dreht man
        die Begleitung leiser, bleibt nur das D hörbar. Gitarre allein: fällt kaum auf; Akustik und Klavier gleichmäßig.
        Einordnung Chat: vermutlich **Lage, kein Fehler** – die D-Figur spielt auf D- und G-Saite (tiefster Ton D3),
        E, Fism und A auf E- bzw. A-Saite (E2, F♯2, A2); sie liegen im Bereich von Bass und Bassdrum und werden
        verdeckt (Maskierung), das D nicht. Tiefer als D3 gibt es kein D auf der Gitarre. Trotzdem nebenbei prüfen
        (Wunsch Andreas): Pegel der E-Gitarren-Samples Ton für Ton messen und bei Ausreißern angleichen wie beim
        Schlagzeug. Abhilfe sonst später mit der Klangregelung.
        Umgesetzt (Claude Code, 02.01.2027, PR #29, `b002dc2`): gemessen (K-Bewertung, erste 0,4 s), die D-Figur lag rund
        1 dB über E, F♯ und A; Ausgleich je Ton der E-Gitarre (`ausgleichDb`, −3,6 bis +2,6 dB), Streuung der Figur über
        sieben Akkorde 0,6 statt 1,2 dB. Die Lage (D3) bleibt als weitere Ursache; Nachhören im PR, Schritt 11 i)
  - [x] Test PR #29 Teil 2 (Stile anhören, Schritte 11–14) durch Andreas (02.01.2027, 12:45): passt; danach
        Merge und iPad (Schritt 15)
  - [x] **Änderung zu PR #29 „Zurücksetzen“** (entschieden Andreas, 30.12.2026, 23:23): „Zurücksetzen“ geht auf den
        eigenen Standard; dazu ein zweiter, kleinerer Eintrag **„Grundeinstellung“** (alle Spuren 75 %, M und S aus, Hall
        wenig, Raum wie voreingestellt). Der eigene Standard bleibt dabei erhalten.
        Umgesetzt (Claude Code, 02.01.2027, `b002dc2`), Testschritt 10a; Edge 13 neue Prüfungen, dazu 52, 57, 84 und 15,
        `abspielen_pruefen.py` 27/27, `hilfe_pruefen.py` 79 lesbar. Nebenbei Steckbrief in `pentatonik/README.md` repariert
  - [x] Test PR #29 Schritte 10a (1–4) und 11 i) durch Andreas (02.01.2027, 12:45): passt. **Merge freigegeben**
  - [ ] **BT-3b Begleitspuren und Streicher** umsetzen (Claude Code, nach dem Merge von PR #29), Test, mergen –
        festgelegt 02.01.2027, siehe Auftrag
  - [ ] **BT-3c Teile, Ablauf und Stopps** – festgelegt 02.01.2027 (siehe „Festlegung BT-3c“ unten); Claude Code erst
        nach BT-3b
- **Nächster Handgriff:** Claude Code: PR #29 mergen (Freigabe Andreas 02.01.2027), Server 8086 beenden; dann Andreas: iPad (Schritt 15)
- **Wartet auf Andreas:** Test PR #29 (Stil und Mischpult) mit Ton unter `http://localhost:8086/pentatonik/` (Server
  läuft, Branch `mischpult`): Schritte 10a und 11–14 (mit 11 i)
- **Wo:** BT-1: gemergt (PR #26; Branch `bass` und Ordner `D:\dev\musik-tools-bass` bleiben); BT-2: gemergt (PR #28; Branch
  `schlagzeug` und Ordner `D:\dev\musik-tools-schlagzeug` bleiben); BT-3a: Branch `mischpult`, Ordner
  `D:\dev\musik-tools-mischpult`; `pentatonik/`, `werkzeuge/`
- **Pause (Andreas, 30.12.2026, 19:17):** Stand zum Wiedereinstieg – BT-1 (PR #26) und BT-2 (PR #28) gemergt; BT-3a
  (PR #29, Branch `mischpult`, Server 8086) umgesetzt, Bedienung von Andreas getestet (Schritte 1–10 passen). Offen:
  (1) Teil 2 von PR #29, Stile anhören (Andreas, später); (2) Entscheidung „Zurücksetzen“ (geht heute auf den
  eigenen Standard, die Grundeinstellung 75 % ist danach nur von Hand zu erreichen) – im Chat klären;
  (3) Merge PR #29 und iPad (Schritt 15); (4) iPad-Tests PR #26 (Schritt 5) und PR #28 (Schritt 17);
  (5) danach BT-3b (Inhalt vorher im Chat). Server 8086 darf laufen bleiben oder beim Wiedereinstieg neu starten
- **Nicht gesichert:** –
- **Auftrag:** (Chat, 02.01.2027, 13:00) Nach dem Merge von PR #29: **BT-3b Begleitspuren und Streicher** (eigener
  Branch, PR, Testanleitung, Server startet Claude Code). Festgelegt mit Andreas (02.01.2027):
  - **Warum:** Andreas will ganze Lieder in eigener Fassung nachbauen (Strophe 1 nur Klavier, Strophe 2 voll usw.).
    Dafür müssen die Begleitinstrumente gleichzeitig und getrennt spielen können; das ist die Grundlage für BT-3c
  - **Spuren:** Akustik, E-Gitarre, Klavier, **Streicher** (neu), Bass, Schlagzeug – je eine Zeile im Mischpult
    (M, S, Lautstärke, Hall). Heute eine Spur „Begleitung“ mit Instrument-Auswahl; künftig je Instrument eine Spur.
    Die Auswahl Gitarre/E-Gitarre/Klavier in der Fußleiste entfällt oder wird zum Schnellschalter „welche Begleitspur
    spielt“ (Claude Code schlägt vor, was einfacher ist)
  - **Voreinstellung wie heute:** eine Begleitspur spielt (Akustik), die anderen sind aus; wer nur schnell übt, merkt
    keinen Unterschied. Alte gespeicherte Lieder laden weiter richtig (Instrument → entsprechende Spur an)
  - **Datenmodell:** Spuren als Liste anlegen, damit später weitere Spuren derselben Art möglich sind (Andreas: im
    Moment reicht eine E-Gitarre, weitere später); jetzt in der Oberfläche eine feste Auswahl
  - **Gitarren:** je Spur eigenes Schlagmuster bzw. eigene Begleitfigur (die bisherigen Bereiche gelten für die Spur,
    die man zum Bearbeiten wählt, z. B. Reiter oder Auswahl „Spur bearbeiten: Akustik ▾“)
  - **Klavier:** eigene Begleitarten statt Schlagmuster (Ab-/Aufschläge passen nicht): gehalten, Viertel, Achtel,
    Arpeggio, Boogie mit der linken Hand. Eigene Klaviermuster später (Wunsch Andreas, nur vorsehen)
  - **Streicher** (vorgezogen, Wunsch Andreas 02.01.2027: schon beim Üben und früh im Mischpult): Fläche (Pad) – je
    Akkord ein gehaltener Akkord bis zum Wechsel, weich ein- und ausgeblendet, in mittlerer Lage. Samples aus freier
    Quelle, die kommerziell genutzt werden darf (z. B. VSCO 2 Community Edition prüfen); Lizenz vor dem Einbau prüfen
    und in „Klänge und Urheber“. Ohne passende Quelle als Frage an den Chat; ein selbst erzeugter Flächenklang ohne
    Samples wäre die Rückfallebene
  - **Stile** (BT-3a) setzen weiter alles zusammen; welche Spuren ein Stil einschaltet, zunächst: wie heute die
    Begleitspur; Streicher bei Ballade an, sonst aus
  - **Speicher auf dem iPad** messen, wenn alle Klangsätze geladen sind (Ergebnis in den Block)
  - **Testanleitung:** mehrere Begleitspuren zugleich, je Spur eigenes Muster, Klavier-Begleitarten, Streicher über
    eine Folge mit Akkordwechseln, Mischpult-Zeilen, altes gespeichertes Lied laden; dann iPad
- **Festlegung BT-3c Teile, Ablauf und Stopps** (Andreas mit Chat, 30.12.2026 und 02.01.2027; Umsetzung nach BT-3b):
  - Entschieden: Teile mit `Name:` je Zeile (`Strophe 1: A | D | A | E`); **beliebig viele** Teile, frei benannt;
    **Ablauf** als eigene Zeile (`Intro Strophe 1 Refrain Strophe 2 Refrain Solo 4x Refrain Schluss`), leer = alle
    Teile der Reihe nach; ein Teil kann **eigenen Groove** (Muster je Spur, Spuren an/aus) **und eigene Mischung**
    haben; **einen Teil in Schleife üben** (Teil antippen); **Schlussakkord klingt aus**, wenn Wiederholen aus ist
  - Vorschlag des Chats, von Andreas nicht widersprochen: Jeder Teil übernimmt die Einstellungen des Lieds und
    speichert nur seine Abweichungen; wählt man einen Teil, zeigen Begleitung, Bass, Schlagzeug und Mischpult die Werte
    dieses Teils; Knopf „wie das Lied“ nimmt die Abweichungen zurück
  - Stopps: zunächst `A!` (Band spielt nur die Eins) und `N.C.` (Takt ohne Band); weitere, wenn Andreas sie braucht
  - Anzeige: Teile als Überschriften im Akkordstreifen, der laufende Teil hervorgehoben
  - Vor dem Start von BT-3c: Bedienung der Teile (Auswahl, Abweichungen sichtbar machen) im Chat kurz abstimmen
- **Entwurf Stile und Grooves** (Chat, 27.12.2026; Antwort auf Frage 1):
  - **Schreibweise Bass:** Einzeltöne, kein Zweiklang. Raster und Zeichen wie bei der Begleitfigur (je Feld eine Stufe,
    `-` Pause, `x` gedämpft, `>` betont). **Ziffern ohne Vorzeichen folgen dem Akkord:** `1` Grundton, `3` Terz des
    Akkords (bei Am also C, bei A C♯), `5` Quinte des Akkords (bei vermindert ♭5), `7` Septime des Akkords, falls er
    eine hat, sonst kleine Septime. **Mit Vorzeichen fest:** `♭3`, `♭7`, `6` (große Sexte, ohne Vorzeichen, aber fest,
    weil kein Akkordton) usw. `8` Oktave über dem Grundton; angehängtes `u` = eine Oktave tiefer, `5u` also die Quinte
    unter dem Grundton. Diese Regel „folgt dem Akkord“ gilt nur für den Bass; die Begleitfigur der Gitarre bleibt wie
    sie ist (fest)
  - **Bassfiguren für BT-1:** „Grundton“ (`1 - 1 - 1 - 1 -`), „Wechselbass“ (`1 - - - 5u - - -`), „Boogie“ in zwei
    Varianten zum Anhören: A über die Oktave `1 3 5 6 8 6 5 3`, B bis zur Septime und zurück `1 3 5 6 ♭7 6 5 3`.
    Walking Bass nur vorsehen
  - **Stile** (ein Stil wählt Schlagmuster, Begleitfigur, Bass und Schlagzeug zusammen; Raster Achtel, wo nicht anders
    angegeben):

    | Stil | Schlagmuster | Begleitfigur | Bass | Schlagzeug |
    |---|---|---|---|---|
    | Pop | Pop `D DU UDU` | – | `1 - 1 - 5u - 1 -` | Bassdrum 1 und 3, Snare 2 und 4, Hi-Hat Achtel |
    | Rock | Rock | – | `1 1 1 1 1 1 1 1` | wie Pop, Bassdrum zusätzlich 3+ |
    | Rock'n'Roll | – | Boogie 5–6 (gerade) | Boogie | Snare 2 und 4, Hi-Hat Achtel, gerade |
    | Blues-Shuffle | Shuffle | Boogie 5–6–♭7–6 | Boogie, Shuffle | wie Rock, Shuffle |
    | Reggae | Reggae | – | `1 - - - 5u - 1 -` | One Drop: Bassdrum und Snare nur auf 3, Hi-Hat Achtel |
    | Funk | Funk (Sechzehntel) | – | `1 - - 1 - - 8 -` (Sechzehntel, halber Takt) | Bassdrum 1 und 3+, Snare 2 und 4, Hi-Hat Sechzehntel |
    | Walzer (3/4) | Walzer | – | `1 - 5u - 5u -` | Bassdrum 1, Hi-Hat 2 und 3 |
    | Country | neu „Country (Boom-Chick)“ `t - h - t - h -` (tief einzeln, hoch angeschlagen) | – | Wechselbass `1 - - - 5u - - -` | Two-Beat: Bassdrum 1 und 3, Snare 2 und 4 (gern Besen), Hi-Hat Achtel |
    | Ballade | Viertel, weich | – | `1 - - - 5 - - -` (Halbe) | ruhig: Bassdrum 1, Rimclick 3, Hi-Hat Achtel leise |

  - **Ballade, Klavier:** Akkorde gehalten; typische Läufe zum nächsten Akkord sind ein eigener Wunsch (siehe `IDEEN.md`,
    „Klavierläufe in der Ballade“), nicht Teil von BT-1 bis BT-3
- **Fragen an den Chat:**
  1. **Stufen für spätere Figuren** (für BT-1 Bass, Walking Bass): Die Figur kennt jetzt `♭3 3 4 ♭5 5 ♯5 6 ♭7 7`
     über dem Grundton, immer als Zweiklang mit dem Grundton. Eine Bassfigur braucht Einzeltöne, den Grundton
     selbst (`1`), die Oktave (`8`) und Töne unter dem Grundton. Bitte beim Festlegen der Grooves angeben, welche
     Stufen und ob Einzelton oder Zweiklang; das Format (je Feld eine Stufe, `-`, `x`, `>`) lässt sich erweitern (übernommen aus „Begleitfigur Boogie“, 27.12.2026) **Beantwortet (Chat, 27.12.2026):** siehe „Entwurf Stile und Grooves“, Schreibweise Bass
  2. **Bass, vorläufig entschieden (Claude Code, 27.12.2026, PR #26), bitte bestätigen oder ändern:** `3` bei sus-Akkorden
     der Ton statt der Terz (sus4 → 4, sus2 → 2), bei Akkorden ohne Terz (z. B. `A5`) die große Terz; `1` bei Akkord mit
     Basston (C/E) der Basston, die übrigen Stufen über dem Grundton; noch keine eigene Eingabe für den Bass (nur Vorlagen)
     **Beantwortet (Chat, 28.12.2026):** sus und C/E bestätigt; ohne Terz (A5) spielt `3` den Grundton; eigene Eingabe
     mit Änderung 1 (umgesetzt 28.12.2026)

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
- **Seit:** 17.12.2026 · **Zuletzt:** 02.01.2027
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
  - [x] Test PR #23 am Laptop (Andreas, 27.12.2026, in Ordnung, Schritte 0–8); gemergt als `c21b907`, Pages geprüft
        (Live-Seite gleich `main`), Server 8080 beendet
  - [x] iPad-Test PR #23 auf der Live-Seite (Andreas, 27.12.2026, in Ordnung)
  - [x] **Befund 1 zu PR #23** (Andreas, 27.12.2026): Nach einem Link aus dem Wörterbuch in einen anderen Artikel
        führt „Zurück“ nicht ins Wörterbuch, sondern verlässt die Seite. Ursache (Chat, aus dem Code): Links
        zwischen Artikeln setzen nur `state.wissen` und legen keinen Eintrag in den Verlauf; den gibt es nur für
        den Sprung aus der App (`zuArtikel`). Schon vor PR #23 so, fällt aber erst mit dem Wörterbuch als
        Drehscheibe auf. Behoben (Claude Code, 27.12.2026, PR #23, `ad01318`): eine Kette `rueckweg` für Sprünge aus der
        App (`zuArtikel`) und zwischen Artikeln (`sprungZuArtikel`), Knopf „← zurück zu „<voriger Artikel>““, je Schritt
        ein Eintrag im Verlauf, „← Übersicht“ und Leiste beenden die Kette; Edge automatisch; Testanleitung Schritte 4–8
  - [x] Artikel 14 „Kirchentonarten in der Praxis“ eingebettet, dazu die geänderten Artikel 4, 7 und 13 (Auftrag Chat
        28.12.2026; Claude Code, 28.12.2026, PR #27, Branch `artikel-14`, Ordner `D:\dev\musik-tools-artikel14`):
        Edge automatisch 26 von 26 bei 390 und 1280 px (9 Tabellen, keine toten Links, Wörterbuch-Zeilen, Sprünge
        und Zurück zwischen 14, 13, 4 und 7)
  - [x] Test PR #27 durch Andreas am Laptop (29.12.2026, 19:06): in Ordnung; **Merge freigegeben**
  - [x] Merge PR #27 (Claude Code, 29.12.2026, `d7fd6fa`; Konflikt in `README.md` mit PR #26 gelöst, beide Abschnitte
        behalten, Artikeltest danach 26/26), Server 8084 beendet, Live-Seite geprüft (Artikel 14)
  - [x] iPad-Test PR #27 durch Andreas (02.01.2027): sieht gut aus
  - [x] **Ergänzung Artikel 14** (Wunsch Andreas, 02.01.2027; Chat hat den Artikel geändert): Tabelle der
        ursprünglichen Grundtöne (Finalis) im Abschnitt 1, neuer Begriff „Finalis“ im Wörterbuch; in die App einbetten.
        Eingebettet (Claude Code, 02.01.2027, PR #30, Branch `artikel-finalis`, Ordner `D:\dev\musik-tools-finalis`); Edge 28/28
  - [x] Test PR #30 durch Andreas (02.01.2027, 12:47): passt (zuerst versehentlich die Seite von PR #29 auf 8086
        geöffnet, kein Befund). **Merge freigegeben**
  - [ ] Merge PR #30 (Claude Code), Server 8087 beenden; dann iPad (Schritt 4) durch Andreas
  - [ ] Probeeinbau später in einem eigenen kleinen PR (Claude Code, nach der Aufnahme), dann Teil 2 der
        Testanleitung (Schritte 5–8)
- **Nächster Handgriff:** Claude Code: PR #30 mergen (Freigabe Andreas 02.01.2027); Probeaufnahme (ohne Eile), danach Probeeinbau (Claude Code, eigener PR). B-10 in `docs/anforderungen.md` erledigt (Chat, 25.12.2026, neuer Abschnitt 7 „Stand der Umsetzung“);
  Block „Begleitfigur Boogie“ als PR #24 umgesetzt (26.12.2026)
- **Wartet auf Andreas:** nach dem Merge iPad-Test PR #30 (Schritt 4); Probeaufnahme (ohne Eile)
- **Pause (Andreas, 23.12.2026, 00:10):** Stand zum Wiedereinstieg – 5a, 5b, 5c gemergt (PR #19, #21, #22),
  13 Artikel eingebettet (Codeblöcke jetzt als Block). Offen: (1) iPad-Test PR #22 (Andreas); (2) Probeaufnahme
  E2, E4, E5 und Probeeinbau als eigener PR (Andreas, dann Claude Code); (3) ~~B-10 in
  `docs/anforderungen.md` nachtragen~~ erledigt 25.12.2026; (4) dann Block „Begleitfigur Boogie“ (Claude
  Code), danach „Backing Tracks“ (zuerst Stile und Grooves im Chat), dann „Tabelle der Grundformen“, dann
  Stufe 6. Nebenher Chat: Artikel „Kirchentonarten in der Praxis“, später „Stile, Teil 1: Funk“, Block „Texte
  in akkordtypen.md durchsehen“. Die Fragen 1 und 2 unten sind erledigt (Salamander berichtigt, E-Gitarre
  bleibt)
- **Wo:** `main` (PR #23 gemergt, `c21b907`) (5c gemergt, PR #22); `werkzeuge/eigene_klaenge.py`; `werkzeuge/abspielen_pruefen.py`; `pentatonik/` (`klang/`, `sw.js`), `werkzeuge/klang_holen.py`, `README.md`; später `samples-roh/`
- **Nicht gesichert:** –
- **Auftrag:**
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
