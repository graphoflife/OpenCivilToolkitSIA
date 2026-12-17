---
erzeugt: 44ce1971cd34
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/konstruktion.py
> die Regeln der Konstruktion einer Wand.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/konstruktion.py)

## VERANTWORTUNG

Was SIA 266:2015, Kapitel 5, an eine Wand aus unbewehrtem Mauerwerk stellt
und sich aus ihrer Beschreibung prüfen lässt – je ein Nachweis für die
ganze Wand ([[opencivil.mauerwerk.nachweise#Konstanten|WAND]]):

- die Mindestdicke ([[opencivil.mauerwerk.konstruktion#Mindestdicke|Mindestdicke]], 5.1.3.1): eine tragende Wand
  mindestens 115 mm dick und mindestens ein 28stel der Stockwerkshöhe, eine
  Schubwand mindestens 150 mm. Als Stockwerkshöhe gilt die Höhe der Wand
  h_w – nach Vorgabe, nicht nachgeschlagen;
- das Überbindemass ([[opencivil.mauerwerk.konstruktion#Ueberbindemass|Ueberbindemass]]): längs der Wand mindestens
  ein Fünftel der Länge eines Steins (5.1.1.2), im Verband quer zur Wand
  mindestens 40 mm (5.1.1.3);
- die Einbindung einer Decke in eine Aussenwand ([[opencivil.mauerwerk.konstruktion#Deckeneinbindung|Deckeneinbindung]],
  5.1.3.4): bis 150 mm Dicke ganz, darüber in der Regel mindestens 120 mm.

Ob eine Wand tragend ist und ob sie Schub trägt, sagen ihre Lasten
([[opencivil.mauerwerk.modell#Wand.tragend|tragend]],
[[opencivil.mauerwerk.modell#Wand.schubwand|schubwand]]); Steinlänge,
Überbindemasse und Einbindetiefe stehen in der Gruppe «Konstruktion» der
Vorgaben ([[opencivil.mauerwerk.werk#Konstanten|KONSTRUKTION]]).


## EINHEITEN

SI-Basis.

## Inhalt

### _anfang

```python
def _anfang(p: Protokoll, nachweis: Wandnachweis, s: Stelle) -> Zwischenwerte
```

Der Titel der Stelle in die Herleitung, ihre Zwischenwerte zurück.

### Mindestdicke

```python
class Mindestdicke(Wandnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Mindestdicke')`
- `ART = 't'`
- `FELD = 'mindestdicke'`

#### Mindestdicke.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Mindestdicke.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```

### Ueberbindemass

```python
class Ueberbindemass(Wandnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Überbindemass')`
- `ART = 'ue'`
- `FELD = 'ueberbindemass'`

#### Ueberbindemass.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Ueberbindemass.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```

### Deckeneinbindung

```python
class Deckeneinbindung(Wandnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Deckeneinbindung')`
- `ART = 'D'`
- `FELD = 'deckeneinbindung'`

#### Deckeneinbindung.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Deckeneinbindung.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```


## Konstanten

- `REFERENZ_DICKE = 'SIA 266:2015, 5.1.3.1'` – Wo die Regeln stehen.
- `REFERENZ_LAENGS = 'SIA 266:2015, 5.1.1.2'`
- `REFERENZ_QUER = 'SIA 266:2015, 5.1.1.3'`
- `REFERENZ_DECKE = 'SIA 266:2015, 5.1.3.4'`
- `DICKE_TRAGEND = 0.115` – So dick ist eine tragende Wand mindestens, in m (5.1.3.1) ...
- `HOEHE_IN_DICKEN = 28.0` – ... und mindestens dieser Teil ihrer Höhe.
- `DICKE_SCHUB = 0.15` – So dick ist eine Schubwand mindestens, in m (5.1.3.1).
- `LAENGS = 1.0 / 5.0` – Längs der Wand überdecken sich die Steine mindestens um diesen Teil ihrer Länge (5.1.1.2).
- `QUER = 0.04` – Im Verband quer zur Wand mindestens um so viel, in m (5.1.1.3).
- `GANZ_BIS = 0.15` – Bis zu dieser Dicke in m bindet eine Decke ganz in eine Aussenwand ein (5.1.3.4) ...
- `EINBINDUNG = 0.12` – ... darüber in der Regel mindestens so tief, in m.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.werk]]

## Gebraucht von

- [[opencivil.projekt.aufbau.mauerwerk]]

## Formeln aus diesem Modul

- [[Kleinstes Überbindemass im Mauerwerk]] · `Ueberbindemass.stelle`
- [[Mindestdicke einer tragenden Wand aus Mauerwerk]] · `Mindestdicke.stelle`
