---
erzeugt: b1718662bc8e
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/boden.py
> die Zahlen eines Bodens in der Rechnung eines Bauteils.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/boden.py)

## VERANTWORTUNG

Grundbruch, Setzung und Pfahl rechnen mit den Zahlen ihres Bodens, eines
Materials des Projekts ([[opencivil.material.boden]]). Ein
[[opencivil.geotechnik.boden#Bodenwert|Bodenwert]] setzt eine Zahl des Bauteils gleich einem Kennwert des
Bodens, als eigene Zeile der Herleitung, deren Titel den Boden nennt – wie
die Raumlast des Grundwassers ([[opencivil.geotechnik.wasser]]). Wer
einen Kennwert des Bodens ueberschreibt, rechnet so auch hier mit seiner
Zahl.

Die Zahl heisst im Bauteil wie bis 2026-12-18 ihr Feld – `phi_k`,
`M_E_2` –, mit demselben Zeichen und derselben Beschreibung
([[opencivil.core.vorgaben#Feld|Feld]]): die Rechnung dahinter liest sie
wie vorher, nur kommt sie nicht mehr aus dem Eintrag.

## Inhalt

### Bodenwert

```python
class Bodenwert(Berechnung)
```

Die Zahl `feld` des Bauteils mit dem Namensraum `praefix`: der
Kennwert `kennwert` des Bodens `boden` – im Kasten `kasten` der
Herleitung, wie zuvor die Vorgabe des Felds. Ohne `kennwert` der
gleichnamige.

#### Bodenwert.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Mapping[str, Groesse]
```


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.material.basis]]

## Gebraucht von

- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.pfahl.pfahl]]
