---
erzeugt: f45738c01904
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/schnitte.py
> die Schnitte im Fundament: Biegung, Querkraft, Durchstanzen.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/schnitte.py)

## VERANTWORTUNG

Wo das Fundament geschnitten wird und was dort wirkt und widersteht, in
Zahlen – die Herleitung schreiben die Nachweise ([[opencivil.fundament.nachweise|.nachweise]]).

- **Biegung**: am Anschnitt, am Rand der Stütze oder Wand, in x und y, je
  Seite; beim Anzug auch am Beginn der Schräge und auf ihr, wo die Höhe
  abnimmt. Die Bewehrung liegt über die ganze Breite der Sohle (nach
  Vorgabe, nicht nachgeschlagen); der Beton drückt oben über die Breite, die
  der Querschnitt dort hat, im Spannungsblock (SIA 262:2025, 4.2.1.5,
  Figur 12): Tiefe 0.85·x, Spannung f_cd.
- **Querkraft** ohne Bügel: der erste Schnitt d_v/2 vom Anschnitt
  (4.3.3.2.1), beim Anzug weitere bis zum Rand, je mit der Höhe am Schnitt.
  d gilt in der Mitte, für k_d, und d_v gemittelt über die Breite, für den
  Widerstand. Die geneigte Oberseite hilft nicht (4.3.3.1.4).
- **Durchstanzen** beim Einzelfundament: der geschlossene Schnitt d_v/2 um
  die Stütze (4.3.6.2.2), beim Anzug dazu Schnitte weiter aussen mit der
  kleinsten Höhe auf ihnen (Figur 24b); in einer Bodenplatte der Schnitt
  0.5·d_v der Platte vor der einspringenden Ecke, innerhalb des Umrisses der
  Vertiefung (Figur 24c).

