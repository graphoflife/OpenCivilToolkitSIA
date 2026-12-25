---
erzeugt: c2d4f84ce27f
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_nagel.py
> die Nachweise am genagelten Holz (SIA 265:2012, 6.4).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_nagel.py)

## VERANTWORTUNG

Was Nägel anders machen als Stabdübel und Bolzen ([[opencivil.verbindungen.nachweise_holz|.nachweise_holz]]):

- ihr Widerstand steht in Tabellen, ohne Hilfswerte der Holzdicke
  ([[opencivil.verbindungen.mittel.nagel|.mittel.nagel]]). Schweres Holz ist vorzubohren: wo es das nicht ist,
  geht der Nachweis nicht auf;
- der Block, der unter Zug ausreisst, reicht nur so tief, wie der Nagel auf
  das Holz drückt, nicht durch das ganze Holz – auf jeder Seite einer.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Der Block an Nägeln. Die SIA 265 sagt nur, dass er zu prüfen ist (6.1.1.7).
Seine Tiefe t_ef ist die eines dünnen Blechs aus dem Anhang A der EN 1995-1-1,
aus dem Gedächtnis: höchstens 0.4 Mal die Einschlagtiefe und höchstens das
1.16-Fache von √(M_u/(f_h·d)). Er hält mit dem Grösseren aus dem Zug hinten
und dem Abscheren an Flanken und Boden, neben den Nägeln; die Beiwerte und die
kleinste Länge der Scherfläche sind die der übrigen Stifte.


## EINHEITEN

SI-Basis.

## Inhalt

### Nageltragfaehigkeit

```python
class Nageltragfaehigkeit(Stabduebeltrag)
```

Die zwei Nägel einer Stelle mit ihrer Kraft und ihrem Widerstand unter deren Winkel.

- `THEMA = T('Nägel im Holz')`
- `MEISTE = T('Kraft an der am stärksten ausgenützten Stelle, für zwei Nägel')`
- `BEDINGUNG = T('Kraft gegen Widerstand einer Stelle')`

#### Nageltragfaehigkeit.in_allen

```python
def in_allen(self, e, p, w, stifte, s, stossartig) -> Fallausgang
```

#### Nageltragfaehigkeit.widerstand

```python
@staticmethod
def widerstand(e: Eingaben, p: Protokoll, w: Zwischenwerte, trag: Nageltrag, eta: Wert, werte: Sequence[Wandwerte]) -> Wert
```

#### Nageltragfaehigkeit.grund

```python
@staticmethod
def grund(trag: Any) -> str
```

### GenageltesHolz

```python
class GenageltesHolz(HolzImAnschluss)
```

Der Querschnitt neben den Nägeln, und die zwei Blöcke, die mit ihnen ausreissen.

#### GenageltesHolz._block

```python
def _block(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss, s: Schnittkraefte, eta: Wert) -> Optional[Ausnuetzung]
```

Je Seite ein Block, so tief, wie der Nagel drückt – `None`: nichts hält ihn.

#### GenageltesHolz._tiefe

```python
@staticmethod
def _tiefe(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss) -> Wert
```

Wie tief der Block reicht: nach Vorgabe, siehe Dateikopf.


## Konstanten

- `NACHWEISE = (Nageltragfaehigkeit, GenageltesHolz, Querzug)` – Die Nachweise am genagelten Holz, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]

## Gebraucht von

- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]

## Formeln aus diesem Modul

- [[Ausreissen genagelter Blöcke aus Brettschichtholz, auf Abscheren]] · `GenageltesHolz._block`
- [[Ausreissen genagelter Blöcke aus Vollholz, auf Abscheren]] · `GenageltesHolz._block`
- [[Ausreissen genagelter Blöcke, auf Zug]] · `GenageltesHolz._block`
- [[Breite des Blocks an Nägeln]] · `GenageltesHolz._block`
- [[Fliessmoment eines Stabdübels]] · `GenageltesHolz._tiefe`
- [[Länge des Blocks an Nägeln]] · `GenageltesHolz._block`
- [[Lochleibungsfestigkeit längs der Faser]] · `GenageltesHolz._tiefe`
- [[Lochleibungsfestigkeit ohne Vorbohrung]] · `GenageltesHolz._tiefe`
- [[Tiefe des Blocks an Nägeln]] · `GenageltesHolz._tiefe`
