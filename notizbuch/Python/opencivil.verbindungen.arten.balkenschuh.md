---
erzeugt: 24e68664e000
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/balkenschuh.py
> ein Nebenträger in einem Balkenschuh.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/balkenschuh.py)

## VERANTWORTUNG

Die Masse der beiden Hölzer, wie hoch der Schuh reicht und wo seine Nägel
sitzen, und was davon nicht zusammenpasst. Was er trägt, steht in seinem
Datenblatt ([[opencivil.verbindungen.arten|..mittel.formteil]]).


## DER SCHUH

Der Nebenträger liegt mit seiner Unterkante auf dem Boden des Schuhs. Eine
Last nach unten drückt ihn hinein; nur eine, die abhebt, hängt an seinen
Nägeln. Am Hauptträger ziehen die Nägel in beiden Fällen.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Ein Schuh, der niedriger ist als zwei Drittel des Nebenträgers, hält ihn nicht
gegen Verdrehen: die App sagt es.


## EINHEITEN

SI-Basis.

## Inhalt

### widerstandsfeld

```python
def widerstandsfeld(kurz: str, index: str, beschreibung: str, text: str, wert: Datenblattwert, hinweis: str='') -> Feld
```

Ein Widerstand aus dem Datenblatt, kennzeichnend oder als Bemessungswert.

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse in m; Höhen am Schuh ab der Unterkante des Nebenträgers.

- `b: float`
- `h: float`
- `b_2: float`
- `h_2: float`
- `o: float`
- `h_S: float`
- `z_o: float`
- `z_u: float`
- `verstaerkt: bool`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Wahlen, zahl: Zahl) -> 'Form'
```

#### Form.unten

```python
@property
def unten(self) -> float
```

Von der Unterkante des Hauptträgers zu der des Nebenträgers.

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

### Balkenschuh

```python
class Balkenschuh(ImHolz)
```

Ein Nebenträger (`holz`) im Schuh an einem Hauptträger (`holz_2`).

- `WAS = T('Balkenschuh')`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('verstaerkung', 'wert', 'datenblatt', 'feuchteklasse')`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('b', 'h', 'b_2', 'h_2', 'h_S')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.hebt), Kra…`
- `verstaerkung: Verstaerkung`
- `wert: Datenblattwert`
- `datenblatt: str`

#### Balkenschuh.kraefte

```python
@staticmethod
def kraefte(V: float, N: float) -> Formteilkraefte
```

V nach unten positiv am Nebenträger, N als Zug positiv.

#### Balkenschuh.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Balkenschuh.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```


## Konstanten

- `HOCH_GENUG = 2.0 / 3.0` – Ab diesem Teil der Höhe hält der Schuh den Nebenträger gegen Verdrehen.
- `AB = Richtung('R_ab', ('V_Ed', 'V_{Ed}'), T('Was der Schuh nach unten träg…`
- `AUF = Richtung('R_auf', ('V_Ed', 'V_{Ed}'), T('Was der Schuh nach oben hält…`
- `ZUG = Richtung('R_N', ('N_Ed', 'N_{Ed}'), T('Was der Schuh längs des Nebent…`
- `VORGABEN = (Gruppe(T('Nebenträger'), nebentraegerfelder, nach=('verstaerkung',))…`

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.feuchte]]
- [[opencivil.verbindungen.arten.formteil_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.nebentraeger]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.mittel.formteil]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.formteil_bild]]
- [[opencivil.web.verbindungsdaten]]
