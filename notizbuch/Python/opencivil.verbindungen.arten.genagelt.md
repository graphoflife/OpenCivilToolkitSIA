---
erzeugt: 694601b13648
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/genagelt.py
> was genagelte Verbindungen gemeinsam haben.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/genagelt.py)

## VERANTWORTUNG

Ein Holz, von beiden Seiten durch ein Blech oder eine Lasche genagelt: die
Felder der Nägel, ihre Abstände, ob sie tief genug stecken und sich in der
Mitte nicht zu nahe kommen, und wie steif sie sind. Was ein Nagel trägt, steht
in [[opencivil.verbindungen.arten|..mittel.nagel]].


## EINHEITEN

SI-Basis.

## Inhalt

### nagelfelder

```python
def nagelfelder() -> List[Feld]
```

Wie lang die Nägel sind, und wie viele.

### GenagelteForm

```python
class GenagelteForm
```

Was die Masse dazu sagen – vor einer Form aus [[opencivil.verbindungen.arten.holzende|.holzende]].

- `stift: Nagel`
- `bild: Schraubenbild`
- `b: float`
- `zug: bool`
- `quer: bool`

#### GenagelteForm.eindringung

```python
@property
def eindringung(self) -> Optional[float]
```

Wie tief ein Nagel im Holz steckt, m.

#### GenagelteForm.duennstes

```python
@property
def duennstes(self) -> float
```

Die Dicke des dünnsten Holzes, m.

#### GenagelteForm.mindest

```python
@property
def mindest(self) -> Holzabstaende
```

#### GenagelteForm.abstandstabelle

```python
@property
def abstandstabelle(self) -> str
```

#### GenagelteForm.pruefen

```python
def pruefen(self) -> List[str]
```

Dazu, ob die Nägel ins Holz passen, und die grössten Abstände.

### MitNaegeln

```python
class MitNaegeln
```

Was das Bauteil dazu sagt – vor einer [[opencivil.verbindungen.arten.holzende#Holzverbindung|.holzende.Holzverbindung]].

- `bohrung: Bohrung`

#### MitNaegeln.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### MitNaegeln.steifigkeitstabelle

```python
@property
def steifigkeitstabelle(self) -> str
```

#### MitNaegeln.je_fuge_schreiben

```python
def je_fuge_schreiben(self, f: GenagelteForm, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert
```

Vorgebohrt wie ein Stabdübel (6.4.3.1.4), sonst nach Tabelle 25.


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]

## Formeln aus diesem Modul

- [[Verschiebungsmodul eines Nagels, Holz–Holz]] · `MitNaegeln.je_fuge_schreiben`
- [[Verschiebungsmodul eines Nagels, Stahl–Holz]] · `MitNaegeln.je_fuge_schreiben`
