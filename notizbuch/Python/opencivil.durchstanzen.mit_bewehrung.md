---
erzeugt: e7a1eacc558a
art: modul
tags: [modul]
---
> [!abstract] opencivil/durchstanzen/mit_bewehrung.py
> der Nachweis mit Durchstanzbewehrung und Stahlpilz.
> Paket [[opencivil.durchstanzen]] · [Quelltext](../../opencivil/durchstanzen/mit_bewehrung.py)

## VERANTWORTUNG

Was der Durchstanznachweis tut, wenn der Beton allein nicht reicht: die
kleinste Bewehrung des gewählten Systems suchen – ancoPLUS, HALFEN HDB
oder Bügel ([[opencivil.durchstanzen.systeme|.systeme]], [[opencivil.durchstanzen.bewehrung#bemessen|.bewehrung.bemessen]]) – und mit ihr die drei
Nachweise nach SIA 262:2025, 4.3.6.5.1, schreiben – den ersten geteilt in
den Beitrag der Bewehrung (66), (68), (69) und das Verformungsvermögen (67),
dazu die erste Betondruckdiagonale (70) und ausserhalb der Bewehrung
(4.3.6.5.10, Figur 26). Gerechnet wird jede Bedingung einmal, in
[[opencivil.durchstanzen.pruefung|.pruefung]]; die Suche fragt die Prüfung, die Herleitung schreibt
dieselben Zahlen.

Die Elemente haben ihren eigenen Stahl, B500B ([[opencivil.durchstanzen.stelle#Durchstanzstelle|.stelle.Durchstanzstelle.anker]]):
in (67) und (69) gilt seine Fliessgrenze, nicht die der Biegebewehrung
(4.3.6.5.4). Liegt ihre Verankerung auf der Druckseite tiefer als d_v/6,
tragen (68) und (70) 30 % weniger (5.5.3.11). k_sys ist der Faktor des
Systems anstelle der 2 in (70) ([[opencivil.durchstanzen.systeme#System.k_sys|.systeme.System.k_sys]]): bei ancoPLUS
aus dem Gutachten, wie 4.3.6.5.9 es zulässt, bei HDB und Bügeln die 2 selbst.


## IM ÄUSSEREN SCHNITT

d_v,out reicht von der Zugbewehrung bis zur Verankerung der Anker auf der
Druckseite: d − c_v (Figur 26). Läuft der Schnitt durch Plattenbereiche,
trägt jedes Stück mit k_r und d_v,out = d − c_v seiner Stelle, auch wo dort
keine Anker stehen ([[opencivil.durchstanzen.pruefung#widerstand_der_stellen|.pruefung.widerstand_der_stellen]]); er liegt aber
0.5·d_v,out um die Anker, mit d_v,out, wo sie stehen, und so zählt auch die
Regel der Geraden (Figur 26) – nach Vorgabe, nicht nachgeschlagen. k_e gilt
je Schnitt (4.3.6.5.10 verweist
auf 4.3.6.2.3): die Näherung der gestützten Fläche oder (57) mit der Fläche
und dem Schwerpunkt des äusseren Schnitts – wie die Regel der Stelle es sagt
([[opencivil.durchstanzen.pruefung#KeRegel|.pruefung.KeRegel]]). Bis 2026-11-14 galt aussen das
k_e von innen – an Rand- und Eckstützen bis 20 % zu günstig. Abgezogen
wird die Flächenlast innerhalb des äusseren Schnitts (4.3.6.2.6).


## DER STAHLPILZ (4.3.6.6)

Bricht an einer Innenstütze die erste Betondruckdiagonale, hilft mehr
Bewehrung nicht. Dann wird der kleinste ZEUS gewählt, der zwischen die
Überdeckungen passt und mit dem die Platte ausserhalb seiner Stege hält:
ohne Leisten, sonst mit Leisten um ihn – dieselben Schritte wie an der
Stütze, mit dem Pilz als gestützter Fläche (4.3.6.6.2). Seine Fläche reicht
bis an die Enden der Stege; die wirksame Höhe reicht von der Zugbewehrung bis
zur Unterkante des Pilzes, d_v = d − 20 mm: 4.3.6.6.2 verweist für d_v auf
4.3.6.2, und Figur 21 misst d_v bis zur Höhe der gestützten Fläche; die 20 mm
sind eine Vorgabe des Herstellers. Den Widerstand des Pilzes selbst
(4.3.6.6.1) bestätigt der Hersteller.


## MIT PLATTENBEREICHEN ([[opencivil.durchstanzen.bereiche|.bereiche]], [[opencivil.durchstanzen.mit_bewehrung#Platz|Platz]])

Die Leisten an der Stütze sind so hoch, wie die Platte dort dick ist, und
bleiben c_nom vor jeder Stufe ([[opencivil.durchstanzen.bewehrung#setzen|.bewehrung.setzen]]). ψ ist in (69)
dasselbe wie für V_Rd,c: die Drehung der Platte um die Stütze. Einen
Stahlpilz sucht das Werkzeug mit Bereichen nicht – beides nach Vorgabe,
nicht nachgeschlagen. Dieselben Schritte gelten an der Stufe eines Bereichs
([[opencivil.durchstanzen.mit_bewehrung#am_ort|am_ort]], [[opencivil.durchstanzen.stufenleisten|.stufenleisten]]), mit eigenen Graden je Ort
([[opencivil.durchstanzen.mit_bewehrung#Ort|Ort.ziele]]).


## EINHEITEN

SI-Basis; Kräfte in N.

## Inhalt

### Grundlage

```python
@dataclass(frozen=True)
class Grundlage
```

Was der Nachweis ohne Bewehrung schon gerechnet hat – als Prüfung des
Schnitts um die Stütze und als die Werte, mit denen seine Herleitung sie
zeigt.

- `innen: Schnittpruefung`
- `d: Wert`
- `d_v: Wert`
- `k_e: Wert`
- `k_r: Wert`
- `k_g: Wert`
- `tau_cd: Wert`
- `u: Wert`
- `psi: Wert`
- `V_d: Wert` – Die Querkraft im Schnitt um die Stütze, die Flächenlast darin abgezogen.
- `V_Rd_c: Wert`
- `masse: Dict[str, float]`
- `umriss: Tuple[Punkt, ...]`

### Platz

```python
@dataclass(frozen=True)
class Platz
```

Wo die Leisten liegen dürfen, wenn es Plattenbereiche gibt: `h` ist die
Dicke, wo sie stehen, `innerhalb` der Bereich, in dem sie stehen, und
`hindernisse` die übrigen – von jeder Stufe bleiben sie c_nom weg.

- `h: Wert`
- `innerhalb: Tuple[Plattenbereich, ...] = ()`
- `hindernisse: Tuple[Plattenbereich, ...] = ()`
- `jenseits: Optional[Plattenbereich] = None` – Was jenseits der Stufe von `innerhalb` liegt – `None`: die Platte. Fürs Bild.
- `dicken: Optional[Dicken] = None` – Wo welche Dicke gilt: der äussere Schnitt zählt je Stelle mit ihrem d.
- `werte: Optional[Bereichswerte] = None` – Wie die Herleitung die Bereiche zeigt – mit `dicken` gesetzt, ohne Bereiche keine.

#### Platz.mit_bereichen

```python
@property
def mit_bereichen(self) -> bool
```

### Ort

```python
@dataclass(frozen=True)
class Ort
```

Wo die Leisten ansetzen: an der Stütze, um den Stahlpilz (4.3.6.6.2) oder
an der Stufe eines Bereichs ([[opencivil.durchstanzen.stufenleisten|.stufenleisten]]) – die gestützte
Fläche, der Schnitt um sie, die Grade ihrer Nachweise und die Werte, mit
denen die Herleitung ihn zeigt.

- `zusatz: str` – Was hinter dem Namen eines Urteils steht: leer an der Stütze, sonst «um den Stahlpilz» oder «an der Stufe von Bereich B1».
- `vorsilbe: str` – Die Vorsilbe der Zwischenwerte, damit die Orte nebeneinander stehen können.
- `umriss: Tuple[Punkt, ...]`
- `r_zu: Callable[[float], Sequence[Stueck]]` – Der geschlossene Schnitt im Abstand r um die gestützte Fläche.
- `pruefung: Schnittpruefung`
- `ausnahme: bool` – Ob der Faktor des Gutachtens erhöht ist – Innenstütze und Wandende.
- `schatten: Tuple[Schatten, ...]` – Die Schatten der Aussparungen am Schnitt um diese Fläche: dort liegt keine Leiste.
- `ziele: Tuple[WertDef, ...]` – Die Grade der vier Nachweise, in der Reihe von [[opencivil.durchstanzen.mit_bewehrung#Konstanten|FAELLE]].
- `zu_69: str = ''` – Was die Herleitung zu ψ und d in (69) sagt – leer: nichts.
- `d_v: Optional[Wert] = None`
- `k_e: Optional[Wert] = None`
- `u: Optional[Wert] = None`
- `V_d: Optional[Wert] = None`
- `V_Rd_c: Optional[Wert] = None` – Wie die Herleitung den Schnitt zeigt – fehlt nur in der stummen Suche nach dem Pilz.

#### Ort.anhang

```python
@property
def anhang(self) -> str
```

Was an den Namen eines Falls kommt: nichts an der Stütze, sonst « um den Stahlpilz».

#### Ort.fall

```python
def fall(self, fall: str) -> str
```

Der Name eines Falls hier: an der Stütze `fall`, sonst «… um den Stahlpilz».

### _Werte

```python
@dataclass(frozen=True)
class _Werte
```

Was jede Rechnung mit Bewehrung braucht, als Zahlen und als Werte der
Herleitung. f_yd und E_s sind die des Stahls der Anker.

- `e: Eingaben`
- `g: Grundlage`
- `f_yd: Wert`
- `E_s: Wert`
- `f_ctm: Wert`
- `c_v: float`
- `h_A: Wert`
- `d_v_out: Wert`
- `platz: Platz`

#### _Werte.anteile

```python
def anteile(self, a: Auswertung) -> Tuple[Anteil, ...]
```

Was vom äusseren Schnitt `a` je Stelle zählt, mit ihrem d – ohne
Plattenbereiche alles mit dem d des Orts.

### nachweisen

```python
def nachweisen(n: 'Durchstanzen', e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Grundlage, platz: Optional[Platz]=None) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung], Optional[Pilzbefund]]
```

Die Durchstanzbewehrung an der Stütze suchen und mit ihr nachweisen –
und wo die erste Druckdiagonale an einer Innenstütze bricht, einen
Stahlpilz. Zurück kommen die Urteile, die Leisten und der Pilz, so weit es
sie gibt. `platz` sagt, wo es Plattenbereiche gibt, wie dick die Platte
an der Stütze ist und wo die Leisten liegen dürfen.

### am_ort

```python
def am_ort(n: 'Durchstanzen', e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Grundlage, platz: Platz, ort: Ort) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung]]
```

Die Bewehrung an einem Ort ausser der Stütze – der Stufe eines Bereichs
([[opencivil.durchstanzen.stufenleisten|.stufenleisten]]) –, mit denselben Schritten wie an der Stütze,
aber ohne Stahlpilz. `g` ist, was der Schnitt dort ohne Bewehrung
gerechnet hat.

### _werte

```python
def _werte(n: 'Durchstanzen', e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Grundlage, platz: Platz, k: str) -> _Werte
```

Was jede Rechnung mit Bewehrung an einem Ort braucht ([[opencivil.durchstanzen.mit_bewehrung#_Werte|_Werte]]),
mit der Herleitung des Platzes für die Elemente – `k` ist die Vorsilbe
des Orts.

### _am_ort

```python
def _am_ort(n: 'Durchstanzen', p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung]]
```

Die kleinste Bewehrung an `ort` mit ihren Nachweisen – oder, wo keine
passt, der Grund am Ort und die vier Urteile offen.

### _warum_keines

```python
def _warum_keines(n: 'Durchstanzen', werte: _Werte, ort: Ort) -> Tuple[str, str]
```

Warum keine Leiste gesetzt ist, als Hinweis und als Grund der Urteile:
das System passt nicht in die Platte – oder es fände Platz, liessen ihm
die Stufen der Bereiche welchen. Das zweite prüft die Suche ohne die
Bereiche; sie läuft nur hier, wo die erste nichts fand. Ausser an der
Stütze nennt der Grund den Ort, denn ein Urteil steht auch allein.

### _verankerung_schreiben

```python
def _verankerung_schreiben(p: Protokoll, c_v: float, d_v: float, eta: float, system: System) -> str
```

Ob die Elemente auf der Druckseite genügend verankert sind (5.5.3.11) –
und was dann vor (68) und (70) steht: nichts, oder der Faktor 0.7.

### _tabelle_21_pruefen

```python
def _tabelle_21_pruefen(p: Protokoll, d: float, vorschlag: Vorschlag) -> None
```

Ein Hinweis, wo das Produkt Tabelle 21 überschreitet – im Durchmesser
oder im Abstand s_1 der Reihen (5.5.3.8, 5.5.3.12). Ob das Gutachten das
nach 4.3.6.5.6 deckt, ist offen; die Prüfung hält es darum nicht fest.

### _suchen

```python
def _suchen(n: 'Durchstanzen', werte: _Werte, ort: Ort) -> Optional[Leistenpruefung]
```

Die kleinste Bewehrung des Systems für diesen Ort, mit ihrer Prüfung – siehe [[opencivil.durchstanzen.bewehrung#bemessen|.bewehrung.bemessen]].

### _leisten_schreiben

```python
def _leisten_schreiben(n: 'Durchstanzen', p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort, pruefung: Leistenpruefung) -> List[NachweisUrteil]
```

Die Nachweise mit diesen Leisten (4.3.6.5.1), wie die Prüfung sie
gerechnet hat: je einer in den vier Teilen unten, in der Folge von
[[opencivil.durchstanzen.mit_bewehrung#Konstanten|FAELLE]]. Jeder Teil schreibt seine Herleitung und gibt seinen
Vergleich mit dem Satz seines Urteils zurück. Bis 2026-12-11 stand das
in einer Funktion von 165 Zeilen.

### _leisten_erklaeren

```python
def _leisten_erklaeren(p: Protokoll, werte: _Werte, ort: Ort, pruefung: Leistenpruefung) -> None
```

Was vor den Nachweisen steht: die Regeln des Systems, wo Leisten enden, ob sie reichen.

### _bewehrung_schreiben

```python
def _bewehrung_schreiben(p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort, pruefung: Leistenpruefung, gemindert: str, ziel: WertDef) -> Tuple[Teil, Wert]
```

Die Querkraft für die Bewehrung gegen ihren Beitrag (66), (68), (69) –
dazu die anrechenbare Bewehrung, mit der auch (67) rechnet.

### _verformung_schreiben

```python
def _verformung_schreiben(p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort, pruefung: Leistenpruefung, A_sw: Wert, ziel: WertDef) -> Teil
```

Das Verformungsvermögen (67): die halbe Querkraft gegen die fliessende Bewehrung.

### _diagonale_schreiben

```python
def _diagonale_schreiben(p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort, pruefung: Leistenpruefung, gemindert: str, ziel: WertDef) -> Teil
```

Die erste Betondruckdiagonale an der gestützten Fläche (70).

### _ausserhalb_schreiben

```python
def _ausserhalb_schreiben(n: 'Durchstanzen', p: Protokoll, w: Zwischenwerte, werte: _Werte, ort: Ort, pruefung: Leistenpruefung, ziel: WertDef) -> Teil
```

Der Schnitt ausserhalb der Bewehrung (4.3.6.5.10), um die äussersten Elemente.

### _pilz_pruefen

```python
def _pilz_pruefen(n: 'Durchstanzen', werte: _Werte, pilz: Stahlpilz) -> Pilzbefund
```

Die gestützte Fläche des Pilzes und der Schnitt im Abstand d_v/2 um sie, geprüft ohne Leisten.

### _pilzort

```python
def _pilzort(n: 'Durchstanzen', werte: _Werte, befund: Pilzbefund, d_v: Optional[Wert]=None, k_e: Optional[Wert]=None, u: Optional[Wert]=None, V_d: Optional[Wert]=None, V_Rd_c: Optional[Wert]=None) -> Ort
```

Der Pilz als Ort der Leisten: seine Fläche, der Schnitt um ihn und dessen Schatten.

### _pilz_suchen

```python
def _pilz_suchen(n: 'Durchstanzen', werte: _Werte) -> Optional[Tuple[Pilzbefund, Optional[Leistenpruefung]]]
```

Der kleinste ZEUS, der zwischen die Überdeckungen passt, über die Stütze
hinausreicht und mit dem die Platte ausserhalb hält – ohne Leisten oder
mit Leisten um ihn, die alle Nachweise erfüllen.

Ein Pilz, dessen Druckdiagonale nicht einmal mit dem ganzen Umfang um ihn
hielte – der Hülle samt dem Bogen d_v/2 rundum, ohne Abzüge, und mit dem
grössten k_e der Regel, 1 nach (57) –, fällt weg, bevor sein Schnitt gerechnet wird: so
bleibt die Suche schnell.

### _mit_pilz

```python
def _mit_pilz(n: 'Durchstanzen', p: Protokoll, w: Zwischenwerte, werte: _Werte, befund: Pilzbefund, leisten: Optional[Leistenpruefung]) -> Tuple[List[NachweisUrteil], Optional[Leistenpruefung], Pilzbefund]
```

Die Herleitung mit dem gewählten Pilz: der Schnitt um ihn mit denselben
Schritten wie um die Stütze, ohne Leisten oder mit Leisten um ihn.


## Konstanten

- `FAELLE = (T('mit Durchstanzbewehrung'), T('Verformungsvermögen'), T('Betondruc…` – Die Fälle der vier Nachweise mit Durchstanzbewehrung (4.3.6.5.1), in der Reihe von [[opencivil.durchstanzen.mit_bewehrung#Ort|Ort.ziele]] – an einem anderen Ort als der Stütze folgt ihm sein [[opencivil.durchstanzen.mit_bewehrung#Ort|Ort.zusatz]].
- `ZU_69_STUETZE = 'In (69) gilt dasselbe ψ wie für V_Rd,c: ψ ist die Drehung der Platte…` – Was die Herleitung zu ψ und d in (69) sagt, wo die Stütze in einem Bereich steht.
- `Teil = Tuple[Vergleich, str]` – Ein Nachweis mit Leisten: sein Vergleich und der Satz seines Urteils.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.ebene]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.durchstanzen.bereiche]]
- [[opencivil.durchstanzen.bewehrung]]
- [[opencivil.durchstanzen.herleitung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.produkte]]
- [[opencivil.durchstanzen.pruefung]]
- [[opencivil.durchstanzen.schnitt]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.durchstanzen.systeme]]

## Gebraucht von

- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.stufenleisten]]
- [[opencivil.web.durchstanzdaten]]

## Formeln aus diesem Modul

- [[Anrechenbare Durchstanzbewehrung]] · `_bewehrung_schreiben`
- [[Beitrag der Durchstanzbewehrung]] · `_bewehrung_schreiben`
- [[Durchstanzbewehrung an der Fliessgrenze]] · `_verformung_schreiben`
- [[Halbe Querkraft für das Verformungsvermögen]] · `_verformung_schreiben`
- [[Platz für die Durchstanzbewehrung]] · `_werte`
- [[Querkraft für die Durchstanzbewehrung]] · `_bewehrung_schreiben`
- [[Spannung in der Durchstanzbewehrung]] · `_bewehrung_schreiben`
- [[Widerstand der ersten Betondruckdiagonale]] · `_diagonale_schreiben`
- [[Wirksame statische Höhe im äusseren Nachweisschnitt]] · `_ausserhalb_schreiben`
- [[Wirksame statische Höhe um den Stahlpilz]] · `_mit_pilz`
