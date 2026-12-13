---
erzeugt: bf5f4110a780
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/querschnittsanalyse.py
> ein gezeichneter Querschnitt, wie die Oberflaeche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/querschnittsanalyse.py)

## VERANTWORTUNG

Der [[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag|QuerschnittsanalyseEintrag]]: Knoten, Polygone mit Material,
Stahlprofile ([[opencivil.projekt.profile]]), Blechverbunddecken
([[opencivil.projekt.blechdecken]]), Staebe und Stablinien,
Spannglieder ([[opencivil.projekt.spannglieder]]), Schubwaende,
Hilfslinien, die Schnitte und Faelle des Schubflusses
([[opencivil.projekt.schubfluss]]), die Wahl der Werkstoffgesetze, die
Lastfaelle ([[opencivil.projekt.qa_lastfaelle]]), die Faelle von Knicken und Kippen bei Stahl und Holz
([[opencivil.projekt.stabilitaet]]), beim Holz seine Feuchteklasse und die
Schalter der Nachweise – als eine speicherbare
Datenklasse, wie die Platte in [[opencivil.projekt.platte]]. Dazu die
Vorlage einer frischen Analyse und ein Baukasten, der ohne Oberflaeche
zeichnet ([[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag.polygon|QuerschnittsanalyseEintrag.polygon]] und folgende).


## KNOTEN

Die Elemente tragen keine eigenen Koordinaten, sie verweisen auf Knoten –
ein Polygon auf seine Ecken, ein Stab auf seine Lage, ein Profil auf seine
Mitte, eine Blechverbunddecke auf ihre Ecke links unten, eine Linie auf
Anfang und Ende. Wer einen Knoten verschiebt, verschiebt alles, was an ihm
haengt. Jedes Element hat eine Kennung, die nie wiederkommt
([[opencivil.projekt.netz]]): K fuer Knoten, F fuer Flaechen, R fuer
Stahlprofile, B fuer Blechverbunddecken, S fuer Staebe, P fuer Spannglieder,
L fuer alle Linien, auch die Schnitte.


## KOORDINATEN UND EINHEITEN

y nach rechts, z nach oben, alles in Millimetern – so, wie gezeichnet und
eingetippt wird. Schnittgroessen in kN und kNm. Umgerechnet wird beim Bauen.


## VORZEICHEN DER LASTFAELLE

Stehen bei den Faellen ([[opencivil.projekt.qa_lastfaelle]]).


## WAS HIER NICHT GEPRUEFT WIRD

