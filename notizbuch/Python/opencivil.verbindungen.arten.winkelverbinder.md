---
erzeugt: 8c2fa8651e58
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/winkelverbinder.py
> ein Holz auf einem anderen, mit Winkeln gehalten.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/winkelverbinder.py)

## VERANTWORTUNG

Die Masse der beiden Hölzer, die sich rechtwinklig kreuzen, wie viele Winkel
sie halten und wie weit deren Nägel ins Holz reichen. Was ein Winkel trägt,
steht in seinem Datenblatt ([[opencivil.verbindungen.arten|..mittel.formteil]]).


## DIE WINKEL

Sie stehen auf dem unteren Holz und liegen seitlich am oberen. Eine Last nach
unten geht von Holz zu Holz; die Winkel halten nur, was abhebt oder längs des
oberen Holzes schiebt.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Zwei Winkel tragen je die Hälfte. Längs schiebt in beiden Richtungen gleich.


## EINHEITEN

SI-Basis.

## Inhalt

### Winkelzahl

```python
class Winkelzahl(Wahl)
```

Wie viele Winkel ein Holz auf dem anderen halten.

- `EINER = ('1', beschriftung(T('Einer', zusammenhang='winkel')), T('Nur auf ein…`
- `ZWEI = ('2', beschriftung(T('Zwei', zusammenhang='winkel')), T('Auf beiden S…`

#### Winkelzahl.n

```python
@property
def n(self) -> int
```

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse in m; `z_o` und `z_u` ab der Fuge zwischen den Hölzern.

- `b: float`
- `h: float`
- `b_2: float`
- `h_2: float`
- `z_o: float`
- `z_u: float`
- `n: int`
- `verstaerkt: bool`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Wahlen, zahl: Zahl) -> 'Form'
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.hinweise

```python
def hinweise(self) -> List[str]
```

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.bausteine

```python
def bausteine(self, wert: Datenblattwert, quelle: str) -> Formteilanschluss
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Winkelverbinder

```python
class Winkelverbinder(ImHolz)
```

Ein Holz (`holz`) quer auf einem anderen (`holz_2`), mit Winkeln gehalten.

- `WAS = T('Winkelverbinder')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('verstaerkung', 'wert', 'anzahl', 'datenblatt', 'feuchteklasse')`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('b', 'h', 'b_2', 'h_2', 'z_o')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.druck + w.…`
- `verstaerkung: Verstaerkung`
- `wert: Datenblattwert`
- `anzahl: Winkelzahl`
- `datenblatt: str`

#### Winkelverbinder.kraefte

```python
@staticmethod
def kraefte(V: float, N: float) -> Formteilkraefte
```

V nach unten positiv am oberen Holz, N längs dazu.

#### Winkelverbinder.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Winkelverbinder.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Winkelverbinder.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `AUF = Richtung('R_auf', ('V_Ed', 'V_{Ed}'), T('Was ein Winkel gegen Abheben…`
- `LAENGS = Richtung('R_H', ('N_Ed', 'N_{Ed}'), T('Was ein Winkel längs des obere…`
- `VORGABEN = (Gruppe(T('Oberes Holz'), _oberes, nach=('verstaerkung',)), Gruppe(T(…`
- `HILFE = {'oben': {'zeilen': [[T('Lage'), T('es liegt quer auf dem unteren. Ei…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.feuchte]]
- [[opencivil.verbindungen.arten.formteil_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.formteil]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.formteil_bild]]
- [[opencivil.web.verbindungsdaten]]
