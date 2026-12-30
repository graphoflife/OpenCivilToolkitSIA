---
erzeugt: 32e7ad3283d4
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holzauflager.py
> ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holzauflager.py)

## VERANTWORTUNG

Der Träger drückt mit seiner Auflagerkraft auf die Unterlage, quer zu seiner
Faser. Ein Unterzug wird ebenso quer gedrückt, eine Stütze an ihrer Stirn. Am
Auflager darf der Träger ausgeklinkt sein, unten oder oben. Was das Auflager
mit der Schwelle teilt, steht in [[opencivil.verbindungen.arten.druck|.druck]].


## DIE KRAFT

V ist die ganze Kraft, die der Träger hier abgibt, nach unten positiv.


## EINHEITEN

SI-Basis.

## Inhalt

### Unterlage

```python
class Unterlage(Wahl)
```

Worauf der Träger liegt.

- `UNTERZUG = ('unterzug', beschriftung(T('Unterzug')), T('Ein Holz, das quer zum T…`
- `STUETZE = ('stuetze', beschriftung(T('Stütze')), T('Die Stirn einer Stütze aus …`

### Kerblage

```python
class Kerblage(Wahl)
```

Ob und wo der Träger am Auflager ausgeklinkt ist.

- `KEINE = ('keine', beschriftung(T('Keine', zusammenhang='ausklinkung')), T('De…`
- `UNTEN = ('unten', beschriftung(T('Unten')), T('Auf der Seite des Auflagers: a…`
- `OBEN = ('oben', beschriftung(T('Oben')), T('Auf der anderen Seite: das Aufla…`

### Form

```python
@dataclass(frozen=True)
class Form(Druckform)
```

Die Masse in m, der Rand des Auflagers auf der Seite des Überstands bei null.

- `b: float`
- `h: float`
- `l: float`
- `ue: float`
- `l_1: float`
- `b_S: Optional[float]` – Die Breite der Stütze – `None`: ein Unterzug.
- `b_2: float`
- `h_2: float`
- `v_l: float`
- `v_r: float`
- `l_2: float`
- `ausklinkung: Kerblage`
- `dh: float`
- `s: float`
- `verstaerkt: bool`
- `ABHEBEN = T('Diese Kraft hebt den Träger ab: das braucht eine Verankerung, und …`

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

Die Breite des Trägers, auf der es drückt.

#### Form.kerbe

```python
@property
def kerbe(self) -> Optional[Kerbe]
```

#### Form.flaechen

```python
def flaechen(self) -> tuple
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

### Holzauflager

```python
class Holzauflager(Druckverbindung)
```

Ein Träger (`holz`) auf einem Unterzug oder einer Stütze (`holz_2`).

- `WAS = T('Trägerauflager')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = (*Druckverbindung.WAHLEN, 'unterlage', 'ausklinkung', 'verstaerkung')`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('b', 'h', 'l', 'ue', 'l_1', 'b_S', 'b_2', 'h_2', 'v_l', 'v_r', 'l_2'…`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.F),)`
- `NIMMT = ('V',)`
- `unterlage: Unterlage`
- `ausklinkung: Kerblage`
- `verstaerkung: Verstaerkung`
- `datenblatt: str`

#### Holzauflager.kraft

```python
def kraft(self, k: Verbindungskombination) -> float
```

#### Holzauflager.nachweise

```python
def nachweise(self) -> List[Verbindungsnachweis]
```

Den an der Ausklinkung nur, wo es eine gibt.

#### Holzauflager.hinweise

```python
def hinweise(self, f: Form, e: Eingaben) -> List[str]
```

#### Holzauflager.lage_schreiben

```python
def lage_schreiben(self, f: Form, p: Protokoll) -> None
```


## Konstanten

- `VORGABEN = (Gruppe(T('Träger'), _traeger), Gruppe(T('Auflager'), _auflager, nach…`
- `HILFE = {'traeger': {'zeilen': [[T('Was'), T('der Träger, der hier endet oder…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.druck_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.kerbe]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.druck_bild]]
- [[opencivil.web.verbindungsdaten]]
