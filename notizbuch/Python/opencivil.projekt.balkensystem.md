---
erzeugt: 95fa23d06b49
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/balkensystem.py
> ein 2D-Balkensystem, wie die Oberflaeche es beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/balkensystem.py)

## VERANTWORTUNG

Der [[opencivil.projekt.balkensystem#BalkensystemEintrag|BalkensystemEintrag]]: ein ebener Rahmen aus Knoten und Linien,
Lagern und Lasten, mit seinen Materialien, Querschnitten, Lastfaellen und
Kombinationen
– als speicherbare Datenklasse wie die Querschnittsanalyse
([[opencivil.projekt.querschnittsanalyse]]). Was es mit dem
3D-Balkensystem teilt – zeichnen ohne Oberflaeche, teilen, umkehren, die
Felder eines Querschnitts –, steht in [[opencivil.projekt.staebe]].
Gerechnet wird in [[opencivil.stabwerk]].


## ZUERST GEOMETRIE

Gezeichnet werden Knoten und Linien. Eine Linie ist ein Stab, sobald sie
einen Querschnitt hat; sie kann daneben – oder statt dessen – ein
Linienlager sein, quer und laengs je frei, fest oder federnd. Ein Knoten
wird zum Lager durch ein [[opencivil.projekt.balkensystem#LagerEintrag|LagerEintrag]] an ihm, nicht durch ein Feld
am Knoten: das Zeichenfenster fuehrt Knoten zusammen und legt neue an, und
ein Feld daran ginge dabei verloren.


## LASTEN AN IHREN ELEMENTEN

Eine Last auf einem Stab steht an seiner Linie (`lasten`), mit dem
Lastfall, zu dem sie gehoert. So bleibt sie bei der Linie, wenn diese
kopiert, geteilt, geloescht oder rueckgaengig gemacht wird. Eine Last an
einem Knoten ist – wie ein Lager – ein eigener Eintrag an ihm. Jede Last
hat eine eigene Kennung (`P1`): im Zeichenfenster laesst sie sich fuer sich
waehlen und loeschen (Benutzer, 2026-10-23). Eine verteilte Last liegt immer
auf der ganzen Linie, eine Einzellast und ein Einzelmoment an einer Stelle
in Prozent der Linie ab ihrem Anfang.


## KOORDINATEN UND EINHEITEN

x nach rechts, z nach oben, in m; Stellen auf einem Stab in % seiner Laenge
ab seinem Anfang. Querschnittsmasse in mm, A in mm², I in 10⁶ mm⁴. Lasten in kN, kN/m,
kNm und kNm/m; Federn in kN/m und kNm/rad, Bettung in kN/m². Umgerechnet
wird beim Bauen.


## VORZEICHEN

Eine Kraftlast ist positiv in ihrer Richtung: «senkrecht» nach unten,
«waagrecht» nach rechts, «quer» zur gestrichelten Faser, «laengs» vom Anfang
zum Ende. Momente drehen im Gegenuhrzeigersinn ([[opencivil.stabwerk.eben]]).

## Inhalt

### Lagerhalt

```python
class Lagerhalt(Wahl)
```

Wie ein Lager oder Linienlager je Richtung haelt: frei, fest oder mit
einer Feder – an einer Linie heisst sie Bettung. Bis 2026-12-11 standen
hier nur die Woerter, und die Oberflaeche fuehrte sie mit ihren
Beschriftungen noch einmal.

- `FREI = ('frei', T('frei'))`
- `FEST = ('fest', T('fest'))`
- `FEDER = ('feder', T('Feder'))`

#### Lagerhalt.an_linie

```python
@property
def an_linie(self) -> str
```

Wie sie an einer Linie heisst: die Feder dort ist eine Bettung.

### federfeld

```python
def federfeld(heisst: str, einheit: Einheit) -> Any
```

Das Feld einer Feder: Lager in kN/m und kNm/rad, Bettung in kN/m je m
Stab – nie negativ. Null nimmt das Feld an, frei heisst die Richtung
damit nicht: eine Feder ohne Steifigkeit meldet das System.

### Knotenlastart

```python
class Knotenlastart(Wahl)
```

Was fuer eine Last an einem Knoten liegt: eine Kraft oder ein Moment –
was auf einem Stab eine Einzellast oder ein Einzelmoment ist
([[opencivil.projekt.balkensystem#Knotenlastart.auf_stab|auf_stab]]), in deren Einheit. An einem Stab liegt jede
[[opencivil.stabwerk.modell#Lastart|Lastart]]. Bis 2026-11-20 war die Art ein Text, und die
Oberflaeche las Einheit und Bild von Hand aus ihm: was nicht «kraft»
hiess, war im Feld ein Moment, was nicht «moment» hiess, in Liste und
Zeichnung eine Kraft.

Dazu, nur an einem Knoten, ein Lager, das sich verschiebt oder dreht –
eine Setzung etwa ([[opencivil.projekt.balkensystem#Knotenlastart.zwang|zwang]]; Benutzer, 2026-12-17): in mm, positiv
in Pfeilrichtung wie eine Kraft, und in rad, positiv im
Gegenuhrzeigersinn wie ein Moment. Es wirkt, wo ein Lager in dieser
Richtung haelt, fest oder mit einer Feder; sonst meldet es das System.

- `KRAFT = ('kraft', T('Kraft'))`
- `MOMENT = ('moment', T('Moment'))`
- `VERSCHIEBUNG = ('verschiebung', T('Lagerverschiebung'))`
- `VERDREHUNG = ('verdrehung', T('Lagerverdrehung'))`

#### Knotenlastart.auf_stab

```python
@property
def auf_stab(self) -> Optional[Lastart]
```

Was dieselbe Last auf einem Stab ist – an einer Stelle, nicht
verteilt. Ein Lager, das sich bewegt, gibt es nur an einem Knoten.

#### Knotenlastart.zwang

```python
@property
def zwang(self) -> bool
```

Ob ein Lager sich verschiebt oder dreht – statt einer Kraft oder eines Moments.

#### Knotenlastart.dreht

```python
@property
def dreht(self) -> bool
```

Ob sie um eine Achse wirkt, wie ein Moment – sonst entlang einer Richtung.

#### Knotenlastart.einheit

```python
@property
def einheit(self) -> Einheit
```

kN oder kNm: die ihrer Last auf einem Stab ([[opencivil.projekt.balkensystem#Konstanten|EINHEIT_DER_LAST]]);
ein Lager verschiebt sich in mm und dreht sich in rad.

#### Knotenlastart.vorgabe

```python
@property
def vorgabe(self) -> Optional[float]
```

Womit eine neue beginnt: ein Lager, das sich bewegt, mit 1 mm oder
1 rad (Benutzer, 2026-12-17); eine Kraft und ein Moment wie die Last
auf einem Stab.

### Profilachse

```python
class Profilachse(Wahl)
```

Um welche Achse ein Stahlprofil sich im Rahmen biegt: um `y`, die
starke – der Steg liegt in der Ebene des Rahmens –, oder um `z`.

- `Y = ('y', T('um y, die starke Achse'))`
- `Z = ('z', T('um z, die schwache Achse'))`

#### Profilachse.kurz

```python
@property
def kurz(self) -> str
```

Fuer den Schalter – der lange Name steht in seinem Titel.

#### Profilachse.traegheit

```python
@property
def traegheit(self) -> str
```

Der Kurzname des Traegheitsmoments der Profilform, das dann `I` ist.

### SystemknotenEintrag

```python
@dataclass
class SystemknotenEintrag(Beschreibung)
```

Ein Punkt des Systems, in m.

- `kennung: str = ''`
- `x: float = bereich(0.0, heisst='x', einheit=M)`
- `z: float = bereich(0.0, heisst='z', einheit=M)`

### StablastEintrag

```python
@dataclass
class StablastEintrag(MitHerkunft, Beschreibung)
```

Eine Last auf einem Stab, in einem Lastfall – in der Einheit ihrer Art
([[opencivil.projekt.balkensystem#Konstanten|EINHEIT_DER_LAST]]). Eine verteilte liegt auf der ganzen Linie:
`wert_a` am Anfang, `wert_b` am Ende, leer: wie `wert_a`.
Einzellast und Einzelmoment stehen bei `stelle`, in % der Linie ab
ihrem Anfang (Benutzer, 2026-10-23).

- `kennung: str = ''`
- `lastfall: str = ''`
- `art: Lastart = Lastart.LINIENLAST`
- `richtung: Lastrichtung = Lastrichtung.SENKRECHT`
- `wert_a: float = bereich(10.0, heisst='Wert am Anfang')`
- `wert_b: Optional[float] = bereich(None, heisst='Wert am Ende')`
- `stelle: float = bereich(50.0, heisst=T('Stelle'), einheit=PROZENT, ab=0.0, bis=100.0)`
- `projiziert: bool = False` – Senkrecht und waagrecht je Meter Projektion statt je Meter Stab.
- `aus: StabAusSchneeWindEintrag = teil(StabAusSchneeWindEintrag, heisst=T('Schnee und Wind'))` – Woher der Wert einer Linienlast kommt. Kommt er aus der App «Schnee und Wind», gelten Wert, Richtung und Projektion von dort, nicht die hier.

#### StablastEintrag.aus_schnee_wind

```python
@property
def aus_schnee_wind(self) -> bool
```

#### StablastEintrag.verteilt

```python
@property
def verteilt(self) -> bool
```

### SystemlinieEintrag

```python
@dataclass
class SystemlinieEintrag(Beschreibung)
```

Eine Linie des Systems: ein Stab, wenn sie einen Querschnitt hat; dazu,
oder ohne Stab, ein Linienlager quer und laengs.

- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''`
- `querschnitt: str = ''` – Kennung des Querschnitts im System (`Q1`); leer: kein Stab, nur eine Linie.
- `material: str = ''` – Kennung eines Materials des Systems (`M1`) – oder [[opencivil.projekt.staebe#Konstanten|MATERIAL_DES_QUERSCHNITTS]]: das Material, das eine Platte oder Querschnittsanalyse als Querschnitt mitbringt.
- `gelenk_anfang: bool = False`
- `gelenk_ende: bool = False`
- `quer: str = einer_von(Lagerhalt, 'frei')`
- `k_quer: float = federfeld(T('Bettung quer'), KN_PRO_M2)`
- `laengs: str = einer_von(Lagerhalt, 'frei')`
- `k_laengs: float = federfeld(T('Bettung längs'), KN_PRO_M2)`
- `lasten: List[StablastEintrag] = field(default_factory=list)`

#### SystemlinieEintrag.stab

```python
@property
def stab(self) -> bool
```

Ob die Linie traegt – sie hat einen Querschnitt.

### LagerEintrag

```python
@dataclass
class LagerEintrag(Beschreibung)
```

Ein Lager an einem Knoten: je Richtung frei, fest oder Feder.

- `kennung: str = ''`
- `knoten: str = ''`
- `x: str = einer_von(Lagerhalt, 'fest')`
- `k_x: float = federfeld(T('Federsteifigkeit k_x'), KN_PRO_M)`
- `z: str = einer_von(Lagerhalt, 'fest')`
- `k_z: float = federfeld(T('Federsteifigkeit k_z'), KN_PRO_M)`
- `phi: str = einer_von(Lagerhalt, 'frei')`
- `k_phi: float = federfeld(T('Federsteifigkeit k_φ'), KNM_PRO_RAD)`

### KnotenlastEintrag

```python
@dataclass
class KnotenlastEintrag(Beschreibung)
```

Eine Last an einem Knoten, in einem Lastfall: eine Kraft mit Richtung
oder ein Moment – oder ein Lager, das sich verschiebt oder dreht. Ihre
Kennung zaehlt mit denen der Stablasten (`P1`).

- `kennung: str = ''`
- `knoten: str = ''`
- `lastfall: str = ''`
- `art: Knotenlastart = Knotenlastart.KRAFT`
- `richtung: Lastrichtung = einer_von(KNOTENRICHTUNGEN, Lastrichtung.SENKRECHT)`
- `wert: float = bereich(10.0, heisst=T('Wert'))` – kN, kNm, mm oder rad, nach der Art ([[opencivil.projekt.balkensystem#Knotenlastart.einheit|Knotenlastart.einheit]]); ohne Grenze wie jede Last.

### StabmaterialEintrag

```python
@dataclass
class StabmaterialEintrag(Beschreibung)
```

Ein Material der Staebe (Benutzer, 2026-10-24): ein Beton, Baustahl oder Holz
des Projekts (`stoff`) – E und Dichte von ihm, siehe
[[opencivil.stabwerk.rechnung#Konstanten|STABKENNWERTE]] – oder ein eigenes
mit `E` und `rho` von Hand.

- `IM_ORT = T('Material')`
- `kennung: str = ''`
- `art: str = einer_von(STABMATERIALARTEN, 'beton')`
- `stoff: str = materialfeld(*AUS_DEM_PROJEKT, wirkt=wenn('art', *AUS_DEM_PROJEKT))` – Die Kennung des Betons, Baustahls oder Holzes im Projekt (`b1`, `st1`, `h1`), von der Art `art` – nicht bei `eigen`. Es wirkt auch, wo es gerade keinen Stab traegt: wer es loescht, liesse es ins Leere zeigen, und spaetestens die naechste Aenderung machte daraus einen Fehler beim Rechnen.
- `name: str = ''` – Wie ein eigenes heisst; ein Beton, Baustahl oder Holz heisst wie im Projekt.
- `E: float = bereich(EIGENES_MATERIAL['E'], heisst=T('E-Modul E'), einheit=N_PRO_M…` – N/mm² – nur bei `eigen`; zu Beginn E_cm des ersten Betons ([[opencivil.projekt.balkensystem#Konstanten|EIGENES_MATERIAL]]).
- `rho: float = bereich(EIGENES_MATERIAL['rho'], heisst=T('Dichte ρ'), einheit=KG_PRO…` – kg/m³, fuer das Eigengewicht – nur bei `eigen`; zu Beginn die des Stahlbetons.

### StabquerschnittEintrag

```python
@dataclass
class StabquerschnittEintrag(StabquerschnittBasis)
```

Ein Querschnitt der Staebe in der Ebene: ein Stahlprofil biegt sich um `achse`.

- `KENNWERTE = EBEN`
- `achse: Profilachse = Profilachse.Y`

#### StabquerschnittEintrag.biegeachse

```python
@property
def biegeachse(self) -> Optional[Profilachse]
```

Um welche Achse sich das Profil biegt: `achse` – keine, wo die Wahl
nichts aendert. Ein Rundrohr, ein quadratisches Rohr, Vierkant- und
Rundstahl sehen um 90 Grad gedreht gleich aus
([[opencivil.stahlprofile.lage#drehbar|drehbar]]), ihr I_y ist ihr I_z:
dort steht kein Schalter, und der Bericht nennt keine Achse (Benutzer,
2026-11-27). Bis dahin bog sich ein Rundrohr «um y, die starke Achse».

### StatikdiagrammEintrag

```python
@dataclass
class StatikdiagrammEintrag(Beschreibung)
```

Ein Diagramm der Statik-Analyse (Benutzer, 2026-10-23): ein Fall und was
es von ihm zeigt. Gerechnet wird damit nichts – das System rechnet jeden
Fall; die Liste sagt nur, welche Diagramme rechts stehen.

- `IM_ORT = T('Diagramm')`
- `fall: str = ''` – Die Kennung eines Lastfalls (`LF1`) oder einer Kombination (`LK1`) – oder eine Umhuellende ([[opencivil.stabwerk.umhuellende#Umfang|Umfang]]).
- `groesse: str = einer_von(DIAGRAMMGROESSEN, 'M')`
- `auswahl: List[str] = field(default_factory=list)` – Nur bei der Umhuellenden aus eigener Wahl: die Kennungen ihrer Kombinationen.

### BalkensystemEintrag

```python
@dataclass
class BalkensystemEintrag(MitStaeben, MitEinwirkungen, BauteilEintrag)
```

Ein ebener Rahmen: Knoten, Linien, Lager, Lasten, Querschnitte, Lastfaelle, Kombinationen.

Ohne Regeln, die das ganze Projekt aufhielten: was an einem System nicht
stimmt – auch zwei Faelle gleichen Namens –, steht in seinen Meldungen
([[opencivil.projekt.balkensystem#BalkensystemEintrag|modell]]), und die anderen Bauteile rechnen weiter.

- `BEZEICHNUNG = T('Balkensystem')`
- `STAMM = T('System')`
- `kennung: str`
- `name: str`
- `knoten: List[SystemknotenEintrag] = field(default_factory=list)`
- `linien: List[SystemlinieEintrag] = field(default_factory=list)`
- `lager: List[LagerEintrag] = field(default_factory=list)`
- `knotenlasten: List[KnotenlastEintrag] = field(default_factory=list)`
- `stabmaterialien: List[StabmaterialEintrag] = field(default_factory=list)`
- `querschnitte: List[StabquerschnittEintrag] = field(default_factory=list)`
- `lastfaelle: List[EinwirkungsfallEintrag] = field(default_factory=list)`
- `kombinationen: List[ArtkombinationEintrag] = field(default_factory=list)`
- `automatisch: bool = False` – Ob sich dazu alle Kombinationen nach SIA 260 selbst bilden ([[opencivil.projekt.einwirkungen|einwirkungen]]).
- `diagramme: List[StatikdiagrammEintrag] = field(default_factory=list)`
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.
- `ACHSEN = ('x', 'z')`
- `LAGERFELDER = ('x', 'z', 'phi')`
- `LINIENLAGER = ('quer', 'laengs')`
- `LAGERARTEN = LAGERARTEN`
- `NEUE_DIAGRAMME = ('M', 'V', 'N')`
- `LAUFRICHTUNGEN = ((1.0, 0.0), (0.0, -1.0))` – Nach rechts, steht sie senkrecht, nach unten: so liegt die gestrichelte Faser einer neuen Linie unten bzw. links (Benutzer, 2026-10-24). Wohin die Faser zeigt, legt der Kern ([[opencivil.stabwerk.raumstab#achsen_eben|achsen_eben]]); ein Test prueft beides zusammen.
- `KNOTEN = SystemknotenEintrag`
- `LINIE = SystemlinieEintrag`
- `LAGER = LagerEintrag`
- `STABLAST = StablastEintrag`
- `KNOTENLAST = KnotenlastEintrag`
- `MATERIAL = StabmaterialEintrag`
- `QUERSCHNITT = StabquerschnittEintrag`
- `DIAGRAMM = StatikdiagrammEintrag`
- `TEILE = stabteile(LINIE, LAGER, KNOTENLAST, MATERIAL, QUERSCHNITT)`

#### BalkensystemEintrag._kehrt_um

```python
def _kehrt_um(self, last: StablastEintrag) -> bool
```

Die gestrichelte Faser liegt nach dem Umkehren auf der anderen Seite:
eine Kraft quer oder laengs kehrt mit ihr um. Senkrecht, waagrecht und
Momente – sie drehen im Gegenuhrzeigersinn – aendern sich nicht.

#### BalkensystemEintrag.stahlprofil

```python
def stahlprofil(self, name: str, profil: str, achse: str='y') -> StabquerschnittEintrag
```

Ein Stahlprofil aus der Tabelle, «HEB 300» – gebogen um `achse`, y die starke.


## Konstanten

- `EIGENES_MATERIAL = {k.kurzname: wert for k, wert in zip((E_MODUL, DICHTE, SCHUBMODUL), s…` – Womit ein eigenes Material anfaengt: mit den Werten des ersten Betons eines Projekts ([[opencivil.material.beton#Konstanten|ERSTER_BETON]], C25/30), aus seiner Vorlage gerechnet – E = E_cm, ρ = ρ_sb, im Raum G = G_cm – und gerundet wie im Bericht (Benutzer, 2026-11-20; bis dahin die Werte eines Baustahls, E = 200 000 N/mm² und ρ = 7850 kg/m³).
- `EINHEIT_DER_LAST = {Lastart.LINIENLAST: KN_PRO_M, Lastart.EINZELLAST: KN, Lastart.MOMENT…` – Die Einheit jeder Last auf einem Stab in der Beschreibung, nach ihrer Art; an einem Knoten die derselben Last auf einem Stab ([[opencivil.projekt.balkensystem#Knotenlastart.einheit|Knotenlastart.einheit]]). Umgerechnet wird beim Bauen, mit diesen.
- `KNOTENRICHTUNGEN = (Lastrichtung.SENKRECHT, Lastrichtung.WAAGRECHT)` – Wohin eine Kraft an einem Knoten zeigt – nur senkrecht oder waagrecht.
- `STABMATERIALARTEN = (*(art.value for art in STABARTEN), 'eigen')` – Was ein Material des Systems ist: ein Beton, Baustahl oder Holz des Projekts – E und Dichte von ihm, nicht zu aendern – oder ein eigenes mit E und Dichte von Hand (Benutzer, 2026-10-24; Baustahl seit 2026-11-15). Betonstahl ist keines: aus ihm ist kein Stab ([[opencivil.stabwerk.rechnung#Konstanten|STABARTEN]]).
- `AUS_DEM_PROJEKT = STABMATERIALARTEN[:-1]` – Die Arten, die ein Material des Systems aus dem Projekt nimmt – alle ausser «eigen».
- `DIAGRAMMGROESSEN = ('N', 'V', 'M', 'verschiebung', 'verdrehung', 'lagerkraefte')` – Was ein Diagramm der Statik-Analyse zeigt: je Stab den Verlauf einer Schnittgroesse oder der Verdrehung, das verschobene System oder die Lagerkraefte. N, V, M wie im Raum und in der Tabelle der Grenzwerte – bis 2026-11-19 stand M zuerst.
- `LAGERARTEN = {'gelenkig': ('fest', 'fest', 'frei'), 'verschieblich': ('frei', 'fes…` – Die Vorwahlen eines Lagers – je Richtung frei oder fest.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.material.basis]]
- [[opencivil.material.beton]]
- [[opencivil.projekt.aus_schnee_wind]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.staebe]]
- [[opencivil.stabwerk.eben]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stahlprofile.lage]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.systemkatalog]]
