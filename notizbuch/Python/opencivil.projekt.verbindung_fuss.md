---
erzeugt: b410f3e4b713
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung_fuss.py
> der Fuss einer Stahlstütze und ein Stahlträger auf Beton, wie die Oberfläche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung_fuss.py)

## VERANTWORTUNG

Die Masse des gelenkigen und des eingespannten Stützenfusses als speicherbare
Datenklassen ([[opencivil.projekt.artteil#Artteil|Artteil]]): was beide haben
([[opencivil.projekt.verbindung_fuss#Fussteil|Fussteil]]), und je was nur einer hat. Dazu die eines Trägers auf Beton. Die Vorgaben nennt
[[opencivil.projekt.verbindung]].

## Inhalt

### VomKnotenEintrag

```python
@dataclass
class VomKnotenEintrag(Beschreibung)
```

Der Stahlknoten über einem Stützenfuss – ohne ihn nur die Kombinationen von Hand und aus einem System.

- `knoten: str = ''` – Die Kennung einer Verbindung der Art «Stahlknoten»; leer: keiner.
- `z: float = bereich(-500.0, heisst=T('Höhe z'), einheit=MM)` – Wo die Unterkante der Fussplatte liegt, im Mass der Höhen des Knotens.

### Fussteil

```python
@dataclass
class Fussteil(Artteil)
```

Eine Stütze auf ihrer Fussplatte, mit Mörtel, Beton und der Knagge.

- `stuetze: str = 'HEB 200'`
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
- `schub: am_fuss.Schubweg = am_fuss.Schubweg.REIBUNG`
- `mu: float = bereich(0.2, heisst=T('Reibbeiwert μ'), einheit=EINHEITSLOS, ab=0.0, …`
- `knagge: str = 'HEB 100'`
- `l_K: float = bereich(130.0, heisst=T('Länge l_K'), einheit=MM, ueber=0.0)`
- `a_K: float = bereich(5.0, heisst=T('Kehlnaht a_K'), einheit=MM, ueber=0.0)`
- `vom_knoten: VomKnotenEintrag = teil(VomKnotenEintrag, heisst=T('Aus dem Stahlknoten'))`

#### Fussteil.mit_knagge

```python
@property
def mit_knagge(self) -> bool
```

#### Fussteil.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### Fussteil.bezuege

```python
def bezuege(self) -> List[str]
```

#### Fussteil.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit Profilen, die es gibt ([[opencivil.projekt.verbindung_fuss#Fussteil.regeln_der_art|regeln_der_art]]) – die Knagge nur, wo sie V hält.

#### Fussteil.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### Fussteil.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### StuetzenfussEintrag

```python
@dataclass
class StuetzenfussEintrag(Fussteil)
```

Der gelenkige Fuss: V in einer von zwei Richtungen, der Druck auch über Kontakt.

- `VORGABEN = am_fuss.VORGABEN`
- `druckweg: am_fuss.Druckweg = am_fuss.Druckweg.NAHT`
- `richtung: am_fuss.Querrichtung = am_fuss.Querrichtung.STEG`

#### StuetzenfussEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

#### StuetzenfussEintrag.laengs_des_stegs

```python
def laengs_des_stegs(self) -> bool
```

### EinspannungEintrag

```python
@dataclass
class EinspannungEintrag(Fussteil)
```

Der eingespannte Fuss: grösser, und mit Ankern beidseits der Stütze.

- `VORGABEN = mit_ankern.VORGABEN`
- `h_p: float = bereich(400.0, heisst=T('Länge h_p'), einheit=MM, ueber=0.0)`
- `t: float = bereich(30.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0)`
- `a: float = bereich(6.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `L: float = bereich(1500.0, heisst=T('Länge L'), einheit=MM, ueber=0.0)`
- `B: float = bereich(1500.0, heisst=T('Breite B'), einheit=MM, ueber=0.0)`
- `H: float = bereich(1000.0, heisst=T('Höhe H'), einheit=MM, ueber=0.0)`
- `verankerung: Verankerung = Verankerung.STOSS`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8` – Nur bei einer Ankerschraube gebraucht.
- `n_A: int = bereich(2, heisst=T('Anker je Seite'), ab=2, bis=6)`
- `p_A: float = bereich(150.0, heisst=T('Abstand p_A'), einheit=MM, ueber=0.0)`
- `e_A: float = bereich(50.0, heisst=T('Abstand e_A'), einheit=MM, ueber=0.0)`
- `D_A: float = bereich(20.0, heisst=T('Durchmesser ⌀_A'), einheit=MM, ab=10.0, bis=4…`
- `l_v: float = bereich(900.0, heisst=T('Länge l_v'), einheit=MM, ueber=0.0)`
- `s_A: float = bereich(0.0, heisst=T('Lichter Abstand s_A'), einheit=MM, ab=0.0)`
- `N_A: float = bereich(50.0, heisst=T('Widerstand N_Rd,A'), einheit=KN, ueber=0.0)`
- `datenblatt: str = ''` – Woher `N_A` kommt – beide nur bei einem Produkt gebraucht.

#### EinspannungEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### StahlauflagerEintrag

```python
@dataclass
class StahlauflagerEintrag(Artteil)
```

Ein Träger auf seiner Lagerplatte, mit Mörtel und Beton.

- `VORGABEN = auflager.VORGABEN`
- `l_p: float = bereich(150.0, heisst=T('Länge l_p'), einheit=MM, ueber=0.0)`
- `b_p: float = bereich(200.0, heisst=T('Breite b_p'), einheit=MM, ueber=0.0)`
- `t: float = bereich(20.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0)`
- `ue: float = bereich(0.0, heisst=T('Überstand ü'), einheit=MM, ab=0.0)`
- `t_m: float = bereich(20.0, heisst=T('Mörtelfuge t_m'), einheit=MM, ueber=0.0)`
- `f_ckm: float = bereich(50.0, heisst=T('Mörtelfestigkeit f_ck,m'), einheit=N_PRO_MM2,…` – Mindestens 20 N/mm² (SIA 262:2025, 5.5.5.5).
- `a_R: float = bereich(40.0, heisst=T('Randabstand a_R'), einheit=MM, ab=0.0)`
- `d: float = bereich(250.0, heisst=T('Tiefe d'), einheit=MM, ueber=0.0)`
- `B: float = bereich(1000.0, heisst=T('Breite B'), einheit=MM, ueber=0.0)`
- `H: float = bereich(1000.0, heisst=T('Höhe H'), einheit=MM, ueber=0.0)`
- `mu: float = bereich(0.2, heisst=T('Reibbeiwert μ'), einheit=EINHEITSLOS, ab=0.0, …`

#### StahlauflagerEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### StahlauflagerEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit einem Profil, das es gibt ([[opencivil.projekt.verbindung_fuss#StahlauflagerEintrag.regeln_der_art|regeln_der_art]]).

#### StahlauflagerEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### StahlauflagerEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### AnkerplatteEintrag

```python
@dataclass
class AnkerplatteEintrag(Artteil)
```

Ein Blech an einer Platte mit zwei Reihen zu zwei Kopfbolzen, mitten in einer Wand.

- `VORGABEN = ankerplatte.VORGABEN`
- `h_B: float = bereich(220.0, heisst=T('Höhe des Blechs h_B'), einheit=MM, ab=40.0)`
- `t_B: float = bereich(12.0, heisst=T('Blechdicke t_B'), einheit=MM, ueber=0.0)`
- `e: float = bereich(60.0, heisst=T('Abstand der Querkraft e'), einheit=MM, ab=0.0)`
- `a: float = bereich(5.0, heisst=T('Kehlnaht a'), einheit=MM, ab=3.0)`
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `h_P: float = bereich(260.0, heisst=T('Höhe der Platte h_P'), einheit=MM, ueber=0.0)`
- `b_P: float = bereich(200.0, heisst=T('Breite b_P'), einheit=MM, ueber=0.0)`
- `t_P: float = bereich(20.0, heisst=T('Dicke der Platte t_P'), einheit=MM, ueber=0.0)`
- `n: int = bereich(2, heisst=T('Bolzen nebeneinander n'), einheit=EINHEITSLOS, a…`
- `g: float = bereich(120.0, heisst=T('Nebeneinander g'), einheit=MM, ueber=0.0)`
- `p: float = bereich(160.0, heisst=T('Übereinander p'), einheit=MM, ueber=0.0)`
- `d_B: float = bereich(22.0, heisst=T('Schaft ⌀ d'), einheit=MM, ab=16.0, bis=25.0)`
- `h_D: float = bereich(150.0, heisst=T('Länge h'), einheit=MM, ueber=0.0)`
- `d_K: float = bereich(35.0, heisst=T('Kopf ⌀ d_K'), einheit=MM, ueber=0.0)`
- `k_K: float = bereich(10.0, heisst=T('Kopfhöhe k'), einheit=MM, ueber=0.0)`
- `f_uB: float = bereich(450.0, heisst=T('Zugfestigkeit f_u,B'), einheit=N_PRO_MM2, ab…`
- `f_yB: float = bereich(350.0, heisst=T('Streckgrenze f_y,B'), einheit=N_PRO_MM2, ab=…`
- `c_o: float = bereich(1500.0, heisst=T('Rand oben c_o'), einheit=MM, ueber=0.0)`
- `c_u: float = bereich(1500.0, heisst=T('Rand unten c_u'), einheit=MM, ueber=0.0)`
- `c_s: float = bereich(1500.0, heisst=T('Rand seitlich c_s'), einheit=MM, ueber=0.0)`
- `d_W: float = bereich(250.0, heisst=T('Dicke des Betons d_W'), einheit=MM, ueber=0.…`
- `zustand: Betonzustand = Betonzustand.GERISSEN`

#### AnkerplatteEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### AnkerplatteEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
