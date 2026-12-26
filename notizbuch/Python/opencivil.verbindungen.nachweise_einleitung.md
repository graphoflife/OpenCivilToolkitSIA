---
erzeugt: daf2321d2236
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_einleitung.py
> wie ein Anschluss die Stütze eines Knotens örtlich beansprucht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_einleitung.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen ([[opencivil.verbindungen.stuetzenknoten|.stuetzenknoten]]):

- ein Blech am Flansch: der Steg gleich dahinter fliesst (SIA 263:2013, 4.6.2)
  oder weicht unter Druck aus (4.6.3);
- ein Blech am Steg: es biegt ihn zwischen den Flanschen;
- zwei Anschlüsse, die links und rechts auf denselben Steg drücken (4.6.3, (16)).


## NACH VORGABE, NICHT NACHGESCHLAGEN

Hinter dem Flansch verteilt sich das Moment eines Blechs elastisch, und sein
Schub zählt in der Vergleichsspannung (6) dazu. Gegen das Ausweichen steht der
grösste Druck, als wäre er auf der ganzen Länge so gross. Drücken die zwei Seiten
verschieden stark, zählt der gemeinsame Teil gegen (16) und der Rest gegen (15).

Am Steg gelten Fliesslinien um das Blech: ein Mechanismus nach der
Plastizitätstheorie, die Norm hat dafür keine Formel. Die Flansche halten den
Steg, aber sie spannen ihn nicht ein (auf der sicheren Seite). Eine
Längsspannung in der Stütze mindert sein Fliessmoment mit 1 − n².


## EINHEITEN

SI-Basis.

## Inhalt

### _masse

```python
def _masse(w: Zwischenwerte, k: Knotenbausteine) -> Tuple[Wert, Wert, Wert, Wert]
```

Höhe, Breite, Steg und Flansch der Stütze.

### _laengs_schreiben

```python
def _laengs_schreiben(p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, schnitte: Tuple[Schnitt, ...], kurz: str, e: Eingaben, seite: Any=None) -> Wert
```

Die Längsspannung der Stütze neben einem Anschluss, als Teil von f_yd.

### Einleitungsnachweis

```python
class Einleitungsnachweis(Stuetzennachweis)
```

Was beide Arten gemeinsam haben: den Steg, bis er ausweicht.

#### Einleitungsnachweis._ausweichen

```python
@staticmethod
def _ausweichen(e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, s_s: Wert, eta: Wert, vom_ende: float, kurz: str) -> Tuple[Wert, krafteinleitung.Ausweichen, Any]
```

(15) an einer Stelle – mit ihren Beiwerten, für (16).

### Blecheinleitung

```python
class Blecheinleitung(Einleitungsnachweis)
```

Der Steg der Stütze gleich hinter einem Blech an ihrem Flansch.

- `THEMA = T('Steg hinter einem Blech')`
- `ART = 'F'`
- `FELD = 'blecheinleitung'`

#### Blecheinleitung.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

### Stegbiegung

```python
class Stegbiegung(Stuetzennachweis)
```

Der Steg der Stütze, an dem ein Blech quer zieht oder drückt.

- `THEMA = T('Biegung des Stegs')`
- `ART = 'm'`
- `FELD = 'stegbiegung'`

#### Stegbiegung.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

#### Stegbiegung._zug

```python
def _zug(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, zug: Stegzug, wirkung: Knotenwirkung, i: str) -> Vergleich
```

Fliesslinien um das Blech – siehe Dateikopf.

### Druckbeidseits

```python
class Druckbeidseits(Einleitungsnachweis)
```

Links und rechts drückt etwas auf denselben Steg.

- `THEMA = T('Druck von beiden Seiten')`
- `ART = '2F'`
- `FELD = 'druckbeidseits'`

#### Druckbeidseits.am_knoten

```python
def am_knoten(self, e, p, w, k, s) -> Fallausgang
```

#### Druckbeidseits._paar

```python
def _paar(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Knotenbausteine, a: Druckstelle, b: Druckstelle, wirkung: Knotenwirkung, i: str) -> Vergleich
```

`a` drückt am stärksten.


## Konstanten

- `NACHWEISE = (Blecheinleitung, Stegbiegung, Druckbeidseits)` – In der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.mittel.krafteinleitung]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.stuetzenknoten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.stahlknoten]]

## Formeln aus diesem Modul

- [[Abstand eines Blechs am Steg zum Flansch]] · `Stegbiegung._zug`
- [[Ausnützung unter Druck von beiden Seiten]] · `Druckbeidseits._paar`
- [[Bezogene Druckspannung einer Stütze am Flansch]] · `_laengs_schreiben`
- [[Bezogene Längsspannung einer Stütze]] · `_laengs_schreiben`
- [[Breite des Stegs zwischen den Flanschen]] · `Stegbiegung._zug`
- [[Druck eines Blechs auf den Steg]] · `Blecheinleitung._druck`
- [[Fliessmoment eines Stegs]] · `Stegbiegung._zug`
- [[Länge des Stegs hinter einem Blech]] · `Blecheinleitung._fliessen`
- [[Schub im Steg hinter einem Blech]] · `Blecheinleitung._fliessen`
- [[Spannung im Steg hinter einem Blech]] · `Blecheinleitung._fliessen`
- [[Steg mit Fliesslinien um ein Blech]] · `Stegbiegung._zug`
- [[Zug eines Blechs am Steg]] · `Stegbiegung._zug`
