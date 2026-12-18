---
erzeugt: 0b3aac0dd020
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

Vier Fundamente auf siltigem Kies und steifem Lehm, aus C30/37 und
B500B. Bei den ersten dreien sind die Stäbe am Rand aufgebogen: 3·d_v
vom Rand der Stütze bleibt keine gerade Länge.

Eine Stütze 400 × 400 mm mit Moment auf einem Fundament 2.6 × 2.2 m,
1.2 m tief, oben und unten bewehrt. Im Wind (N = 800 kN, M_x = 420 kNm,
V_x = 60 kN) liegt die Resultierende ausserhalb des Kerns: die Fuge
klafft am Rand, mit γ_G,inf mehr als mit γ_G,sup. Dazu eine Nutzlast mit
Momenten in beiden Richtungen und eine quasi-ständige Kombination für
die Setzung.

Eine runde Stütze ⌀400 in der Bodenplatte: die Vertiefung 2.2 × 2.2 m,
0.7 m dick, mit schrägen Seiten unter einer Platte von 0.3 m, die
Einzugsfläche 16 m². Durch den Schnitt in der Platte geht, was die
Pressung ausserhalb trägt.

Ein Streifen unter einer Aussenwand von 300 mm: 1.2 m breit, 0.5 m
dick, die Bodenplatte nur innen, auf der Seite in +x; aussen 0.5 m
Auffüllung über dem Fundament, die Sohle 1.0 m unter dem Terrain, im
Lehm. Die Wand bringt N = 200 kN/m, M = 10 kNm/m und V = 12 kN/m.

Ein breiter, dünner Streifen unter einer Wand von 250 mm, 3.0 × 0.35 m,
auf dem Lehm: so weit hinaus bleibt gerade Länge, und die Stäbe enden
mit Haken.

Alle vier erfüllt, mit ihrem Grundbruch und ihrer Setzung.


## Konstanten

- `GEBRAUCH = Kombinationsart.GEBRAUCH`

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
