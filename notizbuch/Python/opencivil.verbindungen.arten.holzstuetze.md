---
erzeugt: c1cf5ab93073
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holzstuetze.py
> eine Stütze aus Holz auf Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holzstuetze.py)

## VERANTWORTUNG

Die Stirn der Stütze steht auf einer Stahlplatte, die Platte auf einem
Mörtelbett auf dem Beton. Die Platte verteilt den Druck neben die Stütze, so
weit sie elastisch bleibt ([[opencivil.verbindungen.fuss#ueberstand|ueberstand]]).
Was sie mit der Schwelle auf Beton teilt, steht in [[opencivil.verbindungen.arten.holz_beton|.holz_beton]].


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(Fugenform)
```

Die Masse in m, die Stütze in der Mitte von Platte und Beton.

- `b: float`
- `h: float`
- `b_p: float`
- `h_p: float`
- `t: float`
- `t_m: float`
- `B: float`
- `L: float`
- `H: float`
- `c: Optional[float] = None` – Der wirksame Überstand der Platte – erst die Rechnung kennt ihn; dann zeigt ihn das Bild.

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

#### Form.wirksam

```python
@property
def wirksam(self) -> tuple
```

Wie breit und wie lang die Platte drückt.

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

### Holzstuetze

```python
class Holzstuetze(Holzfussverbindung)
```

Eine Stütze (`holz`) auf einer Platte (`blech`) auf `beton`.

- `WAS = T('Holzstütze auf Beton')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('halt',)`
- `MASSE = ('b', 'h', 'b_p', 'h_p', 't', 't_m', 'mu', 'V_R', 'Z_R')`

#### Holzstuetze.pressung

```python
@staticmethod
def pressung(f: Form) -> oertliche_pressung.Teilflaeche
```

#### Holzstuetze.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Holzstuetze.fuss

```python
def fuss(self, f: Form, e: Eingaben) -> Holzfuss
```

#### Holzstuetze.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Holzstuetze.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Stütze'), _stuetze), Gruppe(T('Fussplatte', zusammenhang='…`
- `HILFE = {'stuetze': {'zeilen': [hilfe.FEUCHTE_AM_FUSS]}, 'platte': {'zeilen':…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.holz_beton]]
- [[opencivil.verbindungen.arten.holz_beton_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuss]]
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

- [[Fläche einer Stirn]] · `Holzstuetze.form_schreiben`
- [[Wirksame Fläche unter einer Holzstütze]] · `Holzstuetze.form_schreiben`
