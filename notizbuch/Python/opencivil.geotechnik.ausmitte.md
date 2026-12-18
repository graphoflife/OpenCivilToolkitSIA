---
erzeugt: 3eeb19cff5b2
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/ausmitte.py
> die Ausmitte der Last an der Sohle: Kippen, Kern, wirksame Fläche.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/ausmitte.py)

## VERANTWORTUNG

Die drei Regeln, die SIA 267:2013 an die Ausmitte `e = M/N` der Last an
der Sohle eines Flachfundaments knüpft, je an einer Stelle. Das Fundament
aus Stahlbeton ([[opencivil.fundament]]) prüft mit ihnen; der Grundbruch
soll sie übernehmen, statt sie ein zweites Mal zu schreiben.

- **Kippen** (8.5.3.6, (38), (39)): als Grenzzustand Typ 1 höchstens die
  Grenzausmitte e_gr, die doppelte Kernweite – die Fuge klafft dann
  höchstens bis zur Achse des Fundaments. Beim Rechteck
  `(e_x/B_x)² + (e_y/B_y)² ≤ 1/9`, beim Streifen `|e| ≤ B/3`.
- **Kern** (8.5.4.7): im Gebrauch liegt die Resultierende höchstens auf
  der einfachen Kernweite, die Fuge klafft nicht. Die Norm nennt keine
  Formel. Aus der Trapezformel des Buchs (Lang, Huder, Amann, Puzrin,
  Kap. 11.4) folgt für das Rechteck die Raute
  `|e_x|/B_x + |e_y|/B_y ≤ 1/6`: so bleibt die kleinste Eckpressung
  positiv. Beim Streifen `|e| ≤ B/6`.
- **Wirksame Fläche** (Figur 4): je Richtung `B' = B − 2·|e|`, die
  Fläche `A' = B'_x · B'_y`, auf der die Last mittig steht.

Je Regel die Zahl und die Herleitung dazu. Ein Streifen ist ein Rechteck
ohne zweite Richtung: ohne `B_y` und `e_y`.


## DER GRAD

Wie weit die Ausmitte in ihrer Richtung noch wachsen dürfte. Am Streifen
`e_gr/|e|`; am Rechteck die bezogene Ausmitte gegen ihre Grenze –
`1/3` beim Kippen: (39) ist eine Ellipse, und die Wurzel ihrer linken
Seite wächst mit der Ausmitte linear.


## EINHEITEN

SI-Basis: m.

## Inhalt

### bezogene_ausmitte

```python
def bezogene_ausmitte(e_x: float, B_x: float, e_y: float=0.0, B_y: Optional[float]=None) -> float
```

Die linke Seite von (39) unter der Wurzel gezogen,
`√((e_x/B_x)² + (e_y/B_y)²)` – ohne `B_y` ein Streifen,
`|e_x|/B_x`. Höchstens [[opencivil.geotechnik.ausmitte#Konstanten|KIPPGRENZE]].

### kernausmitte

```python
def kernausmitte(e_x: float, B_x: float, e_y: float=0.0, B_y: Optional[float]=None) -> float
```

`|e_x|/B_x + |e_y|/B_y` – ohne `B_y` ein Streifen. Höchstens [[opencivil.geotechnik.ausmitte#Konstanten|KERN]].

### wirksame_breite

```python
def wirksame_breite(B: float, e: float) -> float
```

`B' = B − 2·|e|` (Figur 4) – null, wo die Resultierende ausserhalb liegt.

### _betrag

```python
def _betrag(w: Zwischenwerte, e: Wert, name: str) -> Wert
```

`|e|` als Wert, mit Betragsstrichen um das Zeichen.

### kippen_schreiben

```python
def kippen_schreiben(p: Protokoll, w: Zwischenwerte, *, e_x: Wert, B_x: Wert, e_y: Optional[Wert]=None, B_y: Optional[Wert]=None) -> Vergleich
```

Kippen (8.5.3.6): am Streifen `|e| ≤ e_gr = B/3` (38), am Rechteck die
bezogene Ausmitte gegen 1/3 – (39), gleichwertig. Zurück kommt der
Vergleich; die Zeile des Grads schreibt, wer urteilt.

### kern_schreiben

```python
def kern_schreiben(p: Protokoll, w: Zwischenwerte, *, e_x: Wert, B_x: Wert, e_y: Optional[Wert]=None, B_y: Optional[Wert]=None) -> Vergleich
```

Der Kern (8.5.4.7): am Streifen `|e| ≤ B/6`, am Rechteck
`|e_x|/B_x + |e_y|/B_y ≤ 1/6`. Zurück kommt der Vergleich.

### wirksam_schreiben

```python
def wirksam_schreiben(p: Protokoll, w: Zwischenwerte, *, e: Wert, B: Wert, name: str, symbol: str) -> Wert
```

Die wirksame Breite `B' = B − 2·|e|` einer Richtung (Figur 4), mit ihrer Zeile.

### ausmitte

```python
def ausmitte(N: float, M: float) -> Optional[float]
```

`e = M/N` in m – `None` ohne Druck an der Sohle: dort gibt es keine Ausmitte.

### ausmitten

```python
def ausmitten(N: float, M_x: float, M_y: float=0.0) -> Optional[Tuple[float, float]]
```

`(e_x, e_y)` – `None` ohne Druck an der Sohle.


## Konstanten

- `KERN = 1.0 / 6.0` – Der Kern: die Resultierende liegt innerhalb, solange `|e_x|/B_x + |e_y|/B_y` höchstens so viel ist – beim Streifen `|e|/B` (Kap. 11.4 des Buchs).
- `KIPPGRENZE = 2.0 * KERN` – Die Grenze des Kippens, bezogen: die doppelte Kernweite (SIA 267:2013, 8.5.3.6, (38)).
- `REFERENZ_KIPPEN = 'SIA 267:2013, 8.5.3.6, (38)'`
- `REFERENZ_KIPPEN_RECHTECK = 'SIA 267:2013, 8.5.3.6, (39)'`
- `REFERENZ_KERN = 'SIA 267:2013, 8.5.4.7'`
- `REFERENZ_KERNFORM = 'Kap. 11.4'`
- `REFERENZ_WIRKSAM = 'SIA 267:2013, Figur 4'`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.fundament.baugrund]]
