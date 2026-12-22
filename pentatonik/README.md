---
name: Skalen & Akkorde – Griffbrett
bereich: Privat
art: Browser-Tool
zweck: Nach Aufgaben geordnet (Einstiege Akkord, Lied / Akkordfolge, Griffbrett lernen, Nachschlagen; Ansichtsstufe, Einstellungen im Zahnrad, Abspielen in der Fußleiste). Zeigt Skalen (u. a. Pentatonik-Positionen) und Akkorde auf dem Gitarrengriffbrett, erkennt Akkorde aus Griff oder Tönen, nimmt Akkordnamen an und schlägt spielbare Griffe nach Lage vor; für Anfänger gängige Akkorde zum Antippen mit senkrechtem Griffbild wie im Liederbuch, Fingersatz, leichter Form und Tonrollen in Farbe (Ansicht „Einfach“, Griffstil Lagerfeuer); erklärt Akkorde (Aufbau, Tonarten, Klang, passende Skalen) und Skalen (Herkunft, Aufbau, Klang, Akkorde der Tonart, verwandte Skalen); spielt Töne, Griffe und Skalen ab (Gitarre, E-Gitarre oder Klavier aus Samples, Rückfall auf selbst erzeugten Klang, offline, ein Tempo für alles, Tempo tippen); Metronom mit beliebigen Taktarten (5/4, 7/8 …), Betonungen und Schlaganzeige; Akkordfolgen eingeben, aus Vorlagen wählen (Blues, Moll-Blues, Pop, Jazz, Moll-Kadenz, Flamenco), in eine andere Tonart verschieben (transponieren), Tonart korrigieren, mit Griffbildern je Akkord durchschalten (Lagerfeuer-Griff bzw. nah am vorigen), Kapo mit Vorschlag für leichte Griffe und Umrechnung von Liederbuch-Angaben, Zieltöne zum Solieren (Skala wählt die App, Blues mit Blue Note), Rhythmus per Punkt-Schreibweise und Taktwechsel in der Folge, Vorzähler, abspielen und speichern; zeigt die Artikel des Nachschlagewerks Musiktheorie offline; blendet die Skala in der gewählten Box über dem Akkord ein (Box wählt den passenden Griff, CAGED-Namen der Boxen)
status: fertig
ausloeser: [von Hand]
einsatz:
  - 'iPad: https://andreasnickel.github.io/musik-tools/pentatonik/ als App auf dem Home-Bildschirm'
  - 'Laptop: python -m http.server 8080 im Repo (8000 belegt Autodesk Dynamo), dann /pentatonik/ öffnen'
getestet: ['Chromium (Windows)', iPad Safari]
suchworte: [Pentatonik, Skalen, Akkorde, Griffbrett, Gitarre, Boxen, Akkorderkennung, Akkordname, Akkordsymbol,
            Griffe, Lagen, Voicings, Akkordlehre, Stufen, Tonarten, Kirchentonarten, Modi, Skala erklärt, Ton, Abspielen, Arpeggio, Klavier, E-Gitarre, Samples, Klänge und Urheber, Tempo, Akkordfolge, Backing Track, Progression, Transponieren, Überlagerung, CAGED, Solospiel, Nachschlagewerk, Musiktheorie, Einstiege, Ansichtsstufe, Kapo, Kapodaster, Zieltöne, Liederbuch, Fingersatz, Griffbild, Lagerfeuer, Anfänger, leichte Form, Metronom, Taktart, Taktwechsel, Vorzähler, Tap, Rhythmus, Eingabe vereinheitlichen, Kleinschreibung, Hilfe, Tonartname]
stolperfallen:
  - Cache-Namen in sw.js müssen je App eindeutig sein (gemeinsamer Speicher unter andreasnickel.github.io)
  - Texte für „Akkord erklärt“ und „Akkordlehre“ in docs/akkordtypen.md, für „Skala erklärt“ in docs/skalen.md, Artikel in docs/wissen/, gängige Griffe mit Fingersatz in docs/griffe-gaengig.md ändern, dann python werkzeuge/akkordtypen_einbauen.py (prüft vorher die Griffe und die Artikel auf interne Verweise wie docs/, .py, STAND, „Chat“)
  - Texte der Bedienung stehen in TEXTE im Skript, im HTML nur Schlüssel (data-t …)
  - Klang nur über INSTRUMENTE (spiele, anschlag) und ton(); kein AudioContext außerhalb davon; Samples nur über klang/klangsaetze.json (python werkzeuge/klang_holen.py, --pruefen), Namensnennung in „Klänge und Urheber“ aus den Daten; Töne tragen eine Prüfsumme im Namen (der Service Worker übernimmt gleichnamige aus dem Speicher); Zeitpunkte im Takt nur über den Taktgeber Uhr und taktart() (Metronom, Vorzähler, Abspielen); Schlagmuster nur über musterLesen() (Vorlagen SCHLAGMUSTER), Anschlag eines Felds nur über schlage(), Shuffle-Zeitpunkte nur über zellAnteil() und swingAn(); Funktionen mit Parametern nie direkt als Klick-Handler (sonst kommt das Ereignis als Parameter an), sondern () => f(); nach Änderungen an Knöpfen oder am Klang python werkzeuge/abspielen_pruefen.py
  - Hilfe „?“ an einem Bedienelement nur über hilfeBaustein() mit Text in TEXTE.hilfe (Muster für die ganze App); nach Änderungen an den Beispielen oder an der Akkorderkennung python werkzeuge/hilfe_pruefen.py
  - Eine Stelle je Regel – Akkordnamen zerlegen nur zerlegeAkkord(), Tonnamen lesen nur parseNoteSpelled(), Regeln der Akkord-Eingabe nur einheitlicherName() / vereinheitlicheEingabe() mit korrekturBaustein() (dazu tonartAlsAkkord(), istFolgeText(); beim Tippen lesbarerAkkord(), Fehlermeldungen erst nach tipppause()); neue Eingabefelder für Akkordnamen nutzen sie; Tonartnamen (Dur groß, Moll klein) nur tonartName(), Rückfall-Taktart nur TAKTART_RUECKFALL
  - Links aus der App in einen Artikel nur über zuArtikel(datei) (Rücksprung „← zurück zu …“ und Browser-Zurück)
  - Elemente, die nur ab einer Ansichtsstufe erscheinen, über data-ab bzw. data-ab-akkord / data-ab-lied kennzeichnen, nicht im Skript aus- und einblenden
---
# Skalen & Akkorde – Griffbrett

Beschreibung, iPad-Einrichtung und Aufbau: siehe [README des Repos](../README.md).
