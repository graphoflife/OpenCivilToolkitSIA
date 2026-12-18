---
erzeugt: e4f44819ac4b
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele_boeschung.py
> die Böschungen des Prüfprojekts.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele_boeschung.py)

## VERANTWORTUNG

Die Böschungen, die «Jeder Nachweis»
([[opencivil.projekt.beispiele#jeder_nachweis|opencivil.projekt.beispiele.jeder_nachweis]]) einmal laut führt – in
einer eigenen Datei wie die Wände aus Mauerwerk
([[opencivil.projekt.beispiele_mauerwerk]]), damit
[[opencivil.projekt.beispiele]] unter tausend Zeilen bleibt.

## Inhalt

### boeschungen

```python
def boeschungen(p: Projekt) -> None
```

Sieben Böschungen. Ein Hang im Schnitt, 30 m breit: oben eben auf y = 10 m, dann 1 : 2
hinunter auf y = 5 m. Darin ein drainierter Sand mit etwas Kohäsion und
darunter, ab y = 4 m nach rechts auf 2 m fallend, ein undrainierter Ton;
der Grundwasserspiegel liegt links auf 6 m, ab der Mitte auf 5 m, auf der
Höhe des Fusses. Der Fuss ist ein Knoten beider Linien: das Gelände und
der Spiegel gehen durch ihn. Ein Gleitkreis um (16, 15) mit r = 12.5 m
tritt oben auf der Krone ein, unten kurz nach dem Fuss aus und streift
den Ton. Ein Gleitpolygon gleitet 0.2 m unter der Oberkante des Tons.
Darüber ein Suchraster von (10, 12) bis (24, 20) mit Radien von 6 bis
16 m: es findet einen ungünstigeren Kreis, F = 1.49 statt 1.69, und von
ihm aus nach Janbu ein Gleitpolygon tiefer im Ton, F = 1.19. Der
Gleitkörper des Kreises reicht bis an den linken Rand des Schnitts; das
sagt ein grauer Hinweis. Die Kreise gerechnet nach Bishop.

Dazu der Hang aus Beispiel 17.12 des Buchs, nach Fellenius: 5 m hoch,
1 : 1.6, der Kreis um (4, 7) mit R = 8.07 m. Mit charakteristischen
Werten gibt das Buch F = 1.66, aus gerundeten Summen; das Werkzeug sagt
es zur Auskunft unter dem Nachweis. Ein Suchraster von (0, 6) bis
(10, 14) mit Radien von 5 bis 15 m findet einen Kreis mit F = 1.08
statt 1.28 – ohne Polygonsuche: in einem homogenen Boden dürfen es
Kreise allein sein (SIA 267:2013, 14.4.3.4).

Dazu eine Baugrube, 6 m tief in Sand mit φ'_k = 30°: eine Wand vom
Gelände bis 4 m unter die Sohle, 2 m unter dem Kopf ein Anker, 15 m
lang, schräg in den Boden, dahinter eine veränderliche Last von 10 kPa.
Ein Gleitkreis um (0, 2) mit R = 10 m kreuzt Wand und Anker; Wand und
Anker halten mit, F = 2.15. Ein Suchraster findet einen Kreis knapp
unter der Sohle, durch die Wand, F = 1.82 – ebenfalls ohne
Polygonsuche, der Sand ist homogen.

Dazu ein Ufer, 8 m hoch, 1 : 3, in Sand mit φ'_k = 32°: der See steht
auf y = 7 m und wird rasch auf 1 m abgesenkt. Der Kreis um (12, 22)
mit R = 21 m hat danach F = 1.22; ohne die Absenkung wären es 2.18.

Dazu ein Hang im Erdbeben, 10 m hoch, 1 : 1.5, nach Fellenius: Zone Z2,
Baugrund C, Bauwerksklasse II, q_a = q_h = 1.5, also k_h = 1.2 · 1.0 ·
1.45 / (10 · 1.5 · 1.5) = 0.077. Auf der Krone 10 kPa veränderlich: vier
Lastfälle. Der Kreis um (8, 18) mit R = 18 m hat ohne Erdbeben
F = 1.51, im Erdbeben 1.30; ein Gleitpolygon nach Janbu 1.40 und 1.20.

Dazu zwei unendlich lange Böschungen. Die eine aus Kap. 9.1.8 des Buchs:
α = 20°, φ'_k = 30°, γ_g = 21 kN/m³, das Wasser strömt hangparallel bis
zur Oberfläche; mit charakteristischen Werten F = γ' / γ_g · tan φ /
tan α = 0.83 wie im Buch, mit Bemessungswerten 0.69 – nicht erfüllt.
Die andere im Erdbeben, wie oben Z2, C, II: α = 18°, die Gleitfläche
2.5 m tief, das Wasser 1.5 m unter dem Gelände, φ'_k = 32°,
c'_k = 5 kPa; ohne Erdbeben F = 1.51, im Erdbeben 1.19.

Jede Schicht und jeder Hang wählt seinen Boden; der Hang einer
gezeichneten Böschung, der dort nicht rechnet, das Lockergestein. Die
Namen der Böden kommen in der Sprache der Seite.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
