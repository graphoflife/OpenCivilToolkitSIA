---
erzeugt: ae31b21c0cc2
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/beton.py
> die Nachweise in Wand und Fussplatte einer Winkelstützmauer.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/beton.py)

## VERANTWORTUNG

Mit den Schnitten von [[opencivil.stuetzmauer.schnitte|.schnitte]], je Meter Mauer:

- Biegung und Querkraft ohne Bügel, je Kragarm: Wand, Fussplatte vorn,
  Fussplatte hinten. Gerechnet ist jeder Schnitt in jedem Fall,
  aufgeschrieben der massgebende;
- Druckzonenhöhe und sprödes Versagen am Anschnitt jedes Kragarms, mit der
  Lage, die dort sonst zieht;
- Mindestbewehrung gegen Risse, je Lage und längs.

Die Zeilen der Herleitung, die eine Mauer mit einem Fundament teilt,
schreiben dessen Module ([[opencivil.fundament.gemeinsam]]).


## EINHEITEN

SI-Basis, je Meter Mauer.

## Inhalt

### Teil

```python
@dataclass(frozen=True)
class Teil
```

Ein Teil eines Nachweises: ein Kragarm oder eine Lage der Bewehrung.

- `name: str`
- `kennung: str`
- `was: Union[Kragarm, Lage, 'Laengs']`

### Laengs

```python
class Laengs(Wahl)
```

Die Längseisen, je Bauteil.

- `WAND = ('wl', beschriftung(T('Wand längs')))`
- `PLATTE = ('pl', beschriftung(T('Fussplatte längs')))`

### a_s_schreiben

```python
def a_s_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, lage: Lage) -> Wert
```

### hoehe_schreiben

```python
def hoehe_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Betonbefund, arm: Kragarm, s: Optional[Wert]) -> Wert
```

Die Dicke am Schnitt `s` – am Anschnitt, wo keiner steht.

### d_schreiben

```python
def d_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Betonbefund, lage: Lage, h: Wert) -> Wert
```

Die statische Höhe der Lage bei der Dicke `h`, mit ihrer Zeile.

### schnitt_schreiben

```python
def schnitt_schreiben(p: Protokoll, w: Zwischenwerte, schnitt: Schnitt, *, referenz: str='') -> Wert
```

Wo der Schnitt liegt und was dort je Einwirkung wirkt. Zurück kommt sein Abstand.

### Mauernachweis

```python
class Mauernachweis(Betonnachweis)
```

Ein Nachweis im Beton der Mauer, je [[opencivil.stuetzmauer.beton#Teil|Teil]].

- `TEILE: Tuple[Wahl, ...] = tuple(Kragarm)`
- `MIT_PRESSUNG = False` – Ob der Teil an der Fussplatte ihre Pressung braucht.

#### Mauernachweis.ein_teil

```python
def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund, teil: Teil, vorweg) -> Optional[Fallausgang]
```

Der Teil – ausser an einer Fussplatte, die dort nicht auskragt oder nicht gedrückt wird.

#### Mauernachweis.im_beton

```python
def im_beton(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Betonbefund, teil: Teil, vorweg) -> Fallausgang
```

### Biegung

```python
class Biegung(Mauernachweis)
```

Biegung je Kragarm: das Moment am massgebenden Schnitt gegen den Widerstand der Lage, die zieht.

- `THEMA = T('Biegung')`
- `ART = 'M'`
- `FELD = 'biegung'`
- `MIT_PRESSUNG = True`

#### Biegung.im_beton

```python
def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### Querkraft

```python
class Querkraft(Mauernachweis)
```

Querkraft ohne Bügel je Kragarm (SIA 262:2025, 4.3.3.2), je mit der
Dehnung aus dem Moment am selben Schnitt (39).

- `THEMA = T('Querkraft')`
- `ART = 'V'`
- `FELD = 'querkraft'`
- `MIT_K_G = True`
- `MIT_PRESSUNG = True`

#### Querkraft.im_beton

```python
def im_beton(self, e, p, w, b, teil, k_g) -> Fallausgang
```

### _wo

```python
def _wo(schnitt: Schnitt) -> str
```

Wo der massgebende Schnitt liegt und welche Lage dort zieht, als Begründung des Urteils.

### Druckzonenhoehe

```python
class Druckzonenhoehe(Mauernachweis)
```

Die Druckzonenhöhe am Anschnitt je Kragarm: x/d ≤ 0.35·435/f_yd (SIA 262:2025, 4.1.4.2.5).

- `THEMA = T('Druckzonenhöhe')`
- `ART = 'x/d'`
- `FELD = 'druckzone'`

#### Druckzonenhoehe.im_beton

```python
def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### _am_anschnitt

```python
def _am_anschnitt(e: Eingaben, b: Betonbefund, arm: Kragarm, h: Wert)
```

Der Biegewiderstand der Lage, die am Anschnitt sonst zieht.

### SproedesVersagen

```python
class SproedesVersagen(Mauernachweis)
```

Sprödes Versagen (SIA 262:2025, 4.3.1.2) je Kragarm: der Biegewiderstand
am Anschnitt mindestens das Rissmoment dort.

- `THEMA = T('Sprödes Versagen')`
- `ART = 'SV'`
- `FELD = 'sproede'`

#### SproedesVersagen.im_beton

```python
def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### Mindestbewehrung

```python
class Mindestbewehrung(Mauernachweis)
```

Mindestbewehrung gegen Risse je Lage und längs (SIA 262:2025, 4.4.2.3):
was die gezogene Hälfte beim Reissen abgibt, gegen die Bewehrung einer
Seite unter der zulässigen Spannung (Tabelle 17) – die Wand mit ihrer
Dicke unten, wo die Fussplatte sie am meisten hält.

- `THEMA = T('Mindestbewehrung gegen Risse')`
- `ART = 'MB'`
- `FELD = 'mindestbewehrung'`
- `TEILE = (*Lage, *Laengs)`

#### Mindestbewehrung.im_beton

```python
def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

### nachweise

```python
def nachweise(mauer: Stuetzmauer) -> List[Mauernachweis]
```


## Konstanten

- `_LAGE_DES_SCHNITTS = {Kragarm.WAND: T('Schnitt durch die Wand, über der Oberseite der Fuss…` – Wo ein Schnitt liegt, je Kragarm.
- `KLASSEN = (Biegung, Querkraft, Druckzonenhoehe, SproedesVersagen, Mindestbewehr…` – Die Nachweise der Mauer im Beton, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]

## Formeln aus diesem Modul

- [[Dicke der Wand einer Stützmauer am Schnitt]] · `hoehe_schreiben`
- [[Statische Höhe]] · `d_schreiben`
