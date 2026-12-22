---
erzeugt: 3180e6dd6728
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/ausmitte.py
> die Ausmitte der Last an der Sohle: Kippen, Kern, wirksame Fläche.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/ausmitte.py)

## VERANTWORTUNG

Die drei Regeln, die SIA 267:2013 an die Ausmitte `e = M/N` der Last an
der Sohle eines Flachfundaments knüpft, je an einer Stelle, und die
Ausmitte selbst ([[opencivil.geotechnik.ausmitte#ausmitte_schreiben|ausmitte_schreiben]]). Das Fundament aus Stahlbeton
([[opencivil.fundament]]) prüft mit ihnen, der Grundbruch
([[opencivil.geotechnik.grundbruch]], [[opencivil.geotechnik.kippen]])
seit 2026-12-18 ebenso.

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
ohne zweite Richtung: ohne `B_y` und `e_y`. Eine Grenze der Ausmitte
zeigt die Herleitung in der Einheit der Ausmitte, die wirksame Breite in mm,
wo der Aufrufer keine andere nennt – der Grundbruch rechnet in m.

Das Kippen ist ein Grenzzustand Typ 1: die Kombination, mit der es geprüft
wird, gehört nach Typ 1 gebildet ([[opencivil.geotechnik.ausmitte#Konstanten|REFERENZ_TYP_1]]) – das sagt die
Herleitung dessen, der prüft.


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

### betrag_wert

```python
def betrag_wert(w: Zwischenwerte, e: Wert, name: str) -> Wert
```

`|e|` als Wert, mit Betragsstrichen um das Zeichen.

### _grenze

```python
def _grenze(w: Zwischenwerte, name: str, symbol: str, si: float, e: Wert) -> Wert
```

Die Grenze der Ausmitte `e`, in derselben Einheit – so liest man beide nebeneinander.

### ausmitte_schreiben

```python
def ausmitte_schreiben(p: Protokoll, w: Zwischenwerte, *, M: Wert, N: Wert, name: str, symbol: str) -> Wert
```

Die Ausmitte `e = M/N` an der Sohle, in m, mit ihrer Zeile – `N`
ist ein Druck, grösser als null ([[opencivil.geotechnik.ausmitte#ausmitte|ausmitte]]).

### kippen_schreiben

```python
def kippen_schreiben(p: Protokoll, w: Zwischenwerte, *, e_x: Wert, B_x: Wert, e_y: Optional[Wert]=None, B_y: Optional[Wert]=None) -> Vergleich
```

Kippen (8.5.3.6): am Streifen `|e| ≤ e_gr = B/3` (38), am Rechteck die
bezogene Ausmitte gegen 1/3 – (39), gleichwertig. Zurück kommt der
Vergleich; die Zeile des Grads schreibt, wer urteilt. e_gr steht in der
Einheit der Ausmitte.

### kern_schreiben

```python
def kern_schreiben(p: Protokoll, w: Zwischenwerte, *, e_x: Wert, B_x: Wert, e_y: Optional[Wert]=None, B_y: Optional[Wert]=None) -> Vergleich
```

Der Kern (8.5.4.7): am Streifen `|e| ≤ B/6`, am Rechteck
`|e_x|/B_x + |e_y|/B_y ≤ 1/6`. Zurück kommt der Vergleich.

### wirksam_schreiben

```python
def wirksam_schreiben(p: Protokoll, w: Zwischenwerte, *, e: Wert, B: Wert, name: str, symbol: str, einheit: Einheit=MM, stellen: int=0, laenge: bool=False) -> Wert
```

Die wirksame Breite `B' = B − 2·|e|` einer Richtung (Figur 4), mit
ihrer Zeile – mit `laenge` die wirksame Länge: ihre Zeile heisst so,
und in der Formelsammlung hat sie ihre eigene Seite, eine Seite rechnet
ein Zeichen.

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
- `REFERENZ_TYP_1 = 'SIA 260:2013, Tabelle 1'` – Wo die Beiwerte des Typs 1 stehen, nach denen die Kombination des Kippens gebildet ist.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.fundament.baugrund]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.kippen]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.unbewehrt]]

## Formeln aus diesem Modul

- [[Ausmitte an der Sohle]] · `ausmitte_schreiben`
- [[Ausmitte, bezogen auf den Kern des Rechtecks]] · `kern_schreiben`
- [[Bezogene Ausmitte am Rechteck]] · `kippen_schreiben`
- [[Grenzausmitte des Kippens am Streifen]] · `kippen_schreiben`
- [[Grenze nach (39)]] · `kippen_schreiben`
- [[Kernweite am Streifen]] · `kern_schreiben`
- [[Rand des Kerns]] · `kern_schreiben`
- [[Wirksame Breite der Sohle]] · `wirksam_schreiben`
- [[Wirksame Länge der Sohle]] · `wirksam_schreiben`
