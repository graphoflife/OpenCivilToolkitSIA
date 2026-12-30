---
erzeugt: 86c723f85f5c
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/vollgewinde.py
> ein Nebenträger, mit schrägen Schrauben am Hauptträger.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/vollgewinde.py)

## VERANTWORTUNG

Die Masse der beiden Hölzer und der Vollgewindeschrauben, die schräg durch die
Fuge gehen, und was davon nicht zusammenpasst. Die Regeln der Schrauben stehen
in [[opencivil.verbindungen.arten|..mittel.vollgewinde]].


## DIE FUGE

Der Nebenträger stösst mit seinem Hirnholz seitlich an den Hauptträger. Die
Schrauben liegen in Ebenen längs des Nebenträgers und gehen in halber Höhe
durch die Fuge: gekreuzt fällt und steigt je Paar eine, sonst fallen alle zum
Nebenträger hin und ziehen ihn hoch. Eine Reihe ist ein Paar oder eine
einzelne Schraube; mehrere stehen übereinander und nebeneinander.


## EINHEITEN

SI-Basis, Winkel in rad.

## Inhalt

### Schraubenstellung

```python
class Schraubenstellung(Wahl)
```

Wie die Schrauben zueinander stehen.

- `GEKREUZT = ('gekreuzt', beschriftung(T('Gekreuzt')), T('Je Paar eine Schraube au…`
- `ZUG = ('zug', beschriftung(T('Nur auf Zug')), T('Alle gleich gerichtet: sie…`

### Schraubenprodukt

```python
class Schraubenprodukt(Wahl)
```

Woher kommt, was die Norm nicht sagt.

- `NORM = ('norm', beschriftung(T('Nur nach Norm')), T('Mindestabstände nach Ta…`
- `DATENBLATT = ('datenblatt', beschriftung(T('Nach Datenblatt')), T('Zug- und Knickw…`

### Form

```python
@dataclass(frozen=True)
class Form(ZweiTraeger)
```

Die Masse in m. Die Mitte der Schrauben in der Fuge ist null: x in den
Nebenträger hinein, z nach oben, y quer zu ihm.

- `groesse: Gewindegroesse`
- `gekreuzt: bool`
- `verstaerkt: bool`
- `nass: bool` – Ob das Holz in der Feuchteklasse 3 liegt.
- `b: float`
- `h: float`
- `b_2: float`
- `h_2: float`
- `o: float`
- `alpha: float`
- `l_1: float`
- `l_2: float`
- `spalten: int`
- `a_y: float`
- `c: float` – Null, wo sich keine kreuzen.
- `reihen: int`
- `a_z: float`
- `a_x: float` – Der Mindestabstand zweier, die sich kreuzen.
- `a_e: float` – Der Mindestabstand vom Hirnholz.
- `eigen: Optional[Eigenwiderstand]`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Wahlen, zahl: Zahl) -> 'Form'
```

#### Form.hoch

```python
@property
def hoch(self) -> float
```

Von der Mitte bis zur obersten Schraube in der Fuge.

#### Form.breit

```python
@property
def breit(self) -> float
```

Zwischen den äussersten Schrauben, quer zum Nebenträger.

#### Form.steigt

```python
def steigt(self, l: float) -> float
```

Wie weit ein Stück der Schraube in der Höhe reicht.

#### Form.reicht

```python
def reicht(self, l: float) -> float
```

Wie weit von der Fuge weg.

#### Form.ausladung

```python
def ausladung(self, erstes: bool, l: float) -> Tuple[float, float]
```

Wie weit die Schrauben mit dem Stück `l` über und unter ihre Mitte
reichen: gekreuzt nach beiden Seiten, sonst im Nebenträger nach unten
und im Hauptträger nach oben.

#### Form.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Mass unter seinem Mindestwert diesen, m.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form._dicken

```python
def _dicken(self, stelle: str) -> List[str]
```

In Richtung der Schraube ist jedes Holz dick genug für die Tabelle 36.

#### Form._spitzen

```python
def _spitzen(self) -> List[str]
```

Keine Schraube schaut aus dem Holz.

#### Form._schwerpunkte

```python
def _schwerpunkte(self, stelle: str) -> List[str]
```

Der Schwerpunkt jedes Gewindes ist weit genug vom Hirnholz und von jedem Rand.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.schwerpunkte

```python
def schwerpunkte(self, erstes: bool) -> Tuple[float, float]
```

Von der Ober- und der Unterkante eines Holzes zum nächsten Schwerpunkt eines Gewindes.

#### Form.bausteine

```python
def bausteine(self) -> Schraubenanschluss
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Vollgewindeanschluss

```python
class Vollgewindeanschluss(ImHolz)
```

Ein Nebenträger (`holz`) an einem Hauptträger (`holz_2`).

- `WAS = T('Vollgewindeschrauben')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('groesse', 'stellung', 'produkt', 'verstaerkung', 'datenblatt', 'feu…`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('b', 'h', 'b_2', 'h_2', 'alpha', 'l_1', 'l_2')`
- `KRAEFTE = (Kraftspalte(T('Zug je Schraube [kN]'), lambda w: w.zug, 2), Kraftspa…`
- `groesse: Gewindegroesse`
- `stellung: Schraubenstellung`
- `produkt: Schraubenprodukt`
- `verstaerkung: Verstaerkung`
- `datenblatt: str`

#### Vollgewindeanschluss.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### Vollgewindeanschluss.nachweise

```python
def nachweise(self) -> list
```

Den Druck in der Fuge nur, wo die Schrauben ihn brauchen.

#### Vollgewindeanschluss.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Vollgewindeanschluss.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Vollgewindeanschluss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Nebenträger'), nebentraegerfelder, nach=('verstaerkung',))…`
- `HILFE = {'nebentraeger': {'zeilen': [[T('Feuchteklasse'), T('durch das Hirnho…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.feuchte]]
- [[opencivil.verbindungen.arten.gewinde_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.nebentraeger]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.vollgewinde]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.gewinde_bild]]
- [[opencivil.web.verbindungsdaten]]
