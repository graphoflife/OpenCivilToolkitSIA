---
erzeugt: 2b77330ccf9c
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_knoten.py
> die Nachweise eines geschweissten Rahmenknotens (SIA 263:2013, 6.6).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_knoten.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen ([[opencivil.verbindungen.knoten|.knoten]]):

- das Moment gegen den Biegewiderstand, mit N (6.6.2);
- der Schub im Schubfeld der Stütze (6.6.3);
- die Nähte am Flansch und am Steg des Trägers, der Rippen und der Stegbleche.


## NACH VORGABE, NICHT NACHGESCHLAGEN

N geht je zur Hälfte durch die Flansche. Eine Rippe bekommt so viel von der
Kraft eines Flanschs, wie sie vom Widerstand stellt, und gibt alles an den
Steg weiter. Die Naht eines Stegblechs trägt seinen Schub auf jedem Rand.


## EINHEITEN

SI-Basis.

## Inhalt

### Knotennachweis

```python
class Knotennachweis(Verbindungsnachweis)
```

Ein Nachweis am Knoten: er liest die Bausteine und was in ihnen wirkt.

#### Knotennachweis.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### Knotennachweis.am_knoten

```python
def am_knoten(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knoten, s: Knotenkraefte) -> Fallausgang
```

### Knotenmoment

```python
class Knotenmoment(Knotennachweis)
```

Das Moment gegen das, was Flansche und Steg zusammen übertragen.

- `THEMA = T('Biegung im Knoten')`
- `ART = 'M'`
- `FELD = 'knotenmoment'`

#### Knotenmoment.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

#### Knotenmoment._nur_N

```python
@staticmethod
def _nur_N(p: Protokoll, w: Zwischenwerte, k: Knoten, s: Knotenkraefte, N_Ed: Wert) -> Fallausgang
```

N allein, oder N, das schon ohne Moment zu viel ist.

### Schubfeld

```python
class Schubfeld(Knotennachweis)
```

Der Schub im Steg der Stütze zwischen den Flanschen des Trägers.

- `THEMA = T('Schubfeld in der Stütze')`
- `ART = 'VKn'`
- `FELD = 'schubfeld'`

#### Schubfeld.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

### schub_schreiben

```python
def schub_schreiben(p: Protokoll, w: Zwischenwerte, k: Knoten, s: Knotenkraefte) -> Tuple[Wert, Wert]
```

Was im Schubfeld wirkt und was es trägt.

### naht_schreiben

```python
def naht_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, *, F: Wert, laenge: Tuple[str, str, float], n: int, a: str, staehle: Sequence[str], index: str, titel: str) -> Vergleich
```

`n` gleiche Nähte der `laenge` (Name, Zeichen, m) unter `F`, je Länge gegen ihren Widerstand.

### flanschkraft_schreiben

```python
def flanschkraft_schreiben(p: Protokoll, w: Zwischenwerte, k: Knoten, s: Knotenkraefte) -> Wert
```

Die Kraft im stärker belasteten Flansch, nachdem der Steg seinen Teil vom Moment hat.

### Flanschnaht

```python
class Flanschnaht(Knotennachweis)
```

Die Kehlnähte an den Flanschen des Trägers, auf der Breite, die mitträgt.

- `THEMA = T('Kehlnaht am Flansch')`
- `ART = 'Ff'`
- `FELD = 'flanschnaht'`

#### Flanschnaht.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

### Stegnaht

```python
class Stegnaht(Kehlnaht)
```

Die Kehlnähte am Steg des Trägers, unter V und seinem Teil vom Moment.

- `THEMA = T('Kehlnaht am Steg')`
- `FELD = 'stegnaht'`

#### Stegnaht.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

### Rippennaht

```python
class Rippennaht(Knotennachweis)
```

Die Nähte der Rippen: am Flansch der Stütze und an ihrem Steg.

- `THEMA = T('Nähte der Rippen')`
- `ART = 'R'`
- `FELD = 'rippe'`

#### Rippennaht.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

### Stegblechnaht

```python
class Stegblechnaht(Knotennachweis)
```

Die Naht rings um ein Stegblech, unter dem Schub, den es übernimmt.

- `THEMA = T('Naht der Stegbleche')`
- `ART = 'S'`
- `FELD = 'stegblech'`

#### Stegblechnaht.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```


## Konstanten

- `REFERENZ_BIEGUNG = 'SIA 263:2013, 6.6.2.3'`
- `REFERENZ_N = 'SIA 263:2013, 6.6.2.5'`
- `REFERENZ_SCHUBFELD = 'SIA 263:2013, 6.6.3.3, (89)'`
- `NACHWEISE = (Knotenmoment, Schubfeld, Flanschnaht, Stegnaht, Rippennaht, Stegblec…` – In der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.knoten]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]

## Formeln aus diesem Modul

- [[Biegewiderstand eines Rahmenknotens]] · `Knotenmoment.am_knoten`
- [[Flanschkraft in einem Rahmenknoten]] · `flanschkraft_schreiben`
- [[Flanschkraft neben einer Normalkraft]] · `Knotenmoment.am_knoten`
- [[Kraft in einem Rippenpaar]] · `Rippennaht.am_knoten`
- [[Kraft je Länge in gleichen Nähten]] · `naht_schreiben`
- [[Länge der Nähte an einem Flansch]] · `Flanschnaht.am_knoten`
- [[Massgebende Flanschkraft]] · `Knotenmoment.am_knoten`
- [[Normalkraft in einem Flansch]] · `Knotenmoment._nur_N`
- [[Schub im Schubfeld eines Rahmenknotens]] · `schub_schreiben`
- [[Schub in einem Stegblech]] · `Stegblechnaht.am_knoten`
