---
erzeugt: 84fcf35f0191
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/versatz.py
> eine Strebe aus Holz drückt in einem Versatz auf einen Gurt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/versatz.py)

## VERANTWORTUNG

Die Masse der beiden Hölzer und des Einschnitts, und was davon nicht
zusammenpasst. Die Regeln des Versatzes stehen in [[opencivil.verbindungen.arten|..mittel.versatz]], was
er mit den anderen Fugen teilt, in [[opencivil.verbindungen.arten.druck|.druck]].


## EINHEITEN

SI-Basis, Winkel in rad.

## Inhalt

### Versatzform

```python
class Versatzform(Wahl)
```

Wie oft der Gurt eingeschnitten ist.

- `EINFACH = ('einfach', beschriftung(T('Einfach')), T('Ein Einschnitt vorn an der…`
- `DOPPELT = ('doppelt', beschriftung(T('Doppelt')), T('Zwei Einschnitte hinterein…`

### Form

```python
@dataclass(frozen=True)
class Form(Fugenform)
```

Die Masse in m, der Beginn des Einschnitts an der Oberkante des Gurts bei null.

- `b: float`
- `d: float`
- `beta: float`
- `b_2: float`
- `h: float`
- `a_v: float`
- `t_v: float` – Die Tiefe des einzigen oder des vorderen Einschnitts.
- `t_2: Optional[float]`
- `ABHEBEN = T('Zug zieht die Strebe aus dem Versatz: das braucht eine andere Verb…`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Wahlen, zahl: Zahl) -> 'Form'
```

#### Form.bausteine

```python
def bausteine(self) -> regeln.Versatz
```

#### Form.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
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

### Strebenversatz

```python
class Strebenversatz(Fugenverbindung)
```

Eine Strebe (`holz`) in einem Versatz auf einem Gurt (`holz_2`).

- `WAS = T('Versatz')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('versatz',)`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('b', 'd', 'beta', 'b_2', 'h', 'a_v', 't_v', 't_1', 't_2')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: -w.F),)`
- `NIMMT = ('N',)`
- `versatz: Versatzform`

#### Strebenversatz.kraft

```python
def kraft(self, k: Verbindungskombination) -> float
```

#### Strebenversatz.lage_schreiben

```python
def lage_schreiben(self, f: Form, p: Protokoll) -> None
```

#### Strebenversatz.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Strebe'), _strebe), Gruppe(T('Gurt'), _gurt), Gruppe(T('Ei…`
- `HILFE = {'strebe': {'zeilen': [[T('Winkel'), T('zwischen den Achsen der beide…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.druck_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.mittel.versatz]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.druck_bild]]
- [[opencivil.web.verbindungsdaten]]
