---
name: Skalen & Akkorde – Griffbrett
bereich: Privat
art: Browser-Tool
zweck: Zeigt Skalen (u. a. Pentatonik-Positionen) und Akkorde auf dem Gitarrengriffbrett, erkennt Akkorde aus Griff oder Tönen, nimmt Akkordnamen an und schlägt spielbare Griffe nach Lage vor
status: fertig
ausloeser: [von Hand]
einsatz:
  - 'iPad: https://andreasnickel.github.io/musik-tools/pentatonik/ als App auf dem Home-Bildschirm'
  - 'Laptop: python -m http.server 8000 im Repo, dann /pentatonik/ öffnen'
getestet: ['Chromium (Windows)', iPad Safari]
suchworte: [Pentatonik, Skalen, Akkorde, Griffbrett, Gitarre, Boxen, Akkorderkennung, Akkordname, Akkordsymbol,
            Griffe, Lagen, Voicings]
stolperfallen:
  - Cache-Namen in sw.js müssen je App eindeutig sein (gemeinsamer Speicher unter andreasnickel.github.io)
---
# Skalen & Akkorde – Griffbrett

Beschreibung, iPad-Einrichtung und Aufbau: siehe [README des Repos](../README.md).
