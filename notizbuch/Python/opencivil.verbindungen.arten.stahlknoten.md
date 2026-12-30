---
erzeugt: 4f52a84c8522
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stahlknoten.py
> mehrere Anschlüsse an einer Stütze aus Stahl.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stahlknoten.py)

## VERANTWORTUNG

Ein Knoten einer Stütze: an ihren Flanschen und ihrem Steg sitzen Träger und
Streben, jeder an seiner eigenen Verbindung. Diese weisen sich bei sich nach; der
Knoten bringt ihre Kräfte in der Stütze zusammen und weist sie dort nach. Wie,
sagt [[opencivil.verbindungen.stuetzenknoten]].


## DIE KRÄFTE

N, V und M einer Kombination gelten in der Stütze gleich über dem obersten
Anschluss. Was die Anschlüsse bringen, kommt aus ihrer Kombination mit demselben
Namen. Endet die Stütze am Knoten, ist über ihm nichts, und die Kombinationen
sind die der Anschlüsse.


## DIE HÖHEN

Jeder Anschluss sitzt auf seiner Höhe z, ab einem Punkt, den man frei wählt: bei
einem Träger die seiner Achse, bei einer Strebe die, auf der ihre Systemlinie die
Stütze trifft.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Glied

```python
@dataclass(frozen=True)
class Glied
```

Eine Verbindung an ihrem Platz an der Stütze.

- `name: str`
- `seite: Seite`
- `z: float`
- `anschluss: Knotenanschluss`
- `form: Any` – Ihre eigene Form: aus ihr kommt das Bild.
- `kraefte: Mapping[str, Tuple[float, float, float]]` – Je Kennung einer Kombination des Knotens V, N und M dieses Anschlusses.

#### Glied.unten

```python
@property
def unten(self) -> float
```

#### Glied.oben

```python
@property
def oben(self) -> float
```

#### Glied.hat_blech

```python
@property
def hat_blech(self) -> bool
```

Ob ein Blech längs an die Stütze geschweisst ist.

#### Glied.beruehrt

```python
def beruehrt(self, anderes: 'Glied') -> bool
```

Ob beide auf derselben Höhe Platz brauchen.

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Stütze und was an ihr hängt.

- `stuetze: Profil`
- `endet: bool`
- `glieder: Tuple[Glied, ...]`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Form.flaeche

```python
def flaeche(self, seite: Seite) -> float
```

Von der Achse der Stütze bis zur Fläche, an der eine Seite sitzt.

#### Form.angriffe

```python
def angriffe(self, kombination: str) -> Tuple[Tuple[str, Angriff], ...]
```

#### Form.felder

```python
def felder(self) -> Tuple[Schubfeld, ...]
```

#### Form.ende

```python
@property
def ende(self) -> float
```

Wo die Stütze aufhört: über dem obersten Anschluss, oder nirgends.

#### Form.mit_blech

```python
@property
def mit_blech(self) -> List[Glied]
```

#### Form.blechstelle

```python
def blechstelle(self, g: Glied) -> Blechstelle
```

Wo das Blech von `g` sitzt, und wie weit der Steg darüber hinaus trägt.

#### Form.druck

```python
def druck(self, kombination: str, stellen: Sequence[Blechstelle], kraefte: Sequence[Blechkraft]) -> List[Druckstelle]
```

Was eine Kombination auf die Flansche der Stütze drückt: Flansche von Trägern und Bleche.

#### Form.paare

```python
def paare(self) -> List[Tuple[Glied, Glied]]
```

Was von vorn und hinten am selben Stück Steg sitzt.

#### Form.stegpaar

```python
def stegpaar(self, a: Glied, b: Glied) -> Stegpaar
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Stahlknoten

```python
class Stahlknoten(Verbindung)
```

Ein Knoten einer Stütze – `stoffe`: `tragend`, ihr Stahl.

- `WAS = T('Stahlknoten')`
- `HILFE = HILFE`
- `FORM = Form`
- `WAHLEN = ('tragend', 'oben', 'glieder')`
- `NACHWEISE = pruefungen.NACHWEISE + oertlich.NACHWEISE`
- `NIMMT = ('V', 'N', 'M')`
- `KRAEFTE = (Kraftspalte(T('N oben [kN]'), lambda w: w.oben.N), Kraftspalte(T('N …`
- `tragend: Profil`
- `oben: Stuetzenende`
- `glieder: Sequence[Glied]`

#### Stahlknoten.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu der Elastizitätsmodul der Stütze: ihr Steg kann unter Schub beulen.

#### Stahlknoten._schub

```python
def _schub(self, e: Eingaben) -> Dict[str, schub.Schubwiderstand]
```

Der Steg auf Schub unter «z», die Flansche unter «y».

#### Stahlknoten.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Stahlknoten._am_steg

```python
@staticmethod
def _am_steg(g: Glied, kombination: str) -> Schnittkraefte
```

Was ein Anschluss am Steg überträgt: in seinen Schrauben, sonst an seiner Naht.

#### Stahlknoten.nachweise

```python
def nachweise(self) -> List[pruefungen.Verbindungsnachweis]
```

Nur, was es hier gibt: den Steg von beiden Seiten etwa, wo vorn und hinten etwas gleich hoch sitzt.

#### Stahlknoten.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Was wo an der Stütze sitzt, und was ihr Steg und ihre Flansche auf Schub tragen.

#### Stahlknoten.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `HILFE = {'stuetze': {'zeilen': [[T('Profil'), T('dasselbe wie in den Verbindu…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.stahlbau.klasse]]
- [[opencivil.stahlbau.schub]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.stahlknoten_bild]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.stahlknoten_bild]]

## Formeln aus diesem Modul

- [[Schubwiderstand einer Stütze am Knoten]] · `Stahlknoten.form_schreiben`
