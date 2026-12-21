---
erzeugt: 1702dcb0b87f
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/fundament.py
> ein Flachfundament auf seinem Baugrund.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/fundament.py)

## VERANTWORTUNG

Das [[opencivil.geotechnik.fundament#Fundament|Fundament]] – die Zahlen seines Bodens, eines Materials
([[opencivil.geotechnik.boden]]), Abmessungen, Gelände und Grundwasser
als Vorgaben, dazu die Bemessungswerte der Scherfestigkeit –, die
[[opencivil.geotechnik.fundament#Kombination|Kombination]] einer Einwirkung und was die drei Nachweise am
Fundament gemeinsam haben ([[opencivil.geotechnik.fundament#Fundamentnachweis|Fundamentnachweis]]): den Grundbruch
([[opencivil.geotechnik.grundbruch|grundbruch]]), das Gleiten
([[opencivil.geotechnik.gleiten|gleiten]]) und das Kippen
([[opencivil.geotechnik.kippen|kippen]]). Dazu die Angaben über der Tabelle
der Zusammenfassung ([[opencivil.geotechnik.fundament#angaben|angaben]]).

Gerechnet wird mit Bemessungswerten: phi_eff = arctan(tan phi'_k / gamma_phi)
und c_eff = c'_k / gamma_c, undrainiert s_u,d = s_u,k / gamma_cu (SIA
267:2013, 5.3.2.1, 5.3.2.2). Bricht der Boden örtlich
([[opencivil.geotechnik.tragfaehigkeit#Abscheren|Abscheren]]), zählen davor
phi'_k und c'_k nur zu 2/3 (Kap. 9.2.7) – die charakteristischen Werte,
wie am Fuss eines Pfahls; das Gleiten rechnet weiter mit phi'_k. Unter dem
Grundwasser wiegt der Boden
gesaettigt, gamma' = gamma_g - gamma_w (Kap. 1.4 des Buches); bis
2026-12-18, als der Boden noch eine Raumlast hatte, gamma - gamma_w. Die
Zeichen sind die der Norm (1.2.1), wie bei Pfahl und Boeschung; bis
2026-12-11 standen phi_k und c_k ohne Strich.
Ein globaler Sicherheitsgrad wie F_stat des Buches kommt nicht dazu. Beide
Widerstände teilt der Widerstandsbeiwert gamma_R der Norm (8.5.2.1, (29)),
ein Feld mit der Vorgabe 1.2 (Benutzer, 2026-12-03); bis dahin galt fest
1.0.


## FORM ([[opencivil.geotechnik.fundamentform#Fundamentform|Fundamentform]])

Ein Rechteck b × L, b die kürzere Seite, oder ein Streifen der Breite b:
L → ∞, ohne Feld L, und alles je Meter – N, T und die Widerstände in
kN/m, M in kNm/m ([[opencivil.geotechnik.fundament#Fundament.kraft|Fundament.kraft]]). Bis 2026-12-18 war ein
Streifen ein sehr langes Rechteck.


## AUSMITTE ([[opencivil.geotechnik.fundament#Fundamentnachweis.wirksame_sohle|Fundamentnachweis.wirksame_sohle]])

Bringt eine Kombination ein Moment mit, M_b quer oder M_L längs, steht
ihre Last um e = M/N neben der Mitte. Gerechnet wird dann auf der
wirksamen Fläche, auf der sie mittig steht: b' = b - 2·\|e_b\| und
L' = L - 2·\|e_L\| (SIA 267:2013, Figur 4; Kap. 9.2.11), die Regeln dazu in
[[opencivil.geotechnik.ausmitte|ausmitte]]. Ist L' kürzer als b', ist sie die
Breite. Bis 2026-12-18 gab man b' und L' von Hand ein.


## WINKEL

(Bild 9.2.15 in Lang, Huder, Amann, Puzrin: Bodenmechanik und
Grundbau, 8. Aufl. 2007):
alpha ist die Neigung der Sohle, positiv, wenn sie gegen T ansteigt – das
Abgleiten wird schwerer; beta die Neigung des Geländes, positiv, wenn es vom
Fundament weg abfällt. N steht normal zur Sohle, T in ihrer Richtung.


## EINHEITEN

Alles in SI-Basis; die Winkel als Groessen in Grad.

## Inhalt

### _boden

```python
def _boden(verhalten: Verhalten) -> Tuple[Feld, ...]
```

Je Verhalten die Partialfaktoren seiner Festigkeit; was nicht gilt,
steht weder in der Herleitung noch in der Maske (Benutzer, 2026-11-19).
Die Zahlen des Bodens selbst kommen aus ihm ([[opencivil.geotechnik.fundament#bodenwerte|bodenwerte]]), das
Wasser ist ein Material ([[opencivil.geotechnik.wasser]]); es zählt
nur drainiert, über γ' – undrainiert gelten totale Spannungen.

### bodenwerte

```python
def bodenwerte(verhalten: Verhalten) -> Tuple[Feld, ...]
```

Die Zahlen des Bodens, die der Grundbruch je Verhalten liest – aus dem
gewaehlten Boden ([[opencivil.geotechnik.boden#Bodenwert|Bodenwert]]), im
Kasten «Boden» vor den Partialfaktoren. Die gesaettigte Raumlast nur
drainiert: undrainiert zaehlen totale Spannungen, mit gamma.

### _fundament

```python
def _fundament(form: Fundamentform) -> Tuple[Feld, ...]
```

Die Masse des Fundaments: beim Rechteck b, die kürzere Seite, und L,
beim Streifen nur b – seine Länge zählt nicht (Dateikopf, «Form»).

### Fundament

```python
@dataclass
class Fundament(Rechenobjekt)
```

Ein Flachfundament auf seinem Baugrund: die Eingaben als Vorgaben im
Rechenwerk, die Zahlen des Bodens aus ihm, dazu die Bemessungswerte –
drainiert phi_eff, c_eff und gamma', undrainiert s_u,d.

`b` ist die Breite, die kürzere Seite, `L` die Länge – ein
Streifen (`form`) liest sie nicht. `boden` ist der Boden, ein
Material; `wasser` das Grundwasser, eine Flüssigkeit – nur
drainiert, sonst `None`. `abscheren` zählt nur drainiert.

- `WAS = T('Grundbruch')`
- `name: str`
- `verhalten: Verhalten`
- `form: Fundamentform`
- `abscheren: Abscheren`
- `boden: Baustoff`
- `gamma_phi: Groesse`
- `gamma_c: Groesse`
- `gamma_cu: Groesse`
- `wasser: Optional[Baustoff]`
- `q_Ed: Groesse`
- `b: Groesse`
- `L: Groesse`
- `t1: Groesse`
- `t: Groesse`
- `alpha: Groesse`
- `beta: Groesse`
- `delta_faktor: Groesse`
- `gamma_R: Groesse`
- `praefix: str`
- `naechste_schicht: Optional[Tuple[float, str]] = None` – Wo unter der Sohle ein anderer Boden beginnt: die Tiefe unter der Sohle in m und sein Name – ohne Angabe reicht der Boden tief genug. Reicht der Gleitkörper hinein, sagt es der Grundbruch (seit 2026-12-18, für die Fundamente der App, deren Baugrund aus Schichten besteht).
- `definitionen: Dict[str, WertDef] = field(default_factory=dict, init=False)`
- `berechnungen: List[Berechnung] = field(default_factory=list, init=False)`

#### Fundament.abschnitt

```python
@property
def abschnitt(self) -> Abschnitt
```

Ueberschrift, unter der das Fundament in der Herleitung steht.

#### Fundament.kraft

```python
@property
def kraft(self) -> Einheit
```

Die Einheit einer Kraft an diesem Fundament: kN, am Streifen kN/m.

#### Fundament.oertlich

```python
@property
def oertlich(self) -> bool
```

Ob der Boden örtlich abschert – nur drainiert eine Frage.

#### Fundament._abscheren

```python
def _abscheren(self, abschnitt: Abschnitt) -> Tuple[str, str]
```

Woraus die Bemessungswerte der Festigkeit kommen: allgemein aus
phi'_k und c'_k, örtlich aus 2/3 davon (Kap. 9.2.7) – die Namen der
beiden Werte.

### _zwei_drittel

```python
def _zwei_drittel(kennwert: Groesse) -> Groesse
```

Was beim örtlichen Abscheren von einem Kennwert zählt (Kap. 9.2.7).

### bemessungswinkel

```python
def bemessungswinkel(phi_k: Groesse, gamma_phi: Groesse) -> Groesse
```

Der Bemessungswert eines Reibungswinkels, arctan(tan φ'_k / γ_φ) (SIA 267:2013, 5.3.2.1).

### Kombination

```python
@dataclass(frozen=True)
class Kombination
```

Eine Einwirkung auf das Fundament: N normal zur Sohle, T in ihrer
Richtung – am Streifen je Meter, in kN/m ([[opencivil.geotechnik.fundament#Fundament.kraft|Fundament.kraft]]) –,
dazu die Momente an der Sohle, ohne Angabe null.

- `name: str`
- `N_Ed: Groesse`
- `T_Ed: Groesse`
- `M_b: Optional[Groesse] = None` – Das Moment um die Längsachse: es schiebt die Last quer, e_b = M_b/N_Ed.
- `M_L: Optional[Groesse] = None` – Das Moment um die Querachse: es schiebt die Last längs – nur am Rechteck.
- `frage: Optional[str] = None` – Wo mehrere Kombinationen eine Frage beantworten, ihr Name: die Zusammenfassung zeigt von ihnen nur die massgebende. Am Grundbruch eines Fundaments die Kombination des Fundaments, mit dem Gewicht einmal unter γ_G,sup und einmal unter γ_G,inf ([[opencivil.projekt.aufbau.fundament]]). `None`: jede ist ihre eigene.

#### Kombination.kennung

```python
@property
def kennung(self) -> str
```

#### Kombination.ausmittig

```python
@property
def ausmittig(self) -> bool
```

Ob ein Moment die Last aus der Mitte schiebt.

### Sohle

```python
@dataclass(frozen=True)
class Sohle
```

Die Fläche, auf der die Last steht: am Rechteck b · L, am Streifen b je
Meter, bei ausmittiger Last b' · L' – ihre Masse unter den Platzhaltern
der Formeln, `b` und `L`, in ihrer Folge. Aus ihr kommen die Zahl
([[opencivil.geotechnik.fundament#Sohle.flaeche|flaeche]]) und die Formel ([[opencivil.geotechnik.fundament#Sohle.vorlage|vorlage]]) jeder Stelle, die sie
braucht: im Widerstand des Grundbruchs, in seinen Lastneigungsfaktoren,
im Gleitkörpergewicht und undrainiert im Gleiten.

- `masse: Dict[str, Wert]`
- `e_b: float = 0.0` – Die Ausmitte quer, in m, mit dem Vorzeichen von M_b.
- `e_L: float = 0.0` – Die Ausmitte längs, in m – am Streifen null.
- `getauscht: bool = False` – Ob b' aus L kommt: L - 2·\|e_L\| war kürzer als b - 2·\|e_b\|.

#### Sohle.flaeche

```python
@property
def flaeche(self) -> float
```

b · L, am Streifen b – in m², am Streifen in m²/m.

#### Sohle.vorlage

```python
@property
def vorlage(self) -> str
```

`@b \cdot @L`, am Streifen `@b`.

#### Sohle.ausmittig

```python
@property
def ausmittig(self) -> bool
```

Ob die wirksame Fläche gilt, nicht die ganze Sohle.

#### Sohle.traegt

```python
@property
def traegt(self) -> bool
```

Ob es eine Fläche gibt – liegt die Resultierende ausserhalb, ist sie null.

#### Sohle.quer

```python
@property
def quer(self) -> Wert
```

Was quer, in Richtung b, wirkt: b, b' – oder L', wo sie getauscht sind.

### Fundamentnachweis

```python
class Fundamentnachweis(Teilnachweis)
```

Was Grundbruch, Gleiten und Kippen gemeinsam haben: je Kombination einen
Erfüllungsgrad, die Eingänge aus dem Fundament – je Verhalten andere –,
Titel und Abschnitt, die Fläche, auf der die Last steht
([[opencivil.geotechnik.fundament#Fundamentnachweis.wirksame_sohle|wirksame_sohle]]), und wie ein Fall ausgeht ([[opencivil.geotechnik.fundament#Fundamentnachweis.vergleichen|vergleichen]]).
Vorbild ist [[opencivil.pfahl.achse#Achsnachweis|Achsnachweis]].

- `FELD: str = ''` – Wie der Nachweis im Aufbau und in seinen Kennungen heisst: «grundbruch».
- `BODEN: Dict[Verhalten, Tuple[str, ...]] = {}` – Was er je Verhalten vom Boden liest – drainiert anderes als undrainiert.
- `MASSE: Tuple[str, ...] = ()` – Was er sonst vom Fundament liest, unter jedem Verhalten – mit «gamma_R», wo er teilt.

#### Fundamentnachweis.frage_des_teils

```python
def frage_des_teils(self, teil: Kombination) -> Optional[str]
```

#### Fundamentnachweis.sohle

```python
def sohle(self, e: Eingaben) -> Sohle
```

Die ganze Fläche unter der Last: b · L, am Streifen b je Meter.

#### Fundamentnachweis.ausmitten_schreiben

```python
def ausmitten_schreiben(self, p: Protokoll, zw: Zwischenwerte, k: Kombination, N: Wert) -> Tuple[Wert, Optional[Wert]]
```

Die Momente der Kombination und ihre Ausmitten e = M/N
([[opencivil.geotechnik.ausmitte#ausmitte_schreiben|ausmitte_schreiben]]): e_b, am
Rechteck auch e_L – am Streifen `None`.

#### Fundamentnachweis.wirksame_sohle

```python
def wirksame_sohle(self, e: Eingaben, p: Protokoll, zw: Zwischenwerte, k: Kombination, N: Wert) -> Sohle
```

Die Fläche, auf der die Last der Kombination mittig steht: ohne
Moment die ganze Sohle, sonst b' = b - 2·\|e_b\| und L' = L - 2·\|e_L\|
(SIA 267:2013, Figur 4) – ist L' kürzer, ist sie die Breite b'.
Liegt die Resultierende ausserhalb, ist die Fläche null
([[opencivil.geotechnik.fundament#Sohle.traegt|Sohle.traegt]]).

#### Fundamentnachweis.geteilt

```python
def geteilt(self, p: Protokoll, zw: Zwischenwerte, kurz: str, roh: float, vorlage: str, eingaben: Dict[str, Wert], gamma_R: Wert, *, titel: str, referenz: str, name: str) -> Wert
```

Ein Widerstand `kurz` – «N_Rd», «T_Rd» –, durch γ_R geteilt (SIA
267:2013, 8.5.2.1, (29)): `roh` ist er ohne, in N – am Streifen
in N/m –, und `vorlage` seine Formel ohne den Bruch.

#### Fundamentnachweis.vergleichen

```python
def vergleichen(self, p: Protokoll, k: Kombination, E: Wert, R: Wert, namen: Tuple[str, str]) -> Tuple[Vergleich, str]
```

Die Einwirkung `E` einer Kombination gegen den Widerstand `R`, in
die Herleitung geschrieben, und der Satz für die Nachweistabelle –
«N_Rd = 812.3 kN ≥ N_Ed = 600.0 kN.», am Streifen in kN/m; `namen`
sind die von E und R.

### angaben

```python
def angaben(fundament: Fundament, werte: Dict[str, Wert]) -> GleichungBlock
```

Die Angaben über der Tabelle, aus den Werten der Lösung, wie sie
gerechnet wurden: in der ersten Zeile der Boden mit seinen
Bemessungswerten, in der zweiten die Masse und das Grundwasser – beim
Streifen statt L, dass je Meter gerechnet ist. In einer Zeile wären es
acht Angaben – breiter als die Spalte.


## Konstanten

- `KAP_AUFLAST = 'Kap. 9.2.5'` – Die dauernde Auflast neben dem Fundament, Kap. 9.2.5 des Buches.
- `_TABELLE_1 = 'SIA 267:2013, 5.3.2.2, Tabelle 1'` – Die Teilfaktoren des Bodens und seine Raumlast.
- `REFERENZ_GAMMA_R = 'SIA 267:2013, 8.5.2.1, (29), (30)'` – Der Widerstandsbeiwert beider Widerstände, Grundbruch und Gleiten.
- `OHNE_FLAECHE = T('Die Resultierende liegt ausserhalb der Sohle: es bleibt keine wirk…` – Der Satz, wo die Resultierende ausserhalb der Sohle liegt: im Grundbruch und undrainiert im Gleiten – rot, nicht grau: ändern muss man die Last oder das Fundament.
- `KAP_WIRKSAM = 'SIA 267:2013, Figur 4; Kap. 9.2.11'` – Die wirksame Fläche, auf der eine ausmittige Last mittig steht – ihre Regel steht in [[opencivil.geotechnik.ausmitte|ausmitte]], das Buch rechnet mit ihr den Grundbruch.
- `_FESTIGKEIT = {'phi_k': (Feld('phi_k', "\\varphi'_k", GRAD, T('Reibungswinkel, char…` – Je Kennwert der Festigkeit sein Wert aus dem Boden und sein Partialfaktor, eine Vorgabe; welche gelten, sagt das Verhalten ([[opencivil.geotechnik.verhalten#Verhalten.festigkeiten|festigkeiten]]).
- `_GAMMA = Feld('gamma', '\\gamma', KN_PRO_M3, T('Raumlast des Bodens, ohne Part…` – Die Raumlasten des Bodens, über dem Grundwasser und darunter.
- `_GAMMA_G = Feld('gamma_g', '\\gamma_g', KN_PRO_M3, T('Raumlast des Bodens unter …`
- `VORGABEN = (Gruppe(T('Boden'), _boden, nach=('verhalten',)), Gruppe(T('Fundament…` – Die Vorgaben des Grundbruchs, je Kasten der Herleitung und Karte der Maske ([[opencivil.core.vorgaben]]). Die Sohlreibung hängt am Reibungswinkel: undrainiert gilt sie nicht. Im Kasten «Boden» stehen dazu, vor den Partialfaktoren, die Zahlen des Bodens ([[opencivil.geotechnik.fundament#bodenwerte|bodenwerte]]).
- `MIT_GAMMA_R_EINS = T('γ_R = 1.0: SIA 267:2013 lässt das nur bei bewährten, zuverlässigen…` – Steht in der Herleitung, wo γ_R = 1.0 gewählt ist: die Norm lässt das nur bei bewährten Verfahren zu, und die Formel des Buches ist eine Näherung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.fundamentform]]
- [[opencivil.geotechnik.tragfaehigkeit]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.kippen]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.web.grundbruchdaten]]

## Formeln aus diesem Modul

- [[Bemessungswert der Kohäsion]] · `_c_eff`
- [[Bemessungswert der undrainierten Scherfestigkeit]] · `_s_u_d`
- [[Bemessungswert des Reibungswinkels]] · `bemessungswinkel`
- [[Gleitwiderstand]] · `Fundamentnachweis.geteilt`
- [[Grundbruchwiderstand]] · `Fundamentnachweis.geteilt`
- [[Kohäsion für örtliches Abscheren]] · `_zwei_drittel`
- [[Raumlast unter Auftrieb]] · `_gamma_auftrieb`
- [[Reibungswinkel für örtliches Abscheren]] · `_zwei_drittel`
