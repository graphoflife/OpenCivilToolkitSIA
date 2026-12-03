---
erzeugt: 32086cad0c00
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/schub.py
> die Nachweise des Schubs in der Ebene einer Wand.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/schub.py)

## VERANTWORTUNG

Je Pfeiler und Kombination die beiden Bedingungen des einfachen Nachweises
nach SIA 266:2015, 4.3.2.2: die geneigte Druckstrebe ([[opencivil.mauerwerk.schub#Schub|Schub]],
Gl. (13)) und das Gleiten in der Lagerfuge ([[opencivil.mauerwerk.schub#Gleiten|Gleiten]], Gl. (14)).
Die Querkraft und je Ende des Pfeilers Normalkraft und Moment kommen aus
dem Abtrag der Wand ([[opencivil.mauerwerk.lasten|lasten]],
[[opencivil.mauerwerk.scheibe|scheibe]]); ohne Querkraft gibt es keinen
Nachweis. Wie bei der Normalkraft ist er nicht erfüllt, rot mit dem Grad 0,
wo der Pfeiler nicht gedrückt ist: ohne Druck trägt unbewehrtes Mauerwerk
keinen Schub (4.1.2).


## AN BEIDEN ENDEN

Geprüft wird am Fuss und am Kopf des Pfeilers, je mit ihrer Normalkraft und
ihrem Moment ([[opencivil.mauerwerk.nachweise#enden|enden]]), und das
strengere Ende urteilt (Benutzer, 2026-12-03). Am Fuss ist die Normalkraft
am grössten; am Kopf fehlt ihr das Gewicht des Pfeilers, und im Rahmen mit
dem starren Teil ist das Moment dort oft fast so gross wie am Fuss.


## DIE DRUCKSTREBE

(Gl. (13))
Die Resultierende aus N_xd und V_d geht als Strebe durch den Pfeiler,
geneigt um tan α = V_d / N_xd. Geneigt trägt das Mauerwerk nur f_yd
(Figur 7), an jedem Ende auf der gedrückten Länge
l_2 = l_w − 2 · M_z2d / N_xd: N_xd ≤ f_yd · l_2 · t · cos² α. Steht die
Normalkraft quer zur Wand ausmittig, gilt 4.3.3.1: die Strebe trägt nur auf
der Dicke t_nom = t_w − 2 · e_z, mit e_z der grössten Ausmitte der
verformten Wand unter N_xd auf der Länge l_2 (4.3.1.3,
[[opencivil.mauerwerk.knicken|knicken]]); findet die Wand dort kein
Gleichgewicht, gilt vereinfacht t_nom = 0.25 · t_w. Die Norm verlangt mit
t_nom den Nachweis nach Figur 9 (Gl. (18)); das Werkzeug rechnet ihn mit
dem einfachen der Gl. (13), denn der erweiterte nach 4.3.2.3 legt der
Strebe nur Druck zu (Gl. (15)) – nach Vorgabe, nicht nachgeschlagen, auf
der sicheren Seite.


## DAS GLEITEN

(Gl. (14))
Steiler als arctan μ_d kann die Strebe nicht stehen: V_d / N_xd ≤ μ_d,
nach V_d aufgelöst V_d ≤ V_Rd = μ_d · N_xd.


## EINHEITEN

SI-Basis.

## Inhalt

### Schubnachweis

```python
class Schubnachweis(Wandnachweis)
```

Was beide teilen: die Querkraft – ohne sie kein Nachweis – und die
beiden Enden des Pfeilers, je mit ihrer Normalkraft: ohne Druck ein
Nachweis, der nicht aufgeht.

#### Schubnachweis.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```

#### Schubnachweis.gedrueckt

```python
def gedrueckt(self, p: Protokoll, befund: 'Wandbefund', s: Stelle, pf: Pfeiler, a: Abtrag, zw: Zwischenwerte, V: Wert) -> Stellenausgang
```

Der Nachweis eines Pfeilers mit Querkraft, an dessen Kopf die Lasten drücken.

#### Schubnachweis.beide_enden

```python
def beide_enden(self, p: Protokoll, s: Stelle, pf: Pfeiler, a: Abtrag, zw: Zwischenwerte, pruefen: Callable[[Ende, Zwischenwerte, Wert], Bedingung]) -> Stellenausgang
```

Fuss und Kopf, je unter eigenem Titel: `pruefen` gibt die Bedingung
eines gedrückten Endes, aus seinen Zwischenwerten und seiner
Normalkraft, und die strengere urteilt. Ist ein Ende nicht gedrückt,
ist der Nachweis nicht erfüllt.

### Schub

```python
class Schub(Schubnachweis)
```

Die geneigte Druckstrebe – siehe Dateikopf.

- `LANGNAME = 'Schub'`
- `ART = 'V'`
- `FELD = 'schub'`

#### Schub.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Schub.gedrueckt

```python
def gedrueckt(self, p: Protokoll, befund: 'Wandbefund', s: Stelle, pf: Pfeiler, a: Abtrag, zw: Zwischenwerte, V: Wert) -> Stellenausgang
```

#### Schub._strebe

```python
def _strebe(self, p: Protokoll, befund: 'Wandbefund', pf: Pfeiler, ende: Ende, zw: Zwischenwerte, V: Wert, N: Wert, e_o: Optional[Wert], e_u: Optional[Wert]) -> Bedingung
```

Die Druckstrebe an einem gedrückten Ende.

#### Schub._dicke

```python
@staticmethod
def _dicke(p: Protokoll, zw: Zwischenwerte, befund: 'Wandbefund', ende: Ende, N: Wert, l_2: Wert, e_o: Optional[Wert], e_u: Optional[Wert]) -> Wert
```

t_nom: auf dieser Dicke trägt die Strebe – t_w, wo die Normalkraft mittig steht.

### Gleiten

```python
class Gleiten(Schubnachweis)
```

Das Gleiten in der Lagerfuge – siehe Dateikopf.

- `LANGNAME = 'Gleiten'`
- `ART = 'G'`
- `FELD = 'gleiten'`

#### Gleiten.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Gleiten.gedrueckt

```python
def gedrueckt(self, p: Protokoll, befund: 'Wandbefund', s: Stelle, pf: Pfeiler, a: Abtrag, zw: Zwischenwerte, V: Wert) -> Stellenausgang
```

#### Gleiten._reibung

```python
@staticmethod
def _reibung(p: Protokoll, ende: Ende, zw: Zwischenwerte, V: Wert, N: Wert, mu: Wert) -> Bedingung
```

Das Gleiten an einem gedrückten Ende.


## Konstanten

- `REFERENZ_GL_13 = 'SIA 266:2015, 4.3.2.2, Gl. (13), Figur 7 und 8'` – Wo die Regeln stehen.
- `REFERENZ_GL_14 = 'SIA 266:2015, 4.3.2.2, Gl. (14)'`
- `REFERENZ_T_NOM = 'SIA 266:2015, 4.3.3.1'`
- `T_NOM_MIN = 0.25` – So dünn rechnet eine Wand mit ausmittiger Normalkraft höchstens, in Dicken – 4.3.3.1.
- `ENDEN = 'Geprüft wird am Fuss und am Kopf des Pfeilers, je mit ihrer Normalkr…` – Was beide Nachweise über die Enden des Pfeilers sagen, in eigenen Worten.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.wert]]
- [[opencivil.mauerwerk.knicken]]
- [[opencivil.mauerwerk.lasten]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.werk]]

## Gebraucht von

- [[opencivil.projekt.aufbau.mauerwerk]]

## Formeln aus diesem Modul

- [[Dicke einer Schubwand mit ausmittiger Normalkraft]] · `Schub._dicke`
- [[Neigung der Druckstrebe in einem Pfeiler]] · `Schub._strebe`
- [[Widerstand der Druckstrebe in einem Pfeiler]] · `Schub._strebe`
- [[Widerstand eines Pfeilers gegen Gleiten]] · `Gleiten._reibung`
