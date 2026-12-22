---
erzeugt: d0af870ef273
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/querkraft_buegel.py
> Querkraft mit Querkraftbewehrung.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/querkraft_buegel.py)

## VERANTWORTUNG

Der Querkraftnachweis einer Platte mit Buegeln ([[opencivil.nachweis.querkraft_buegel#QuerkraftMitBuegeln|QuerkraftMitBuegeln]]),
samt dem Verlauf seines Widerstands ueber der Neigung. Was er mit dem Ansatz
ohne Buegel teilt, steht in [[opencivil.nachweis.querkraft]].


## MIT BUEGELN

Fachwerkmodell, siehe [[opencivil.nachweis.querkraft_buegel#buegelwiderstand|buegelwiderstand]]:

```
V_Rd,s = A_(⌀,V)/(s_V,x * s_V,y) * 0.9 * d * f_yd * cot(alpha)
V_Rd,c = 0.9 * d * k_c * f_cd * sin(alpha) * cos(alpha)
V_Rd   = max ueber alpha von min(V_Rd,s; V_Rd,c)
```

Die Buegel stehen in SIA 262:2025, 4.3.3.4.3, Gl. (45), die Druckdiagonale
in 4.3.3.4.6, Gl. (47), der Hebelarm `0.9 * d` in 4.3.3.4.2.

Gesucht wird ganzgradig zwischen `alpha_min` und `alpha_max` (4.3.3.3.2,
Gl. (42)). Bei Normalzug steilt sich die Druckdiagonale auf – beide Grenzen
werden dann auf mindestens `ALPHA_ZUG` gehoben (4.3.3.3.3). Der Betonanteil
des Ansatzes ohne Buegel geht nicht zusaetzlich ein.


## LAENGSZUGKRAFT

Die schraegen Druckdiagonalen ziehen an der Laengsbewehrung, ``F_tVd = V_Ed ·
cot(alpha)``, je zur Haelfte am Zug- und am Druckgurt (4.3.3.4.11, (51)).
Zwei gleiche Kraefte an beiden Gurten sind ein Zug in der Achse; so geht sie
als `dN = F_tVd · b` in Biegung und Normalkraft ein (:attr:`QuerkraftMitBuegeln.
d_laengszug`), wie bei den Schubwaenden des gezeichneten Querschnitts und beim
Pfahl. Bis 2026-12-22 sagte die Platte nur, dass der Nachweis fehlt.

## Inhalt

### buegelwiderstand

```python
def buegelwiderstand(*, alpha: int, a_s: float, s_x: float, s_y: float, d: float, f_yd: float, f_cd: float, k_c: float) -> Buegelpunkt
```

Das Fachwerk der Platte, je Laufmeter (Rueckgabe in N/m):

```
V_Rd,s = A_(⌀,V)/(s_x · s_y) · 0.9 · d · f_yd · cot(alpha)
V_Rd,c = 0.9 · d · k_c · f_cd · sin(alpha) · cos(alpha)
```

`A_(⌀,V)/(s_x · s_y)` ist der Bewehrungsgehalt: ein Buegelschenkel je
Rasterfeld. Beide Groessen gelten **je Laufmeter** – so wie `V_Ed` und
wie der Widerstand ohne Buegel. Darum ist die Stegbreite ein Meter, und der
Hebelarm `0.9 · d`.

### Buegelwerte

```python
@dataclass(frozen=True)
class Buegelwerte
```

Was ausser der Neigung und der statischen Hoehe in den Widerstand eingeht,
dazu die Grenzen der Neigung.

Alles in SI-Basis, die Neigung in Grad. Gebaut von
[[opencivil.nachweis.querkraft_buegel#QuerkraftMitBuegeln.buegelwerte|QuerkraftMitBuegeln.buegelwerte]]; damit rechnen die Faelle und die
Kennzahlen der Platte je Zugseite ([[opencivil.nachweis.querkraft_buegel#Buegelwerte.suche|suche]]) und das Bild ueber der
Neigung ([[opencivil.nachweis.querkraft_buegel#Buegelwerte.neigungen|neigungen]]) – ohne dass einer, auch nicht die
Oberflaeche, die Formel ein zweites Mal enthaelt. Dasselbe Muster wie
[[opencivil.nachweis.querkraft_buegel#Buegelwerte|Kurvenbeiwerte]] beim Ansatz ohne Buegel.

- `a_s: float`
- `s_x: float`
- `s_y: float`
- `f_yd: float`
- `f_cd: float`
- `k_c: float`
- `alpha_min: int`
- `alpha_max: int` – Die Grenzen der Neigung, wie eingegeben – bei Normalzug hebt sie [[opencivil.nachweis.querkraft_buegel#Buegelwerte.suche|suche]].

#### Buegelwerte.punkt

```python
def punkt(self, d: float, alpha: int) -> Buegelpunkt
```

Der Widerstand bei der Neigung `alpha` in Grad und der statischen Hoehe `d`.

#### Buegelwerte.neigungen

```python
def neigungen(self, d: float, von: int, bis: int) -> List[Buegelpunkt]
```

Der Widerstand je ganzes Grad von `von` bis `bis` bei der
statischen Hoehe `d` – fuer das Bild, das auch ausserhalb der
Grenzen zeichnet, dort blass. Jeder Punkt kommt aus [[opencivil.nachweis.querkraft_buegel#Buegelwerte.punkt|punkt]], wie
bei der Suche: zwei Rechenwege fuer dieselbe Kurve liefen auseinander.

#### Buegelwerte.suche

```python
def suche(self, d: float, *, zugkraft: bool) -> Neigungssuche
```

Die guenstigste Neigung bei der statischen Hoehe `d`
([[opencivil.querschnitt.fachwerk#guenstigste|guenstigste]]) – fuer die
Faelle und die Kennzahlen der Platte dieselbe Suche.

### buegelteilung_y

```python
def buegelteilung_y(buegel, b: float, menge_y: float) -> float
```

Die Buegelteilung in y, in m: angegeben – oder aus der Stabzahl ueber die
betrachtete Breite `b`. Die Formel kennt nur Teilungen.

### protokoll_mit_buegeln

```python
def protokoll_mit_buegeln(p: Protokoll, werte: Zwischenwerte, widerstand: Wert, q: Buegelpunkt, *, e: Eingaben, s_y: Wert, d: Wert, alpha_min: int, alpha_max: int, seite: Optional[Zugseite]=None, zeichen: str='') -> Wert
```

Der Widerstand mit Buegeln bei der guenstigsten Neigung `q`: welche es
ist, die Buegel, die Druckdiagonale und das Kleinere beider.
`widerstand` ist der Wert, der dabei herauskommt; `seite` steht in
den Titeln, wo zwei Seiten nebeneinander stehen. Gibt die Neigung zurueck.

### BefundMitBuegeln

```python
@dataclass
class BefundMitBuegeln
```

Was der Nachweis mit Buegeln festhaelt: je Fall die Zwischenwerte, dazu
die geloesten Eingaenge des Ansatzes. Daraus zeichnet sich der Verlauf
ueber der Neigung, ohne dass die Oberflaeche die Formel ein zweites Mal
enthaelt. Steht nach dem Lauf in der Loesung, nicht am Nachweis.

- `buegelwerte: Buegelwerte` – Die geloesten Eingaenge – fuer das Bild ueber der Neigung ([[opencivil.nachweis.querkraft_buegel#Buegelwerte.neigungen|Buegelwerte.neigungen]]).
- `ergebnisse: List['ErgebnisMitBuegeln'] = field(default_factory=list)`
- `ohne_einwirkung: Optional['ErgebnisMitBuegeln'] = None` – Ohne Lastfall: der Ast ueber der Neigung bei M = 0 und N = 0, damit das Bild auch ohne Fall dasteht. Kein Fall des Nachweises – ohne Ausgabe, Urteil und Herleitung.

### ErgebnisMitBuegeln

```python
@dataclass
class ErgebnisMitBuegeln(Querkraftergebnis)
```

Alle Zwischenwerte eines Falls mit Buegeln, damit die Herleitung vollstaendig ist.

- `punkte: Tuple[Buegelpunkt, ...] = ()` – Der Widerstand je ganzem Grad zwischen den beiden Grenzwinkeln.
- `massgebend: Optional[Buegelpunkt] = None` – Der Punkt mit dem groessten Widerstand – daraus stammt `v_Rd`.
- `alpha_min: int = 0`
- `alpha_max: int = 0` – Die tatsaechlich verwendeten Grenzen; bei Normalzug angehoben.
- `zug_hebt_alpha: bool = False` – Ob die Grenzen wegen einer Normalzugkraft angehoben wurden.
- `F_tVd: float = 0.0` – Die Laengszugkraft `|V_Ed| · cot(alpha)` bei der massgebenden Neigung, in N/m.
- `dN: float = 0.0` – Dieselbe ueber die betrachtete Breite, in N – so liest sie der M-N-Nachweis.

### QuerkraftMitBuegeln

```python
class QuerkraftMitBuegeln(Querkraft)
```

Der Querkraftnachweis einer Platte mit Buegeln – siehe Dateikopf.

- `REFERENZ = REFERENZ`

#### QuerkraftMitBuegeln.ausgaben_des_teils

```python
def ausgaben_des_teils(self, erg: ErgebnisMitBuegeln) -> Mapping[str, Groesse]
```

#### QuerkraftMitBuegeln.buegelwerte

```python
def buegelwerte(self, e: Eingaben) -> Buegelwerte
```

Die geloesten Eingaenge des Ansatzes – fuer die Faelle, das Bild und
die Kennzahlen der Platte dieselben. Eine Stabzahl in y wird hier eine
Teilung ([[opencivil.nachweis.querkraft_buegel#buegelteilung_y|buegelteilung_y]]): die Formel kennt nur Teilungen, und
die Umrechnung steht in der Herleitung ([[opencivil.nachweis.querkraft_buegel#QuerkraftMitBuegeln.protokoll_teilung_y|protokoll_teilung_y]]).

#### QuerkraftMitBuegeln.teilung_y

```python
def teilung_y(self, werte: Zwischenwerte, e: Eingaben, s_y: float) -> Wert
```

Die Teilung in y als Wert der Herleitung: angegeben, oder aus der
Stabzahl ueber die Breite (`s_y` der [[opencivil.nachweis.querkraft_buegel#QuerkraftMitBuegeln.buegelwerte|buegelwerte]]).

#### QuerkraftMitBuegeln.protokoll_teilung_y

```python
def protokoll_teilung_y(self, p: Protokoll, e: Eingaben, s_y: Wert) -> None
```

Die Zeile `s_y = b/n`, wenn die Teilung aus der Stabzahl kommt.

#### QuerkraftMitBuegeln.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll)
```

Fachwerkmodell: Bügel gegen Druckdiagonale, über die Neigung gesucht.

Der Betonanteil des bügellosen Ansatzes entfällt hier vollständig –
beides zu addieren wäre ein anderes Modell, und dieses Werkzeug rechnet
nur, was es auch herleitet.


## Konstanten

- `MIT_BUEGELN = T('Querkraftwiderstand mit Querkraftbewehrung')`
- `REFERENZ_BUEGEL = 'SIA 262:2025, 4.3.3.4.3, (45)'` – Wo die Gleichungen stehen, je eine Stelle.
- `REFERENZ_DIAGONALE = 'SIA 262:2025, 4.3.3.4.6, (47)'`
- `REFERENZ = 'SIA 262:2025, 4.3.3.4.2; 4.3.3.4.3, (45); 4.3.3.4.6, (47)'` – Der Ansatz als Ganzes: der Hebelarm 0.9 · d und beide Gleichungen.
- `OHNE_EINWIRKUNG = Querkraftfall(name=T('ohne Einwirkung'), V_Ed=Groesse(0.0, KN_PRO_M),…` – Was der Nachweis mit Buegeln ohne Lastfall rechnet, nur fuer sein Bild (siehe [[opencivil.nachweis.querkraft_buegel#BefundMitBuegeln|BefundMitBuegeln.ohne_einwirkung]]).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.querschnitt.fachwerk]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.zugseite]]

## Gebraucht von

- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.kennzahlen]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.projekt.aufbau.platte]]

## Formeln aus diesem Modul

- [[Längszugkraft aus der Querkraft]] · `QuerkraftMitBuegeln._protokoll_fall_buegel`
- [[Längszugkraft über die Breite]] · `QuerkraftMitBuegeln._protokoll_fall_buegel`
- [[Querkraftwiderstand mit Querkraftbewehrung]] · `QuerkraftMitBuegeln._protokoll_ansatz_buegel`
- [[Querkraftwiderstand mit Querkraftbewehrung]] · `protokoll_mit_buegeln`
- [[Teilung in y aus der Stabzahl]] · `QuerkraftMitBuegeln.protokoll_teilung_y`
- [[Widerstand der Bügel]] · `protokoll_mit_buegeln`
- [[Widerstand der Druckdiagonalen]] · `protokoll_mit_buegeln`
