---
erzeugt: 23e54e912ee3
art: modul
tags: [modul]
---
> [!abstract] opencivil/pfahl/pfahl.py
> ein Einzelpfahl in seinem Baugrund.
> Paket [[opencivil.pfahl]] · [Quelltext](../../opencivil/pfahl/pfahl.py)

## VERANTWORTUNG

Der [[opencivil.pfahl.pfahl#Pfahl|Pfahl]]: Art, Masse und Querschnitt, die Schichten des Baugrunds,
das Grundwasser und die Beiwerte des Widerstands – als Vorgaben im
Rechenwerk, und nur die, die nach den Wahlen gelten ([[opencivil.pfahl.pfahl#Konstanten|VORGABEN]],
[[opencivil.pfahl.pfahl#Konstanten|JE_SCHICHT]]); je Schicht die Zahlen ihres Bodens, eines Materials,
aus ihm ([[opencivil.pfahl.pfahl#aus_dem_boden|aus_dem_boden]]):

* [[opencivil.pfahl.pfahl#Pfahlart|Pfahlart]] – Bohrpfahl aus Stahlbeton oder Mikropfahl mit einem
  Tragglied aus Stahl ([[opencivil.pfahl.pfahl#Tragglied|Tragglied]]) in einem Verpresskörper;
* [[opencivil.pfahl.pfahl#Grundlage|Grundlage]] – worauf der äussere Widerstand R_a,k beruht: auf einer
  Berechnung aus den Schichten, auf Erfahrung oder auf einem Versuch, und
  wie gross der Umrechnungsfaktor η_a darum höchstens ist;
* [[opencivil.pfahl.pfahl#Umrechnung|Umrechnung]] – ob η_a dieser Grenzwert ist oder von Hand kommt;
* [[opencivil.pfahl.pfahl#Spitze|Spitze]] und [[opencivil.pfahl.pfahl#Abscheren|Abscheren]] – ob der Fuss trägt und wie;
* [[opencivil.pfahl.pfahl#Kopf|Kopf]] – ob sich der Kopf frei drehen kann oder eingespannt ist.

Gerechnet wird in den Nachweisen: äusserer Widerstand in
[[opencivil.pfahl.aussen]], innerer in [[opencivil.pfahl.innen]], der
äussere quer zur Achse in [[opencivil.pfahl.quer]], der innere quer in
[[opencivil.pfahl.innen_quer]] – und die Steifigkeit
in [[opencivil.pfahl.steifigkeit]]. Welche Kombination den Pfahl quer
belastet, sagt [[opencivil.pfahl.pfahl#Pfahl.quer_belastet|Pfahl.quer_belastet]].


## TIEFEN

z zählt ab Oberkante Terrain nach unten. Der Kopf liegt in der Tiefe t_K,
der Fuss in t_K + L. Über dem Kopf trägt der Boden nur als Auflast.


## DER DURCHMESSER

Beim Bohrpfahl der des Pfahls – verrohrt aussen an der Verrohrung,
unverrohrt der des Bohrwerkzeugs (SIA 267:2013, 9.5.2.4.7); beim
Mikropfahl der des Verpresskörpers, an dem Mantel und Fuss tragen. Das
Tragglied hat seine eigenen Masse.


## EINHEITEN

SI-Basis.

## Inhalt

### Pfahlart

```python
class Pfahlart(Wahl)
```

Was für ein Pfahl – daran hängen sein Querschnitt und was der Durchmesser meint.

- `BOHRPFAHL = 'bohrpfahl'`
- `MIKROPFAHL = 'mikropfahl'`

#### Pfahlart.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Pfahlart.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Grundlage

```python
class Grundlage(Wahl)
```

Worauf der charakteristische äussere Widerstand R_a,k beruht – und
darum, wie gross der Umrechnungsfaktor η_a höchstens ist
(SIA 267:2013, 9.5.2.2.5). Aus einer Berechnung oder aus Erfahrung kommt
R_a,k aus den Schichten, aus einem Versuch wird er eingegeben.

- `BERECHNUNG = 'berechnung'`
- `ERFAHRUNG = 'erfahrung'`
- `DYNAMISCH = 'dynamisch'`
- `STATISCH = 'statisch'`

#### Grundlage.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Grundlage.erklaerung

```python
@property
def erklaerung(self) -> str
```

#### Grundlage.eta_grenze

```python
@property
def eta_grenze(self) -> float
```

Der Grenzwert von η_a.

#### Grundlage.referenz

```python
@property
def referenz(self) -> str
```

Wo der Grenzwert steht.

#### Grundlage.aus_versuch

```python
@property
def aus_versuch(self) -> bool
```

Ob R_a,k eingegeben wird, statt aus den Schichten zu folgen.

### Umrechnung

```python
class Umrechnung(Wahl)
```

Woher der Umrechnungsfaktor η_a kommt (Benutzer, 2026-11-27): aus der
Grundlage, dann ist er ihr Grenzwert, oder von Hand, höchstens dieser
Grenzwert ([[opencivil.pfahl.pfahl#Konstanten|GRENZWERT_GILT]]). Bis 2026-11-27 war η_a immer eine
Zahl von Hand, Vorgabe 0.7 – auch nach einem statischen Versuch.

- `GRUNDLAGE = 'grundlage'`
- `HAND = 'hand'`

#### Umrechnung.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Umrechnung.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Spitze

```python
class Spitze(Wahl)
```

Ob und wie der Fuss trägt.

- `RECHNEN = 'rechnen'`
- `EINGEBEN = 'eingeben'`
- `KEINE = 'keine'`

#### Spitze.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Spitze.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Abscheren

```python
class Abscheren(Wahl)
```

Wie der Boden am Fuss bricht, drainiert. Das Buch empfiehlt, die
Tragfähigkeitsfaktoren für örtliches Abscheren zu nehmen, mit 2/3 von φ
und c: der volle Spitzendruck stellte sich erst bei grossen Setzungen ein
(Kap. 9.2.7, 12.5).

- `OERTLICH = 'oertlich'`
- `ALLGEMEIN = 'allgemein'`

#### Abscheren.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Abscheren.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Tragglied

```python
class Tragglied(Wahl)
```

Was im Mikropfahl trägt: ein Stahlrohr oder ein Vollstab.

- `ROHR = 'rohr'`
- `STAB = 'stab'`

#### Tragglied.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Tragglied.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Kopf

```python
class Kopf(Wahl)
```

Wie der Pfahlkopf gehalten ist – daran hängt, was eine Querkraft mit ihm macht.

- `FREI = 'frei'`
- `EINGESPANNT = 'eingespannt'`

#### Kopf.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Kopf.erklaerung

```python
@property
def erklaerung(self) -> str
```

### quer_belastet

```python
def quer_belastet(H: float, M: float, kopf: Kopf) -> bool
```

Ob Kräfte am Kopf den Pfahl quer belasten: eine Querkraft, oder ein Moment
am frei drehbaren Kopf – am eingespannten ist das Moment Reaktion.

### Kombination

```python
@dataclass(frozen=True)
class Kombination
```

Eine Einwirkung auf den Pfahlkopf: die Normalkraft, Druck positiv, die
Querkraft und das Moment – das Moment dreht wie die Querkraft, wenn sie
über dem Kopf angreift.

- `name: str`
- `N_Ed: Groesse`
- `H_Ed: Groesse = field(default_factory=lambda: Groesse(0.0, KN))`
- `M_Ed: Groesse = field(default_factory=lambda: Groesse(0.0, KNM))`

#### Kombination.kennung

```python
@property
def kennung(self) -> str
```

### _pfahl

```python
def _pfahl(art: Pfahlart) -> Tuple[Feld, ...]
```

Die Masse – was D meint, hängt an der Art (siehe Dateikopf).

### _aussen

```python
def _aussen(grundlage: Grundlage, umrechnung: Umrechnung) -> Tuple[Feld, ...]
```

η_a: aus der Grundlage fest ihr Grenzwert, von Hand höchstens er – aus
einem Versuch dazu R_a,k selbst.

### _fuss

```python
def _fuss(grundlage: Grundlage, spitze: Spitze) -> Tuple[Feld, ...]
```

Der Spitzendruck, wo er eingegeben wird – aus einem Versuch nie: R_a,k enthält den Fuss.

### _querschnitt

```python
def _querschnitt(art: Pfahlart, tragglied: Tragglied) -> Tuple[Feld, ...]
```

Beim Bohrpfahl die Bewehrung, beim Mikropfahl das Tragglied – dazu η_i.

### aus_dem_boden

```python
def aus_dem_boden(verhalten: Verhalten) -> Tuple[Feld, ...]
```

Die Zahlen, die eine Schicht aus ihrem Boden liest – seine Kennwerte
unter ihrem Namen ([[opencivil.geotechnik.boden#Bodenwert|Bodenwert]]): die
Raumlasten über und unter dem Wasser, drainiert φ'_k und c'_k,
undrainiert s_u,k ([[opencivil.geotechnik.verhalten#Verhalten.festigkeiten|Verhalten.festigkeiten]]), und der Steifemodul.
Bis 2026-12-18 Vorgaben der Schicht, mit einer Raumlast für beide
Seiten des Wassers.

### _mantel

```python
def _mantel(verhalten: Verhalten, mantel: Mantel) -> Tuple[Feld, ...]
```

Eingegeben q_s,k selbst, gerechnet die Beiwerte nach dem Verhalten.

### Pfahl

```python
@dataclass
class Pfahl(Rechenobjekt)
```

Siehe Dateikopf.

- `WAS = T('Pfahl')`
- `name: str`
- `praefix: str`
- `art: Pfahlart`
- `D: Groesse`
- `L: Groesse`
- `t_K: Groesse` – Die Tiefe des Pfahlkopfs unter Terrain.
- `t_w: Groesse` – Die Tiefe des höchsten Grundwasserspiegels unter Terrain.
- `wasser: Baustoff` – Das Grundwasser, eine Flüssigkeit: seine Raumlast γ_w rechnet der Pfahl aus ihr ([[opencivil.geotechnik.wasser]]). Bis 2026-11-27 eine Zahl.
- `schichten: Sequence[Pfahlschicht]`
- `grundlage: Grundlage`
- `umrechnung: Umrechnung`
- `eta_a: Groesse` – η_a von Hand – aus der Grundlage gilt ihr Grenzwert ([[opencivil.pfahl.pfahl#_aussen|_aussen]]).
- `R_ak: Groesse`
- `R_ak_zug: Groesse` – R_a,k aus einem Versuch, auf Druck und auf Zug – nur dann.
- `spitze: Spitze`
- `abscheren: Abscheren`
- `q_b: Groesse` – Der Spitzendruck, charakteristisch – eingegeben.
- `eta_i: Groesse`
- `stahl: Baustoff` – Die Längsbewehrung des Bohrpfahls, das Tragglied des Mikropfahls.
- `beton: Optional[Baustoff]` – Der Beton des Bohrpfahls – beim Mikropfahl trägt nur der Stahl.
- `n: Groesse`
- `phi_l: Groesse`
- `c: Groesse`
- `phi_w: Groesse`
- `s_w: Groesse` – Bohrpfahl: Zahl und Durchmesser der Längsstäbe, Überdeckung, Durchmesser und Ganghöhe der Wendel.
- `tragglied: Tragglied`
- `d_a: Groesse`
- `t_r: Groesse`
- `dt: Groesse` – Mikropfahl: Aussendurchmesser und Wanddicke des Tragglieds, Abrostung aussen.
- `kopf: Kopf`
- `t_red: Groesse` – Bis in diese Tiefe unter Terrain wächst die Bettung quer von null an.
- `eta_tr: Groesse` – Der Umrechnungsfaktor des äusseren Widerstands quer zur Achse.
- `definitionen: Dict[str, WertDef] = field(default_factory=dict, init=False)`
- `berechnungen: List[Berechnung] = field(default_factory=list, init=False)`

#### Pfahl.abschnitt

```python
@property
def abschnitt(self) -> Abschnitt
```

Ueberschrift, unter der der Pfahl in der Herleitung steht.

#### Pfahl.bohrpfahl

```python
@property
def bohrpfahl(self) -> bool
```

#### Pfahl.quer_belastet

```python
def quer_belastet(self, k: Kombination) -> bool
```

Ob eine Kombination den Pfahl quer belastet ([[opencivil.pfahl.pfahl#Pfahl.quer_belastet|quer_belastet]]).

#### Pfahl.fuss_traegt

```python
@property
def fuss_traegt(self) -> bool
```

Ob der Fuss trägt: nach der Wahl «Fuss» – mit R_a,k aus einem Versuch
immer, der Versuch hat den ganzen Pfahl belastet.

#### Pfahl.baustoffe

```python
@property
def baustoffe(self) -> Tuple[Baustoff, ...]
```

Keine eigenen – Beton und Stahl meldet das Projekt an.

#### Pfahl.stoffe

```python
@property
def stoffe(self) -> Tuple[Baustoff, ...]
```

Die Baustoffe des Querschnitts: Beton und Stahl beim Bohrpfahl, Stahl beim Mikropfahl.

#### Pfahl.profil

```python
def profil(self, e: Eingaben) -> Profil
```

Die Schichten und das Wasser als Zahlen, aus den Eingaben eines
Nachweises: je Schicht ihr Boden über dem Wasser feucht, darunter
gesättigt – bis 2026-12-18 mit einer Raumlast für beide.

#### Pfahl._vorgaben

```python
def _vorgaben(self) -> Iterator[Tuple[str, str, Feld, Union[Groesse, Tuple[Baustoff, str]]]]
```

Je Zahl, die nach den Wahlen gilt: ihre Gruppe – die der Schichten
zusammen «Schicht» –, ihr Kasten in der Herleitung, ihr Feld und
woher sie kommt: ihre Grösse oder, bei einer Zahl des Bodens einer
Schicht, der Boden und sein Kennwert ([[opencivil.pfahl.pfahl#aus_dem_boden|aus_dem_boden]]). Im
Kasten einer Schicht stehen sie nach der Dicke.

#### Pfahl.kurznamen

```python
def kurznamen(self, *gruppen: str) -> List[str]
```

Die Kurznamen der Vorgaben, die gelten – aus den genannten Gruppen, ohne
Angabe aus allen. Die Schichten heissen zusammen «Schicht».


## Konstanten

- `ETA_I_HOECHSTENS = 0.9` – Wie gross der Umrechnungsfaktor des inneren Widerstands höchstens ist – nur mit verlässlicher Prüfung der Integrität (SIA 267:2013, 9.5.2.4.9).
- `ETA_I_REGEL = 0.8` – Ohne diese Prüfung, in der Regel (SIA 267:2013, 9.5.2.4.4, (51)).
- `ADHAESION = T('am Bohrpfahl etwa 0.6 in weichem, 0.9 in steifem Ton')` – Wie gross die Adhäsion α undrainiert etwa ist – am Feld und in der Hilfe ([[opencivil.pfahl.hilfe]]).
- `GRENZWERT_GILT = T('Der Grenzwert gilt, wenn R_a,k sehr zuverlässig bestimmt ist; sons…` – Wann der Grenzwert von η_a gilt – am Schalter, in der Maske und in der Herleitung (SIA 267:2013, 9.5.2.2.6).
- `_VERSUCH = 'SIA 267:2013, 9.4.4.1.3, 9.4.4.1.6'` – R_a,k aus einem Versuch: der kleinste gemessene Wert.
- `_ABROSTUNG = Feld('dt', '\\Delta t', MM, T('Abrostung aussen'), 1, 'SIA 267:2013, …`
- `VORGABEN = (Gruppe(T('Pfahl'), _pfahl, nach=('art',)), Gruppe(T('Grundwasser'), …` – Die Vorgaben des Pfahls, je Kasten der Herleitung und Karte der Maske ([[opencivil.core.vorgaben]]) – je nur, was nach den Wahlen gilt.
- `_FESTIGKEIT = {'phi_k': Feld('phi_k', "\\varphi'_k", GRAD, T('Reibungswinkel der #,…` – Je Kennwert der Festigkeit seine Zahl in der Schicht; welche gelten, sagt das Verhalten.
- `JE_SCHICHT = (Gruppe(SCHICHT, lambda: (Feld('d', 'd', M, T('Dicke der #'), 2, besc…` – Die Vorgaben jeder Schicht, je mit ihrer Nummer – in der Herleitung ein Kasten je Schicht, in der Maske eine Karte. Die Gruppen teilen sich beide; ihre Titel sagen der Maske nur, wo die Wahl des Bodens und die Schalter für Verhalten und Mantel stehen. Im Kasten der Herleitung stehen nach der Dicke die Zahlen des Bodens ([[opencivil.pfahl.pfahl#aus_dem_boden|aus_dem_boden]]).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.profil]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.buch]]

## Gebraucht von

- [[opencivil.pfahl.achse]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.hilfe]]
- [[opencivil.pfahl.innen]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.quer]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.pfahl.uebersicht]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.pfahldaten]]
