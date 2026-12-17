---
erzeugt: 682bda385f96
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/brand.py
> der Feuerwiderstand einer Wand nach Tabelle 10.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/brand.py)

## VERANTWORTUNG

Ob die Wand dick genug ist für den Feuerwiderstand, den sie braucht
([[opencivil.mauerwerk.brand#Feuerwiderstandsnachweis|Feuerwiderstandsnachweis]]), nach SIA 266:2015, 4.6, mit den Werten
der Tabelle 10 ([[opencivil.mauerwerk.brand#Konstanten|TABELLE_10]]); wo er urteilt ([[opencivil.mauerwerk.brand#stellen|stellen]]) und was
dazu zu sagen ist ([[opencivil.mauerwerk.brand#hinweise|hinweise]]).


## WELCHE ZEILE (4.6.1.3)

Trägt die Wand ausser ihrem Eigengewicht Lasten
([[opencivil.mauerwerk.modell#Wand.tragend|tragend]]), ist sie tragend:
schliesst sie einen Raum ab, REI, sonst R. Eine unbelastete Wand, die einen
Raum abschliesst, ist EI; eine, die weder trägt noch abschliesst, nennt die
Tabelle nicht. Ein Pfeiler unter 1 m Breite in einer tragenden Wand gilt
als Pfeiler: Zeile R, auch in einer raumabschliessenden Wand, und dazu
Gl. (25) und (26) (4.6.2.5) mit dem t_F, das nach 4.6.2.2 gilt; ein
verputzter gilt als allseitig verputzt – nach Vorgabe, nicht
nachgeschlagen.


## DIE DICKE (4.6.2.1 bis 4.6.2.4)

t_w ≥ t_F nach Gl. (24). Tabelle 10 gilt nur bis h_w ≤ 28 · t_w, für
unbelastete Wände bis 40 · t_w (4.6.2.3): darüber lässt sich der Nachweis
nicht führen. Der Verputz zählt nur mit vollfugigen Stossfugen (4.6.2.4).
Bei tragenden Wänden gelten die Werte bis zu einem Ausnutzungsgrad
E_d/R_d von 0.6; darüber gilt die kleinere Dicke aus der nächsthöheren
Klasse und aus t_F + 25 mm (4.6.2.2). E_d ist die Normalkraft am Fuss des
Pfeilers in einer Kombination des Gebrauchs – quasi-ständig, dieselben
Lasten wie im Brand nach SIA 260:2013, Gl. (17) –, R_d ihr Widerstand
bei Normaltemperatur nach Gl. (11) oder (17), mit den Ausmitten dieser
Kombination, gerechnet wie im Nachweis der Normalkraft
([[opencivil.mauerwerk.nachweise#Normalkraft|Normalkraft]]) – nach Vorgabe,
nicht nachgeschlagen.


## DIE STELLEN

Eine tragende Wand je Pfeiler und Kombination des Gebrauchs, eine
unbelastete die ganze Wand ([[opencivil.mauerwerk.nachweise#Konstanten|WAND]]).
Zweischalenmauerwerk (4.6.2.6) rechnet das Werkzeug nicht.


## EINHEITEN

SI-Basis; die Tabelle in mm, wie in der Norm.

## Inhalt

### bauteil

```python
def bauteil(wand: Wand) -> Optional[str]
```

«R», «REI» oder «EI» nach 4.6.1.3 – `None`, wo die Wand weder trägt noch abschliesst.

### klasse

```python
def klasse(wand: Wand) -> str
```

«REI 60» – leer ohne Anforderung oder ohne Zeile der Tabelle.

### verputzt

```python
def verputzt(wand: Wand) -> bool
```

Ob der Verputz im Brand zählt: beidseitig und mit vollfugigen Stossfugen (4.6.2.4).

### t_F

```python
def t_F(zeile: str, sorte: str, mit_verputz: bool, minuten: int) -> float
```

Die Mindestdicke der Tabelle 10, in m.

### b_F

```python
def b_F(sorte: str, mit_verputz: bool) -> float
```

Die Bezugsbreite eines Pfeilers in Gl. (26), in m (4.6.2.5).

### ist_pfeiler

```python
def ist_pfeiler(pf: Pfeiler) -> bool
```

Ob ein Pfeiler einer tragenden Wand schmaler ist als 1 m: dann gilt 4.6.2.5.

### stellen

```python
def stellen(wand: Wand, pfeiler: Sequence[Pfeiler]) -> List[Stelle]
```

Wo der Feuerwiderstand urteilt: tragend je Pfeiler und Kombination des
Gebrauchs, unbelastet an der ganzen Wand – ohne Anforderung oder ohne
Zeile der Tabelle nirgends.

### hinweise

```python
def hinweise(wand: Wand) -> List[Meldung]
```

Was die Kachel «Brand» sagt: welche Zeile der Tabelle gilt und warum,
dass der Verputz nicht zählt, dass einer tragenden Wand die Lasten im
Brand fehlen – grau, und dieser letzte unfertig.

### Feuerwiderstandsnachweis

```python
class Feuerwiderstandsnachweis(Wandnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Feuerwiderstand')`
- `ART = 'F'`
- `FELD = 'feuerwiderstand'`

#### Feuerwiderstandsnachweis.ansatz

```python
def ansatz(self, p: Protokoll, befund: 'Wandbefund') -> None
```

#### Feuerwiderstandsnachweis.stelle

```python
def stelle(self, p: Protokoll, befund: 'Wandbefund', s: Stelle) -> Stellenausgang
```

#### Feuerwiderstandsnachweis._ausgenutzt

```python
def _ausgenutzt(self, p: Protokoll, zw: Zwischenwerte, befund: 'Wandbefund', s: Stelle, zeile: str, dicke: Wert) -> Wert
```

Der Ausnutzungsgrad E_d/R_d der Stelle, und ab 0.6 die grössere
Mindestdicke nach 4.6.2.2 – sonst `dicke` selbst.

#### Feuerwiderstandsnachweis.ausnutzung

```python
def ausnutzung(self, p: Protokoll, zw: Zwischenwerte, befund: 'Wandbefund', s: Stelle) -> float
```

E_d/R_d der Stelle, aus der stillen Rechnung der Normalkraft – siehe Dateikopf.

### _pfeiler

```python
def _pfeiler(p: Protokoll, zw: Zwischenwerte, befund: 'Wandbefund', pf: Pfeiler, dicke: Wert, t_w: Wert) -> List[Bedingung]
```

Gl. (25) und (26) für einen Pfeiler unter 1 m Breite (4.6.2.5).

### _bauteilname

```python
def _bauteilname(b: Optional[str]) -> str
```

Wie die Zeile der Tabelle heisst: «tragend, raumabschliessend».

### _verputztext

```python
def _verputztext(w: Wand) -> str
```

«mit Verputz» – oder warum ohne.


## Konstanten

- `REFERENZ_BAUTEILE = 'SIA 266:2015, 4.6.1.3'` – Wo die Regeln stehen.
- `REFERENZ_TABELLE_10 = 'SIA 266:2015, 4.6.2.1, Tabelle 10'`
- `REFERENZ_AUSNUTZUNG = 'SIA 266:2015, 4.6.2.2'`
- `REFERENZ_SCHLANKHEIT = 'SIA 266:2015, 4.6.2.3'`
- `REFERENZ_VERPUTZ = 'SIA 266:2015, 4.6.2.4'`
- `REFERENZ_PFEILER = 'SIA 266:2015, 4.6.2.5'`
- `REFERENZ_LASTEN = 'SIA 260:2013, 4.4.3.5, Gl. (17)'`
- `DAUERN = (30, 60, 90, 120, 180, 240)` – Die Spalten der Tabelle 10: die Dauer in Minuten.
- `TABELLE_10 = {('R', 'MB'): ((115, 125, 175, 250, 300, 350), (115, 115, 125, 150, 2…` – Je Bauteil und Zeile der Sorten die Mindestdicke t_F in mm, je Dauer – ohne und mit Verputz (SIA 266:2015, Tabelle 10).
- `ZEILE = {'MB': 'MB', 'MBL': 'MB', 'MC': 'MC', 'MCL': 'MC', 'MK': 'MK', 'MP': …` – In welcher Zeile der Tabelle 10 eine Sorte steht: die Leichtsteine bei ihren Steinen.
- `ZEILENNAME = {'MB': 'MB, MBL', 'MC': 'MC, MCL', 'MK': 'MK', 'MP': 'MP, MPL'}` – Wie die Zeilen der Sorten in der Tabelle heissen.
- `AUSNUTZUNG = 0.6` – Bis unter diesen Ausnutzungsgrad gelten die Werte tragender Bauteile (4.6.2.2).
- `ZUSCHLAG = 0.025` – Um so viel wächst t_F darüber, in m, wenn die nächste Klasse mehr verlangt (4.6.2.2).
- `PFEILERBREITE = 1.0` – Unter dieser Breite in m gilt ein tragender Pfeiler als Pfeiler (4.6.2.5).
- `BREITE_IN_T_F = 2.5` – Gl. (25): so viele t_F breit ist ein Pfeiler mindestens.
- `SCHLANKHEIT = {True: 28.0, False: 40.0}` – Bis zu so vielen Dicken Höhe gilt Tabelle 10 – tragend oder unbelastet (4.6.2.3).
- `OHNE_LASTEN = T('Noch keine Kombination des Gebrauchs – sie gibt die Lasten im Bran…` – Was eine tragende Wand braucht, solange keine Kombination dem Gebrauch gilt.

## Braucht

- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.mauerwerk.werk]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.web.mauerwerkdaten]]

## Formeln aus diesem Modul

- [[Ausnutzungsgrad einer Wand aus Mauerwerk im Brand]] · `Feuerwiderstandsnachweis.ausnutzung`
- [[Fläche eines Pfeilers aus Mauerwerk]] · `_pfeiler`
- [[Mindestbreite eines Pfeilers aus Mauerwerk im Brand]] · `_pfeiler`
