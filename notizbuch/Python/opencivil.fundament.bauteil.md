---
erzeugt: 95ba374b5abf
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/bauteil.py
> ein Fundament aus Stahlbeton im Rechenwerk.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/bauteil.py)

## VERANTWORTUNG

Was ein Einzel- oder Streifenfundament im Rechenwerk anmeldet: seine
Vorgaben ([[opencivil.fundament.bauteil#Konstanten|VORGABEN_EINZEL]], [[opencivil.fundament.bauteil#Konstanten|VORGABEN_STREIFEN]]) – Form,
Stütze oder Wand, Auflast, Bewehrung, Bodenplatte, Baugrund und die
Beiwerte –, seine Baustoffe und eine Prozedur ([[opencivil.fundament.bauteil#Betonfundament|Betonfundament.rechnung]]):
aus Form, Gewicht und Lastkombinationen die Kräfte an der Sohle und die
Pressungen, gerechnet und aufgeschrieben. Ihr Ergebnis ist der Befund
([[opencivil.fundament.bauteil#Fundamentbefund|Fundamentbefund]]); die Nachweise ([[opencivil.fundament.nachweise|.nachweise]]) lesen ihn,
und die Kräfte an der Sohle ([[opencivil.fundament.bauteil#Sohlkraefte|Sohlkraefte]]) sind für Grundbruch,
Gleiten und Setzung.


## DIE LASTEN ([[opencivil.fundament.bauteil#Lastkombination|Lastkombination]])

Oben auf dem Fundament, an der Stütze oder Wand: N als Druck, die Momente
M_x und M_y und die Querkräfte V_x und V_y – beim Streifen je Meter, ohne
y. M_x hebt die Pressung am Rand +x wie eine Last, die in +x neben der
Achse steht; V_x wirkt in +x und gibt an der Sohle V_x·h dazu. Eine
Kombination gilt der Tragsicherheit, mit Bemessungswerten, oder dem
Gebrauch.


## DAS GEWICHT

Fundament und Auflast kommen an der Sohle dazu – der Stahlbeton mit seiner
Rohdichte und g = 10 m/s², 25 kN/m³. Je Kombination der Tragsicherheit mit
γ_G,sup = 1.35 und mit γ_G,inf = 1.0 für Grundbruch und Gleiten (SIA
267:2013, 8.5.2.4, (35)) und mit γ_G,inf = 0.90 für das Kippen, einen
Grenzzustand Typ 1 (8.5.3.6; SIA 260:2013, Tabelle 1); im Gebrauch mit 1.0.
Im Beton zählen nur die Lasten der Stütze: Gewicht und Auflast drücken
gleichmässig und heben sich mit ihrer Pressung auf.


## DIE BEWEHRUNG ([[opencivil.fundament.bauteil#Bewehrung|Bewehrung]])

Unten zwei Lagen, x und y, je Ø und Teilung über die ganze Breite (nach
Vorgabe, nicht nachgeschlagen); welche zuunterst liegt, ist eine Wahl –
beim Streifen liegt die Querbewehrung zuunterst. Oben, wo es eine gibt,
dieselbe in beiden Richtungen; ihre statische Höhe misst bis zur Mitte
beider Lagen.


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### Kombinationsart

```python
class Kombinationsart(Wahl)
```

Wofür eine Lastkombination des Fundaments gilt.

- `TRAGSICHERHEIT = ('tragsicherheit', beschriftung(T('Tragsicherheit')), T('Mit den Beme…`
- `GEBRAUCH = ('gebrauch', beschriftung(T('Gebrauch')), T('Quasi-ständig: die Resul…`

### Lastkombination

```python
@dataclass(frozen=True)
class Lastkombination
```

Was oben auf das Fundament wirkt – siehe Dateikopf. Beim Streifen je
Meter: N in kN/m, M_x in kNm/m, V_x in kN/m; M_y und V_y bleiben null.

- `name: str`
- `art: Kombinationsart`
- `N: Groesse`
- `M_x: Groesse = Groesse(0.0, KNM)`
- `M_y: Groesse = Groesse(0.0, KNM)`
- `V_x: Groesse = Groesse(0.0, KN)`
- `V_y: Groesse = Groesse(0.0, KN)`

#### Lastkombination.kennung

```python
@property
def kennung(self) -> str
```

#### Lastkombination.tragsicherheit

```python
@property
def tragsicherheit(self) -> bool
```

### Lastfaktor

```python
class Lastfaktor(Wahl)
```

Mit welchem Lastbeiwert das Gewicht an der Sohle steht.

- `SUP = ('sup', T('ungünstig, γ_G,sup'))`
- `INF = ('inf', T('günstig, γ_G,inf'))`
- `KIPPEN = ('kippen', T('Kippen, γ_G,inf nach Typ 1'))`
- `GEBRAUCH = ('gebrauch', T('Gebrauch'))`

#### Lastfaktor.an_der_sohle

```python
@property
def an_der_sohle(self) -> str
```

Der Satz vor den Kräften an der Sohle – je Stellung ein ganzer.

#### Lastfaktor.zeichen

```python
@property
def zeichen(self) -> str
```

#### Lastfaktor.feld

```python
@property
def feld(self) -> Optional[str]
```

Das Feld, aus dem der Beiwert kommt – im Gebrauch keines.

### _form

```python
def _form(form: Form, seiten: Seiten, streifen: bool) -> List[Feld]
```

Die Masse der Form – je Form, was sie braucht.

### _auflast

```python
def _auflast(form: Form, plattenseiten: Plattenseiten=Plattenseiten.BEIDE) -> List[Feld]
```

Boden über dem Fundament – in einer Bodenplatte nur ausserhalb der
Aussenwand: am Streifen mit der Platte auf einer Seite, jenseits der
Wand; liegt die Platte ringsum oder auf beiden Seiten, keiner
(Benutzer, 2026-12-21).

### _bodenplatte

```python
def _bodenplatte(form: Form) -> List[Feld]
```

Die Platte neben der Vertiefung: ihre Dicke und ihre untere Bewehrung.
Was ihren Schnitt quert, ist die Pressung unter der Sohle jenseits davon
– keine Einzugsfläche (Benutzer, 2026-12-21).

### Bewehrung

```python
@dataclass(frozen=True)
class Bewehrung
```

Die Bewehrung in m – siehe Dateikopf. `a_s` je Meter Breite, in m²/m.

- `phi: Dict[Richtung, float]`
- `s: Dict[Richtung, float]`
- `zuunterst: Richtung`
- `c_u: float`
- `c_R: float`
- `oben: bool = False`
- `phi_o: float = 0.0`
- `s_o: float = 0.0`
- `c_o: float = 0.0`

#### Bewehrung.a_s

```python
def a_s(self, r: Richtung) -> float
```

#### Bewehrung.a_s_oben

```python
@property
def a_s_oben(self) -> float
```

#### Bewehrung.davor

```python
def davor(self, r: Richtung) -> float
```

Der Durchmesser der Lage, die unter der Lage `r` liegt – null, wo sie zuunterst liegt.

#### Bewehrung.d

```python
def d(self, r: Richtung, h_s: float) -> float
```

Die statische Höhe der unteren Lage `r` bei der Höhe `h_s`.

#### Bewehrung.d_mittel

```python
def d_mittel(self, h_s: float) -> float
```

Bis zur Mitte beider unteren Lagen (SIA 262:2025, 4.3.6.2.1).

#### Bewehrung.d_oben

```python
def d_oben(self, h_s: float) -> float
```

Die statische Höhe der oberen Bewehrung: bis zur Mitte ihrer beiden Lagen.

### Stabende

```python
@dataclass(frozen=True)
class Stabende
```

Wie die unteren Stäbe einer Richtung am Rand enden, in m ([[opencivil.fundament.ausbildung|.ausbildung]]):
gerade bis vor den Rand, wo `gerade` die Verankerungslänge `l_bd`
fasst; sonst dort um `schenkel` aufgebogen und, wo auch das nicht
reicht, oben um `oben` weitergeführt. `reicht`: ob es so reicht.

- `richtung: Richtung`
- `l_bd: float`
- `gerade: float`
- `schenkel: float = 0.0`
- `oben: float = 0.0`
- `reicht: bool = True`

### Sohlkraefte

```python
@dataclass(frozen=True)
class Sohlkraefte
```

Was an der Sohle wirkt, für Grundbruch, Gleiten und Setzung: N mit dem
Gewicht, die Momente um die Mitte der Sohle und die Kräfte in ihr, in
N und Nm – beim Streifen je Meter. `e_x`, `e_y` die Ausmitten;
`sigma_m` die mittlere Pressung, im Gebrauch die der Setzung.

- `kombination: str`
- `art: Kombinationsart`
- `faktor: Lastfaktor`
- `gamma_G: float`
- `N: float`
- `M_x: float`
- `M_y: float`
- `T_x: float`
- `T_y: float`
- `B_x: float`
- `B_y: float`

#### Sohlkraefte.e_x

```python
@property
def e_x(self) -> Optional[float]
```

#### Sohlkraefte.e_y

```python
@property
def e_y(self) -> Optional[float]
```

#### Sohlkraefte.sigma_m

```python
@property
def sigma_m(self) -> float
```

### Lastfall

```python
@dataclass
class Lastfall
```

Eine Lastkombination, wie die Prozedur sie an der Sohle findet.

- `kombination: Lastkombination`
- `N: float` – Die Last der Stütze, N.
- `M_x: float` – Ihr Moment an der Sohle, M_x + V_x·h, in Nm.
- `M_y: float`
- `beton: Optional[Pressung]` – Die Pressung aus den Lasten der Stütze – die des Betons.
- `sohle: Dict[Lastfaktor, Sohlkraefte] = field(default_factory=dict)`
- `pressungen: Dict[Lastfaktor, Optional[Pressung]] = field(default_factory=dict)`

#### Lastfall.name

```python
@property
def name(self) -> str
```

#### Lastfall.kennung

```python
@property
def kennung(self) -> str
```

### Fundamentbefund

```python
@dataclass
class Fundamentbefund
```

Was die Prozedur findet: Form, Bewehrung, Gewicht und je Kombination die Sohle.

- `geometrie: Geometrie`
- `bewehrung: Bewehrung`
- `meldungen: List[str] = field(default_factory=list)` – Was an der Form nicht stimmt – dann rechnet nichts weiter.
- `V_F: float = 0.0`
- `G_F: float = 0.0`
- `V_A: float = 0.0`
- `G_A: float = 0.0`
- `M_G: float = 0.0` – Das Moment des Gewichts um die Mitte der Sohle, ohne Beiwert – null, wo es mittig liegt.
- `faelle: List[Lastfall] = field(default_factory=list)`
- `K: Dict[Richtung, float] = field(default_factory=dict)` – Die relative Steifigkeit gegenüber dem Boden, je Richtung ([[opencivil.fundament.ausbildung|.ausbildung]]).
- `stabenden: Dict[Richtung, Stabende] = field(default_factory=dict)` – Wie die unteren Stäbe je Richtung enden – beim Streifen nur quer.
- `hinweise: List[str] = field(default_factory=list)` – Was die Rechnung als Hinweis meldet: die Zusammenfassung zeigt es unter den Nachweisen.

#### Fundamentbefund.bereit

```python
@property
def bereit(self) -> bool
```

#### Fundamentbefund.starr

```python
@property
def starr(self) -> bool
```

Ob das Fundament in jeder Richtung starr ist, K ≥ 0.1 (Kap. 11.3):
so rechnet die Setzung, die es bindet, starr oder schlaff
([[opencivil.projekt.aufbau.fundament]]).

#### Fundamentbefund.G

```python
@property
def G(self) -> float
```

Fundament und Auflast, ohne Beiwert.

#### Fundamentbefund.sohlkraefte

```python
@property
def sohlkraefte(self) -> List[Sohlkraefte]
```

Alle Kräfte an der Sohle, je Kombination und Beiwert – für die Geotechnik.

#### Fundamentbefund.fall

```python
def fall(self, name: str) -> Lastfall
```

### Betonfundament

```python
class Betonfundament(Rechenobjekt)
```

Ein Fundament aus Stahlbeton, fertig für das Rechenwerk – Einzel- oder
Streifenfundament. `vorgaben` je Feld der Vorgaben seine Zahl, wie
sie eingegeben ist; `kombinationen` die Lasten. Mit `boden` kommt
der Baugrund ([[opencivil.fundament.bauteil#Konstanten|BAUGRUND]], M_E) aus diesem Boden statt aus
`vorgaben`: so rechnet die App mit dem Boden unter der Sohle
([[opencivil.projekt.aufbau.fundament]]).

- `STREIFEN = False`
- `WAS = T('Einzelfundament')`

#### Betonfundament.vorgabengruppen

```python
@classmethod
def vorgabengruppen(cls) -> Sequence[Gruppe]
```

#### Betonfundament.baustoffe

```python
@property
def baustoffe(self) -> Sequence[Baustoff]
```

#### Betonfundament.abschnitt

```python
@property
def abschnitt(self) -> Abschnitt
```

#### Betonfundament.platte_minus

```python
@property
def platte_minus(self) -> bool
```

#### Betonfundament.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Was die Rechnung und die Nachweise lesen: alle Vorgaben und die Kennwerte.

#### Betonfundament.geometrie

```python
def geometrie(self, e: Eingaben) -> Geometrie
```

#### Betonfundament.bewehrung

```python
def bewehrung(self, e: Eingaben) -> Bewehrung
```

#### Betonfundament.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Fundamentbefund
```

Die Form geprüft, Gewicht und Sohle gerechnet, die Herleitung
geschrieben – dazu, was gewählt ist statt nachgewiesen
([[opencivil.fundament.ausbildung|.ausbildung]]).

### Einzelfundament

```python
class Einzelfundament(Betonfundament)
```

Ein Einzelfundament unter einer Stütze.

- `STREIFEN = False`
- `WAS = T('Einzelfundament')`

### Streifenfundament

```python
class Streifenfundament(Betonfundament)
```

Ein Streifenfundament unter einer Wand, je Meter.

- `STREIFEN = True`
- `WAS = T('Streifenfundament')`


## Konstanten

- `THEMA = T('Fundament')` – Unter welchem Thema die Herleitung in der Formelsammlung steht.
- `REFERENZ_GAMMA_G = 'SIA 267:2013, 8.5.2.4, (35)'`
- `REFERENZ_GAMMA_KIPPEN = 'SIA 260:2013, 4.4.3.2, Tabelle 1'`
- `BETON = ('f_ck', 'f_ctm', 'f_cd', 'tau_cd', 'E_cm', 'rho_sb')` – Die Kennwerte, die das Fundament von seinen Baustoffen liest.
- `STAHL = ('f_yd', 'f_yk', 'E_s')`
- `FAKTOREN = {Kombinationsart.TRAGSICHERHEIT: (Lastfaktor.SUP, Lastfaktor.INF, Las…` – Mit welchen Beiwerten das Gewicht je Art der Kombination an der Sohle steht.
- `BAUGRUND = Gruppe(T('Baugrund'), _baugrund)` – Der Baugrund unter der Sohle: M_E, für die Steifigkeit. In der App kommt die Zahl aus dem Boden der Schicht unter der Sohle, nicht aus einem Feld ([[opencivil.projekt.fundament]]) – darum für sich.
- `VORGABEN_EINZEL = (Gruppe(T('Form'), lambda form, seiten: _form(form, seiten, False), n…` – Die Vorgaben des Einzelfundaments, je Kasten der Herleitung und Karte der Maske.
- `VORGABEN_STREIFEN = (Gruppe(T('Form'), lambda form, seiten: _form(form, seiten, True), na…` – Die Vorgaben des Streifenfundaments, je Meter.
- `EINHEITEN_DER_LASTEN = {False: (KN, KNM), True: (KN_PRO_M, KNM_PRO_M)}` – Die Einheiten der Lasten je Art: beim Streifen je Meter.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.pressung]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.material.basis]]
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.nachweis.ueberdeckung]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.nachweise]]
- [[opencivil.fundament.uebersicht]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.beispiele_fundament]]
- [[opencivil.projekt.fundament]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.katalogdaten]]
