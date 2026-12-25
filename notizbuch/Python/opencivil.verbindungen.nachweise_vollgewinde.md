---
erzeugt: 752cb681602a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_vollgewinde.py
> die Nachweise an schrägen Vollgewindeschrauben.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_vollgewinde.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination:

- das Gewinde im Holz: Ausziehen und Eindrücken, je Holz, (103) bis (106);
- die Schraube selbst: Reissen und Knicken. Dafür nennt die SIA 265 keinen
  Widerstand – er kommt aus dem Datenblatt, oder der Nachweis bleibt offen;
- der Druck in der Fuge, wo alle Schrauben nur ziehen;
- der Querzug in beiden Hölzern, (140).


## NACH VORGABE, NICHT NACHGESCHLAGEN

In der Fuge drückt die ganze Höhe um die Mitte der Schrauben, quer zur Faser
des Hauptträgers und ohne erhöhten Wert für das Holz daneben. Reibung zählt
nicht mit. Beim Querzug liegt die Kraft einer Schraube im Schwerpunkt ihres
Gewindes.


## EINHEITEN

SI-Basis.

## Inhalt

### Schraubennachweis

```python
class Schraubennachweis(Verbindungsnachweis)
```

Ein Nachweis an schrägen Schrauben: er liest ihre Kräfte und ob sie stossartig sind.

#### Schraubennachweis.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

#### Schraubennachweis.an_schrauben

```python
def an_schrauben(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraubenanschluss, k: Schraegkraefte, stossartig: bool) -> Fallausgang
```

### Gewindetrag

```python
class Gewindetrag(Schraubennachweis)
```

Die grösste Kraft in einer Schraube gegen das, was ihr Gewinde in jedem Holz hält.

- `THEMA = T('Gewinde im Holz')`
- `ART = 'Rax'`
- `FELD = 'gewinde'`

#### Gewindetrag.an_schrauben

```python
def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang
```

### _schraubenkraft

```python
def _schraubenkraft(e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraubenanschluss, k: Schraegkraefte) -> Wert
```

Die grösste Kraft in einer Schraube, Zug oder Druck, aus V und N.

### Schraubenstahl

```python
class Schraubenstahl(Schraubennachweis)
```

Reissen und Knicken der Schraube: die Norm verlangt es, ein Widerstand steht im Datenblatt.

- `THEMA = T('Zug und Knicken der Schrauben')`
- `ART = 'Rt'`
- `FELD = 'schraubenstahl'`

#### Schraubenstahl.an_schrauben

```python
def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang
```

### Fugendruck

```python
class Fugendruck(Schraubennachweis)
```

Wo alle Schrauben nur ziehen: der Druck, der die Hölzer aneinander hält.

- `THEMA = T('Druck zwischen den Hölzern')`
- `ART = 'Nc'`
- `FELD = 'fugendruck'`

#### Fugendruck.an_schrauben

```python
def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang
```

### SchraegQuerzug

```python
class SchraegQuerzug(Schraubennachweis)
```

Was die Schrauben in jedem Holz quer zur Faser abreissen wollen.

- `THEMA = T('Querzug im Holz')`
- `ART = 'Ft90'`
- `FELD = 'querzug'`

#### SchraegQuerzug.an_schrauben

```python
def an_schrauben(self, e, p, w, s, k, stossartig) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Gewindetrag, Schraubenstahl, Fugendruck, SchraegQuerzug)` – Die Nachweise, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.mittel.vollgewinde]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.vollgewinde]]

## Formeln aus diesem Modul

- [[Ausziehfestigkeit einer Holzschraube]] · `Gewindetrag._widerstand`
- [[Ausziehwiderstand einer Schraube in der Gruppe]] · `Gewindetrag._widerstand`
- [[Druck in der Fuge unter schrägen Schrauben]] · `Fugendruck.an_schrauben`
- [[Kraft in einer schrägen Schraube auf Zug]] · `_schraubenkraft`
- [[Kraft in gekreuzten Schrauben]] · `_schraubenkraft`
- [[Querdruckwiderstand einer Kontaktfläche]] · `Fugendruck.an_schrauben`
- [[Scherfestigkeit am Gewinde einer Holzschraube]] · `Gewindetrag._widerstand`
