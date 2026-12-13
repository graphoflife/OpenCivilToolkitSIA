---
erzeugt: 8194937020f7
art: modul
tags: [modul]
---
> [!abstract] opencivil/durchstanzen/herleitung.py
> wie ein Nachweisschnitt in der Herleitung steht.
> Paket [[opencivil.durchstanzen]] · [Quelltext](../../opencivil/durchstanzen/herleitung.py)

## VERANTWORTUNG

Die Schritte, die jeder Schnitt durchläuft – was von ihm nicht zählt, k_e
nach (57), der wirksame Umfang, die Querkraft und der Widerstand (58) –, einmal
geschrieben: für den Schnitt um die Stütze ([[opencivil.durchstanzen.nachweis|.nachweis]]), um die
äussersten Anker und um einen Stahlpilz ([[opencivil.durchstanzen.mit_bewehrung|.mit_bewehrung]]). Läuft ein
Schnitt durch Stellen verschiedener Dicke, stehen (58) und (59) je Stelle
([[opencivil.durchstanzen.herleitung#stellen|stellen]]): am Schnitt durch verschiedene Dicken ([[opencivil.durchstanzen.weg|.weg]]) und im
äusseren Schnitt der Leisten, der durch Plattenbereiche läuft. Die Zahlen
kommen aus der [[opencivil.durchstanzen.pruefung#Schnittpruefung|Schnittpruefung]], sie werden hier nicht
gerechnet. Weil es dieselben Formeln sind, hat jede in der Formelsammlung
eine Seite, gleich an welchem Schnitt sie steht.


## DIE ZEICHEN ([[opencivil.durchstanzen.herleitung#Index|Index]])

Um die Stütze u_0, u_red, u, V_{d,red} und V_{Rd,c}; aussen um die Anker mit
«out», um den Pilz mit «P», der Index zuletzt: u_{red,out}, V_{d,P} ...


## EINHEITEN

SI-Basis.

## Inhalt

### Index

```python
@dataclass(frozen=True)
class Index
```

Wie die Werte eines Schnitts heissen: `zeichen` hängt am Symbol – leer um
die Stütze, «out» aussen um die Anker, «P» um den Pilz –, `vorsilbe` an
den Namen der Zwischenwerte, damit die Leisten um die Stütze, um den Pilz
und an den Stufen der Bereiche nebeneinander stehen können.

- `zeichen: str = ''`
- `vorsilbe: str = ''`

#### Index.name

```python
def name(self, grund: str) -> str
```

Der Name eines Zwischenwerts – ein Zeichen aus zwei Teilen, «W,B2», heisst «W_B2».

#### Index.unten

```python
def unten(self, *teile: str) -> str
```

Der Index eines Symbols, der eigene zuletzt: `unten("red")` – «red» oder «red,out».

#### Index.symbol

```python
def symbol(self, grund: str, *teile: str) -> str
```

`symbol("V", "d")` – «V_{d,out}»; ohne Index «V_d», «u».

### d_im_bereich

```python
def d_im_bereich(p: Protokoll, w: Zwischenwerte, e: Eingaben, h_B: Dict[str, Wert], d: Wert, b: Optional[Plattenbereich], name: str, symbol: str, *, titel: str, referenz: str) -> Wert
```

d im Bereich `b`: d der Platte, um den Unterschied der Dicke verschoben
([[opencivil.durchstanzen.bereiche|.bereiche]]) – `None`: die Platte selbst. `h_B` sind die Dicken
der Bereiche, wie sie in der Herleitung stehen.

### rand

```python
def rand(p: Protokoll, w: Zwischenwerte, a: Auswertung, *, ix: Index, titel: str, referenz: str) -> Wert
```

u_0: der Schnitt, soweit er in der Platte liegt.

### abzuege

```python
def abzuege(p: Protokoll, w: Zwischenwerte, a: Auswertung, u_0: Wert, *, ix: Index, ecken_text: str, ecken_referenz: str, ecken: bool=True) -> Wert
```

Was vom Schnitt nicht zählt – neben den Ecken und hinter Aussparungen
(Figur 23) – und was bleibt, u_red. `ecken` falsch, wo u_0 die Ecken
schon nicht mitzählt (die Formeln um Wandende und Wandecke). Die Zahl ist
die der Auswertung, mit der auch die Prüfung rechnet.

### k_e

```python
def k_e(p: Protokoll, w: Zwischenwerte, s: Schnittlast, *, ix: Index, an_der_stuetze: Optional[Wert]=None) -> Wert
```

k_e an diesem Schnitt, wie die Regel der Stelle ihn gibt
([[opencivil.durchstanzen.pruefung#KeRegel|KeRegel]]). `an_der_stuetze` ist k_e am Schnitt um
die Stütze – fehlt es, ist es dieser. Die Näherung steht nur dort und
gilt an jedem Schnitt; (57) steht an jedem, mit seiner Fläche, b und e_u.

### wirksam

```python
def wirksam(p: Protokoll, w: Zwischenwerte, k_e: Wert, u_red: Wert, *, ix: Index, titel: str) -> Wert
```

Der wirksame Umfang u = k_e · u_red.

### querkraft

```python
def querkraft(p: Protokoll, w: Zwischenwerte, e: Eingaben, s: Schnittlast, *, ix: Index, titel_last: str, titel: str, V_d: Optional[Wert]=None) -> Wert
```

Die Querkraft, die den Schnitt kreuzt: V_d ohne die Flächenlast darin
(4.3.6.2.6), gerechnet aus den Zahlen, die dastehen. `titel_last` sagt,
was die Flächenlast ist; `V_d` die Stützenkraft, wo es nicht die
eingegebene ist – die gesuchte der Kennzahl ([[opencivil.durchstanzen.kennzahl|.kennzahl]]).

### k_r

```python
def k_r(p: Protokoll, w: Zwischenwerte, psi: Wert, d: Wert, k_g: Wert, *, ix: Index, titel: str) -> Wert
```

Der Beiwert k_r (59) an diesem Schnitt, mit dem d seiner Stelle – um die
Stütze und an den Stufen von Plattenbereichen ([[opencivil.durchstanzen.stufen|.stufen]]) je ein
eigenes.

### widerstand

```python
def widerstand(p: Protokoll, w: Zwischenwerte, s: Schnittpruefung, *, ix: Index, k_r: Wert, tau_cd: Wert, d_v: Wert, u: Wert, titel: str, referenz: str, ergebnis: Optional[WertDef]=None) -> Wert
```

V_Rd,c nach (58) an diesem Schnitt – ein Zwischenwert, oder `ergebnis`
belegt, wo V_Rd,c selbst ein Wert des Rechenwerks ist: die Kennzahl
([[opencivil.durchstanzen.kennzahl|.kennzahl]]).

### stellen

```python
def stellen(p: Protokoll, w: Zwischenwerte, e: Eingaben, anteile: Sequence[Anteil], *, ix: Index, d: Wert, h_B: Dict[str, Wert], psi: Wert, k_g: Wert, tau_cd: Wert, k_e: Wert, schnitt: str, titel: str, referenz: str, c_v: Optional[Wert]=None) -> Wert
```

Der Widerstand eines Schnitts durch verschiedene Dicken
([[opencivil.durchstanzen.pruefung#widerstand_der_stellen|.pruefung.widerstand_der_stellen]]): je Stelle (58) mit k_r (59)
und d_v ihres d – d_v = d, im äusseren Schnitt der Leisten d − `c_v`
(Figur 26) –, dann die Summe. `d` ist das d der Platte, `h_B` sind
die Dicken der Bereiche; `schnitt` nennt ihn in den Titeln je Stelle:
«Schnitt», «äusseren Schnitt».

### _anteil

```python
def _anteil(p: Protokoll, w: Zwischenwerte, e: Eingaben, a: Anteil, *, ix: Index, d: Wert, h_B: Dict[str, Wert], psi: Wert, k_g: Wert, tau_cd: Wert, k_e: Wert, schnitt: str, referenz: str, c_v: Optional[Wert]) -> Wert
```

Was der Schnitt an einer Stelle trägt: (58) mit ihrem d und ihrem Teil des Schnitts.


## Konstanten

- `STUETZE = Index()`

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.durchstanzen.bereiche]]
- [[opencivil.durchstanzen.pruefung]]
- [[opencivil.durchstanzen.schnitt]]

## Gebraucht von

- [[opencivil.durchstanzen.kennzahl]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.durchstanzen.weg]]

## Formeln aus diesem Modul

- [[Beiwert der Momentenübertragung]] · `k_e`
- [[Beiwert k_r]] · `k_r`
- [[Bemessungswert der Querkraft im Nachweisschnitt]] · `querkraft`
- [[Durchmesser des flächengleichen Kreises]] · `k_e`
- [[Durchstanzwiderstand ohne Durchstanzbewehrung]] · `widerstand`
- [[Flächenlast innerhalb des Nachweisschnitts]] · `querkraft`
- [[Nachweisschnitt ohne das, was nicht zählt]] · `abzuege`
- [[Wirksamer Umfang des Nachweisschnitts]] · `wirksam`
