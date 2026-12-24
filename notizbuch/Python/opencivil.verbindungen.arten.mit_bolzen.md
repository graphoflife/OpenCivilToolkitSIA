---
erzeugt: c9401ffff0e0
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/mit_bolzen.py
> was die Verbindungen mit Bolzen im Holz teilen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/mit_bolzen.py)

## VERANTWORTUNG

Die Zahlen der Bolzen und ihrer Abstände, ihre Festigkeit im Rechenwerk und
was die Norm zu ihrem Loch sagt.


## DIE BOLZEN

Rechtwinklig zu ihrer Achse tragen sie wie Stabdübel (SIA 265:2012, 6.3.1.2).
Ihr Loch ist auch im Holz 1 mm grösser. Dass ein Bolzen selbst abschert, ist
nie massgebend: vorher biegt er sich im Holz.

## Inhalt

### bolzen

```python
def bolzen(w: SimpleNamespace) -> Stift
```

Der Bolzen aus den Wahlen.

### MitBolzen

```python
class MitBolzen(Holzverbindung)
```

Ein Holz an Bolzen einer Festigkeitsklasse.

- `WAHLEN = (*Holzverbindung.WAHLEN, 'klasse')`
- `klasse: Festigkeitsklasse`

#### MitBolzen.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### MitBolzen.schlupf_schreiben

```python
@staticmethod
def schlupf_schreiben(p: Protokoll) -> None
```


## Konstanten

- `REFERENZ_LOCHSPIEL = 'SIA 265:2012, 6.3.1.1'`
- `REFERENZ_SCHLUPF = 'SIA 265:2012, 6.3.1.4'`
- `VORGABEN_BOLZEN = (Gruppe(T('Bolzen'), anzahlfelder), Gruppe(T('Abstände der Bolzen'), …` – Die Zahlen der Bolzen, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.laschenstoss]]
