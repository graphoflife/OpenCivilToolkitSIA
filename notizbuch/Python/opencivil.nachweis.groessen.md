---
erzeugt: 539f7b3c7fdc
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/groessen.py
> Kraft, Moment und Länge als Zwischenwert einer Herleitung.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/groessen.py)

## VERANTWORTUNG

Je Grösse die Einheit und die Stellen, mit denen eine Herleitung sie zeigt –
am Fundament, an der Stützmauer und an der Verbindung dieselben. Je Meter,
wo ein Streifen gerechnet wird. Bis 2026-12-22 standen sie in der Herleitung
des Fundaments.


## EINHEITEN

Die Zahlen kommen in SI-Basis.

## Inhalt

### einheiten

```python
def einheiten(streifen: bool) -> Tuple
```

Kraft und Moment: beim Streifen je Meter.

### kraft

```python
def kraft(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool=False, stellen: int=1) -> Wert
```

### moment

```python
def moment(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool=False, stellen: int=1) -> Wert
```

### meter

```python
def meter(w: Zwischenwerte, name: str, symbol: str, si: float, stellen: int=3) -> Wert
```


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.unbewehrt]]
