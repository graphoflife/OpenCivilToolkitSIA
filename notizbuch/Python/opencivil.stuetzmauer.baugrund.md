---
erzeugt: acc514e3376a
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/baugrund.py
> die Nachweise einer Stützmauer an der Sohle: Kippen und Kern.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/baugrund.py)

## VERANTWORTUNG

Mit der Ausmitte an der Sohle ([[opencivil.geotechnik.ausmitte]]), wie am
Streifenfundament ([[opencivil.fundament.baugrund]]):

- Kippen als Grenzzustand Typ 1 (SIA 267:2013, 12.5.1.2, 8.5.3.6): das
  Gewicht mit γ_G,inf nach Typ 1, der Erddruck mit γ_G,Q;
- Kern im Gebrauch (SIA 267:2013, 12.5.4.3): die Fuge klafft nicht.

Grundbruch, Gleiten und Setzung rechnen ihre Apps aus den Kräften des
Befunds ([[opencivil.projekt.aufbau.stuetzmauer]]).


## EINHEITEN

Der Befund in m und kN, die Werte der Herleitung in SI.

## Inhalt

### Einzelnachweis

```python
class Einzelnachweis(Nachweis)
```

Ein Nachweis mit einem Grad, der den Befund der Mauer liest – auch [[opencivil.stuetzmauer.unbewehrt|.unbewehrt]].

- `FELD: str`
- `REFERENZ = ''`

#### Einzelnachweis.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Einzelnachweis.ergebnis

```python
def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund) -> Fallausgang
```

### Sohlnachweis

```python
class Sohlnachweis(Einzelnachweis)
```

Die Ausmitte eines Sohlfalls gegen ihre Grenze – Kippen oder Kern.

- `FALL: Sohlfall`
- `GRENZE: Callable`

#### Sohlnachweis.ergebnis

```python
def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund) -> Fallausgang
```

### Kippen

```python
class Kippen(Sohlnachweis)
```

Kippen als Grenzzustand Typ 1: die Ausmitte höchstens die doppelte Kernweite.

- `THEMA = T('Kippen', zusammenhang='fundament')`
- `LANGNAME = T('Kippen der Mauer')`
- `ART = 'KF'`
- `FELD = 'kippen'`
- `FALL = Sohlfall.KIPPEN`
- `REFERENZ = REFERENZ_KIPPEN`
- `GRENZE = ausmitte.kippen_schreiben`

### Kern

```python
class Kern(Sohlnachweis)
```

Im Gebrauch liegt die Resultierende im Kern: die Fuge klafft nicht.

- `THEMA = T('Resultierende im Kern')`
- `ART = 'KW'`
- `FELD = 'kern'`
- `FALL = Sohlfall.KERN`
- `REFERENZ = REFERENZ_KERN`
- `GRENZE = ausmitte.kern_schreiben`

### nachweise

```python
def nachweise(mauer: Stuetzmauer) -> List[Sohlnachweis]
```


## Konstanten

- `REFERENZ_KIPPEN = 'SIA 267:2013, 12.5.1.2'`
- `REFERENZ_KERN = 'SIA 267:2013, 12.5.4.3'`
- `KLASSEN = (Kippen, Kern)` – Die Nachweise der Mauer an der Sohle, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.stuetzmauer.unbewehrt]]
