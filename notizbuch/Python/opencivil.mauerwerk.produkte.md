---
erzeugt: 86d5b3270456
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/produkte.py
> was eine Wand aus Mauerwerk an Produkten braucht.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/produkte.py)

## VERANTWORTUNG

Die Stückliste einer Wand ([[opencivil.mauerwerk.produkte#stueckliste|stueckliste]]): je Öffnung mit einem
vorfabrizierten Sturz die Sturzbretter, unter den Brüstungen eine
Lagerfugenbewehrung und an jedem gehaltenen Rand Anschlussanker – je Zeile
das Produkt, wo es hinkommt, seine Masse, die Menge, das Gewicht und woher
die Zahlen stammen. Dazu, was an einer Zeile nicht aufgeht: rot, was eine
Regel des Herstellers verletzt, sonst grau. Einen Widerstand rechnet hier
nichts; die zulässigen Lasten der Anker stehen da, wie das Handbuch sie
nennt.


## QUELLEN (am 2026-11-28 als Webseite gelesen)

- «AGZ»: AGZ, Stahlton Sturzbrett, Technische Daten (www.agz.ch) – Breiten,
  Gewichte und Längen der Sturzbretter.
- «Handbuch»: Ziegelindustrie Schweiz, Mauerwerkshandbuch 02/2020
  (handbuch.ziegelindustrie.ch). S. 21: die Lagerlängen alle 20 cm, das
  Auflager mindestens 15 cm je Seite, statt eines Bretts von 200 oder
  250 mm in der Regel zwei schmale, darüber vollfugig gemauert und bis dahin
  höchstens alle 1.20 m unterstellt. S. 30: die Anschlussanker AM, AB und
  AS mit ihren zulässigen Lasten. S. 33 bis 35: Murfor und Murinox, Stäbe
  von 3.05 m, je Seite mindestens 15 mm Mörtel neben dem Stab. S. 67:
  mindestens drei Anker je Geschoss.
- «Ancotech»: Ancotech, MURINOX Lagerfugenbewehrung (www.ancotech.ch) –
  für Wände von 70 bis 280 mm.
- SIA 266:2015: in bewittertem Sichtmauerwerk rät 5.2.2.2 zu nicht
  rostendem Stahl; neben einer Lagerfugenbewehrung verlangt 5.2.2.3 bis zur
  Oberfläche mindestens 15 mm Mörtel; trägt das Mauerwerk über einem Sturz
  mit, sind seine Stossfugen dort nach 5.3.4 in der Regel vollfugig.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Wo die Lagerfugenbewehrung liegt – in der Lagerfuge unter jeder Brüstung,
0.5 m beidseitig über die Öffnung hinaus, Brüstungen gleicher Höhe in einem
Zug, die Stäbe ohne Übergreifen gezählt –; dass eine Wand mit hoher
Anforderung im Gebrauch bewittert ist und darum Murinox bekommt; die Wand ein
Geschoss hoch, darum drei Anker je gehaltenem Rand; die Anker 180 mm lang;
zwei Bretter verschiedener Breite, wo zwei gleiche die Dicke schlechter
decken.


## EINHEITEN

In m und kg; in den Texten Millimeter.

## Inhalt

### Sturzbrett

```python
@dataclass(frozen=True)
class Sturzbrett
```

Ein Format des Stahlton-Sturzbretts (AGZ): die Breite in m, das Gewicht
in kg/m, die längste Lagerlänge in m – die Längen ab Lager laufen von
[[opencivil.mauerwerk.produkte#Sturzbrett|KUERZESTE]] im [[opencivil.mauerwerk.produkte#Sturzbrett|SCHRITT]] bis zu ihr – und die Längen, die es
nur auf schriftliche Bestellung gibt.

- `breite: float`
- `gewicht: float`
- `bis: float`
- `bestellung: Tuple[float, ...] = ()`

#### Sturzbrett.name

```python
@property
def name(self) -> str
```

#### Sturzbrett.lager

```python
@property
def lager(self) -> Tuple[float, ...]
```

### Murfor

```python
@dataclass(frozen=True)
class Murfor
```

Ein Typ Murfor, feuerverzinkt: Breite und Längsdraht in m, Gewicht in kg/m.

- `breite: float`
- `draht: float`
- `gewicht: float`

#### Murfor.name

```python
@property
def name(self) -> str
```

### Zeile

```python
@dataclass(frozen=True)
class Zeile
```

Eine Zeile der Stückliste – `gewicht` in kg, `None`, wo keines veröffentlicht ist.

- `produkt: str`
- `ort: str`
- `masse: str`
- `menge: str`
- `gewicht: Optional[float]`
- `quelle: str`

### Stueckliste

```python
@dataclass
class Stueckliste
```

Die Zeilen und was zu ihnen zu sagen ist – siehe Dateikopf.

- `zeilen: List[Zeile] = field(default_factory=list)`
- `meldungen: List[Meldung] = field(default_factory=list)`

#### Stueckliste.quellen

```python
@property
def quellen(self) -> List[str]
```

Die Quellen, auf die eine Zeile verweist, ausgeschrieben.

### stueckliste

```python
def stueckliste(wand: Wand, t: float) -> Stueckliste
```

Die Stückliste der Wand mit der Dicke `t` in m – leer, solange sie kein Rechteck ist.

### bretter

```python
def bretter(t: float) -> Tuple[Sturzbrett, ...]
```

Welche Bretter nebeneinander die Dicke `t` am besten decken, ohne
vorzustehen: unter 200 mm eines, sonst zwei – bei gleicher Deckung zwei
gleiche. Leer, wenn keines schmal genug ist.

### laenge

```python
def laenge(formate: Sequence[Sturzbrett], erforderlich: float) -> Tuple[Optional[float], bool]
```

Die kürzeste Länge, mindestens `erforderlich`, die es in jedem der
Formate gibt, und ob nur auf Bestellung – `None`: keine ist so lang.

### _sturzbretter

```python
def _sturzbretter(liste: Stueckliste, wand: Wand, t: float) -> None
```

Je Öffnung mit einem vorfabrizierten Sturz die Bretter über ihr.

### _strecken

```python
def _strecken(wand: Wand, flaeche: Rechteck) -> List[Tuple[float, float, float, List[str]]]
```

Wo die Lagerfugenbewehrung liegt: je Höhe einer Brüstung die Strecken
`(y, x0, x1, Öffnungen)` – über jede Öffnung hinaus, so weit die Wand
reicht, und was sich überlappt, in einem Zug.

### _lagerfugen

```python
def _lagerfugen(liste: Stueckliste, wand: Wand, flaeche: Rechteck, t: float) -> None
```

Die Lagerfugenbewehrung unter den Brüstungen: Murfor, im Regen Murinox.

### _anker

```python
def _anker(liste: Stueckliste, wand: Wand) -> None
```

An jedem gehaltenen Rand die Anschlussanker.


## Konstanten

- `AGZ = 'AGZ'`
- `HANDBUCH = 'Handbuch'`
- `ANCOTECH = 'Ancotech'`
- `QUELLEN = {AGZ: 'AGZ, Stahlton Sturzbrett, Technische Daten (www.agz.ch)', HAND…` – Die Quellen, wie sie unter der Stückliste stehen – die Zeilen nennen sie kurz.
- `BRETTHOEHE = 0.065` – Wie hoch ein Sturzbrett ist (AGZ).
- `AUFLAGER = 0.15` – Wie weit ein Sturzbrett je Seite mindestens aufliegt (Handbuch, S. 21).
- `ZWEI_BRETTER_AB = 0.2` – Ab dieser Dicke zwei schmale Bretter statt eines breiten (Handbuch, S. 21).
- `LUECKE = 0.025` – Decken die Bretter die Wand um mehr als das schlechter, sagt es ein Hinweis.
- `UNTERSTELLEN = 1.2` – So weit liegen die Stützen höchstens auseinander, bis die Übermauerung trägt (Handbuch, S. 21).
- `STURZBRETTER = (Sturzbrett(0.075, 10.0, 1.6), Sturzbrett(0.1, 13.0, 3.0, (4.0, 5.0))…` – Die Formate nach AGZ. Die Bretter von 200 und 250 mm fehlen: statt ihrer nimmt man in der Regel zwei schmale (Handbuch, S. 21).
- `STAB = 3.05` – Wie lang ein Stab Murfor oder Murinox ist (Handbuch, S. 33 und 35; Ancotech).
- `DECKUNG = 0.015` – Wie viel Mörtel je Seite mindestens neben dem Stab liegt (SIA 266:2015, 5.2.2.3).
- `UEBERSTAND = 0.5` – So weit reicht die Bewehrung beidseitig über die Öffnung hinaus – nach Vorgabe.
- `MURINOX_DICKEN = (0.07, 0.28)` – Für welche Dicken der Wand es Murinox gibt, in m (Ancotech).
- `MURFOR = (Murfor(0.05, 0.004, 0.29), Murfor(0.08, 0.004, 0.29), Murfor(0.1, 0.…` – Die Typen nach dem Handbuch, S. 34; der Stahl fliesst bei 520 N/mm².
- `ANKER_JE_RAND = 3` – Anker je gehaltenem Rand: mindestens drei je Geschoss (Handbuch, S. 67).
- `ANKERLAENGE = 0.18` – Die Länge der Anker in m: die längere der beiden (Handbuch, S. 30) – nach Vorgabe.
- `ANKER = (('AM', T('an Mauerwerk'), 1.0, 0.5), ('AB', T('an eine Betonwand, ge…` – Je Typ, woran er anschliesst, und seine zulässigen Lasten V und Z in kN (Handbuch, S. 30).

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.mauerwerk.uebersicht]]
