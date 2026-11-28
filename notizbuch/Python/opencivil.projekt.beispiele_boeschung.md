---
erzeugt: ed3cb68185ce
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

Ein Hang im Schnitt, 30 m breit: oben eben auf y = 10 m, dann 1 : 2
hinunter auf y = 5 m. Darin ein drainierter Sand mit etwas Kohäsion und
darunter, ab y = 4 m nach rechts auf 2 m fallend, ein undrainierter Ton;
der Grundwasserspiegel liegt links auf 6 m, ab der Mitte auf 5 m, auf der
Höhe des Fusses. Der Fuss ist ein Knoten beider Linien: das Gelände und
der Spiegel gehen durch ihn.


## Braucht

- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