Die Lasten im Beton kommen aus der Pressung der Stützenlasten allein
([[opencivil.fundament.bauteil#Lastfall|.bauteil.Lastfall.beton]]).


## EINHEITEN

SI-Basis: m, N, Pa. Beim Streifen je Meter.

## Inhalt

### Biegewiderstand

```python
@dataclass(frozen=True)
class Biegewiderstand
```

Der Spannungsblock und was er trägt: A_s·f_yd am Hebel z.

- `A_s: float`
- `F_s: float`
- `A_c: float` – Die gedrückte Fläche, F_s/f_cd.
- `a: float` – Die Tiefe des Blocks.
- `tiefe: float` – Wie tief sein Schwerpunkt vom gedrückten Rand liegt.
- `x: float`
- `z: float`
- `M_Rd: float`

### biegewiderstand

```python
def biegewiderstand(form: Querschnittsform, A_s: float, f_yd: float, f_cd: float, d: float, *, von_oben: bool=True) -> Optional[Biegewiderstand]
```

Der Biegewiderstand der Bewehrung `A_s` bei der statischen Höhe `d`
– `None`, wo der Block den Querschnitt sprengt oder über die Bewehrung
reicht.

### Biegestelle

```python
@dataclass(frozen=True)
class Biegestelle
```

Ein Schnitt der Biegung quer zu `richtung`, `s` von der Achse, auf der Seite `seite`.

- `richtung: Richtung`
- `s: float`
- `seite: int`
- `anschnitt: bool`
- `M: float` – Das Moment der Pressung jenseits, um den Schnitt – über die ganze Breite.
- `h_s: float`
- `d: float`
- `form: Querschnittsform`
- `breite: float` – Die Breite der Sohle quer zum Schnitt: über sie liegt die Bewehrung.
- `widerstand: Optional[Biegewiderstand]`

#### Biegestelle.grad

```python
@property
def grad(self) -> float
```

### biegestellen

```python
def biegestellen(g: Geometrie, r: Richtung) -> List[Tuple[float, bool]]
```

Wo die Biegung geschnitten wird, als Abstand von der Achse und ob es der
Anschnitt ist: dort immer, beim Anzug dazu am Beginn der Schräge und auf
ihr.

### biegung

```python
def biegung(g: Geometrie, druck: Pressung, r: Richtung, *, a_s: float, d_von_h, f_yd: float, f_cd: float) -> List[Biegestelle]
```

Je Stelle und Seite das Moment und der Widerstand; `d_von_h` gibt die
statische Höhe zur Höhe am Schnitt.

### massgebend

```python
def massgebend(stellen: Sequence) -> object
```

Die Stelle mit dem kleinsten Grad – bei gleichem die erste.

### abgehoben

```python
def abgehoben(druck: Pressung) -> List[Punkt]
```

Der Teil der Sohle, unter dem die Fuge klafft: wo die Ebene nicht positiv ist.

### jenseits_flaeche

```python
def jenseits_flaeche(punkte: Sequence[Punkt], r: Richtung, s: float, seite: int) -> Tuple[float, float]
```

Was vom Vieleck `punkte` jenseits des Schnitts quer zu `r` im
Abstand `s` liegt: seine Fläche und deren Moment um den Schnitt.

### Querkraftstelle

```python
@dataclass(frozen=True)
class Querkraftstelle
```

Ein Schnitt der Querkraft: was wirkt und was widersteht, über die ganze Breite.

- `richtung: Richtung`
- `s: float`
- `seite: int`
- `erster: bool`
- `V: float`
- `M: float`
- `h_s: float`
- `d: float`
- `d_v: float`
- `breite: float`
- `m_Rd: float`
- `punkt: Widerstandspunkt`

#### Querkraftstelle.V_Rd

```python
@property
def V_Rd(self) -> float
```

#### Querkraftstelle.grad

```python
@property
def grad(self) -> float
```

### erster_schnitt

```python
def erster_schnitt(anschnitt: float, d_v_bei) -> float
```

`s` mit `s − Anschnitt = d_v(s)/2` (SIA 262:2025, 4.3.3.2.1) – die
Höhe kann am Schnitt schon abnehmen.

### d_v_im_schnitt

```python
def d_v_im_schnitt(g: Geometrie, r: Richtung, s: float, d_von_h) -> float
```

d_v am Schnitt `s`: d zur Höhe dort, weniger, was die mittlere Höhe längs des Schnitts fehlt.

### querkraftstellen

```python
def querkraftstellen(g: Geometrie, r: Richtung, d_von_h) -> List[float]
```

Wo die Querkraft geschnitten wird, als Abstand von der Achse: d_v/2 vom
Anschnitt, beim Anzug dazu weitere auf der Schräge bis zum Rand – leer,
wo der erste jenseits des Rands liegt. Die Zeichnung legt sie ebenso.

### querkraft

```python
def querkraft(g: Geometrie, druck: Pressung, r: Richtung, *, a_s: float, d_von_h, f_yd: float, f_cd: float, E_s: float, tau_cd: float, k_g: float) -> List[Querkraftstelle]
```

Je Schnitt und Seite Querkraft und Widerstand – leer, wo der erste Schnitt jenseits des Rands liegt.

### Rundschnitt

```python
@dataclass(frozen=True)
class Rundschnitt
```

Ein Nachweisschnitt um die Stütze: `abstand` von ihrem Rand, mit seinem d_v.

- `abstand: float`
- `d_v: float`
- `auswertung: Auswertung`

#### Rundschnitt.u

```python
@property
def u(self) -> float
```

#### Rundschnitt.flaeche

```python
@property
def flaeche(self) -> float
```

#### Rundschnitt.polygon

```python
@property
def polygon(self) -> List[Punkt]
```

### stuetzenflaeche

```python
def stuetzenflaeche(g: Geometrie) -> Stuetzenflaeche
```

Die Stütze um die Achse: ein Rechteck mit Radius null, rund ein Punkt mit dem halben Durchmesser.

### raender

```python
def raender(g: Geometrie) -> Tuple[Halbebene, ...]
```

Die vier Ränder der Sohle: was jenseits liegt, zählt nicht.

### rundschnitt

```python
def rundschnitt(g: Geometrie, abstand: float, d_v: float) -> Rundschnitt
```

Der geschlossene Schnitt im Abstand `abstand` um die Stütze: was über
die Sohle hinausreicht, zählt nicht. Ein Schnitt, der zum Rand läuft
(Figur 22d), gilt hier nicht: unter einem Fundament ist der Rand frei und
die Pressung drückt von unten (nach Vorgabe, nicht nachgeschlagen).

### rundschnitte

```python
def rundschnitte(g: Geometrie, d_mittel) -> List[Rundschnitt]
```

Die Nachweisschnitte um die Stütze: d_v/2 von ihrem Rand, beim Anzug
dazu weitere bis kurz vor den Rand der Sohle, je mit dem d_v der
kleinsten Höhe auf ihnen (Figur 24b). `d_mittel` gibt d_v zu einer
Höhe. Die Zeichnung legt sie ebenso.

### abstaende_im_anzug

```python
def abstaende_im_anzug(g: Geometrie, erster: float) -> List[float]
```

Beim Anzug die Abstände der Schnitte vom Rand der Stütze: der erste,
dann bis kurz vor den Rand der Sohle.

### kleinste_hoehe

```python
def kleinste_hoehe(g: Geometrie, abstand: float) -> float
```

Die kleinste Höhe auf dem Schnitt `abstand` vom Rand der Stütze: wo der Anzug steiler fällt.

### schnitt_der_platte_am_streifen

```python
def schnitt_der_platte_am_streifen(g: Geometrie, d_vP: float) -> float
```

Am Streifen in einer Bodenplatte: der Schnitt der Querkraft in der
Platte, 0.5·d_v vor der einspringenden Ecke, als Abstand von der Achse.

### schnitt_in_der_platte

```python
def schnitt_in_der_platte(g: Geometrie, d_vP: float) -> Optional[Kandidat]
```

Der Schnitt in der Bodenplatte (Figur 24c): 0.5·d_v der Platte innerhalb
des Umrisses der Vertiefung an der Unterkante der Platte, wo die Platte
einspringt – `None`, wo neben der Stütze kein 0.5·d_v Platz bleibt.


## Konstanten

- `AUF_DER_SCHRAEGE = 8` – So viele Schnitte legt die Rechnung auf die Schräge eines Anzugs.

## Braucht

- [[opencivil.core.ebene]]
- [[opencivil.core.einheiten]]
- [[opencivil.durchstanzen.schnitt]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.pressung]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.werkstoffgesetz]]

## Gebraucht von

- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.stuetzmauer.schnitte]]
- [[opencivil.web.fundamentdaten]]
