---
erzeugt: 113d69a31630
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_fuge.py
> die Nachweise in einer Fuge zwischen zwei Betonen (SIA 262:2025).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_fuge.py)

## VERANTWORTUNG

Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
einer Fuge ([[opencivil.verbindungen.fuge|.fuge]]):

- ob sie N und M trägt, mit den Abminderungen für Fugen (4.3.4.3.1);
- ob sie V trägt: Haftung und Reibung nach (54) und Tabelle 11;
- ob die Stäbe auf beiden Seiten lang genug sind, (108), 5.2.5.8 und 5.2.6.6.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Haftung zählt nur auf der gedrückten Breite. Was N und M von den Stäben
schon brauchen, drückt die Fuge nicht noch einmal zusammen. Mit einem Moment
gilt die obere Grenze von (54) auf der statischen Höhe statt auf der ganzen
Dicke. Verankert wird f_yd, nicht nur die Kraft, die wirkt: die Stäbe sollen
fliessen, bevor sie aus dem Beton reissen.


## EINHEITEN

SI-Basis, für den ganzen Streifen.

## Inhalt

### schwaecher

```python
def schwaecher(e: Eingaben, kurz: str) -> Wert
```

Der kleinere der beiden Betone.

### festigkeiten_schreiben

```python
def festigkeiten_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, f: Fuge) -> List[Wert]
```

Was Beton und Stahl in der Fuge höchstens bekommen – der Stahl nur, wo es Stäbe gibt.

### druck_schreiben

```python
def druck_schreiben(p: Protokoll, w: Zwischenwerte, wirkung: Fugenwirkung) -> Wert
```

### lage_schreiben

```python
def lage_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, f: Fuge) -> Wert
```

Die Stäbe einer Lage im Streifen.

### Fugenmoment

```python
class Fugenmoment(Verbindungsnachweis)
```

N und M in der Fuge: Druck im Beton, Zug in den Stäben.

- `THEMA = T('Normalkraft und Moment in der Fuge')`
- `ART = 'MN'`
- `FELD = 'fugenmoment'`

#### Fugenmoment.fall

```python
def fall(self, e, p, w, b, wirkung: Fugenwirkung) -> Fallausgang
```

### Fugenschub

```python
class Fugenschub(Verbindungsnachweis)
```

V in der Fuge: Haftung, und Reibung unter dem, was sie zusammendrückt.

- `THEMA = T('Schub in der Fuge')`
- `ART = 'V'`
- `FELD = 'fugenschub'`

#### Fugenschub.fall

```python
def fall(self, e, p, w, b, wirkung: Fugenwirkung) -> Fallausgang
```

#### Fugenschub._druck

```python
@staticmethod
def _druck(e, p, w, f: Fuge, wirkung: Fugenwirkung, f_c: Wert, *stahl: Wert) -> Wert
```

Was die Fuge zusammendrückt.

#### Fugenschub._breite

```python
@staticmethod
def _breite(p, w, e, f: Fuge, wirkung: Fugenwirkung) -> Wert
```

Wie breit die Fuge drückt.

### Stabverankerung

```python
class Stabverankerung(Verbindungsnachweis)
```

Ob die Stäbe unter und über der Fuge lang genug sind.

- `THEMA = T('Länge der Stäbe')`
- `ART = 'l'`
- `FELD = 'fugenstaebe'`

#### Stabverankerung.fall

```python
def fall(self, e, p, w, b, wirkung: Fugenwirkung) -> Fallausgang
```


## Konstanten

- `REFERENZ_BEIWERTE = 'SIA 262:2025, 4.3.4.3.1'`
- `REFERENZ_HAKEN = 'SIA 262:2025, 5.2.5.8'`
- `PLASTISCH = 1.2` – Um so viel mehr hält ein Stoss, wo der Stahl fliessen könnte (SIA 262:2025, 5.2.6.6).
- `X_BIS = 0.5` – Weiter reicht die gedrückte Zone nie, bezogen auf d_s: so ziehen die Stäbe, bis sie fliessen.
- `NACHWEISE = (Fugenmoment, Fugenschub, Stabverankerung)` – Die Nachweise in einer Fuge, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.fuge]]

## Formeln aus diesem Modul

- [[Biegewiderstand einer Fuge]] · `Fugenmoment._moment`
- [[Druck aus der Normalkraft]] · `druck_schreiben`
- [[Druck in einer Fuge mit Stäben]] · `Fugenschub._druck`
- [[Druckfestigkeit in einer Fuge]] · `festigkeiten_schreiben`
- [[Druckwiderstand einer Fuge]] · `Fugenmoment._druck`
- [[Gedrückte Breite einer Fuge unter Moment und Druck]] · `Fugenschub._breite`
- [[Gedrückte Zone einer Fuge]] · `Fugenmoment._moment`
- [[Gedrückte Zone einer Fuge]] · `Fugenschub._breite`
- [[Lichter Abstand der Stäbe einer Lage]] · `Stabverankerung._fuer_sich`
- [[Schubwiderstand einer Fuge mit Stäben]] · `Fugenschub.fall`
- [[Stahlquerschnitt einer Lage]] · `lage_schreiben`
- [[Stahlquerschnitt zweier Lagen]] · `Fugenschub._druck`
- [[Stahlspannung am Stoss, wo der Stahl fliessen kann]] · `Stabverankerung._oben`
- [[Verankerungslänge mit Endhaken]] · `Stabverankerung._unten`
- [[Zug der Stäbe aus Moment und Normalkraft in einer Fuge]] · `Fugenschub._druck`
- [[Zug einer Lage in einer offenen Fuge]] · `Fugenmoment._zug`
- [[Zug einer Lage neben der gedrückten Zone]] · `Fugenmoment._moment`
- [[Zugfestigkeit der Stäbe in einer Fuge]] · `festigkeiten_schreiben`
- [[Zugwiderstand einer Lage in einer Fuge]] · `Fugenmoment._zug`
