---
erzeugt: 3e1ed6534dfe
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/querkraft_ohne_buegel.py
> Querkraft ohne Querkraftbewehrung.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/querkraft_ohne_buegel.py)

## VERANTWORTUNG

Der Querkraftnachweis einer Platte ohne Buegel ([[opencivil.nachweis.querkraft_ohne_buegel#QuerkraftOhneBuegel|QuerkraftOhneBuegel]]),
samt der Kurve seines Widerstands ueber dem Moment. Was er mit dem Ansatz mit
Buegeln teilt, steht in [[opencivil.nachweis.querkraft]].


## OHNE BUEGEL


```
V_Rd = k_d * tau_cd * d_v                                   (35)

k_d   = 1 / (1 + eps_v * d * k_g)                           (36)
k_g   = max[1.20; 48 / (16 + D_max * min[1.0; (60/f_ck)^2])]   (37)
m_Dd  = -N_Ed * h / 6               Dekompressionsmoment, Zug positiv
eps_v = f_yd * (m_Ed - m_Dd) / (E_s * (m_Rd(N_Ed) - m_Dd))  (39)

d_v = d - e,  falls  e > d/6        e: groesstes Mass der Einlage
d_v = d       sonst
```

Die Nummern sind die der Gleichungen in SIA 262:2025, 4.3.3.2; die Einlage
regelt 4.3.3.2.9, das Dekompressionsmoment 4.3.3.2.6. Dass `h/6` dazu
gehoert, sagt die Norm nicht – es ist der Rand eines Rechtecks, der unter
`N_Ed` und `m_Dd` spannungsfrei wird.


## DIE NORMALKRAFT ZAEHLT MIT VORZEICHEN

Druck hebt das Dekompressionsmoment, Zug macht es negativ: der Querschnitt
ist dann schon ohne Moment gerissen, und die Dehnung waechst. SIA 262:2025,
4.3.3.2.6 will den Zug bei m_Rd und bei m_Dd beruecksichtigt haben. Bis
2026-11-14 zaehlte hier nur Druck, ueber `min(N_Ed; 0)`; noch frueher
setzte ein Sonderfall bei Zug `V_Rd = 0`.


## EINHEITEN

Die Formeln der Norm sind dimensionell inhomogen – `d` und `D_max` gehen
in Millimeter ein, `f_ck` in N/mm^2. `k_g` laeuft deshalb ueber
[[opencivil.core.einheiten#empirisch|opencivil.core.einheiten.empirisch]], das diese Voraussetzung erzwingt;
`k_d` rechnet `d` in Millimeter um, und die Herleitung sagt es dazu.
`V_Rd` ergibt sich in N/mm, also kN/m – eine Querkraft je Laufmeter.

## Inhalt

### Kurvenbeiwerte

```python
@dataclass(frozen=True)
class Kurvenbeiwerte
```

Was ausser Moment und Normalkraft in den Widerstand eingeht.

Alles in SI-Basis. Gebaut von [[opencivil.nachweis.querkraft_ohne_buegel#QuerkraftOhneBuegel.kurvenbeiwerte|QuerkraftOhneBuegel.kurvenbeiwerte]];
damit rechnen je Zugseite ([[opencivil.nachweis.querkraft_ohne_buegel#Kurvenbeiwerte.widerstand|widerstand]]) die Faelle, die Kurve zu
jeder eingestellten Normalkraft und die Kennzahlen der Platte – ohne dass
einer, auch nicht die Oberflaeche, die Formel ein zweites Mal enthaelt.

- `h: float`
- `statische_hoehen: Mapping[Zugseite, float]` – Je Zugseite die statische Hoehe der gezogenen Bewehrung ([[opencivil.nachweis.querkraft#statische_hoehen|statische_hoehen]]). Fehlt eine Seite, liegt auf ihr keine Bewehrung.
- `einlage: float` – Das groesste Mass der Einlage, Breite oder Hoehe.
- `tau_cd: float`
- `zugstahl: Mapping[Zugseite, Tuple[float, float]]` – Je Zugseite `(f_yd, E_s)` des Stahls, der dort liegt – unten und oben duerfen verschiedene Staehle liegen. Fehlt eine Seite, liegt auf ihr keine Bewehrung.
- `k_g: float`

#### Kurvenbeiwerte.hoehen

```python
def hoehen(self, seite: Zugseite) -> Optional[Tuple[float, float]]
```

`(d, d_v)` fuer diese Zugseite – `None` ohne Zugbewehrung.

#### Kurvenbeiwerte.widerstand

```python
def widerstand(self, seite: Zugseite, *, M_Ed: float, N_Ed: float, m_Rd: float, index: str='Rd') -> Widerstandspunkt
```

Der Widerstand der Zugseite `seite` bei diesem Moment und
dieser Normalkraft ([[opencivil.nachweis.querkraft_ohne_buegel#Kurvenbeiwerte.widerstand|widerstand]]) – fuer die Faelle, die Kurve
und die Kennzahlen der Platte dieselbe Rechnung. Nur fuer eine Seite
mit Zugbewehrung ([[opencivil.nachweis.querkraft_ohne_buegel#Kurvenbeiwerte.hoehen|hoehen]]).

### wirksame_hoehe

```python
def wirksame_hoehe(d: float, einlage: float) -> float
```

`d_v`: `d`, um die Einlage vermindert, sobald ihr groesstes Mass `d/6`
uebersteigt – sonst `d` (SIA 262:2025, 4.3.3.2.9). Eine obere Grenze
gibt es nicht: reicht die Einlage ueber `d`, wird `d_v` null oder
negativ, und ohne Buegel bleibt kein Widerstand ([[opencivil.nachweis.querkraft_ohne_buegel#widerstand|widerstand]]).

Bis 2026-11-14 zaehlte die Einlage erst ab `h/6` und nur bis `d` –
zwischen `d/6` und `h/6` und ab `d` blieb sie unbeachtet.

### Widerstandspunkt

```python
@dataclass(frozen=True)
class Widerstandspunkt
```

Was bei einem bestimmten Moment noch an Querkraft aufnehmbar ist.

Ein einzelner Punkt der Rechnung – der Nachweis braucht ihn fuer seine
Faelle, die Kurve fuer ihre fuenfzig Stuetzstellen. Beide ueber dieselbe
Funktion, sonst zeigte das Diagramm etwas anderes als der Nachweis.

- `m_Dd: float`
- `eps_v: float`
- `k_d: float`
- `v_Rd: float` – in N/m.
- `plastisch: bool = False` – `m_Ed` liegt ueber dem Momentenwiderstand; die Bewehrung fliesst.
- `grund: str = ''` – Gesetzt, wenn sich kein Widerstand bestimmen liess.

### widerstand

```python
def widerstand(*, M_Ed: float, N_Ed: float, h: float, d: float, d_v: float, tau_cd: float, f_yd: float, E_s: float, k_g: float, m_Rd: float, index: str='Rd') -> Widerstandspunkt
```

Der Querkraftwiderstand bei diesem Moment und dieser Normalkraft.

Alles in SI-Basis; `tau_cd` in Pa, `m_Rd` in Nm, Rueckgabe in N/m.
`index` ist der des Momentenwiderstands, `Rd` oder `Rk` – je nach
der Linie, aus der er kommt; er steht nur im Text.

**DREI AESTE**


* `|m_Ed| <= m_Dd` – der Querschnitt bleibt ungerissen, `eps_v = 0`
  und `k_d` damit am groessten. Unter Zug ist `m_Dd` negativ, und
  diesen Ast gibt es nicht.
* `|m_Ed| <= m_Rd` – der Regelfall der Norm.
* `|m_Ed| >  m_Rd` – die Bewehrung fliesst. Die Dehnung folgt dann nicht
  mehr dem Moment, sondern ist **fest**: `eps_v = 1.5 * f_yd/E_s`. Der
  Widerstand faellt an dieser Stelle sprunghaft und bleibt danach
  unveraendert – in der Kurve eine Waagrechte.

Ist `d_v` null oder negativ, nimmt die Einlage die ganze Hoehe: kein
Widerstand.

### beiwert_k_g

```python
def beiwert_k_g(p: Protokoll, basis: str, D_max: Wert, f_ck: Wert) -> Wert
```

Der Beiwert der Gesteinskoernung, samt seiner Zeile in der Herleitung –
fuer den Querkraftnachweis und die Kennzahlen der Platte, eine Formel.
Empirisch: `D_max` in mm, `f_ck` in N/mm^2.

### tau_cd_wert

```python
def tau_cd_wert(werte: Zwischenwerte, e: Eingaben) -> Wert
```

tau_cd fuer die Herleitung, mit vier Stellen: in der Baustofftabelle steht
es auf zwei (1.1), und mit so wenigen ginge die Nachrechnung um ein halbes
Prozent daneben. Fuer den Nachweis und die Kennzahlen.

### protokoll_ohne_buegel

```python
def protokoll_ohne_buegel(p: Protokoll, werte: Zwischenwerte, widerstand: Wert, *, k_d: float, eps_v: Wert, d: Wert, d_v: Wert, k_g: Wert, tau_cd: Wert, titel: str=T('Querkraftwiderstand'), zeichen: str='', je_meter: bool=False) -> None
```

Der Widerstand ohne Buegel aus der Dehnung `eps_v`, die schon dasteht:
`k_d` und `V_Rd = k_d · tau_cd · d_v`. `widerstand` ist der Wert,
der dabei herauskommt, mit seinem Zeichen. `je_meter`: das Zeichen ist
v_Rd, je Meter Breite – im Notizbuch eine eigene Seite, denn je Seite gilt
ein Zeichen.

### BefundOhneBuegel

```python
@dataclass
class BefundOhneBuegel
```

Was der Nachweis ohne Buegel festhaelt: je Fall die Zwischenwerte, dazu
die geloesten Eingaenge des Ansatzes. Daraus zeichnet sich die Kurve
ueber dem Moment, ohne dass die Oberflaeche die Formel ein zweites Mal
enthaelt. Steht nach dem Lauf in der Loesung, nicht am Nachweis.

- `beiwerte: Kurvenbeiwerte` – Die geloesten Eingaenge – fuer [[opencivil.nachweis.querkraft_ohne_buegel#BefundOhneBuegel.kurve|kurve]].
- `mn: MNBefund` – Der Befund des M-N-Nachweises: aus seiner Linie kommt `m_Rd(N_Ed)` der Kurve.
- `index: str = 'Rd'` – Wie der Momentenwiderstand heisst – `Rd`, oder `Rk` mit charakteristischen Werten.
- `ergebnisse: List['ErgebnisOhneBuegel'] = field(default_factory=list)`

#### BefundOhneBuegel.kurve

```python
def kurve(self, N_Ed: float) -> dict
```

Der Querkraftwiderstand ueber dem Moment, bei festgehaltener Normalkraft.

**Ein** Diagramm je Tragrichtung, mit vorzeichenbehafteter Waagrechten:
rechts das positive Moment (Zug unten), links das negative (Zug oben).
Frueher waren das zwei Bilder; nebeneinander liessen sie sich schlecht
vergleichen, obwohl sie dieselbe Platte beschreiben.

Die beiden Aeste sind getrennte Linienzuege und treffen sich bei
`M_Ed = 0` nicht unbedingt: sie haben verschiedene statische Hoehen,
also auch verschiedene Widerstaende bei verschiedwindendem Moment. Das
ist kein Zeichenfehler, sondern die Platte.

Je Ast fuenfzig Stuetzstellen von null bis `m_Rd + 20 kNm`. Der
Bereich jenseits von `m_Rd` ist der eigentliche Zweck: dort faellt der
Widerstand, weil die Bewehrung fliesst (siehe [[opencivil.nachweis.querkraft_ohne_buegel#widerstand|widerstand]]).

Gerechnet wird mit derselben Funktion wie im Nachweis. Die Kurve kann
also nicht etwas anderes zeigen als die Punkte, die darauf liegen.

:param N_Ed: eingestellte Normalkraft in N, Zug positiv.

#### BefundOhneBuegel._ast

```python
def _ast(self, N_Ed: float, seite: Zugseite) -> Optional[dict]
```

Ein Ast der Kurve. `None`, wenn es ihn nicht gibt.

Es gibt ihn nicht, wenn auf der gezogenen Seite keine Bewehrung liegt
oder die Normalkraft ausserhalb der Resistenzlinie faellt – in beiden
Faellen waere jeder gezeichnete Widerstand erfunden.

### ErgebnisOhneBuegel

```python
@dataclass
class ErgebnisOhneBuegel(Querkraftergebnis)
```

Alle Zwischenwerte eines Falls ohne Buegel, damit die Herleitung vollstaendig ist.

- `d_v: float = 0.0`
- `k_d: float = 0.0`
- `eps_v: float = 0.0`
- `m_Dd: float = 0.0`
- `m_Rd: float = 0.0` – Momentenwiderstand bei der wirkenden Normalkraft, in Nm.
- `plastisch: bool = False` – `m_Ed` liegt ueber dem Momentenwiderstand – siehe [[opencivil.nachweis.querkraft_ohne_buegel#widerstand|widerstand]].

### QuerkraftOhneBuegel

```python
class QuerkraftOhneBuegel(Querkraft)
```

Der Querkraftnachweis einer Platte ohne Buegel – siehe Dateikopf.

- `REFERENZ = REFERENZ`

#### QuerkraftOhneBuegel.zugstahl

```python
def zugstahl(self, e: Eingaben, seite: Zugseite) -> Tuple[Wert, Wert]
```

`f_yd` und `E_s` des Stahls der gezogenen Seite – unten und oben
duerfen verschiedene liegen, eine Seite hat nur einen.

#### QuerkraftOhneBuegel.kurvenbeiwerte

```python
def kurvenbeiwerte(self, e: Eingaben, k_g: float) -> Kurvenbeiwerte
```

Die geloesten Eingaenge des Ansatzes, `k_g` aus [[opencivil.nachweis.querkraft_ohne_buegel#beiwert_k_g|beiwert_k_g]]
– fuer die Faelle, die Kurve und die Kennzahlen der Platte dieselben;
auch `d_v` entsteht darum an einer Stelle ([[opencivil.nachweis.querkraft_ohne_buegel#Kurvenbeiwerte.hoehen|Kurvenbeiwerte.hoehen]]).

#### QuerkraftOhneBuegel.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll)
```

#### QuerkraftOhneBuegel._protokoll_fall

```python
def _protokoll_fall(self, p: Protokoll, e: Eingaben, erg: ErgebnisOhneBuegel, k_g: Wert, mn: MNBefund) -> None
```

Die vollstaendige Rechnung eines Falls, mit Zahlen in jeder Zeile.

Frueher stand hier nur der Ansatz und eine Ergebnistabelle – damit war
der Querkraftwiderstand die einzige Zahl im ganzen Werkzeug, die man
nicht nachrechnen konnte.


## Konstanten

- `K_G_MINDEST = 1.2` – Unterer Riegel fuer den Beiwert der Gesteinskoernung – er steht in der Gleichung selbst.
- `PLASTISCH = 1.5` – Vielfaches der Fliessdehnung, sobald `m_Ed` den Widerstand ueberschreitet. `eps_v = PLASTISCH * f_yd / E_s` – fest, nicht vom Moment abhaengig. Die Norm setzt den Wert, wo plastische Verformungen der Biegebewehrung nicht auszuschliessen sind ([[opencivil.nachweis.querkraft_ohne_buegel#Konstanten|REFERENZ_PLASTISCH]]).
- `REFERENZ = 'SIA 262:2025, 4.3.3.2.1, (35)'` – Wo die Gleichungen stehen, je eine Stelle.
- `REFERENZ_K_D = 'SIA 262:2025, 4.3.3.2.1, (36)'`
- `REFERENZ_K_G = 'SIA 262:2025, 4.3.3.2.1, (37)'`
- `REFERENZ_DEHNUNG = 'SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6'`
- `REFERENZ_PLASTISCH = 'SIA 262:2025, 4.3.3.2.3, (41)'`
- `REFERENZ_DEKOMPRESSION = 'SIA 262:2025, 4.3.3.2.6'`
- `DEHNUNG = T('Nominelle Dehnung der Zugbewehrung')` – Was eps_v ist: die Dehnung, mit der die Norm den Widerstand bemisst.
- `OHNE_BUEGEL = T('Querkraftwiderstand ohne Querkraftbewehrung')` – Die Seite des Widerstands im Notizbuch – Ansatz und Rechnung stehen darauf.
- `KURVENPUNKTE = 50` – Stuetzstellen der M_Ed-v_Rd-Kurve.
- `KURVENZUGABE = 20000.0` – Wie weit die Kurve ueber `m_Rd` hinaus gezeichnet wird, in Nm.
- `SPRUNGSCHRITT = 0.001` – Abstand der beiden Stellen, zwischen denen der Sprung bei `m_Rd` liegt, in Nm. Nur damit der Absatz senkrecht gezeichnet wird – 1 mNm.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.querschnitt.zugseite]]

## Gebraucht von

- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.kennzahlen]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.schnitte]]

## Formeln aus diesem Modul

- [[Beiwert der Gesteinskörnung]] · `beiwert_k_g`
- [[Beiwert für den Querkraftwiderstand]] · `protokoll_ohne_buegel`
- [[Dekompressionsmoment]] · `QuerkraftOhneBuegel._protokoll_fall`
- [[Dekompressionsmoment und Dehnung]] · `QuerkraftOhneBuegel._protokoll_ansatz`
- [[Nominelle Dehnung der Zugbewehrung]] · `QuerkraftOhneBuegel._protokoll_fall`
- [[Querkraftwiderstand je Meter Breite]] · `protokoll_ohne_buegel`
- [[Querkraftwiderstand ohne Querkraftbewehrung]] · `QuerkraftOhneBuegel._protokoll_ansatz`
- [[Querkraftwiderstand ohne Querkraftbewehrung]] · `protokoll_ohne_buegel`
