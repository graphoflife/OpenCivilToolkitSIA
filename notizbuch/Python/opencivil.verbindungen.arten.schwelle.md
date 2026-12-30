---
erzeugt: 70f30d7cc73a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/schwelle.py
> eine Stütze aus Holz steht auf einer Schwelle.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/schwelle.py)

## VERANTWORTUNG

Die Stirn der Stütze drückt quer zur Faser auf ein liegendes Holz. Beides wird
geprüft: die Schwelle und die Stirn. Was sie mit dem Trägerauflager teilt,
steht in [[opencivil.verbindungen.arten.druck|.druck]].


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(Druckform)
```

Die Masse in m, die Achse der Stütze bei null.

- `b: float`
- `h: float`
- `b_2: float`
- `h_2: float`
- `v_l: float`
- `v_r: float`
- `l_1: float`
- `ABHEBEN = T('Zug hebt die Stütze ab: das braucht eine Verankerung, und die ist …`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Wahlen, zahl: Zahl) -> 'Form'
```

#### Form.b_K

```python
@property
def b_K(self) -> float
```

Die Breite, auf der es drückt.

#### Form.flaechen

```python
def flaechen(self) -> tuple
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

### Schwelle

```python
class Schwelle(Druckverbindung)
```

Eine Stütze (`holz`) auf einer Schwelle (`holz_2`).

- `WAS = T('Stütze auf Schwelle')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `NACHWEISE = (Querdruck,)`
- `MASSE = ('b', 'h', 'b_2', 'h_2', 'v_l', 'v_r', 'l_1')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: -w.F),)`
- `NIMMT = ('N',)`

#### Schwelle.kraft

```python
def kraft(self, k: Verbindungskombination) -> float
```

#### Schwelle.lage_schreiben

```python
def lage_schreiben(self, f: Form, p: Protokoll) -> None
```


## Konstanten

- `VORGABEN = (Gruppe(T('Stütze'), _stuetze), Gruppe(T('Schwelle'), _schwelle, nach…`
- `HILFE = {'stuetze': {'zeilen': [[T('Stirn'), T('die Stütze drückt mit ihrer S…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.druck_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.druck_bild]]
