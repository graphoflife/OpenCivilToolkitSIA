---
erzeugt: 3df7867350a0
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_stoss.py
> was ein Stoss mit Laschen neben Schrauben und Löchern braucht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_stoss.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen ([[opencivil.verbindungen.stoss|.stoss]]):

- der gezogene Flansch am äussersten Loch, voll und ohne die Löcher (SIA
  263:2013, 5.1.2.1);
- die gedrückten Laschen zwischen den Schrauben beidseits der Fuge.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Eine Lasche knickt zwischen zwei Schraubenreihen wie ein Stab mit Gelenken an
beiden Enden, nach der Kurve c. Die Schrauben halten sie dort auch gegen
Verdrehen: das ist auf der sicheren Seite. Am Steg gilt die grösste
Druckspannung über die ganze Höhe.


## EINHEITEN

SI-Basis.

## Inhalt

### flanschkraft_schreiben

```python
def flanschkraft_schreiben(p: Protokoll, w: Zwischenwerte, stoss: Stoss, M: Wert, N_si: float, *, kurz: str, titel: str) -> Wert
```

Die Kraft in einem Flansch aus `M` und `N_si` – positiv, wo N sie vergrössert.

### Flanschzug

```python
class Flanschzug(Verbindungsnachweis)
```

Der gezogene Flansch am äussersten Loch: er trägt dort noch alles allein, mit den Löchern.

- `THEMA = T('Zug im Flansch am Stoss')`
- `ART = 'Nf'`
- `FELD = 'flanschzug'`

#### Flanschzug.fall

```python
def fall(self, e, p, w, b, wirkung: Stosskraefte) -> Fallausgang
```

### Laschendruck

```python
class Laschendruck(Verbindungsnachweis)
```

Die gedrückten Laschen: sie knicken zwischen den Schrauben beidseits der Fuge.

- `THEMA = T('Druck in den Laschen')`
- `ART = 'NL'`
- `FELD = 'laschendruck'`

#### Laschendruck.fall

```python
def fall(self, e, p, w, b, wirkung: Stosskraefte) -> Fallausgang
```

#### Laschendruck._am_flansch

```python
def _am_flansch(self, p: Protokoll, w: Zwischenwerte, stoss: Stoss, l: Druckblech, s: Stosskraefte) -> Wert
```

Die Druckspannung in einer Lasche am Flansch.

#### Laschendruck._am_steg

```python
def _am_steg(self, p: Protokoll, w: Zwischenwerte, stoss: Stoss, l: Druckblech, s: Stosskraefte) -> Wert
```

Die grösste Druckspannung in den Laschen am Steg.

#### Laschendruck._knicken

```python
def _knicken(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, l: Druckblech, sigma: Wert) -> Vergleich
```

Die Spannung gegen die, bei der die Lasche zwischen den Schrauben knickt.


## Konstanten

- `EIGENE = (Flanschzug, Laschendruck)` – Nur hier.
- `NACHWEISE = (Abscheren, Lochleibung, Lochriss, Blechspannung, *EIGENE)` – Alle Nachweise eines Stosses, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.stoss]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.profilstoss]]

## Formeln aus diesem Modul

- [[Bezogene Schlankheit einer Lasche]] · `Laschendruck._knicken`
- [[Druckspannung in den Laschen am Steg]] · `Laschendruck._am_steg`
- [[Druckspannung in einer Lasche]] · `Laschendruck._am_flansch`
- [[Flanschkraft in einem Stoss]] · `flanschkraft_schreiben`
- [[Knickspannung einer Lasche]] · `Laschendruck._knicken`
- [[Moment am äussersten Loch eines Stosses]] · `Flanschzug.fall`
- [[Nettofläche eines Flanschs]] · `Flanschzug.fall`
- [[Zug im Nettoquerschnitt]] · `Flanschzug.fall`
- [[Zug in einem Flansch]] · `Flanschzug.fall`
