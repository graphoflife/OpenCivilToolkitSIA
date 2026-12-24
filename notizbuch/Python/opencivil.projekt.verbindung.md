---
erzeugt: 7f3f7e8a36d9
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung.py
> Verbindungen, wie die Oberflaeche sie beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung.py)

## VERANTWORTUNG

Der [[opencivil.projekt.verbindung#VerbindungEintrag|VerbindungEintrag]] als speicherbare Datenklasse: was verbunden
wird – die Profile und ihre Stähle, das Holz, der Beton –, die Art der Verbindung und
die Kombinationen. Die Masse je Art stehen in einem eigenen Teil unter dem
Namen der Art ([[opencivil.projekt.artteil#Artteil|Artteil]]), die Schrauben oder Stabdübel darin in einem
weiteren: ein Wechsel der Art deutet so keine Zahl um, und eine Art kann
mehrere Schraubenbilder haben (Plan vom 2026-12-22). Gerechnet wird in
[[opencivil.verbindungen]].


## DIE VORGABEN (nach Vorgabe, nicht vom Benutzer)

Ein IPE 300 an einer HEA 200, ein Fahnenblech von 10 mm mit drei Schrauben
M20 8.8 in Regelabständen und Kehlnähten von 6 mm, das Gelenk «beides»
(Benutzer, 2026-12-22), V = 100 kN. Ein Holz von 160 × 240 mm an einem
Schlitzblech von 8 mm mit 3 × 4 Stabdübeln ⌀12 aus S235 in Regelabständen, eines
von 120 × 200 mm zwischen zwei Blechen von 8 mm mit 2 × 3 Bolzen M16 4.6.
Eine HEB 200 auf einer Fussplatte 300 × 300 × 25 mm, 30 mm Mörtel mit
f_ck = 50 N/mm² und ein Beton von 1.2 × 1.2 × 0.5 m; die Reibung mit μ = 0.20
hält V, sonst eine Knagge HEB 100 von 130 mm. Ein L 80 × 80 × 8 mit drei M20
8.8 an einem Knotenblech von 10 mm, unter 45° zur Naht. Eine Stirnplatte von
10 mm mit 2 × 3 M20 8.8, 110 mm über den Steg, und Kehlnähten von 4 mm.

## Inhalt

### VerbindungskombinationEintrag

```python
@dataclass
class VerbindungskombinationEintrag(Beschreibung)
```

Was die Verbindung überträgt, als Bemessungswerte der Tragsicherheit.

- `IM_ORT = T('Kombination')`
- `name: str`
- `V: float = bereich(100.0, heisst=T('Querkraft V'), einheit=KN)`
- `N: float = bereich(0.0, heisst=T('Normalkraft N'), einheit=KN)` – Zug ist positiv.
- `M: float = bereich(0.0, heisst=T('Moment M'), einheit=KNM)` – Mit Zug unten positiv – nur, wo die Art ein Moment trägt.
- `stossartig: bool = False` – Nur beim Holz: ob die Einwirkung stossartig ist.
- `aktiv: bool = True` – Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen.

#### VerbindungskombinationEintrag.fuer_den_kern

```python
def fuer_den_kern(self) -> Verbindungskombination
```

### nur_i_profile

```python
def nur_i_profile(namen: Iterable[str], wo: str) -> Iterator[ProjektFehler]
```

Jedes Profil gibt es, und es hat einen Steg zwischen zwei Flanschen.

### nur_winkel

```python
def nur_winkel(name: str, wo: str) -> Iterator[ProjektFehler]
```

Den Winkel gibt es.

### SchraubenbildEintrag

```python
@dataclass
class SchraubenbildEintrag(Beschreibung)
```

Die Schrauben eines Anschlusses: welche, wie viele und wie sie stehen.

- `VORGABEN = VORGABEN_SCHRAUBEN`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8`
- `fuge: Scherfuge = Scherfuge.GEWINDE`
- `reihen: int = bereich(3, heisst=T('Schrauben übereinander'), ab=2, bis=12)`
- `spalten: Spalten = Spalten.EINE`
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `p_1: float = bereich(60.0, heisst=T('Abstand p_1'), einheit=MM, ueber=0.0)`
- `p_2: float = bereich(60.0, heisst=T('Abstand p_2'), einheit=MM, ueber=0.0)`
- `e_1: float = bereich(40.0, heisst=T('Randabstand e_1'), einheit=MM, ueber=0.0)`
- `e_2: float = bereich(40.0, heisst=T('Randabstand e_2'), einheit=MM, ueber=0.0)`
- `e_T: float = bereich(40.0, heisst=T('Randabstand e_T'), einheit=MM, ueber=0.0)`

### TraegerendeEintrag

```python
@dataclass
class TraegerendeEintrag(Beschreibung)
```

Was am Ende eines Trägers wegfällt.

- `VORGABEN = traegerende.VORGABEN`
- `ausklinkung: Ausklinkung = Ausklinkung.KEINE`
- `l_A: float = bereich(100.0, heisst=T('Länge l_A'), einheit=MM, ueber=0.0)`
- `h_o: float = bereich(40.0, heisst=T('Tiefe h_o'), einheit=MM, ueber=0.0)`
- `h_u: float = bereich(40.0, heisst=T('Tiefe h_u'), einheit=MM, ueber=0.0)` – Nur gebraucht, wo auch unten ausgeklinkt ist.

### FahnenblechEintrag

```python
@dataclass
class FahnenblechEintrag(Artteil)
```

Die Masse eines Fahnenblechs, mit seinen Schrauben.

- `VORGABEN = VORGABEN_BLECH`
- `anschluss: Anschluss = Anschluss.STUETZENFLANSCH`
- `gelenk: Gelenk = Gelenk.BEIDES`
- `lage: Blechlage = Blechlage.MITTE`
- `t: float = bereich(10.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=30.0)` – Bis 30 mm: so bleibt die Klemmdicke auch mit einer M12 unter 5 · d (SIA 263:2013, 6.2.6.3).
- `g: float = bereich(10.0, heisst=T('Spalt g'), einheit=MM, ab=0.0)`
- `a: float = bereich(6.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `a_o: float = bereich(50.0, heisst=T('Abstand a_o'), einheit=MM, ab=0.0)` – Von der Oberkante des Trägers zum Blech – nur mit eigener Lage gebraucht.
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `schrauben: SchraubenbildEintrag = teil(SchraubenbildEintrag, heisst=T('Schrauben'))`
- `traegerende: TraegerendeEintrag = teil(TraegerendeEintrag, heisst=T('Ende des Trägers'))`

#### FahnenblechEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### FahnenblechEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit Profilen, die es gibt ([[opencivil.projekt.verbindung#FahnenblechEintrag.regeln_der_art|regeln_der_art]]).

#### FahnenblechEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### FahnenblechEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### SchraubenpaareEintrag

```python
@dataclass
class SchraubenpaareEintrag(Beschreibung)
```

Schrauben in zwei Spalten, beidseits eines Stegs.

- `VORGABEN = am_ende.VORGABEN_SCHRAUBEN`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8`
- `fuge: Scherfuge = Scherfuge.GEWINDE`
- `reihen: int = bereich(3, heisst=T('Schrauben übereinander'), ab=2, bis=12)`
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `w: float = bereich(110.0, heisst=T('Abstand w'), einheit=MM, ueber=0.0)`
- `p_1: float = bereich(60.0, heisst=T('Abstand p_1'), einheit=MM, ueber=0.0)`
- `e_1: float = bereich(40.0, heisst=T('Randabstand e_1'), einheit=MM, ueber=0.0)`
- `e_2: float = bereich(40.0, heisst=T('Randabstand e_2'), einheit=MM, ueber=0.0)`

### StirnplatteEintrag

```python
@dataclass
class StirnplatteEintrag(Artteil)
```

Die Masse einer kurzen Stirnplatte, mit ihren Schrauben.

- `VORGABEN = am_ende.VORGABEN_PLATTE`
- `anschluss: Auflage = Auflage.STUETZENFLANSCH`
- `lage: Blechlage = Blechlage.MITTE`
- `t: float = bereich(10.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=30.0)`
- `a: float = bereich(4.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `a_o: float = bereich(50.0, heisst=T('Abstand a_o'), einheit=MM, ab=0.0)` – Von der Oberkante des Trägers zur Platte – nur mit eigener Lage gebraucht.
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `schrauben: SchraubenpaareEintrag = teil(SchraubenpaareEintrag, heisst=T('Schrauben'))`
- `traegerende: TraegerendeEintrag = teil(TraegerendeEintrag, heisst=T('Ende des Trägers'))`

#### StirnplatteEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### StirnplatteEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit Profilen, die es gibt ([[opencivil.projekt.verbindung#StirnplatteEintrag.regeln_der_art|regeln_der_art]]).

#### StirnplatteEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### StirnplatteEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### SchraubenspalteEintrag

```python
@dataclass
class SchraubenspalteEintrag(Beschreibung)
```

Schrauben übereinander, in jedem Schenkel eines Winkels dieselben.

- `VORGABEN = am_winkel.VORGABEN_SCHRAUBEN`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8`
- `fuge: Scherfuge = Scherfuge.GEWINDE`
- `reihen: int = bereich(3, heisst=T('Schrauben übereinander'), ab=2, bis=12)`
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `p_1: float = bereich(60.0, heisst=T('Abstand p_1'), einheit=MM, ueber=0.0)`
- `e_1: float = bereich(40.0, heisst=T('Randabstand e_1'), einheit=MM, ueber=0.0)`

### WinkelanschlussEintrag

```python
@dataclass
class WinkelanschlussEintrag(Artteil)
```

Die Masse eines Winkelanschlusses, mit seinen Schrauben.

- `VORGABEN = am_winkel.VORGABEN_WINKEL`
- `anschluss: Auflage = Auflage.STUETZENFLANSCH`
- `winkel: str = 'L 100 x 100 x 10'`
- `schenkel: am_winkel.Stegschenkel = am_winkel.Stegschenkel.LANG` – Nur bei einem ungleichschenkligen Winkel gebraucht.
- `winkelzahl: am_winkel.Winkelzahl = am_winkel.Winkelzahl.ZWEI`
- `lage: Blechlage = Blechlage.MITTE`
- `w_1: float = bereich(55.0, heisst=T('Wurzelmass w_1'), einheit=MM, ueber=0.0)`
- `w_2: float = bereich(55.0, heisst=T('Wurzelmass w_2'), einheit=MM, ueber=0.0)`
- `g: float = bereich(10.0, heisst=T('Spalt g'), einheit=MM, ab=0.0)`
- `a_o: float = bereich(50.0, heisst=T('Abstand a_o'), einheit=MM, ab=0.0)` – Von der Oberkante des Trägers zum Winkel – nur mit eigener Lage gebraucht.
- `schrauben: SchraubenspalteEintrag = teil(SchraubenspalteEintrag, heisst=T('Schrauben'))`
- `traegerende: TraegerendeEintrag = teil(TraegerendeEintrag, heisst=T('Ende des Trägers'))`

#### WinkelanschlussEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### WinkelanschlussEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit Profilen und einem Winkel, die es gibt ([[opencivil.projekt.verbindung#WinkelanschlussEintrag.regeln_der_art|regeln_der_art]]).

#### WinkelanschlussEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### WinkelanschlussEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### SchraubenreiheEintrag

```python
@dataclass
class SchraubenreiheEintrag(Beschreibung)
```

Eine Reihe Schrauben längs eines Stabs.

- `VORGABEN = am_knoten.VORGABEN_SCHRAUBEN`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8`
- `fuge: Scherfuge = Scherfuge.GEWINDE`
- `anzahl: int = bereich(3, heisst=T('Schrauben hintereinander'), ab=2, bis=10)` – Ab zwei: um eine einzige dreht sich der Stab.
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `p_1: float = bereich(60.0, heisst=T('Abstand p_1'), einheit=MM, ueber=0.0)`
- `e_1: float = bereich(40.0, heisst=T('Randabstand e_1'), einheit=MM, ueber=0.0)`
- `e_K: float = bereich(40.0, heisst=T('Randabstand e_K'), einheit=MM, ueber=0.0)`

### KnotenblechEintrag

```python
@dataclass
class KnotenblechEintrag(Artteil)
```

Ein Stab an seinem Knotenblech, mit den Schrauben.

- `VORGABEN = am_knoten.VORGABEN_BLECH`
- `stabform: am_knoten.Stabform = am_knoten.Stabform.WINKEL`
- `winkel: str = 'L 80 x 80 x 8'`
- `schenkel: am_knoten.Schenkelwahl = am_knoten.Schenkelwahl.LANG` – Nur bei einem ungleichschenkligen Winkel gebraucht.
- `stabzahl: am_knoten.Stabzahl = am_knoten.Stabzahl.EINER`
- `linie: am_knoten.Systemlinie = am_knoten.Systemlinie.SCHWERACHSE`
- `w: float = bereich(45.0, heisst=T('Wurzelmass w'), einheit=MM, ueber=0.0)`
- `b_s: float = bereich(80.0, heisst=T('Breite b_s'), einheit=MM, ueber=0.0)`
- `t_s: float = bereich(10.0, heisst=T('Dicke t_s'), einheit=MM, ueber=0.0, bis=40.0)`
- `t: float = bereich(10.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=40.0)`
- `b_K: float = bereich(120.0, heisst=T('Breite b_K'), einheit=MM, ueber=0.0)`
- `alpha: float = bereich(45.0, heisst=T('Winkel α'), einheit=GRAD, ab=20.0, bis=160.0)`
- `g: float = bereich(60.0, heisst=T('Abstand g'), einheit=MM, ueber=0.0)`
- `l_K: float = bereich(260.0, heisst=T('Länge l_K'), einheit=MM, ueber=0.0)`
- `e_N: float = bereich(0.0, heisst=T('Versatz e_N'), einheit=MM)`
- `a: float = bereich(4.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `schrauben: SchraubenreiheEintrag = teil(SchraubenreiheEintrag, heisst=T('Schrauben'))`

#### KnotenblechEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### KnotenblechEintrag.ist_winkel

```python
@property
def ist_winkel(self) -> bool
```

#### KnotenblechEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit einem Winkel, den es gibt ([[opencivil.projekt.verbindung#KnotenblechEintrag.regeln_der_art|regeln_der_art]]) – oder ohne, als Flachstahl.

#### KnotenblechEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

### StuetzenfussEintrag

```python
@dataclass
class StuetzenfussEintrag(Artteil)
```

Eine Stütze auf ihrer Fussplatte, mit Mörtel, Beton und der Knagge.

- `VORGABEN = am_fuss.VORGABEN`
- `stuetze: str = 'HEB 200'`
- `druckweg: am_fuss.Druckweg = am_fuss.Druckweg.NAHT`
- `h_p: float = bereich(300.0, heisst=T('Länge h_p'), einheit=MM, ueber=0.0)`
- `b_p: float = bereich(300.0, heisst=T('Breite b_p'), einheit=MM, ueber=0.0)`
- `t: float = bereich(25.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0)`
- `a: float = bereich(5.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `t_m: float = bereich(30.0, heisst=T('Mörtelfuge t_m'), einheit=MM, ueber=0.0)`
- `f_ckm: float = bereich(50.0, heisst=T('Mörtelfestigkeit f_ck,m'), einheit=N_PRO_MM2,…` – Mindestens 20 N/mm² (SIA 262:2025, 5.5.5.5).
- `L: float = bereich(1200.0, heisst=T('Länge L'), einheit=MM, ueber=0.0)`
- `B: float = bereich(1200.0, heisst=T('Breite B'), einheit=MM, ueber=0.0)`
- `H: float = bereich(500.0, heisst=T('Höhe H'), einheit=MM, ueber=0.0)`
- `richtung: am_fuss.Querrichtung = am_fuss.Querrichtung.STEG`
- `schub: am_fuss.Schubweg = am_fuss.Schubweg.REIBUNG`
- `mu: float = bereich(0.2, heisst=T('Reibbeiwert μ'), einheit=EINHEITSLOS, ab=0.0, …`
- `knagge: str = 'HEB 100'`
- `l_K: float = bereich(130.0, heisst=T('Länge l_K'), einheit=MM, ueber=0.0)`
- `a_K: float = bereich(5.0, heisst=T('Kehlnaht a_K'), einheit=MM, ueber=0.0)`

#### StuetzenfussEintrag.mit_knagge

```python
@property
def mit_knagge(self) -> bool
```

#### StuetzenfussEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### StuetzenfussEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit Profilen, die es gibt ([[opencivil.projekt.verbindung#StuetzenfussEintrag.regeln_der_art|regeln_der_art]]) – die Knagge nur, wo sie V hält.

#### StuetzenfussEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### StuetzenfussEintrag.laengs_des_stegs

```python
def laengs_des_stegs(self) -> bool
```

#### StuetzenfussEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### VerbindungEintrag

```python
@dataclass
class VerbindungEintrag(BauteilEintrag)
```

Eine Verbindung – siehe Dateikopf.

- `BEZEICHNUNG = T('Verbindung', zusammenhang='stahlbau')`
- `STAMM = T('Verbindung', zusammenhang='stahlbau')`
- `kennung: str`
- `name: str`
- `art: Verbindungsart = Verbindungsart.FAHNENBLECH`
- `traeger: str = 'IPE 300'` – Das Profil des Trägers, der angeschlossen wird.
- `stahl_traeger: str = materialfeld('baustahl', wirkt=wenn('art', Verbindungsart.FAHNENBLECH…`
- `stahl_stab: str = materialfeld('baustahl', wirkt=wenn('art', Verbindungsart.KNOTENBLECH…`
- `tragend: str = 'HEA 200'` – Das Profil, das ihn trägt: die Stütze oder der Hauptträger.
- `stahl_tragend: str = materialfeld('baustahl', wirkt=wenn('art', Verbindungsart.FAHNENBLECH…`
- `stahl_blech: str = materialfeld('baustahl', wirkt=wenn('art', *(a for a in Verbindungsar…`
- `holz: str = materialfeld('holz', wirkt=wenn('art', Verbindungsart.SCHLITZBLECH, V…`
- `holz_2: str = materialfeld('holz', wirkt=wenn('art', *Paarung.HOLZ_HOLZ.arten))` – Das zweite Holz: das der Laschen, das, an dem der Stab endet, oder das, worauf er drückt.
- `stahl_stuetze: str = materialfeld('baustahl', wirkt=wenn('art', Verbindungsart.STUETZENFUS…`
- `beton: str = materialfeld('beton', wirkt=wenn('art', Verbindungsart.STUETZENFUSS))`
- `fahnenblech: FahnenblechEintrag = teil(FahnenblechEintrag, heisst=T('Fahnenblech'))`
- `stirnplatte: StirnplatteEintrag = teil(StirnplatteEintrag, heisst=T('Kurze Stirnplatte'))`
- `winkelanschluss: WinkelanschlussEintrag = teil(WinkelanschlussEintrag, heisst=T('Winkelanschluss'))`
- `knotenblech: KnotenblechEintrag = teil(KnotenblechEintrag, heisst=T('Stab an Knotenblech'))`
- `schlitzblech: SchlitzblechEintrag = teil(SchlitzblechEintrag, heisst=T('Schlitzblech'))`
- `aussenbleche: AussenblecheEintrag = teil(AussenblecheEintrag, heisst=T('Bleche aussen'))`
- `laschenstoss: LaschenstossEintrag = teil(LaschenstossEintrag, heisst=T('Laschenstoss'))`
- `gekreuzt: GekreuztEintrag = teil(GekreuztEintrag, heisst=T('Gekreuzte Hölzer'))`
- `schwelle: SchwelleEintrag = teil(SchwelleEintrag, heisst=T('Stütze auf Schwelle'))`
- `holzauflager: HolzauflagerEintrag = teil(HolzauflagerEintrag, heisst=T('Trägerauflager'))`
- `versatz: VersatzEintrag = teil(VersatzEintrag, heisst=T('Versatz'))`
- `stuetzenfuss: StuetzenfussEintrag = teil(StuetzenfussEintrag, heisst=T('Stützenfuss'))`
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.
- `kombinationen: List[VerbindungskombinationEintrag] = field(default_factory=list)` – Die von Hand – die aus einem Balkensystem kommen im Aufbau dazu.
- `von_stabenden: VonStabendenEintrag = teil(VonStabendenEintrag, heisst=T('Aus dem Balkensystem'))`

#### VerbindungEintrag.bezuege

```python
def bezuege(self) -> List[str]
```

#### VerbindungEintrag.artteil

```python
@property
def artteil(self) -> Artteil
```

Die Masse der gewählten Art.

#### VerbindungEintrag.regeln

```python
def regeln(self, wo: str) -> Iterator[ProjektFehler]
```

Was die Art verlangt – und V, N und M nur, wo sie es trägt.

#### VerbindungEintrag.wahlen

```python
def wahlen(self) -> Dict[str, Any]
```

Die Wahlen der Art, wie der Kern sie nimmt.

#### VerbindungEintrag.kernvorgaben

```python
def kernvorgaben(self) -> Dict[str, Groesse]
```

Je Feld der Vorgaben, das gilt, seine Zahl – eine feste kommt aus der Tabelle.

#### VerbindungEintrag.form

```python
def form(self) -> Any
```

Die Form aus den eingegebenen Zahlen – für das Bild, auch wo nichts rechnet.

#### VerbindungEintrag.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> 'VerbindungEintrag'
```

Eine frische Verbindung, wie die Oberfläche sie anlegt: mit einer Kombination.

#### VerbindungEintrag.kombination_anlegen

```python
def kombination_anlegen(self, sprache: str='de') -> VerbindungskombinationEintrag
```

«+ Kombination»: «Kombination 3» in `sprache`, mit der Vorgabe ihrer
Klasse – wo die Art keine Querkraft trägt, zieht sie mit derselben Zahl.

#### VerbindungEintrag.fallnamen

```python
def fallnamen(self) -> List[Fallnamen]
```

Die Namen der Kombinationen: jeder einmal, sonst träfen sich ihre Nachweise.

#### VerbindungEintrag.kombination

```python
def kombination(self, name: str, **felder: Any) -> VerbindungskombinationEintrag
```

Eine Kombination: `V` und `N` in kN, Zug positiv, `M` in kNm.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.namen]]
- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.stahlprofile.winkel]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.web.verbindungsdaten]]
