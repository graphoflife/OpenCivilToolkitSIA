---
erzeugt: 944d5fbb9d77
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/windherleitung.py
> wie ein Gebäude seine Windlast aufschreibt.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/windherleitung.py)

## VERANTWORTUNG

Die Herleitung zu [[opencivil.einwirkungen.wind#rechne|rechne]], in dieser
Folge: was angenommen ist; der Staudruck am höchsten Punkt; welche Tabelle
des Anhangs C gilt und ihre Beiwerte; der Druck auf jede Fläche, aussen und
mit dem Innendruck zusammen; die Kräfte auf das ganze Gebäude; die ψ;
zuletzt, was die Rechnung nicht enthält.


## EINHEITEN

Wie im Kern: Längen in m, Drücke in kN/m², Kräfte in kN.

## Inhalt

### richtung

```python
def richtung(phi: float) -> str
```

Wie eine Windrichtung heisst: «0°, von links».

### paartext

```python
def paartext(paar: Paar) -> str
```

Ein Druck auf zwei Stellen; wo es zwei gibt, beide: «0.10 / −0.10».

### schreiben

```python
def schreiben(p: Protokoll, befund: Windbefund, basis: str, lasten: Mapping[str, Wert], eingaben: Mapping[str, Wert]) -> None
```

Die ganze Herleitung. `lasten` sind die Kennzahlen nach Kurzname,
`eingaben` die Zahlen des Gebäudes, wie das Rechenwerk sie liefert.

### _staudruck

```python
def _staudruck(p: Protokoll, befund: Windbefund, w: Zwischenwerte, lasten: Mapping[str, Wert], eingaben: Mapping[str, Wert]) -> None
```

c_h am höchsten Punkt, daraus q_p.

### _je_richtung

```python
def _je_richtung(befund: Windbefund, flaechen: Mapping[str, str], druck: Callable[[Windbild, str], Paar]) -> List[List[Zelle]]
```

Je Fläche eine Zeile, je Windrichtung eine Spalte.

### _beiwerte

```python
def _beiwerte(p: Protokoll, befund: Windbefund) -> None
```

Welche Tabelle gilt, mit beiden Verhältnissen, und ihre Beiwerte.

### _druecke

```python
def _druecke(p: Protokoll, befund: Windbefund, w: Zwischenwerte, lasten: Mapping[str, Wert]) -> None
```

An einer Fläche vorgerechnet, für alle als Tabelle.

### _kraefte

```python
def _kraefte(p: Protokoll, befund: Windbefund, w: Zwischenwerte, lasten: Mapping[str, Wert], eingaben: Mapping[str, Wert]) -> None
```

Je Richtung der Kraft die grösste vorgerechnet, für alle Winde als Tabelle.


## Konstanten

- `ANNAHME_KARTE = T('Der Referenzwert des Staudrucks ist in der Karte abgelesen ({stell…`
- `ANNAHME_HOEHE = T('Der Staudruck gilt am höchsten Punkt des Gebäudes und über seine g…`
- `FLAECHEN = {'A': T('Wand links'), 'B': T('Wand rechts'), 'C': T('Giebel hinten')…` – Je Fläche, wie sie heisst – hinten und vorn, links und rechts wie im Bild.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.wind]]
- [[opencivil.einwirkungen.windbeiwerte]]

## Gebraucht von

- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.web.schneewinddaten]]

## Formeln aus diesem Modul

- [[Profilbeiwert des Winds]] · `_staudruck`
- [[Staudruck des Winds]] · `_staudruck`
- [[Winddruck auf eine Fläche]] · `_druecke`
- [[Windkraft auf das Gebäude]] · `_kraefte`
