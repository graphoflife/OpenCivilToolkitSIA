---
erzeugt: d3c0d4e3184d
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/staebe.py
> der Baukasten eines Stabwerks, eben und im Raum.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/staebe.py)

## VERANTWORTUNG

Was das 2D- und das 3D-Balkensystem gleich tun ([[opencivil.projekt.staebe#MitStaeben|MitStaeben]]):
Knoten an gleichen Koordinaten zusammenfuehren; Linien, Lager, Materialien,
Querschnitte, Lasten und Diagramme ohne Oberflaeche anlegen; eine Linie
finden, messen, teilen und umkehren. Die Vorsilben und Namen der Teile
stehen in einer Tafel wie bei den Bauteilen in der Ebene ([[opencivil.projekt.staebe#stabteile|stabteile]]).
Welche Klassen die Teile haben und wie die Achsen heissen, sagt die
Beschreibung, die ihn nimmt
([[opencivil.projekt.balkensystem#BalkensystemEintrag|BalkensystemEintrag]],
[[opencivil.projekt.balkensystem3d#Balkensystem3dEintrag|Balkensystem3dEintrag]]). Bis
2026-11-15 stand er im 2D-Balkensystem allein.


## GEOMETRIE FUER SICH

Das Balkensystem analytisch
([[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|BalkensystemAnalytischEintrag]])
hat weder Material noch Querschnitt. Es nimmt nur den Teil, der von Knoten,
Linien, Lagern und Lasten handelt ([[opencivil.projekt.staebe#MitStabnetz|MitStabnetz]]), und rechnet mit
genauen Bruechen statt mit Kommazahlen: wie eine gespeicherte Zahl zur
Zahl wird, mit der er rechnet, und zurueck, sagt jede Beschreibung selbst
([[opencivil.projekt.staebe#MitStabnetz._zahl|MitStabnetz._zahl]], [[opencivil.projekt.staebe#MitStabnetz._gespeichert|MitStabnetz._gespeichert]]).


## TEILEN UND UMKEHREN

Die Lasten gehen mit ihrer Linie. Beim Teilen liegt eine verteilte Last
danach auf beiden Haelften, mit dem Wert an der Schnittstelle; eine
Einzellast bleibt, wo sie steht. Beim Umkehren bleiben die Lasten, wo sie
wirken: ihre Stellen gespiegelt, Anfangs- und Endwert getauscht, und eine
Richtung, die an der Linie haengt, mit umgekehrtem Vorzeichen – welche,
sagt die Beschreibung ([[opencivil.projekt.staebe#MitStaeben|MitStaeben._kehrt_um]]).


## QUERSCHNITTE

Ein Querschnitt der Staebe ist in beiden Systemen nach Vorlage, ein
Stahlprofil aus der Tabelle, mit Kennwerten von Hand oder aus einer Platte
oder Querschnittsanalyse des Projekts ([[opencivil.projekt.staebe#StabquerschnittBasis|StabquerschnittBasis]]);
welche Kennwerte, sagt das System. Seit 2026-11-18 nimmt ihn auch das
3D-Balkensystem aus einer Platte oder Analyse (Benutzer: «genau gleich,
einfach einmal in 3D»).

## Inhalt

### Querschnittsart

```python
class Querschnittsart(Wahl)
```

Woher die Kennwerte eines Stabquerschnitts kommen. Aufgeloest wird die
Art einmal, im Aufbau: je Art eine Klasse
([[opencivil.stabwerk.stabquerschnitt]]).

- `VORLAGE = ('vorlage', T('nach Vorlage'))`
- `PROFIL = ('profil', T('ein Stahlprofil aus der Tabelle'))`
- `KENNWERTE = ('kennwerte', T('Kennwerte von Hand'))`
- `PLATTE = ('platte', T('aus einer Platte'))`
- `ANALYSE = ('analyse', T('aus einer Querschnittsanalyse'))`

#### Querschnittsart.kurz

```python
@property
def kurz(self) -> str
```

Fuer den Schalter und die Zeile des Querschnitts – der lange Name
steht im Titel des Schalters. «QS Analyse», nicht «Analyse»: im
Balkensystem heisst auch die Statik-Analyse so (Benutzer, 2026-11-16).
Ohne «Aus»: der Schalter steht unter «A und I aus» (Benutzer,
2026-11-18).

#### Querschnittsart.quelle

```python
@property
def quelle(self) -> Optional['Quelle']
```

Das Bauteil des Projekts, aus dem er seine Werte nimmt – keines bei
einer Form ([[opencivil.projekt.staebe#Konstanten|QUELLEN]]).

#### Querschnittsart.aus_bauteil

```python
@property
def aus_bauteil(self) -> bool
```

Ob er ein Bauteil des Projekts nimmt, eine Platte oder eine
Querschnittsanalyse. Nur dann bringt er ein Material mit, den Beton
des Bauteils, und nur dann hat er ein E_eq – eine
Momenten-Kruemmungs-Linie mit ihrer Bewehrung, bei einer Platte immer
in x-Richtung, Zug unten (Benutzer, 2026-10-24). Einer nach Vorlage,
aus der Tabelle oder von Hand ist nur eine Form.

### Quelle

```python
@dataclass(frozen=True)
class Quelle
```

Das Bauteil des Projekts, aus dem ein Querschnitt seine Werte nimmt
([[opencivil.projekt.staebe#Querschnittsart.quelle|Querschnittsart.quelle]]). Bis 2026-12-11 stand jede Angabe dazu
in einer eigenen Tafel, und die Oberflaeche schrieb sie nach: fuenfmal
«ist es eine Platte?», und was keine war, galt als Analyse.

- `feld: str` – Das Feld des Querschnitts mit der Kennung des Bauteils: `platte`.
- `art: str` – Die Bauteilart, ihr Name im Aufbau ([[opencivil.projekt.aufbau#Bauteilart|name]]).
- `heisst: str` – Wie eines in Meldungen heisst: «Platte».
- `moment: str` – Wie das Moment zieht, bei dem das E_eq des Querschnitts gilt ([[opencivil.projekt.staebe#ModulEintrag|ModulEintrag]]).

### ModulEintrag

```python
@dataclass
class ModulEintrag(Beschreibung, JeMaterial)
```

Wie das E_eq eines Querschnitts aus einer Platte oder Querschnittsanalyse
entsteht: bei `N` und `M`, Zug positiv und `M > 0` mit Zug unten –
auf der gestrichelten Faser des Stabs, im Raum an der Seite +z, wo M_y
zieht; bei einer Platte immer in x-Richtung, und `M` zieht unten
(Benutzer, 2026-10-24). Gerechnet wie eine Momenten-Kruemmungs-Linie
ihrer Spannung-Dehnung-Analyse, mit Kriechzahl, Werten je Material und
Rechenart je Beton wie dort (Benutzer, 2026-10-23, je Material
2026-11-20, je Beton 2026-11-25).

- `N: float = bereich(0.0, heisst='N für E_eq', einheit=KN)`
- `M: float = bereich(0.0, heisst='M für E_eq', einheit=KNM)`
- `kriechzahl: float = bereich(0.0, heisst=T('Kriechzahl φ'), ab=0.0)`
- `werkstoffsaetze: Dict[str, Werkstoffsatz] = je_material(Werkstoffsatz.BEMESSUNG)`
- `rechenarten: Dict[str, Rechenart] = je_material(Rechenart.PARABEL, FASERARTEN)`

### StabquerschnittBasis

```python
@dataclass
class StabquerschnittBasis(Beschreibung)
```

Ein Querschnitt der Staebe: nach Vorlage mit Massen in mm (`masse`),
ein Stahlprofil aus der Tabelle (`profil`), mit Kennwerten von Hand
(`kennwerte`) oder aus einer Platte oder Querschnittsanalyse des
Projekts (`platte`, `analyse`). E und G kommen vom Material des
Stabs; nimmt der das Material des Querschnitts, sagt `e_modul`, welches E.

Jede Art hat ihre eigenen Felder: wer umschaltet, setzt nur `art`, und
nach dem Zurueckschalten stehen die alten Zahlen wieder da (Benutzer,
2026-11-19). Bis dahin teilten sich die Arten `masse` und `bezug`,
und die Oberflaeche raeumte beim Umschalten ab, was [[opencivil.projekt.staebe#StabquerschnittBasis.fehler|fehler]] sonst
abwies – dreimal nachgebessert.

- `IM_ORT = T('Querschnitt')`
- `KENNWERTE: ClassVar[Tuple[Kennwert, ...]]` – Die Kennwerte von Hand, wie die Rechnung sie nimmt – mit ihrer Grenze.
- `kennung: str = ''`
- `name: str = ''`
- `art: Querschnittsart = einer_von(tuple(Querschnittsart), Querschnittsart.VORLAGE)`
- `vorlage: str = einer_von((v.schluessel for v in qs.VORLAGEN), qs.RECHTECK.schluessel)`
- `masse: Dict[str, float] = field(default_factory=dict)` – Die Masse der Vorlage in mm – was fehlt, gilt mit ihrer Vorgabe.
- `kennwerte: Dict[str, float] = field(default_factory=dict)` – `A` in mm², Traegheitsmomente in 10⁶ mm⁴ – welche, sagt [[opencivil.projekt.staebe#StabquerschnittBasis|KENNWERTE]].
- `profil: str = 'IPE 300'` – Der Name des Stahlprofils ([[opencivil.stahlprofile.tabelle]]), aus Vollstahl mit seinen Massen: «FL 100 x 10». Kein Wahlfeld, damit die Meldung nicht alle Profile aufzaehlt: einen Namen, der nicht geht, meldet der Aufbau mit dem Grund, wie eine Platte, die es nicht gibt.
- `platte: str = ''` – Die Kennung der Platte, aus der er kommt.
- `analyse: str = ''` – Die Kennung der Querschnittsanalyse, aus der er kommt.
- `e_modul: str = einer_von(E_MODULE, 'e0')` – Welches E ein Stab hat, der das Material dieses Querschnitts nimmt: `e0` – E_cm seines Betons – oder `e_eq`, wie `eq` sagt. Ein Material bringt nur einer aus einer Platte oder Analyse mit; bei einer Form wartet die Wahl, bis er zurueckschaltet.
- `eq: ModulEintrag = teil(ModulEintrag, heisst='E_eq')` – Wie das E_eq entsteht – es gilt nur bei `e_modul = "e_eq"`.

#### StabquerschnittBasis.neu

```python
@classmethod
def neu(cls, *, sprache: str='de') -> 'StabquerschnittBasis'
```

Ein frischer Querschnitt, wie die Oberflaeche ihn anlegt: ein Rechteck
mit seinen Vorgaben. Er benennt nichts, `sprache` gilt nicht.

#### StabquerschnittBasis.bezug

```python
@property
def bezug(self) -> str
```

Die Kennung der Platte oder Analyse, aus der er kommt – leer bei einer Form.

#### StabquerschnittBasis.biegeachse

```python
@property
def biegeachse(self) -> Optional[Any]
```

Um welche Achse sich ein Profil im ebenen Rahmen biegt, eine
[[opencivil.projekt.balkensystem#Profilachse|Profilachse]] – hier keine:
im Raum biegt es sich um beide.

#### StabquerschnittBasis.stabvorlage

```python
def stabvorlage(self) -> qs.Stabvorlage
```

#### StabquerschnittBasis.masse_mit_vorgaben

```python
def masse_mit_vorgaben(self) -> Dict[str, float]
```

Die Masse der Vorlage – was fehlt, mit ihrer Vorgabe.

#### StabquerschnittBasis.fehler

```python
def fehler(self) -> Optional[str]
```

Was an Massen, Kennwerten oder der Wahl nicht geht – `None`, wenn
alles geht. Ohne gewaehlte Platte oder Analyse rechnet der Querschnitt
nicht, das Projekt schon – bis 2026-11-19 scheiterte daran das ganze
Projekt, gleich nach dem Umschalten, und die Oberflaeche zeigte weiter
die Werte der vorherigen Art.

#### StabquerschnittBasis.regeln

```python
def regeln(self, wo: str) -> Iterator[ProjektFehler]
```

Was an Massen oder Kennwerten falsch ist ([[opencivil.projekt.staebe#StabquerschnittBasis._widerspruch|_widerspruch]]) –
vor dem Rechnen und am Feld, bevor es eine Zahl nimmt
(`eintrag_pruefen` im Dienst). Ein Kennwert, der noch fehlt, ist
nicht falsch: er gilt als null, und der Querschnitt sagt es am Ort
([[opencivil.projekt.staebe#StabquerschnittBasis.fehler|fehler]]), waehrend das System ohne ihn rechnet. Bis
2026-12-11 sah das erst das Bauen, und das Feld kannte die Grenzen
aus einer eigenen Angabe.

#### StabquerschnittBasis._widerspruch

```python
def _widerspruch(self, kennwerte: Mapping[str, float]) -> Optional[str]
```

Was an Massen oder an `kennwerte` nicht geht – `None`, wenn
alles geht. Ein Mass, das die Vorlage nicht kennt, ist ein
Tippfehler: bis 2026-10-16 stand `B=500` still da, und gerechnet
wurde mit b = 300.

### netzteile

```python
def netzteile(linie: type, lager: type, knotenlast: type) -> Tuple[Teilart, ...]
```

Die Teile eines gezeichneten Stabwerks mit Kennung ([[opencivil.projekt.staebe#MitStabnetz|MitStabnetz.TEILE]]),
aus den Klassen seiner Art – eben, im Raum und analytisch mit denselben
Vorsilben und Namen. Im Zeichenfenster sind es Linien, Lager und Lasten
an Knoten; eine Last auf einer Linie zaehlt mit diesen und hat ihre
Vorsilbe ([[opencivil.projekt.staebe#MitStabnetz.teile_der|MitStabnetz.teile_der]]). Bis 2026-12-11 schrieben Kern
und Seite die Vorsilben je selbst, an 13 und an 9 Stellen.

### stabteile

```python
def stabteile(linie: type, lager: type, knotenlast: type, material: type, querschnitt: type) -> Tuple[Teilart, ...]
```

Die Teile eines Stabwerks mit Material und Querschnitt
([[opencivil.projekt.staebe#MitStaeben|MitStaeben.TEILE]]): die des gezeichneten Netzes
([[opencivil.projekt.staebe#netzteile|netzteile]]), dazu Materialien und Querschnitte, die man nicht
zeichnet.

### MitStabnetz

```python
class MitStabnetz
```

Der Baukasten eines gezeichneten Stabwerks ohne Material und
Querschnitt – fuer eine Beschreibung mit `knoten`, `linien`,
`lager`, `knotenlasten` und `diagramme`. Die Klassen ihrer Teile,
die Achsen und die Arten der Lager stehen in ihr als Klassenattribute;
wie sie ihre Zahlen speichert, sagen [[opencivil.projekt.staebe#MitStabnetz._zahl|_zahl]] und
[[opencivil.projekt.staebe#MitStabnetz._gespeichert|_gespeichert]] (siehe Dateikopf).

- `BEZEICHNUNG: str`
- `ACHSEN: Tuple[str, ...]` – Wie die Koordinaten eines Knotens heissen – `("x", "z")` in der Ebene.
- `LASTEN = ('linien.lasten', 'knotenlasten')` – Wo seine Lasten stehen ([[opencivil.projekt.faelle#MitFaellen|LASTEN]]).
- `LAGERFELDER: Tuple[str, ...]` – Die Richtungen eines Lagers, in der Folge der Vorwahlen in [[opencivil.projekt.staebe#MitStabnetz|LAGERARTEN]] – Felder des Lagers wie des Lagers im Rechenkern.
- `LAGERARTEN: Mapping[str, Tuple[str, ...]]` – Die Vorwahlen eines Lagers – je Richtung frei oder fest.
- `LINIENLAGER: Tuple[str, ...]` – Die Richtungen eines Linienlagers – Felder der Linie wie des Stabs im Rechenkern.
- `NEUE_DIAGRAMME: Tuple[str, ...]` – Was ein frisches System von der GZT zeigt – dazu die Verschiebung im Gebrauch.
- `LAUFRICHTUNGEN: Tuple[Tuple[float, ...], ...]` – Wohin eine neue Linie laeuft, wie herum sie auch gezeichnet ist: in die erste dieser Richtungen, auf der sie nicht senkrecht steht. Keine: wie gezeichnet. Die Oberflaeche legt danach Anfang und Ende.
- `TEILE: Tuple[Teilart, ...]` – Die Arten seiner Teile mit Kennung, gebaut aus den Klassen unten ([[opencivil.projekt.staebe#stabteile|stabteile]]).
- `KNOTEN: type`
- `LINIE: type`
- `LAGER: type`
- `STABLAST: type`
- `KNOTENLAST: type`
- `DIAGRAMM: type`
- `STELLE_GANZ: Any = 100.0` – Wo eine Last am Ende ihrer Linie steht: bei 100 % – im Balkensystem analytisch bei 1, die Stelle ist dort ein Anteil der Laenge.
- `name: str`
- `knoten: List[Any]`
- `linien: List[Any]`
- `lager: List[Any]`
- `knotenlasten: List[Any]`
- `diagramme: List[Any]`

#### MitStabnetz._zahl

```python
def _zahl(self, wert: Any) -> Any
```

Eine gespeicherte Zahl – eine Koordinate, ein Lastwert, eine Stelle
–, wie gerechnet wird: hier als Kommazahl.

#### MitStabnetz._gespeichert

```python
def _gespeichert(self, zahl: Any) -> Any
```

Eine gerechnete Zahl, wie sie gespeichert wird – hier, wie sie ist.

#### MitStabnetz._mal

```python
def _mal(self, wert: Any, faktor: int) -> Any
```

Eine gespeicherte Zahl mal 1 oder -1 – mal 1 bleibt sie, wie sie
dasteht: ein «0.25» wird nicht zu «1/4».

#### MitStabnetz.wo

```python
@property
def wo(self) -> str
```

Wie das System in einer Meldung heisst: «Balkensystem 'Rahmen'».

#### MitStabnetz.linie_von

```python
def linie_von(self, kennung: str) -> Any
```

#### MitStabnetz.enden

```python
def enden(self, linie: Any) -> Tuple[Punkt, Punkt]
```

Anfang und Ende einer Linie, in den Zahlen, mit denen gerechnet wird ([[opencivil.projekt.staebe#MitStabnetz._zahl|_zahl]]).

#### MitStabnetz.laenge

```python
def laenge(self, linie: Any) -> float
```

#### MitStabnetz.anteil_auf

```python
def anteil_auf(self, kennung: str, punkt: Sequence[Any]) -> Any
```

Wo ein Punkt auf einer Linie liegt, als Anteil ihrer Laenge ab dem
Anfang – auf die Linie gelotet. Im Balkensystem analytisch genau:
ein Bruch, auch auf einer schraegen Linie.

#### MitStabnetz.netz

```python
def netz(self) -> Netz
```

#### MitStabnetz._neuer_knoten

```python
def _neuer_knoten(self, kennung: str, *lage: Any) -> Any
```

Ein neuer Knoten an `lage`, in den Zahlen, mit denen gerechnet wird.

#### MitStabnetz.teile_der

```python
def teile_der(self, art: Teilart) -> List[Any]
```

Die Teile einer Art – bei den Lasten auch die auf den Linien: sie
zaehlen mit denen an Knoten und tragen dieselbe Vorsilbe.

#### MitStabnetz._neue_kennung

```python
def _neue_kennung(self, liste: str) -> str
```

Die Kennung eines neuen Teils der Liste `liste` – eine Last: `knotenlasten`.

#### MitStabnetz._gelesen

```python
def _gelesen(self, cls: type, roh: Dict[str, Any], liste: str, neben: Sequence[Any]) -> Any
```

Ein neues Element der Liste `liste` aus `roh`, gelesen wie aus der
Datei – und gemeldet, wie die Datei es nennte: «L3», «Material
'Beton'» ([[opencivil.projekt.meldung#element_ort|element_ort]]). `neben` sind
die Elemente, zu denen es kommt.

#### MitStabnetz.linie

```python
def linie(self, von: Ort, bis: Ort, **felder: Any) -> Any
```

Eine Linie von `von` nach `bis` – weitere Felder wie die Klasse der Linien.

#### MitStabnetz.lager_an

```python
def lager_an(self, ort: Ort, art: str='gelenkig', **felder: Any) -> Any
```

Ein Lager – eine der [[opencivil.projekt.staebe#MitStabnetz|LAGERARTEN]], einzelne Felder darueber.

#### MitStabnetz.diagramm

```python
def diagramm(self, fall: Any, groesse: str, **felder: Any) -> Any
```

Ein Diagramm der Statik-Analyse – `fall` ein Lastfall, eine
Kombination oder, wo das System sie hat, eine Umhuellende
([[opencivil.stabwerk.umhuellende#Umfang|Umfang]]).

#### MitStabnetz.stablast

```python
def stablast(self, lastfall: Any, linie: Any, art: Lastart=Lastart.LINIENLAST, wert: Any=None, **felder: Any) -> Any
```

Eine Last auf einer Linie – `wert` ist `wert_a`, ohne ihn die
Vorgabe der Klasse; Felder wie die Klasse der Stablasten.

#### MitStabnetz.knotenlast

```python
def knotenlast(self, lastfall: Any, ort: Ort, wert: Any=None, **felder: Any) -> Any
```

Eine Last an einem Knoten – eine Kraft oder, `art="moment"`, ein
Moment; `art="verschiebung"` oder `"verdrehung"` ein Lager, das
sich bewegt. Ohne `wert` die Vorgabe der Klasse; Felder wie sie.

#### MitStabnetz.teilen_bei

```python
def teilen_bei(self, kennung: str, anteil: Any) -> Any
```

Teilt eine Linie bei `anteil` ihrer Laenge ab dem Anfang (0.5: in
der Mitte) – siehe [[opencivil.projekt.staebe#MitStabnetz._geteilt|_geteilt]]. Gibt die neue zweite Haelfte
zurueck.

#### MitStabnetz._geteilt

```python
def _geteilt(self, linie: Any, anteil: Any, schnitt: Sequence[Any]) -> Any
```

Teilt `linie` bei `anteil` ihrer Laenge, am Punkt `schnitt`: sie
endet dort, und eine neue laeuft weiter zum alten Ende – mit ihren
Eigenschaften. Die Lasten gehen mit: eine verteilte liegt danach auf
beiden Haelften, mit dem Wert an der Schnittstelle, die auf der
zweiten mit einer eigenen Kennung; eine Einzellast bleibt dort, wo
sie steht, ihre Stelle bezogen auf die neue Haelfte. Das Gelenk am
Ende wandert mit ans neue Ende; an der Schnittstelle ist die Linie
durchlaufend.

#### MitStabnetz.umkehren

```python
def umkehren(self, kennung: str) -> None
```

Tauscht Anfang und Ende einer Linie, mit ihren Gelenken. Die Lasten
bleiben, wo sie wirken: ihre Stellen gespiegelt, Anfangs- und Endwert
getauscht, und mit umgekehrtem Vorzeichen, wo ihre Richtung an der
Linie haengt ([[opencivil.projekt.staebe#MitStabnetz._kehrt_um|_kehrt_um]]).

#### MitStabnetz._kehrt_um

```python
def _kehrt_um(self, last: Any) -> bool
```

Ob eine Last ihr Vorzeichen wechselt, wenn ihre Linie umgekehrt wird.

### MitStaeben

```python
class MitStaeben(MitStabnetz)
```

Der Baukasten eines Stabwerks mit Material und Querschnitt – fuer eine
Beschreibung mit dazu `stabmaterialien` und `querschnitte`: das 2D-
und das 3D-Balkensystem.

- `MATERIAL: type`
- `QUERSCHNITT: type`
- `stabmaterialien: List[Any]`
- `querschnitte: List[Any]`

#### MitStaeben.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> Any
```

Ein frisches System, wie der Benutzer es angelegt bekommt: ohne
Knoten, Linie, Lager und Querschnitt (Benutzer, 2026-10-19), aber mit
den Lastfaellen Eigengewicht – es kommt von selbst –, Auflast und
Nutzlast, die beiden ohne Last; die Kombinationen bilden sich selbst
(Benutzer, 2026-12-22; bis dahin GZT, «GZT günstig» und GZG von Hand).
Dazu die Diagramme [[opencivil.projekt.staebe#MitStaeben|NEUE_DIAGRAMME]] als Umhuellende der
Tragsicherheit und die Verschiebung im seltenen Lastfall mit der
Nutzlast, und das
Material M1, ein Beton – der erste des
Projekts, damit ein gezeichneter Stab gleich eines hat
([[opencivil.projekt.materialfelder#ersten_setzen|ersten_setzen]]).

#### MitStaeben.linie

```python
def linie(self, von: Ort, bis: Ort, *, querschnitt: Any=None, material: Any=None, **felder: Any) -> Any
```

Eine Linie von `von` nach `bis` – ein Stab, sobald `querschnitt`
und `material` dastehen: ein Material des Systems ([[opencivil.projekt.staebe#MitStaeben.beton|beton]],
[[opencivil.projekt.staebe#MitStaeben.baustahl|baustahl]], [[opencivil.projekt.staebe#MitStaeben.eigenes_material|eigenes_material]]). Weitere Felder wie die
Klasse der Linien.

#### MitStaeben.beton

```python
def beton(self, beton: Any) -> Any
```

Das Material des Systems aus einem Beton des Projekts (Eintrag oder
Kennung) – das schon da ist, sonst ein neues. Ein Beton, der noch
keinen gewaehlt hat wie M1 eines frischen Systems ([[opencivil.projekt.staebe#MitStaeben.neu|neu]]),
bekommt diesen.

#### MitStaeben.baustahl

```python
def baustahl(self, stahl: Any) -> Any
```

Das Material des Systems aus einem Baustahl des Projekts – siehe [[opencivil.projekt.staebe#MitStaeben.beton|beton]].

#### MitStaeben.holz

```python
def holz(self, holz: Any) -> Any
```

Das Material des Systems aus einem Holz des Projekts – siehe [[opencivil.projekt.staebe#MitStaeben.beton|beton]].

#### MitStaeben.eigenes_material

```python
def eigenes_material(self, name: str, **werte: float) -> Any
```

Ein eigenes Material des Systems – E in N/mm², die Dichte in kg/m³, Felder wie seine Klasse.

#### MitStaeben.querschnitt

```python
def querschnitt(self, name: str, vorlage: str=qs.RECHTECK.schluessel, **masse: float) -> Any
```

Ein Querschnitt nach Vorlage – Masse in mm, was fehlt nach ihrer Vorgabe.

#### MitStaeben.stahlprofil

```python
def stahlprofil(self, name: str, profil: str, **felder: Any) -> Any
```

Ein Stahlprofil aus der Tabelle, «HEB 300» – Felder wie die Klasse der Querschnitte.

#### MitStaeben.querschnitt_mit_kennwerten

```python
def querschnitt_mit_kennwerten(self, name: str, **kennwerte: float) -> Any
```

Ein Querschnitt mit Kennwerten von Hand – A in mm², Traegheitsmomente in 10⁶ mm⁴.

#### MitStaeben.querschnitt_aus

```python
def querschnitt_aus(self, name: str, art: str, bezug: Any, *, E_eq: Optional[Mapping[str, Any]]=None) -> Any
```

Ein Querschnitt aus einer Platte (`platte`) oder einer
Querschnittsanalyse (`analyse`). Ein Stab «gemäss Querschnitt»
rechnet mit `E_eq` – Felder wie [[opencivil.projekt.staebe#ModulEintrag|ModulEintrag]], etwa
`{"M": 80}` – mit ihrem aequivalenten E-Modul.

#### MitStaeben.bezuege

```python
def bezuege(self) -> List[str]
```

Die Platten und Querschnittsanalysen, deren Querschnitt ein Stab
nimmt, und die Gebäude, aus denen eine Last kommt.

#### MitStaeben.teilen

```python
def teilen(self, kennung: str, stelle: float) -> Any
```

Teilt eine Linie bei `stelle` m ab ihrem Anfang – siehe
[[opencivil.projekt.staebe#MitStabnetz._geteilt|_geteilt]].


## Konstanten

- `Punkt = Tuple[float, ...]` – Ein Punkt in m, mit so vielen Koordinaten, wie das System Achsen hat.
- `QUELLEN = {Querschnittsart.PLATTE: Quelle('platte', 'platte', T('Platte'), T('b…` – Je Art eines Querschnitts aus einem Bauteil, woraus sie ihre Werte nimmt.
- `E_MODULE = ('e0', 'e_eq')` – Womit ein Stab rechnet, der das Material seines Querschnitts nimmt: E₀, das E_cm des Betons, den der Querschnitt mitbringt, oder das E_eq der Platte oder Querschnittsanalyse bei N und M (Benutzer, 2026-10-24). Einen E-Modul von Hand hat ein Querschnitt nicht mehr – den hat ein eigenes Material.
- `MATERIAL_DES_QUERSCHNITTS = 'querschnitt'` – Das Material einer Linie, das ihr Querschnitt mitbringt: der Beton der Platte oder der Querschnittsanalyse (Benutzer, 2026-10-23). Es kann keine Kennung eines Materials sein – die beginnen mit «M» und einer Zahl.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.projekt.aus_schnee_wind]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.netz]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.querschnitte]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stabwerk.umhuellende]]
- [[opencivil.stahlprofile.tabelle]]

## Gebraucht von

- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem3d]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.web.dienst]]
- [[opencivil.web.systemkatalog]]
