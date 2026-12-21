---
erzeugt: 12274bd90a23
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele_fundament.py
> die Fundamente des Prüfprojekts.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele_fundament.py)

## VERANTWORTUNG

Die Einzel- und Streifenfundamente, die «Jeder Nachweis»
([[opencivil.projekt.beispiele#jeder_nachweis|opencivil.projekt.beispiele.jeder_nachweis]]) einmal laut führt, und
aus denen die Sandbox ihre Beispiele lädt – in einer eigenen Datei wie die
Böschungen ([[opencivil.projekt.beispiele_boeschung]]), damit
[[opencivil.projekt.beispiele]] unter tausend Zeilen bleibt.

Ihre beiden Böden legen sie selbst an, nach allen anderen Materialien des
Prüfprojekts: so behält jedes Material davor seine Kennung. Die Kennungen
ihrer Grundbrüche und Setzungen vergeben sie zuletzt, nach allen freien.

## Inhalt

### fundamente

```python
def fundamente(p: Projekt) -> None
```

Sechs Fundamente auf siltigem Kies und steifem Lehm, aus C30/37 und
B500B. Wie die Stäbe am Rand enden, wählt die Rechnung: aufgebogen, wo
3·d_v vom Rand der Stütze keine gerade Länge bleibt, beim breiten
Streifen gerade.

Eine Stütze 400 × 400 mm mit Moment auf einem Fundament 2.6 × 2.2 m,
1.2 m tief, oben und unten bewehrt. Im Wind (N = 800 kN, M_x = 420 kNm,
V_x = 60 kN) liegt die Resultierende ausserhalb des Kerns: die Fuge
klafft am Rand, mit γ_G,inf mehr als mit γ_G,sup. Dazu eine Nutzlast mit
Momenten in beiden Richtungen und eine quasi-ständige Kombination für
die Setzung.

Eine runde Stütze ⌀400 in der Bodenplatte: die Vertiefung 2.2 × 2.2 m,
0.7 m dick, mit senkrechten Seiten unter einer Platte von 0.3 m. Durch
den Schnitt in der Platte geht, was die Pressung unter der Sohle
ausserhalb von ihm trägt. Dieselbe Vertiefung mit schrägen Seiten: der
Schnitt umschliesst die ganze Sohle, und durch die Platte geht nichts;
der Querschnitt ist kein Rechteck mehr.

Ein Streifen unter einer Aussenwand von 300 mm: 1.2 m breit, 0.5 m
dick, die Bodenplatte nur innen, auf der Seite in +x; ausserhalb der Wand
0.5 m Auffüllung über dem Fundament, die Sohle 1.0 m unter dem Terrain, im
Lehm. Die Wand bringt N = 200 kN/m, M = 10 kNm/m und V = 12 kN/m.

Ein breiter, dünner Streifen unter einer Wand von 250 mm, 3.0 × 0.35 m,
auf dem Lehm: so weit hinaus bleibt gerade Länge.

Ein Streifen 2.0 × 0.5 m unter einer Wand von 300 mm mit Moment, oben
und unten bewehrt, auf dem Kies: mit N = 150 kN/m, M = 60 kNm/m und
V = 20 kN/m klafft die Fuge, und die obere Bewehrung trägt das Gewicht
über dem abgehobenen Rand.

Alle sechs erfüllt, mit ihrem Grundbruch und ihrer Setzung. Die beiden
letzten kamen am 2026-12-21 dazu und vergeben ihre gebundenen Kennungen
nach den vier ersten: so behalten diese ihre.


## Konstanten

- `GEBRAUCH = Kombinationsart.GEBRAUCH`

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
