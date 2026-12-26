---
erzeugt: c3d4060e86ab
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/kehlnaht.py
> was eine Kehlnaht trägt.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/kehlnaht.py)

## VERANTWORTUNG

Der Widerstand je Länge nach SIA 263:2013, 6.3.2: im Wurzelschnitt (87) mit
dem Schweissgut, im Schenkelschnitt (88) mit dem schwächeren Stahl, beide
unabhängig von der Richtung der Kraft; ab welcher Dicke zwei Kehlnähte so
stark sind wie ihr Blech; und was die Norm für die Dicke empfiehlt (6.3.6).


## EINHEITEN

SI-Basis, Nahtdicken in m, Widerstände in N/m.

## Inhalt

### wurzel

```python
def wurzel(a: float, f_uE: float, gamma_M2: float) -> float
```

Der Widerstand je Länge im Wurzelschnitt (87).

### schenkel

```python
def schenkel(a: float, f_y: float, gamma_M2: float) -> float
```

Der Widerstand je Länge im Schenkelschnitt (88), die Schenkel gleich lang: s = a · √2.

### voll_ab

```python
def voll_ab(t: float, f_y: float, gamma_M1: float, f_uE: float, gamma_M2: float) -> float
```

Ab welcher Dicke zwei Kehlnähte so viel tragen wie ihr Blech der Dicke `t`, f_y t / γ_M1.

### empfohlen

```python
def empfohlen(t_max: float) -> float
```

Die kleinste empfohlene Dicke nach dem dickeren Teil (6.3.6.4), m – null, wo die Norm keine nennt.

### hinweise

```python
def hinweise(a: float, t_1: float, t_2: float) -> List[str]
```

Wo eine Kehlnaht zwischen Teilen der Dicken `t_1` und `t_2` von der Empfehlung abweicht.

### zu_weich

```python
def zu_weich(e: Eingaben, staehle: Sequence[str]) -> Optional[Fallausgang]
```

Der Ausgang, wo ein Stahl fester ist als das Schweissgut (6.3.2.3) – `None`, wo es reicht.

### schwaechster

```python
def schwaechster(e: Eingaben, staehle: Sequence[str]) -> Wert
```

Die Streckgrenze des schwächeren Stahls, für den Schenkelschnitt.

### widerstand_schreiben

```python
def widerstand_schreiben(p: Protokoll, w: Zwischenwerte, *, a: Wert, f_uE: Wert, f_y: Wert, gamma_M2: Wert) -> Wert
```

Der kleinere Widerstand der beiden Schnitte je Länge – `f_y` der des schwächeren Stahls.


## Konstanten

- `REFERENZ_WURZEL = 'SIA 263:2013, 6.3.2.2, (87)'`
- `REFERENZ_SCHENKEL = 'SIA 263:2013, 6.3.2.2, (88)'`
- `REFERENZ_LAENGE = 'SIA 263:2013, 6.3.2.5'`
- `REFERENZ_GUT = 'SIA 263:2013, 6.3.2.3'`
- `REFERENZ_DICKE = 'SIA 263:2013, 6.3.6.3'`
- `REFERENZ_EMPFOHLEN = 'SIA 263:2013, 6.3.6.4'`
- `LAENGE_AB = 0.04` – Kürzere Nähte zählen nicht (6.3.2.5), m.
- `DICKE_BIS = 0.7` – Wie dick eine Kehlnaht in der Regel höchstens ist, bezogen auf das dünnere Teil (6.3.6.3).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_fuss]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.nachweise_rohr]]

## Formeln aus diesem Modul

- [[Kehlnaht im Schenkelschnitt]] · `widerstand_schreiben`
- [[Kehlnaht im Wurzelschnitt]] · `widerstand_schreiben`
