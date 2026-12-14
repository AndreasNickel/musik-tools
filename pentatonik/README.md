---
name: Skalen & Akkorde – Griffbrett
bereich: Privat
art: Browser-Tool
zweck: Zeigt Skalen (u. a. Pentatonik-Positionen) und Akkorde auf dem Gitarrengriffbrett, erkennt Akkorde aus Griff oder Tönen, nimmt Akkordnamen an und schlägt spielbare Griffe nach Lage vor und erklärt Akkorde (Aufbau, Tonarten, Klang, passende Skalen) und Skalen (Herkunft, Aufbau, Klang, Akkorde der Tonart, verwandte Skalen); spielt Töne, Griffe und Skalen ab (selbst erzeugter Gitarren- oder Klavierklang, offline, ein Tempo für Skala und Arpeggio); Akkordfolgen eingeben, aus Vorlagen wählen (Blues, Pop, Jazz, Moll, Flamenco), durchschalten, abspielen und speichern; blendet die Skala in der gewählten Box über dem Akkord ein (Box wählt den passenden Griff, CAGED-Namen der Boxen)
status: fertig
ausloeser: [von Hand]
einsatz:
  - 'iPad: https://andreasnickel.github.io/musik-tools/pentatonik/ als App auf dem Home-Bildschirm'
  - 'Laptop: python -m http.server 8000 im Repo, dann /pentatonik/ öffnen'
getestet: ['Chromium (Windows)', iPad Safari]
suchworte: [Pentatonik, Skalen, Akkorde, Griffbrett, Gitarre, Boxen, Akkorderkennung, Akkordname, Akkordsymbol,
            Griffe, Lagen, Voicings, Akkordlehre, Stufen, Tonarten, Kirchentonarten, Modi, Skala erklärt, Ton, Abspielen, Arpeggio, Klavier, Tempo, Akkordfolge, Backing Track, Progression, Überlagerung, CAGED, Solospiel]
stolperfallen:
  - Cache-Namen in sw.js müssen je App eindeutig sein (gemeinsamer Speicher unter andreasnickel.github.io)
  - Texte für „Akkord erklärt“ und „Akkordlehre“ in docs/akkordtypen.md, für „Skala erklärt“ in docs/skalen.md ändern, dann python werkzeuge/akkordtypen_einbauen.py
---
# Skalen & Akkorde – Griffbrett

Beschreibung, iPad-Einrichtung und Aufbau: siehe [README des Repos](../README.md).
