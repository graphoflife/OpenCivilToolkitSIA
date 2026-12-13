---
erzeugt: a0922ce00b07
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/gebrauch.py
> der Gebrauch einer Wand: Rissbreite und Verformungen.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/gebrauch.py)

## VERANTWORTUNG

Je Pfeiler und Kombination des Gebrauchs die rechnerische Rissbreite
([[opencivil.mauerwerk.gebrauch#Rissbreite|Rissbreite]]); wo eine Last die Wand waagrecht schiebt, auch die
Stockwerksverschiebung ([[opencivil.mauerwerk.gebrauch#Stockwerksverschiebung|Stockwerksverschiebung]]) und die
Randzugdehnung ([[opencivil.mauerwerk.gebrauch#Randdehnung|Randdehnung]]) – nach SIA 266:2015, 4.4, gegen die
Richtwerte der Tabelle 8 in der Spalte, die die Wand wählt
([[opencivil.mauerwerk.modell#Anforderung|Anforderung]]). Alle drei sind
Verformungen unter quasi-ständigen Lasten: gerechnet mit E_xk und G_k, für
die Dauer mal (1 + φ) (4.2.2.1).


## DIE RISSBREITE

(4.4.1.3, Gl. (21))
r = (1 + φ) · k_r · N_x · h_0 / (E_xk · l_w · t_w). Steht die Normalkraft
ausserhalb des Kerns, \|e_z\| > t_w/6, ist der Querschnitt nur auf der Länge
3 · (t_w/2 − \|e_z\|) gedrückt, linear elastisch, und der gezogene Rand dehnt
sich um χ · t_w · (3 u − 0.5), u = \|e_z\|/t_w. Mit der Krümmung χ der
Figur 3 ([[opencivil.mauerwerk.knicken#g|g]]) ist

```
k_r = 12 · 4.1/π² · tan(2.4 u) · [1 + tan²(2.4 u)] · (3 u − 0.5)
```

([[opencivil.mauerwerk.gebrauch#k_r|k_r]]), null bis u = 1/6. e_z ist die grösste Ausmitte der verformten
Wand nach Theorie 2. Ordnung ([[opencivil.mauerwerk.knicken#gebrauch|gebrauch]]),
mit der Querlast der Kombination (4.4.4). So trifft die Rechnung die oberen
Kurven der Figur 12 (tests/test_mauerwerk_gebrauch.py). Nach Vorgabe, nicht
nachgeschlagen: die Normalkraft in halber Höhe gilt über die ganze Höhe, wie
beim lotrechten Gewölbe; ohne die Drehung, die eine Decke der Wand aufzwingt
(4.4.1.2, die unteren Bilder der Figur 12); über 0.375 · t_w, wo Figur 3
endet, lässt sich der Nachweis nicht führen.


## DIE VERFORMUNG IN DER WANDEBENE

(4.4.2.2, Gl. (22) und (23), Figur 13)
Je Pfeiler aus der Scheibe ([[opencivil.mauerwerk.scheibe|scheibe]]) V, N und
die Momente am Fuss, M_z, und am Kopf, M_z1 = M_z − V · h. In beiden
Gleichungen gelten die Breite des Pfeilers als l_w und seine Höhe bis zum
starren Teil über den Öffnungen als h – nach Vorgabe, nicht nachgeschlagen,
wie in der Scheibe. Die Grenze der Verschiebung misst sich an der Höhe der
Wand h_w: über dem Pfeiler ist sie starr.

Gl. (23) gibt die Randzugdehnung am Fuss, mit M_z1 + V · h. Das Werkzeug
prüft sie auch am Kopf, mit M_z1 und der Normalkraft dort, der das Gewicht
des Pfeilers fehlt, und das strengere Ende urteilt (Benutzer, 2026-12-03)
– nach Vorgabe, nicht nachgeschlagen, wie bei Schub und Gleiten
([[opencivil.mauerwerk.nachweise#enden|enden]]).


## EINHEITEN

SI-Basis.

## Inhalt

### k_r

```python
def k_r(u: float) -> float
```

Der Beiwert der Rissbreite zur Ausmitte von `u` Dicken – siehe Dateikopf.

### _Gebrauchsnachweis

```python
class _Gebrauchsnachweis(Wandnachweis)
```

Was die drei teilen: die Werte des Gebrauchs, je Stelle mit Zeichen.

#### _Gebrauchsnachweis.werte

```python
@staticmethod
def werte(zw: Zwischenwerte, befund: 'Wandbefund', pf: Pfeiler) -> List[Wert]
```

l_w, t_w, E_xk, G_k und φ – die Moduln der Wand, im Verband mit dem Faktor.

#### _Gebrauchsnachweis.grenze

```python
@staticmethod
def grenze(p: Protokoll, befund: 'Wandbefund', grenze: Wert, was: str) -> Wert
```

Der Richtwert der Tabelle 8 in die Herleitung – `was` sagt, wie er heisst.

### Rissbreite

```python
class Rissbreite(_Gebrauchsnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Rissbreite')`
- `ART = 'r'`
- `FELD = 'rissbreite'`

#### Rissbreite.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Rissbreite.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```

#### Rissbreite._verformt

```python
@staticmethod
def _verformt(p: Protokoll, befund: 'Wandbefund', a: Abtrag, pf: Pfeiler, N_x: float, n_E: float, e_u: Optional[float], e_o: Optional[float]) -> Optional[knicken.Zustand]
```

Die verformte Wand, mit der Querlast der Kombination – im Erdbeben in
der Richtung, in der sie stärker ausweicht. `None` ohne Gleichgewicht.

### Stockwerksverschiebung

```python
class Stockwerksverschiebung(_Gebrauchsnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Stockwerksverschiebung')`
- `ART = 'v'`
- `FELD = 'verschiebung'`

#### Stockwerksverschiebung.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Stockwerksverschiebung.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```

### Randdehnung

```python
class Randdehnung(_Gebrauchsnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Randdehnung')`
- `ART = 'eps'`
- `FELD = 'randdehnung'`

#### Randdehnung.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Randdehnung.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```

#### Randdehnung._dehnung

```python
@staticmethod
def _dehnung(p: Protokoll, ende: Ende, zw: Zwischenwerte, werte: List[Wert]) -> Wert
```

ε_x,max nach Gl. (23) an einem Ende, mit dem Betrag seines Moments.

### _scheibe

```python
def _scheibe(p: Protokoll, zw: Zwischenwerte, a: Abtrag, pf: Pfeiler, hoehe: float) -> List[Wert]
```

V und das Moment am Kopf des Pfeilers aus der Scheibe, dazu seine Höhe – in die Herleitung.


## Konstanten

- `REFERENZ_TABELLE_8 = 'SIA 266:2015, 4.2.2.2, Tabelle 8'` – Wo die Regeln stehen.
- `REFERENZ_DAUER = 'SIA 266:2015, 4.2.2.1'`
- `REFERENZ_GL_21 = 'SIA 266:2015, 4.4.1.5, Gl. (21)'`
- `REFERENZ_K_R = 'SIA 266:2015, 4.4.1.3, Figur 3 und 12'`
- `REFERENZ_GL_22 = 'SIA 266:2015, 4.4.2.2, Gl. (22), Figur 13'`
- `REFERENZ_GL_23 = 'SIA 266:2015, 4.4.2.2, Gl. (23), Figur 13'`
- `KERN = 1.0 / 6.0` – Bis zu dieser Ausmitte in Dicken bleibt der Querschnitt ganz gedrückt.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.mauerwerk.knicken]]
- [[opencivil.mauerwerk.lasten]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.werk]]

## Gebraucht von

- [[opencivil.projekt.aufbau.mauerwerk]]

## Formeln aus diesem Modul

- [[Beiwert der Rissbreite einer Wand aus Mauerwerk]] · `Rissbreite.stelle`
- [[Bezugswert der Knicklänge einer Wand]] · `Rissbreite.stelle`
- [[Randzugdehnung einer Wand aus Mauerwerk]] · `Randdehnung._dehnung`
- [[Rechnerische Rissbreite einer Wand aus Mauerwerk]] · `Rissbreite.stelle`
- [[Stockwerksverschiebung einer Wand aus Mauerwerk]] · `Stockwerksverschiebung.stelle`
