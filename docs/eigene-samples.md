# Eigene Samples aufnehmen

Anleitung für Andreas: eigene Gitarrenklänge für die App aufnehmen (Umbau Stufe 5 „Klang“).
Geschrieben im Chat am 17.12.2026. Claude Code wandelt die Aufnahmen um und baut sie ein.

**Warum eigene Aufnahmen:** keine Lizenzfrage, beliebige Klänge (clean, crunch, lead über den
Kemper), und es klingt nach deiner Gitarre.

---

## Ausrüstung

- Gitarre (z. B. Strat), über den Kemper (gewünschtes Profil, **ohne Hall und Delay**)
- Audio-Interface UMC202HD, Aufnahme in Samplitude
- Frisch gestimmt (Stimmgerät, Standardstimmung, A = 440 Hz)

## Aufnahme-Einstellungen

| Einstellung | Wert |
|---|---|
| Format | WAV, 48 kHz (oder 44,1 kHz), 24 Bit, **mono** |
| Pegel | lauteste Stelle etwa −6 dBFS, nie übersteuern |
| Effekte | Amp-Profil ja; Hall, Delay, Chorus aus (die App kann später Hall dazurechnen) |

## Welche Töne

Ein Ton je **kleiner Terz** (alle drei Halbtöne); die App rechnet die Töne dazwischen. Für eine
Gitarre mit 21 Bünden sind das 16 Töne:

| Nr. | Ton | Saite · Bund |
|---|---|---|
| 1 | E2 | E · 0 |
| 2 | G2 | E · 3 |
| 3 | B♭2 (B) | E · 6 |
| 4 | C♯3 (Cis) | A · 4 |
| 5 | E3 | A · 7 |
| 6 | G3 | G · 0 |
| 7 | B♭3 (B) | G · 3 |
| 8 | C♯4 (Cis) | H · 2 |
| 9 | E4 | e · 0 |
| 10 | G4 | e · 3 |
| 11 | B♭4 (B) | e · 6 |
| 12 | C♯5 (Cis) | e · 9 |
| 13 | E5 | e · 12 |
| 14 | G5 | e · 15 |
| 15 | B♭5 (B) | e · 18 |
| 16 | C♯6 (Cis) | e · 21 |

## So spielst du jeden Ton

1. Andere Saiten abdämpfen.
2. Mit dem Plektrum **mittelstark** anschlagen – bei allen Tönen gleich stark.
3. **Ausklingen lassen**, mindestens 4 Sekunden, dann abdämpfen.
4. Zwischen den Tönen 2 Sekunden Stille.

Am einfachsten nimmst du alle 16 Töne eines Klangs am Stück in **einer** Datei auf. Claude Code
schneidet sie.

## Dateien und Ablage

- Eine Datei je Klang, benannt nach dem Klang, z. B. `strat-clean.wav`, `strat-crunch.wav`,
  `strat-lead.wav`
- Ablegen in `D:\Dev\musik-tools\samples-roh\` (Claude Code nimmt den Ordner nicht in die
  veröffentlichte App auf; dort landen nur die umgewandelten Dateien)
- Dazu im selben Ordner eine kurze Notiz `LIESMICH.txt`: Gitarre, Kemper-Profil, Tonabnehmer,
  Datum

## Erst testen, dann alles

Nimm zuerst **drei Töne** auf (E2, E4, E5) und lass Claude Code einen Probeeinbau machen. Wenn das
klingt, folgen die übrigen Töne und weitere Klänge.

## Später möglich

- Zweite Lautstärkestufe (leise und kräftig angeschlagen)
- Gedämpfte Anschläge (für Funk und Schlagmuster)
- Akustikgitarre über Mikrofon (dann Raum möglichst trocken)
