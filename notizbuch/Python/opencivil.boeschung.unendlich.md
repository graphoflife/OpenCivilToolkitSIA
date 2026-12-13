---
erzeugt: e4ce28a6626b
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/unendlich.py
> die unendlich lange Böschung.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/unendlich.py)

## VERANTWORTUNG

Ein Hang, der sich nach beiden Seiten ohne Ende gleich fortsetzt
([[opencivil.boeschung.unendlich#Hang|Hang]]): um α geneigt, mit einer Gleitfläche parallel zum Gelände,
t lotrecht darunter, in einem Boden, ohne Wasser oder mit Wasser, das
parallel zum Hang strömt, sein Spiegel t_w lotrecht unter dem Gelände. Wie
sicher er ist ([[opencivil.boeschung.unendlich#sicherheit|sicherheit]]), in jedem Lastfall und mit
charakteristischen Werten ([[opencivil.boeschung.unendlich#rechnen|rechnen]]), und was der Nachweis dazu
aufschreibt: was für ihn gilt ([[opencivil.boeschung.unendlich#ansatz|ansatz]]) und seine Lamelle je
Lastfall ([[opencivil.boeschung.unendlich#lamelle|lamelle]], [[opencivil.boeschung.unendlich#lastfalltabelle|lastfalltabelle]]). Was ihm fehlt, prüft
[[opencivil.boeschung.pruefen#hang_pruefen|hang_pruefen]], seine Angaben schreibt
[[opencivil.boeschung.herleitung|herleitung]], das Urteil spricht der Nachweis des
Geländebruchs ([[opencivil.boeschung.nachweis|nachweis]]) wie für einen
Gleitkörper der gezeichneten Böschung.


## DIE RECHNUNG (Buch, Kap. 9.1.8 und 9.1.9)

Weil sich der Hang ohne Ende gleich fortsetzt, heben sich die Kräfte
zwischen den Lamellen auf: es genügt eine Lamelle, Δx = 1 m breit, und jedes
Verfahren gäbe dasselbe. Sie wiegt G = (z_1 · γ + z_2 · γ_g) · Δx, z_1 über
dem Grundwasserspiegel, z_2 darunter, zusammen t. Das Wasser strömt parallel
zum Hang und drückt auf ihre Sohle, Δl = Δx / cos α lang, mit
U = z_2 · γ_w · Δx · cos α. Längs der Gleitfläche treibt T = G · sin α, quer
drückt N = G · cos α − U, und sie hält R = c · Δl + N · tan φ: F = R / T.
Undrainiert gelten totale Spannungen: R = s_u · Δl, und das Wasser drückt
nicht. Die Festigkeit zählt wie in der gezeichneten Böschung
([[opencivil.boeschung.verfahren#festigkeit|festigkeit]]).


## IM ERDBEBEN

Die Lamelle trägt dazu waagrecht A = k_h · G, hangabwärts
([[opencivil.boeschung.erdbeben|erdbeben]]): T = G · sin α + A · cos α und
N = G · cos α − A · sin α − U. So rechnet auch eine Lamelle nach Fellenius
([[opencivil.boeschung.verfahren|verfahren]]); weil sich die Kräfte zwischen den
Lamellen aufheben, gilt es hier genau.


## WO DIE FORMEL AN GRENZEN STÖSST

nach Vorgabe, nicht nachgeschlagen
Hebt das Erdbeben an einem steilen Hang die Lamelle stärker, als sie auf die
Gleitfläche drückt, zählt keine Reibung: N ist nie kleiner als null, wie in
der gezeichneten Böschung.


## WAS ER NICHT HAT

nach Vorgabe, nicht nachgeschlagen
Lasten, Wände und Anker: eines davon an einer Stelle störte die Gleichheit,
auf der die Rechnung ruht – wo es sie gibt, zeichnet man die Böschung.
Wasser strömt nur parallel zum Hang, wie im Buch; ein anderes Strömungsbild
rechnet die gezeichnete Böschung mit ihrem Grundwasserspiegel.


## EINHEITEN

α in Grad, Tiefen in m, Kräfte in kN je m Böschung auf Δx = 1 m, Drücke in kPa.

## Inhalt

### Hangwasser

```python
class Hangwasser(Wahl)
```

Ob im Hang Wasser strömt – und wenn, parallel zu ihm.

- `OHNE = 'ohne'`
- `HANGPARALLEL = 'hangparallel'`

#### Hangwasser.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Hangwasser.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Hang

```python
@dataclass(frozen=True)
class Hang
```

Eine unendlich lange Böschung – siehe Dateikopf.

- `alpha: float` – Wie steil Gelände und Gleitfläche sind, in Grad.
- `t: float` – Wie tief die Gleitfläche lotrecht unter dem Gelände liegt, in m.
- `boden: Boden`
- `t_w: Optional[float] = None` – Wie tief der Grundwasserspiegel lotrecht unter dem Gelände liegt, in m – None ohne Wasser.

#### Hang.z_2

```python
@property
def z_2(self) -> float
```

Wie weit die Lamelle unter den Grundwasserspiegel reicht, in m – null ohne Wasser oder unter ihr.

#### Hang.z_1

```python
@property
def z_1(self) -> float
```

Wie weit sie darüber reicht, in m.

### Hangsicherheit

```python
@dataclass(frozen=True)
class Hangsicherheit
```

Wie sicher der Hang in einem Lastfall ist – die Kräfte an seiner Lamelle in kN/m, auf Δx = 1 m.

- `faktoren: Teilfaktoren` – Womit gerechnet ist: die Festigkeit und, im Erdbeben, k_h.
- `G: float`
- `U: float` – Was das Wasser auf die Sohle drückt – undrainiert null: totale Spannungen.
- `A: float` – Die Ersatzkraft des Erdbebens, waagrecht hangabwärts – null ausser im Erdbeben.
- `T: float` – Was die Lamelle längs der Gleitfläche treibt.
- `N: float` – Wie stark sie wirksam auf die Gleitfläche drückt – nie unter null.
- `c: float` – Die Kohäsion an ihrer Sohle, in kPa – undrainiert s_u.
- `tan_phi: float`
- `R: float` – Was sie längs der Gleitfläche hält.
- `ohne_reibung: bool = False` – Ob N rechnerisch unter null fiele: es zählt keine Reibung.

#### Hangsicherheit.F

```python
@property
def F(self) -> float
```

Durch wie viel sich die Festigkeit noch teilen liesse, bis der Hang rutscht.

### sicherheit

```python
def sicherheit(h: Hang, f: Teilfaktoren, gamma_w: float) -> Hangsicherheit
```

Wie sicher der Hang `h` im Lastfall `f` ist, mit dem Wasser `gamma_w` in kN/m³ – siehe Dateikopf.

### Hangergebnis

```python
@dataclass
class Hangergebnis
```

Wie sicher der Hang ist: je Lastfall, im ungünstigsten und dort mit charakteristischen Werten.

- `hang: Hang`
- `lastfaelle: Tuple[Hangsicherheit, ...]` – Mit den Bemessungswerten der Festigkeit, ohne und, wo verlangt, im Erdbeben.
- `bemessung: Hangsicherheit` – Im ungünstigsten Lastfall: F(X_d).
- `charakteristisch: Hangsicherheit` – Im selben Lastfall mit den charakteristischen Werten – zur Auskunft.

#### Hangergebnis.name

```python
@property
def name(self) -> str
```

#### Hangergebnis.zaehlt

```python
@property
def zaehlt(self) -> bool
```

Ob er ein Urteil gibt – immer: ein Hang hat stets eine Gleitfläche.

#### Hangergebnis.lastfall

```python
def lastfall(self, s: Hangsicherheit) -> str
```

Der Lastfall von `s` in Worten – leer, wo es nur einen gibt
([[opencivil.boeschung.rechner#lastfallname|lastfallname]]).

### Hangbefund

```python
@dataclass
class Hangbefund
```

Was die Rechnung der unendlich langen Böschung fand – gelesen wie
[[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund]] die der gezeichneten.

- `hang: Hang`
- `meldungen: List[Meldung]` – Was am Hang falsch ist oder fehlt – rot hält die Rechnung an, grau sagt nur etwas.
- `faktoren: Teilfaktoren` – Die Partialfaktoren des Bodens, mit denen der Nachweis rechnet.
- `ersatzkraft: Optional[Ersatzkraft]` – Die Ersatzkraft des Erdbebens – None ohne Erdbeben.
- `gamma_R: float`
- `gamma_w: float` – Die Raumlast des Wassers in kN/m³ – null ohne Wasser.
- `ergebnis: Optional[Hangergebnis] = None` – None, solange der Hang nicht rechnet.

#### Hangbefund.bereit

```python
@property
def bereit(self) -> bool
```

Ob der Hang rechnet: keine Meldung hält ihn auf.

#### Hangbefund.fall

```python
def fall(self, name: str) -> Hangergebnis
```

Das Ergebnis des Falls `name` – der Hang hat nur einen, [[opencivil.boeschung.unendlich#Konstanten|NAME]].

### rechnen

```python
def rechnen(h: Hang, meldungen: List[Meldung], faktoren: Teilfaktoren, ersatzkraft: Optional[Ersatzkraft], gamma_R: float, gamma_w: float) -> Hangbefund
```

Der Hang `h` mit seinen `meldungen`, gerechnet in jedem Lastfall –
ohne und, mit `ersatzkraft`, im Erdbeben –, wo keine ihn aufhält.

### ansatz

```python
def ansatz(p: Protokoll, beben: bool) -> None
```

Die Formeln des Hangs, einmal vor seinem Fall: die Lamelle und F – `beben`: mit Erdbeben.

### lamelle

```python
def lamelle(h: Hang) -> str
```

Die Lamelle in Worten: wie breit, wie lang ihre Sohle, wie weit über und unter dem Grundwasserspiegel.

### lastfalltabelle

```python
def lastfalltabelle(erg: Hangergebnis) -> tuple
```

Kopf und Zeilen der Lamelle je Lastfall: was sie wiegt und trägt, was
sie treibt und hält, F – den Lastfall nur, wo es mehrere gibt, U nur
mit Wasser über der Gleitfläche, A nur im Erdbeben.

### auskunft

```python
def auskunft(erg: Hangergebnis) -> str
```

Was F mit charakteristischen Werten ist, im selben Lastfall – zur Auskunft.


## Konstanten

- `KAP_HANG = 'Buch, Kap. 9.1.8'` – Wo die Rechnung steht: die unendlich lange Böschung, mit Kohäsion und undrainiert die allgemeine Gleitebene.
- `KAP_HANG_ALLGEMEIN = 'Buch, Kap. 9.1.8 und 9.1.9'`
- `DELTA_X = 1.0` – Wie breit die Lamelle ist, in m – siehe Dateikopf.
- `NAME = T('Hang')` – Wie der Fall des Nachweises heisst: der Hang hat nur diesen einen.
- `ANNAHME_BEBEN = 'Im Erdbeben trägt die Lamelle waagrecht die Ersatzkraft A = k_h · G_…` – Worauf die Ersatzkraft im Hang wirkt – statt der Annahme der gezeichneten Böschung.
- `ANNAHME = 'Eine unendlich lange Böschung: ein Hang, der sich nach beiden Seiten…` – Was das Werkzeug annimmt, in eigenen Worten.
- `ERKLAERUNG = 'Der Boden über der Gleitfläche gleitet parallel zum Hang. Weil sich …` – Wie sich der Hang bewegt und wann er hält, in eigenen Worten.
- `OHNE_REIBUNG = 'Das Erdbeben hebt die Lamelle stärker, als sie auf die Gleitfläche d…` – Was gilt, wo die Lamelle rechnerisch nicht auf die Gleitfläche drückt – nach Vorgabe, nicht nachgeschlagen.

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.web.boeschungsdaten]]

## Formeln aus diesem Modul

- [[Lamelle einer unendlich langen Böschung]] · `ansatz`
- [[Sicherheit einer unendlich langen Böschung]] · `ansatz`
