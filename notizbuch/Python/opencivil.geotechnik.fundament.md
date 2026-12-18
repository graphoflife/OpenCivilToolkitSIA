---
erzeugt: fb4a05425ef3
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
[[opencivil.geotechnik.fundament#Kombination|Kombination]] einer Einwirkung und was die zwei Nachweise am
Fundament gemeinsam haben ([[opencivil.geotechnik.fundament#Fundamentnachweis|Fundamentnachweis]]): den Grundbruch
([[opencivil.geotechnik.grundbruch|grundbruch]]) und das Gleiten
([[opencivil.geotechnik.gleiten|gleiten]]). Dazu die Angaben über der Tabelle
der Zusammenfassung ([[opencivil.geotechnik.fundament#angaben|angaben]]).

Gerechnet wird mit Bemessungswerten: phi_eff = arctan(tan phi'_k / gamma_phi)
und c_eff = c'_k / gamma_c, undrainiert s_u,d = s_u,k / gamma_cu (SIA
267:2013, 5.3.2.1, 5.3.2.2). Unter dem Grundwasser wiegt der Boden
gesaettigt, gamma' = gamma_g - gamma_w (Kap. 1.4 des Buches); bis
2026-12-18, als der Boden noch eine Raumlast hatte, gamma - gamma_w. Die
Zeichen sind die der Norm (1.2.1), wie bei Pfahl und Boeschung; bis
2026-12-11 standen phi_k und c_k ohne Strich.
Ein globaler Sicherheitsgrad wie F_stat des Buches kommt nicht dazu. Beide
Widerstände teilt der Widerstandsbeiwert gamma_R der Norm (8.5.2.1, (29)),
ein Feld mit der Vorgabe 1.2 (Benutzer, 2026-12-03); bis dahin galt fest
1.0.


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

### Fundament

```python
@dataclass
class Fundament(Rechenobjekt)
```

Ein Flachfundament auf seinem Baugrund: die Eingaben als Vorgaben im
Rechenwerk, die Zahlen des Bodens aus ihm, dazu die Bemessungswerte –
drainiert phi_eff, c_eff und gamma', undrainiert s_u,d.

`b` ist die Breite, die kürzere Seite, `L` die Länge; ein
Streifenfundament ist ein sehr langes. `boden` ist der Boden, ein
Material; `wasser` das Grundwasser, eine Flüssigkeit – nur
drainiert, sonst `None`.

- `WAS = T('Grundbruch')`
- `name: str`
- `verhalten: Verhalten`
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
- `definitionen: Dict[str, WertDef] = field(default_factory=dict, init=False)`
- `berechnungen: List[Berechnung] = field(default_factory=list, init=False)`

#### Fundament.abschnitt

```python
@property
def abschnitt(self) -> Abschnitt
```

Ueberschrift, unter der das Fundament in der Herleitung steht.

### Kombination

```python
@dataclass(frozen=True)
class Kombination
```

Eine Einwirkung auf das Fundament: N normal zur Sohle, T in ihrer Richtung.

- `name: str`
- `N_Ed: Groesse`
- `T_Ed: Groesse`

#### Kombination.kennung

```python
@property
def kennung(self) -> str
```

### Fundamentnachweis

```python
class Fundamentnachweis(Teilnachweis)
```

Was Grundbruch und Gleiten gemeinsam haben: je Kombination einen
Erfüllungsgrad, die Eingänge aus dem Fundament – je Verhalten andere –,
Titel und Abschnitt, und wie ein Fall ausgeht ([[opencivil.geotechnik.fundament#Fundamentnachweis.vergleichen|vergleichen]]).
Vorbild ist [[opencivil.pfahl.achse#Achsnachweis|Achsnachweis]].

- `FELD: str = ''` – Wie der Nachweis im Aufbau und in seinen Kennungen heisst: «grundbruch».
- `BODEN: Dict[Verhalten, Tuple[str, ...]] = {}` – Was er je Verhalten vom Boden liest – drainiert anderes als undrainiert.
- `MASSE: Tuple[str, ...] = ()` – Was er sonst vom Fundament liest, unter jedem Verhalten.

#### Fundamentnachweis.geteilt

```python
@staticmethod
def geteilt(p: Protokoll, zw: Zwischenwerte, kurz: str, roh: float, vorlage: str, eingaben: Dict[str, Wert], gamma_R: Wert, *, titel: str, referenz: str, name: str) -> Wert
```

Ein Widerstand `kurz` – «N_Rd», «T_Rd» –, durch γ_R geteilt (SIA
267:2013, 8.5.2.1, (29)): `roh` ist er ohne, in N, und `vorlage`
seine Formel ohne den Bruch.

#### Fundamentnachweis.vergleichen

```python
def vergleichen(self, p: Protokoll, k: Kombination, E: Wert, R: Wert, namen: Tuple[str, str]) -> Tuple[Vergleich, str]
```

Die Einwirkung `E` einer Kombination gegen den Widerstand `R`, in
die Herleitung geschrieben, und der Satz für die Nachweistabelle –
«N_Rd = 812.3 kN ≥ N_Ed = 600.0 kN.»; `namen` sind die von E und R.

### angaben

```python
def angaben(fundament: Fundament, werte: Dict[str, Wert]) -> GleichungBlock
```

Die Angaben über der Tabelle, aus den Werten der Lösung, wie sie
gerechnet wurden: in der ersten Zeile der Boden mit seinen
Bemessungswerten, in der zweiten die Masse und das Grundwasser. In einer
Zeile wären es acht Angaben – breiter als die Spalte.


## Konstanten

- `KAP_AUFLAST = 'Kap. 9.2.5'` – Die dauernde Auflast neben dem Fundament, Kap. 9.2.5 des Buches.
- `_TABELLE_1 = 'SIA 267:2013, 5.3.2.2, Tabelle 1'` – Die Teilfaktoren des Bodens und seine Raumlast.
- `REFERENZ_GAMMA_R = 'SIA 267:2013, 8.5.2.1, (29), (30)'` – Der Widerstandsbeiwert beider Widerstände, Grundbruch und Gleiten.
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
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.web.grundbruchdaten]]

## Formeln aus diesem Modul

- [[Bemessungswert der Kohäsion]] · `_c_eff`
- [[Bemessungswert der undrainierten Scherfestigkeit]] · `_s_u_d`
- [[Bemessungswert des Reibungswinkels]] · `_phi_eff`
- [[Gleitwiderstand]] · `Fundamentnachweis.geteilt`
- [[Grundbruchwiderstand]] · `Fundamentnachweis.geteilt`
- [[Raumlast unter Auftrieb]] · `_gamma_auftrieb`