Ob die Polygone sich ueberlappen, ob ein Stab im Beton liegt: das prueft der
Aufbau. Eine abgelegte Analyse mit einem verunglueckten Polygon soll sich
oeffnen und korrigieren lassen – dasselbe Vorgehen wie bei den Abmessungen
der Platte ([[opencivil.projekt.platte#QuerschnittEintrag.regeln|QuerschnittEintrag.regeln]]).

## Inhalt

### _punkt

```python
def _punkt(roh: Any, wo: str) -> List[float]
```

Ein Punkt `[y, z]` – zwei Zahlen, sonst ein Satz, was fehlt.

### QAGebrauchswahl

```python
@dataclass
class QAGebrauchswahl(Gebrauchswahl)
```

Die Stahlspannungen am gezeichneten Querschnitt: nur ueber die Fasern, ohne Handrechnung.

- `rechenarten: Dict[str, Rechenart] = je_material(Rechenart.PARABEL, FASERARTEN)`

### QAGebrauchsliste

```python
@dataclass
class QAGebrauchsliste(Gebrauchsliste)
```

Die Lastfaelle einer Stahlspannung am gezeichneten Querschnitt: dieselbe
Liste wie bei der Platte, mit N, M_y und M_z je Fall, abgeleitet aus den
Lastfaellen der Tragsicherheit. Gerechnet wird ueber die Fasern – eine
Handrechnung gibt es hier nicht.

- `FALL = QAGebrauchsfallEintrag`
- `BAUTEIL = T('Querschnitt')`
- `faelle: List[QAGebrauchsfallEintrag] = field(default_factory=list)`
- `wahl: QAGebrauchswahl = teil(QAGebrauchswahl, heisst=T('Rechenwahl'))`

### QAKnickEintrag

```python
@dataclass
class QAKnickEintrag(KnickEintrag)
```

Ein Knicknachweis des gezeichneten Querschnitts – wie bei der Platte,
dazu die Zugseite: die Seite, zu der sich der Stab biegt und die das
Moment 1. Ordnung zieht ([[opencivil.querschnitt.zugseite#Zugseite|Zugseite]]).

- `richtung: Zugseite = Zugseite.UNTEN`

### QASpannungsfallEintrag

```python
@dataclass
class QASpannungsfallEintrag(SpannungsfallEintrag)
```

Eine Spannung-Dehnung-Analyse des gezeichneten Querschnitts – dieselben
Felder wie bei der Platte. Die Richtung ist hier die Zugseite: die Seite,
die ein positives Moment zieht ([[opencivil.querschnitt.zugseite#Zugseite|Zugseite]]).

- `richtung: Zugseite = Zugseite.UNTEN`

### QuerschnittsanalyseEintrag

```python
@dataclass
class QuerschnittsanalyseEintrag(Querschnittsangaben, JeMaterial)
```

Ein gezeichneter Querschnitt mit Bewehrung, Schubwaenden und Lastfaellen.
Was er mit der Platte gleich angibt, steht in der Grundlage
([[opencivil.projekt.eintraege#Querschnittsangaben|Querschnittsangaben]]).

- `BEZEICHNUNG = T('Querschnittsanalyse')`
- `STAMM = T('Querschnitt')`
- `knoten: List[KnotenEintrag] = field(default_factory=list)`
- `flaechen: List[FlaecheEintrag] = field(default_factory=list)`
- `profile: List[ProfilEintrag] = field(default_factory=list)`
- `blechdecken: List[BlechdeckeEintrag] = field(default_factory=list)` – Hoechstens eine: die Nachweise der Decke gelten ihr allein ([[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag.elemente|elemente]]).
- `staebe: List[StabEintrag] = field(default_factory=list)`
- `stablinien: List[StablinieEintrag] = field(default_factory=list)`
- `spannglieder: List[SpanngliedEintrag] = field(default_factory=list)`
- `schubwaende: List[SchubwandEintrag] = field(default_factory=list)`
- `hilfslinien: List[HilfslinieEintrag] = field(default_factory=list)`
- `schnitte: List[SchnittEintrag] = field(default_factory=list)` – Die Schnitte des Schubflusses – gerechnet wird mit ihnen nur er.
- `werkstoffsaetze: Dict[str, Werkstoffsatz] = je_material(Werkstoffsatz.BEMESSUNG)` – Je Material die Werte der Tragsicherheit: Bemessungs- oder charakteristische – das legt fest, wo die Plateaus liegen (`f_cd` oder `f_ck`, `f_yd` oder `f_yk`). Duktilitaet und sproedes Versagen rechnen am selben Querschnitt.
- `rechenarten: Dict[str, Rechenart] = je_material(Rechenart.PARABEL, FASERARTEN)` – Je Beton die Rechenart der Tragsicherheit: praezise mit der Parabel-Rechteck-Beziehung oder mit dem vereinfachten Spannungsblock 0.85·x. Bis 2026-11-25 hiess das Feld `betongesetze`, als einziges je Beton.
- `kriechzahl: ClassVar[float] = 0.0` – Die Tragsicherheit rechnet ohne Kriechen ([[opencivil.projekt.eintraege#JeMaterial.wahl|JeMaterial.wahl]]).
- `lastfaelle: List[QALastfallEintrag] = field(default_factory=list)`
- `einachsig: bool = False` – Nur Biegung um y: die Nulllinie bleibt waagrecht, M_z und V_y zaehlen nicht, und Duktilitaet und sproedes Versagen gibt es nur in y. Torsion bleibt. Bei einem unsymmetrischen Querschnitt ist das eine Naeherung – dasselbe, was die Platte immer tut.
- `alpha_min: int = kleinste_neigung()`
- `alpha_max: int = groesste_neigung()` – Die Grenzen der Druckfeldneigung in den Schubwaenden – wie bei den Buegeln der Platte.
- `laengszugkraft: bool = False` – Ob die Laengszugkraft aus Querkraft und Torsion in den M-N-Nachweis eingeht: das Druckfeld jeder Schubwand braucht in Laengsrichtung Zug.
- `quasistaendig: QAGebrauchsliste = teil(lambda: QAGebrauchsliste(anteil=QUASISTAENDIG_ANTEIL), heisst='S…` – Die quasi-staendigen Lastfaelle – fuer die Rissbreite.
- `haeufig: QAGebrauchsliste = teil(lambda: QAGebrauchsliste(anteil=HAEUFIG_ANTEIL), heisst='Fliesse…` – Die haeufigen Lastfaelle – gegen das Fliessen, bei erhoehter und hoher Anforderung.
- `knickfaelle: List[QAKnickEintrag] = field(default_factory=list)` – Knicknachweise, je in einer Richtung; leer heisst: keiner.
- `stabilitaetsfaelle: List[QAStabilitaetEintrag] = field(default_factory=list)` – Knicken und Kippen eines Stabs aus Stahl (SIA 263) oder Holz (SIA 265); leer: keiner.
- `knickkurve_y: Knickkurve = Knickkurve.PROFIL`
- `knickkurve_z: Knickkurve = Knickkurve.PROFIL` – Die Knickspannungskurven um y und um z: die, die Figur 7 dem Profil zuweist – nur fuer einen Querschnitt aus einem einzigen Profil – oder eine gewaehlte. Sie gelten fuer alle Faelle: die Kurve gehoert zum Querschnitt, nicht zum Fall.
- `feuchteklasse: Feuchteklasse = Feuchteklasse.EINS` – Beim Holz: wie feucht es im Bauwerk ist (SIA 265:2012, 3.2.1.2) – einmal fuer die ganze Analyse. Ihr η_w mindert jeden Nachweis; die Spannung-Dehnung-Analysen rechnen ohne (nach Vorgabe, nicht nachgeschlagen).
- `verduebelung: vd.Verduebelung = vd.Verduebelung.VOLL` – Im Verbund: ob Stahl und Beton voll verduebelt angenommen sind oder mit Kopfbolzenduebeln gerechnet wird ([[opencivil.verbund.duebel]]) – der Duebel einmal fuer die ganze Analyse, seine Zahl je Lastfall.
- `duebel_d: float = bereich(19.0, heisst=T('Durchmesser d'), einheit=MM, ab=vd.D_AB, bis=…` – Der Schaftdurchmesser der Kopfbolzenduebel in mm – hoechstens ein Viertel ihrer Laenge.
- `duebel_h: float = bereich(100.0, heisst=T('Länge h_D'), einheit=MM, ueber=0.0)`
- `duebel_f_u: float = bereich(vd.F_U_VORGABE, heisst=T('Zugfestigkeit f_u'), einheit=N_PRO_…` – Ueber 500 N/mm² zaehlt sie in (31) mit 500 – die Zahl bleibt, wie eingegeben.
- `stuetze_kriechzahl: float = bereich(0.0, heisst=T('Kriechzahl φ'), ab=0.0)` – Im Verbund: `φ(t,t_0)` des Betons fuer die Verbundstuetze (SIA 264:2014, (19)) – einmal fuer die Analyse, der staendige Anteil je Fall. Null rechnet ohne Kriechen.
- `blech_m: Optional[float] = bereich(None, heisst=T('Beiwert m'), einheit=N_PRO_MM2, ueber=0.0)`
- `blech_k: Optional[float] = bereich(None, heisst='Beiwert k', einheit=N_PRO_MM2)` – Bei einer Blechverbunddecke: `m` und `k` der m-k-Methode aus dem Datenblatt des Blechs (SIA 264:2014, (28)) – `k` darf negativ sein. Leer: noch keine Zahl, der Laengsschub fehlt grau.
- `blech_L: Optional[float] = bereich(None, heisst=T('Spannweite L'), einheit=M, ueber=0.0)` – Bei einer Blechverbunddecke: die Spannweite ihres Felds in m – fuer (28) und `L/d_p`.
- `blech_feld: bd.Feld = bd.Feld.EINFELD`
- `blech_last: bd.Belastung = bd.Belastung.GLEICHMAESSIG`
- `blech_a: Optional[float] = bereich(None, heisst=T('Abstand a'), einheit=M, ueber=0.0, bis_feld='…` – Mit zwei Einzellasten: ihr Abstand vom naechsten Auflager in m, hoechstens L/2.
- `spannungsfaelle: List[QASpannungsfallEintrag] = field(default_factory=list)` – Die Spannung-Dehnung-Analysen – kein Nachweis, ein Blick in den Querschnitt.
- `schubflussfaelle: List[SchubflussfallEintrag] = field(default_factory=list)` – Die Lastfaelle des Schubflusses – je Schnitt v und τ, kein Nachweis.
- `aus_system: AusSystemEintrag = teil(AusSystemEintrag, heisst='Aus dem Balkensystem')` – Das Balkensystem, dessen massgebende Stellen weitere Lastfaelle sind – oder keines.

#### QuerschnittsanalyseEintrag.laengsschub

```python
@property
def laengsschub(self) -> bd.Laengsschub
```

Was der Laengsschub einer Blechverbunddecke ausser ihrem Querschnitt braucht.

#### QuerschnittsanalyseEintrag.bezuege

```python
def bezuege(self) -> List[str]
```

#### QuerschnittsanalyseEintrag.leer

```python
@property
def leer(self) -> bool
```

Ob noch nichts gezeichnet ist, was traegt: keine Flaeche, kein Profil,
keine Decke, kein Stab, keine Stablinie, kein Spannglied, keine Schubwand. Knoten
und Hilfslinien allein sind Bauhilfen. So beginnt eine neue Analyse
(Benutzer, 2026-10-19), und so gibt es nichts zu rechnen – aber auch
keinen Fehler.

#### QuerschnittsanalyseEintrag.elemente

```python
def elemente(self) -> Elemente
```

Die Elemente mit Name und Kennung, Koordinaten in mm ([[opencivil.projekt.qa_elemente#elemente|.qa_elemente.elemente]]).

#### QuerschnittsanalyseEintrag.netz

```python
def netz(self) -> Netz
```

Die Knoten zum Weiterzeichnen: gleiche Koordinaten sind ein Knoten.

#### QuerschnittsanalyseEintrag._knoten

```python
def _knoten(self, netz: Netz, ort: Ort) -> str
```

Ein Knoten aus einem Punkt `[y, z]` – oder die Kennung, wenn schon eine dasteht.

#### QuerschnittsanalyseEintrag._kennung

```python
def _kennung(self, liste: str) -> str
```

Die naechste Kennung eines Elements der Liste `liste`. Listen mit
derselben Vorsilbe zaehlen gemeinsam: alle Linien, ob Bewehrung, Wand,
Hilfslinie oder Schnitt ([[opencivil.projekt.qa_elemente#Konstanten|.qa_elemente.VORSILBEN]]).

#### QuerschnittsanalyseEintrag.polygon

```python
def polygon(self, punkte: Sequence[Ort], material: str='') -> FlaecheEintrag
```

Ein Polygon aus Ecken `[y, z]` in mm; ohne Material eine Aussparung.

#### QuerschnittsanalyseEintrag.profil

```python
def profil(self, y: float, z: float, profil: str, **felder: Any) -> ProfilEintrag
```

Ein Stahlprofil, «HEB 300» oder aus Vollstahl «FL 100 x 10», die Mitte
bei `(y, z)`; die Felder wie [[opencivil.projekt.profile#ProfilEintrag|ProfilEintrag]]. Einen Namen, der
nicht geht, sagt ein [[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]] – wie im Balkensystem.

#### QuerschnittsanalyseEintrag.blechdecke

```python
def blechdecke(self, y: float, z: float, **felder: Any) -> BlechdeckeEintrag
```

Eine Blechverbunddecke, die Ecke links unten bei `(y, z)`; die
Felder wie [[opencivil.projekt.blechdecken#BlechdeckeEintrag|BlechdeckeEintrag]].

#### QuerschnittsanalyseEintrag.stab

```python
def stab(self, y: float, z: float, **felder: Any) -> StabEintrag
```

Ein einzelner Stab bei `(y, z)` – `durchmesser`, `stahl`.

#### QuerschnittsanalyseEintrag.spannglied

```python
def spannglied(self, y: float, z: float, **felder: Any) -> SpanngliedEintrag
```

Ein Spannglied bei `(y, z)`; die Felder wie [[opencivil.projekt.spannglieder#SpanngliedEintrag|SpanngliedEintrag]].

#### QuerschnittsanalyseEintrag.stablinie

```python
def stablinie(self, von: Ort, bis: Ort, **felder: Any) -> StablinieEintrag
```

Eine Stablinie; die Felder wie [[opencivil.projekt.qa_elemente#StablinieEintrag|StablinieEintrag]].

#### QuerschnittsanalyseEintrag.schubwand

```python
def schubwand(self, von: Ort, bis: Ort, **felder: Any) -> SchubwandEintrag
```

Eine Schubwand; die Felder wie [[opencivil.projekt.qa_elemente#SchubwandEintrag|SchubwandEintrag]].

#### QuerschnittsanalyseEintrag.hilfslinie

```python
def hilfslinie(self, von: Ort, bis: Ort) -> HilfslinieEintrag
```

Eine Hilfslinie – nur zum Konstruieren, gerechnet wird mit ihr nicht.

#### QuerschnittsanalyseEintrag.schnitt

```python
def schnitt(self, von: Ort, bis: Ort, seite: str='links') -> SchnittEintrag
```

Ein Schnitt, der Pfeil `links` oder `rechts` von ihm, in seiner Richtung gesehen.

#### QuerschnittsanalyseEintrag.lage

```python
def lage(self, kennung: str) -> Optional[Tuple[float, float]]
```

Wo ein Knoten liegt, in mm – `None`, wenn es ihn nicht gibt.

#### QuerschnittsanalyseEintrag.vorlage_einsetzen

```python
def vorlage_einsetzen(self, schluessel: str, *, material: str, stahl: str, masse: Optional[Mapping[str, float]]=None, bewehrung: bool=True, schubwaende: bool=True, stoffe: Optional[Mapping[str, str]]=None, ursprung: Tuple[float, float]=(0.0, 0.0)) -> List[str]
```

Setzt eine Vorlage ein ([[opencivil.querschnitt.vorlagen]]) mit
ihren `masse` – auch Ueberdeckung, Lagen und Buegel; was fehlt,
nach Vorgabe. Passen die Masse nicht zueinander, ein `ValueError`
mit dem Grund. Eingesetzt wird wie mit [[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag.teile_einsetzen|teile_einsetzen]].

#### QuerschnittsanalyseEintrag.teile_einsetzen

```python
def teile_einsetzen(self, teile: vorlagen.Teile, *, material: str, stahl: str, stoffe: Optional[Mapping[str, str]]=None, ursprung: Tuple[float, float]=(0.0, 0.0)) -> List[str]
```

Setzt die Teile einer Vorlage ein – dazu, nicht anstatt: was schon
gezeichnet ist, bleibt, und wo ein Punkt genau auf einem Knoten
liegt, haengen sie an ihm. `ursprung` ist, wohin ihre Ecke unten
links kommt; die Lagen auf einen Millionstel Millimeter wie im
Zeichenfenster, damit die Summe keinen Rundungsrest behaelt. Gibt
die Kennungen der neuen Elemente zurueck. `material` ist das der
Flaechen – Beton, Baustahl oder Holz –, `stoffe` je zweites
Material das seine, sonst auch `material` (der Aufbeton einer
Platte); `stahl` ist der der Bewehrung.

#### QuerschnittsanalyseEintrag.fallnamen

```python
def fallnamen(self) -> List[Fallnamen]
```

Die Listen, deren Namen sich unterscheiden muessen – wie bei der Platte.

#### QuerschnittsanalyseEintrag.lastfall

```python
def lastfall(self, name: str, **werte: float) -> QALastfallEintrag
```

Einen Lastfall anfuegen, ohne Oberflaeche – kN und kNm.

#### QuerschnittsanalyseEintrag.knickfall

```python
def knickfall(self, name: str, *, N_Ed: float, M_Ed_1: float=0.0, laenge: float=3.0, knicklaenge: Optional[float]=None, richtung: str=Zugseite.UNTEN.value) -> QAKnickEintrag
```

Ein Knicknachweis – N_Ed in kN (Druck negativ), Längen in m, die Zugseite.

#### QuerschnittsanalyseEintrag.knickkurven

```python
@property
def knickkurven(self) -> Dict[str, Knickkurve]
```

Die Wahl der Knickspannungskurven, je Achse.

#### QuerschnittsanalyseEintrag.stabfaelle

```python
def stabfaelle(self) -> List[Stabfall]
```

Die eingeschalteten Faelle von Knicken und Kippen, in SI.

#### QuerschnittsanalyseEintrag.stabilitaetsfall

```python
def stabilitaetsfall(self, name: str, **werte: float) -> QAStabilitaetEintrag
```

Ein Fall von Knicken und Kippen – N_Ed in kN (Druck negativ), die
Momente in kNm, die Laengen in m; die Felder wie
[[opencivil.projekt.stabilitaet#QAStabilitaetEintrag|QAStabilitaetEintrag]].

#### QuerschnittsanalyseEintrag.spannungsfall

```python
def spannungsfall(self, name: str, *, art: str='schnittgroessen', **felder: Any) -> QASpannungsfallEintrag
```

Eine Spannung-Dehnung-Analyse – Felder wie bei der Platte, die
Richtung als Zugseite (`unten`, `oben`, `links`, `rechts`).
Gelesen wie aus einer Datei, also mit denselben Pruefungen.

#### QuerschnittsanalyseEintrag.schubflussfall

```python
def schubflussfall(self, name: str, **felder: Any) -> SchubflussfallEintrag
```

Ein Lastfall des Schubflusses – N_Ed, V_z_Ed in kN, M_y_Ed in kNm, die Rechenwahl.

#### QuerschnittsanalyseEintrag.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> 'QuerschnittsanalyseEintrag'
```

Eine frische Analyse, wie der Benutzer sie angelegt bekommt: leer,
nichts gezeichnet und kein Lastfall (Benutzer, 2026-10-19). Bis dahin
kam sie als Rechteck 300 × 600 mm mit fuenf Staeben und einem
Feldmoment; das Rechteck gibt es als Vorlage im Zeichenfenster.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.material.holz]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.netz]]
- [[opencivil.projekt.profile]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.qa_lastfaelle]]
- [[opencivil.projekt.schubfluss]]
- [[opencivil.projekt.spannglieder]]
- [[opencivil.projekt.stabilitaet]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbund.blechdecke]]
- [[opencivil.verbund.duebel]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.beispiele_analysen]]
- [[opencivil.projekt.beispiele_einfach]]
- [[opencivil.projekt.beispiele_verbund]]
- [[opencivil.projekt.frueher]]
- [[opencivil.projekt.projekt]]
