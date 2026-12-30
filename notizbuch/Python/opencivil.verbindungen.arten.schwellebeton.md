---
erzeugt: deba93bd7bb8
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/schwellebeton.py
> eine Schwelle aus Holz auf Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/schwellebeton.py)

## VERANTWORTUNG

Ein liegendes Holz auf einem Mörtelbett, etwa unter einer Holzwand: gerechnet
wird ein Streifen seiner Länge. Es drückt auf ganzer Länge quer zur Faser.
Verankert ist es mit einem Produkt in gleichen Abständen, oder nur durch
Reibung. Was es mit der Holzstütze auf Beton teilt, steht in [[opencivil.verbindungen.arten.holz_beton|.holz_beton]].


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(Fugenform)
```

Die Masse eines Streifens der Schwelle, in m.

- `l: float`
- `b: float`
- `h: float`
- `t_m: float`
- `s_A: float = 0.0` – Null, wo nur die Reibung hält.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Wahlen, zahl: Zahl) -> 'Form'
```

#### Form.fugenbreite

```python
@property
def fugenbreite(self) -> float
```

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### SchwelleAufBeton

```python
class SchwelleAufBeton(Holzfussverbindung)
```

Eine Schwelle (`holz`) auf `beton`.

- `WAS = T('Schwelle auf Beton')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('halt',)`
- `MASSE = ('l', 'b', 'h', 't_m', 'mu', 'V_R', 'Z_R', 's_A')`

#### SchwelleAufBeton.fuss

```python
def fuss(self, f: Form, e: Eingaben) -> Holzfuss
```

#### SchwelleAufBeton.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### SchwelleAufBeton.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Schwelle'), _schwelle), Gruppe(T('Mörtel und Beton'), _moe…`
- `HILFE = {'schwelle': {'zeilen': [[T('Streifen'), T('die Kräfte gelten für die…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.holz_beton]]
- [[opencivil.verbindungen.arten.holz_beton_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.holzfuss]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz_beton]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.holz_beton_bild]]

## Formeln aus diesem Modul

- [[Fläche unter einer Schwelle]] · `SchwelleAufBeton.form_schreiben`
- [[Querkraftwiderstand der Anker in einem Streifen]] · `SchwelleAufBeton.form_schreiben`
- [[Zugwiderstand der Anker in einem Streifen]] · `SchwelleAufBeton.form_schreiben`
