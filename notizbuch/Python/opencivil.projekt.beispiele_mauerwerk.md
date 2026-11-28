---
erzeugt: 17d560a65fe7
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele_mauerwerk.py
> die Wände des Prüfprojekts.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele_mauerwerk.py)

## VERANTWORTUNG

Die Wände aus Mauerwerk, die «Jeder Nachweis»
([[opencivil.projekt.beispiele#jeder_nachweis|opencivil.projekt.beispiele.jeder_nachweis]]) einmal laut führt: jede
mit den frischen Fällen einer Wand – Eigengewicht, Auflast, Nutzlast, GZT,
«GZT günstig» und «GZG quasi-ständig» –, alle aus Kalksandstein, dem
Mauerwerk `mw1` des Prüfprojekts. Bis 2026-11-28 standen sie in
[[opencivil.projekt.beispiele]], die sonst bald tausend Zeilen bekommen
hätte.

## Inhalt

### waende

```python
def waende(p: Projekt) -> None
```

Die erste Wand, 6 × 2.7 m und 175 mm dick, als Verbandmauerwerk
vollfugig vermauert, am Fuss eingespannt und rechts gehalten: eine Türe
mit Betonsturz und zwei Fenster, eines mit vorfabriziertem Sturz. Oben
liegt die Decke 20 mm ausmittig auf, und über dem vorfabrizierten Sturz
ein Träger; im Lastfall Wind schiebt die Decke die Wand mit 20 kN nach
rechts und drückt der Wind mit 1 kN/m² quer zu ihr, in «GZT Wind»
1.5-fach. Im Lastfall Erdbeben wirkt quer die Ersatzkraft nach Gl. (49),
im Erdgeschoss eines 6 m hohen Gebäudes, das mit q = 2.0 rechnet – in
«GZT Erdbeben» mit 0.3-mal der Nutzlast. Sie trennt beidseitig verputzt
zwei Brandabschnitte, REI 60: drei ihrer Pfeiler sind schmaler als 1 m.
Die zweite, ein Pfeiler ohne Öffnung, 1.5 × 2.6 m und 150 mm dick, ist
am Kopf eingespannt und steht am Fuss gelenkig 15 mm neben der Mitte.
Die dritte, 2.4 × 2.7 m zwischen zwei Querwänden, trägt den Wind auch
über ein waagrechtes Gewölbe; als Aussenwand trägt sie die Decke nur auf
125 mm ihrer Dicke. Die vierte, eine Kellerwand 2 × 2.6 m und 150 mm dick, trägt die Decke 45 mm
neben ihrer Mitte – im Gebrauch reisst sie auf –, und der Hang drückt das
Haus mit 15 kN in ihrer Ebene, ständig: auch im Gebrauch verschiebt sie
sich, mit der hohen Anforderung der Tabelle 8.

### _kellerwand

```python
def _kellerwand(p: Projekt) -> None
```

Die vierte Wand – siehe [[opencivil.projekt.beispiele_mauerwerk#waende|waende]].


## Braucht

- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
