---
erzeugt: 513a276d90f5
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/kopfbolzen.py
> Kopfbolzen im Beton, auf Zug und auf Schub.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/kopfbolzen.py)

## VERANTWORTUNG

Ein Kopfbolzen ([[opencivil.verbindungen.mittel.kopfbolzen#Bolzen|Bolzen]]), zwei Reihen von ihnen ([[opencivil.verbindungen.mittel.kopfbolzen#Bolzenbild|Bolzenbild]]),
wo der Beton aufhört ([[opencivil.verbindungen.mittel.kopfbolzen#Betonrand|Betonrand]]), und was sie tragen, je mit ihrer
Herleitung: der Stahl, der Kopf, der Kegel, den sie aus dem Beton reissen, und die
Kante, zu der V sie drückt.


## WOHER DIE REGELN KOMMEN

Der Schub eines Bolzens steht in SIA 264:2014, 6.1.2.1, auf die SIA 263, 6.8.1.4,
verweist. Was der Beton auf Zug und an der Kante hält, regelt keine der Normen des
SIA; es steht in SN EN 1992-4. Diese Norm liegt nicht vor: die Formeln und Zahlen
stammen aus zweiter Hand (Notizbuch, «Unterlagen Verbindungen», «Aus dem Netz»)
und heissen im Werkzeug auch so.


## VEREINFACHT, AUF DER SICHEREN SEITE (nach Vorgabe)

- h_ef zählt ab der Unterseite der Platte, nicht ab der Oberfläche des Betons;
- der seitliche Rand gilt auf beiden Seiten;
- an der Kante trägt nur die nächste Reihe, und sie die ganze Kraft;
- wo mehr als zwei Ränder nahe sind, bleibt h_ef, wie es ist;
- der Druck unter der Platte hilft dem Kegel nicht, und Bügel auch nicht.


## EINHEITEN

SI-Basis; die Formeln selbst gelten in N und mm.

## Inhalt

### Betonzustand

```python
class Betonzustand(Wahl)
```

Ob der Beton um die Bolzen Risse haben kann.

- `GERISSEN = ('gerissen', beschriftung(T('Gerissen')), T('Im Zweifel: der Beton ka…`
- `UNGERISSEN = ('ungerissen', beschriftung(T('Ungerissen')), T('Nur, wo der Beton in…`

#### Betonzustand.beiwerte

```python
@property
def beiwerte(self) -> Tuple[float, float, float]
```

k_1 des Kegels, k_2 des Kopfs und k_9 der Kante.

### Bolzen

```python
@dataclass(frozen=True)
class Bolzen
```

Ein Kopfbolzen; Masse in m, Festigkeiten in N/m².

- `d: float`
- `h: float`
- `d_K: float`
- `k: float`
- `f_u: float`
- `f_y: float`

#### Bolzen.h_ef

```python
@property
def h_ef(self) -> float
```

Bis unter den Kopf.

#### Bolzen.c_cr

```python
@property
def c_cr(self) -> float
```

So weit neben ihm bricht der Beton aus: ein Rand, der weiter weg ist, schadet nicht.

#### Bolzen.A_s

```python
@property
def A_s(self) -> float
```

#### Bolzen.A_h

```python
@property
def A_h(self) -> float
```

Womit der Kopf auf den Beton drückt.

#### Bolzen.gamma_Ms

```python
@property
def gamma_Ms(self) -> float
```

### Bolzenbild

```python
@dataclass(frozen=True)
class Bolzenbild
```

Zwei Reihen zu `n` Bolzen, `g` nebeneinander, `p` übereinander.

- `bolzen: Bolzen`
- `n: int`
- `g: float`
- `p: float`

#### Bolzenbild.anzahl

```python
@property
def anzahl(self) -> int
```

### Betonrand

```python
@dataclass(frozen=True)
class Betonrand
```

Wie weit es von den äussersten Bolzen zum Rand ist, und wie dick der Beton ist.

- `oben: float`
- `unten: float`
- `seite: float`
- `dicke: float`

#### Betonrand.kleinster

```python
@property
def kleinster(self) -> float
```

### Kegel

```python
class Kegel(NamedTuple)
```

Ein Ausbruch aus dem Beton: seine Fläche und was er trägt, charakteristisch.

- `hoehe: float`
- `breite: float`
- `N_0: float`
- `A_0: float`
- `rand: float` – Zum nächsten Rand.
- `e_N: float` – Wie weit der Zug neben der Mitte der Bolzen sitzt.
- `psi_s: float`
- `psi_re: float`
- `psi_ec: float`

#### Kegel.N_Rk

```python
@property
def N_Rk(self) -> float
```

### kegel

```python
def kegel(b: Bolzenbild, r: Betonrand, zustand: Betonzustand, f_ck: float, *, reihen: int, nach_unten: bool=True, e_N: float=0.0) -> Kegel
```

Der Kegel einer Reihe oder beider; `nach_unten` sagt, dass die obere zieht.

### Kante

```python
class Kante(NamedTuple)
```

Ein Ausbruch der Kante, zu der oder längs der V wirkt.

- `c_1: float`
- `c_2: float` – Zum näheren Rand quer dazu.
- `dicke: float`
- `breite: float`
- `hoehe: float`
- `alpha: float`
- `beta: float`
- `l_f: float`
- `V_0: float`
- `psi_s: float`
- `psi_h: float`
- `psi_V: float`

#### Kante.A_0

```python
@property
def A_0(self) -> float
```

#### Kante.V_Rk

```python
@property
def V_Rk(self) -> float
```

### kante

```python
def kante(b: Bolzenbild, r: Betonrand, zustand: Betonzustand, f_ck: float, *, nach_unten: bool, laengs: bool=False) -> Optional[Kante]
```

Die Kante, zu der V hin drückt, oder, `laengs`, die seitliche – `None`, wo sie weit weg ist.

### stahl_schreiben

```python
def stahl_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzen) -> Tuple[Wert, Wert]
```

Was der Schaft eines Bolzens trägt: auf Zug und auf Schub.

### stauchung_schreiben

```python
def stauchung_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzen) -> Wert
```

Was der Beton vor einem Bolzen auf Schub trägt.

### kopf_schreiben

```python
def kopf_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzen, zustand: Betonzustand) -> Wert
```

Bei welchem Zug der Kopf den Beton über sich zerdrückt.

### kegel_schreiben

```python
def kegel_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Bolzenbild, k: Kegel, zustand: Betonzustand, *, rueckwaerts: bool=False) -> Wert
```

Was der Kegel der Bolzen trägt, als Bemessungswert – auf Zug oder nach hinten, von V.

### rueckwaerts_beiwert

```python
def rueckwaerts_beiwert(b: Bolzenbild) -> float
```

k_8: tiefe Bolzen brechen den Beton nach hinten erst bei der doppelten Kraft aus.

### kante_schreiben

```python
def kante_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Kante, zustand: Betonzustand) -> Wert
```

Was eine Kante des Betons trägt, als Bemessungswert.


## Konstanten

- `REFERENZ_STAHL = 'SN EN 1992-4, 7.2.1.3, aus zweiter Hand'` – Woher eine Regel des Betons kommt: die Ziffer, wie die gelesene Quelle sie nennt.
- `REFERENZ_KEGEL = 'SN EN 1992-4, 7.2.1.4, aus zweiter Hand'`
- `REFERENZ_KOPF = 'SN EN 1992-4, 7.2.1.5, aus zweiter Hand'`
- `REFERENZ_SEITLICH = 'SN EN 1992-4, 7.2.1.8, aus zweiter Hand'`
- `REFERENZ_RUECKWAERTS = 'SN EN 1992-4, 7.2.2.4, aus zweiter Hand'`
- `REFERENZ_KANTE = 'SN EN 1992-4, 7.2.2.5, aus zweiter Hand'`
- `REFERENZ_BEIDES = 'SN EN 1992-4, 7.2.3, aus zweiter Hand'`
- `TIEF_AB = 0.06` – Ab dieser Tiefe reisst der Kegel nach hinten erst bei der doppelten Kraft aus, m.
- `LAENGS_DER_KANTE = 2.0` – Wo V längs einer Kante wirkt statt zu ihr hin.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.verbund.duebel]]

## Gebraucht von

- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.verbindungen.ankerplatte]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Beiwert ψ_ec des Betonausbruchs]] · `kegel_schreiben`
- [[Beiwert ψ_h des Kantenbruchs]] · `kante_schreiben`
- [[Beiwert ψ_re des Betonausbruchs]] · `kegel_schreiben`
- [[Beiwert ψ_s des Betonausbruchs]] · `kegel_schreiben`
- [[Beiwert ψ_s des Kantenbruchs]] · `kante_schreiben`
- [[Betonausbruch eines Kopfbolzens]] · `kegel_schreiben`
- [[Betonausbruch mehrerer Kopfbolzen]] · `kegel_schreiben`
- [[Druckfläche unter dem Kopf eines Bolzens]] · `kopf_schreiben`
- [[Fläche der Kegel mehrerer Kopfbolzen]] · `kegel_schreiben`
- [[Fläche des Kantenbruchs mehrerer Kopfbolzen]] · `kante_schreiben`
- [[Fläche des Kegels eines Kopfbolzens]] · `kegel_schreiben`
- [[Herausziehen eines Kopfbolzens]] · `kopf_schreiben`
- [[Hochzahl α des Kantenbruchs]] · `kante_schreiben`
- [[Hochzahl β des Kantenbruchs]] · `kante_schreiben`
- [[Kantenbruch vor einem Kopfbolzen]] · `kante_schreiben`
- [[Kantenbruch vor mehreren Kopfbolzen]] · `kante_schreiben`
- [[Querschnitt eines Kopfbolzens]] · `stahl_schreiben`
- [[Rückwärtiger Betonausbruch von Kopfbolzen]] · `kegel_schreiben`
- [[Schubwiderstand eines Kopfbolzens, Beton]] · `stauchung_schreiben`
- [[Schubwiderstand eines Kopfbolzens, Schaft]] · `stahl_schreiben`
- [[Widerstandsbeiwert eines Kopfbolzens auf Zug]] · `stahl_schreiben`
- [[Wirksame Tiefe eines Kopfbolzens]] · `kegel_schreiben`
- [[Zugwiderstand eines Kopfbolzens]] · `stahl_schreiben`
