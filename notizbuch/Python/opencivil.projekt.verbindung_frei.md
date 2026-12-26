---
erzeugt: 02a4e94a14db
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung_frei.py
> ein selbst zusammengesetzter Stahlknoten, wie die Oberfläche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung_frei.py)

## VERANTWORTUNG

Die Teile, die Fugen zwischen ihnen und die Kräfte an ihren Enden, je als speicherbare
Datenklasse, und was daraus der Kern bekommt
([[opencivil.verbindungen.arten.freierknoten]]).


## WER AUF WEN ZEIGT

Fugen, Kräfte und das gehaltene Ende nennen ein Teil mit seiner Kennung, eine Kraft ihre
Kombination mit deren Namen. Ist das Teil gelöscht oder noch keines gewählt, steht es grau
da ([[opencivil.projekt.verbindung_frei#FreierKnotenEintrag.fehlt|FreierKnotenEintrag.fehlt]]): der Rest wird gezeichnet, gerechnet wird erst, wenn
nichts mehr fehlt.


## DIE KRÄFTE

V, N und M einer Kombination wirken am Ende [[opencivil.projekt.verbindung_frei#FreierKnotenEintrag|last]]; so gehen
auch die aus einem Balkensystem. Was sonst noch wirkt, an anderen Enden oder in den
übrigen Richtungen, steht unter `kraefte`. V drückt nach unten, an welchem Ende auch immer.

## Inhalt

### FreiesTeilEintrag

```python
@dataclass
class FreiesTeilEintrag(Beschreibung)
```

Ein Stab oder ein Blech an seinem Platz im Raum.

- `IM_ORT = T('Teil', zusammenhang='knoten')`
- `kennung: str = ''`
- `name: str = ''`
- `art: Teilart = Teilart.STAB`
- `profil: str = 'HEA 200'` – Nur bei einem Stab gebraucht, wie Breite und Dicke nur bei einem Blech.
- `b: float = bereich(200.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `t: float = bereich(12.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=100.0)`
- `l: float = bereich(500.0, heisst=T('Länge l'), einheit=MM, ueber=0.0)`
- `x: float = bereich(0.0, heisst=T('Lage x'), einheit=MM)` – Der Anfang seiner Achse: x nach rechts, y vom Betrachter weg, z nach oben.
- `y: float = bereich(0.0, heisst=T('Lage y'), einheit=MM)`
- `z: float = bereich(0.0, heisst=T('Lage z'), einheit=MM)`
- `neigung: float = bereich(0.0, heisst=T('Neigung'), einheit=GRAD, ab=-180.0, bis=180.0)`
- `drehung: float = bereich(0.0, heisst=T('Drehung im Grundriss'), einheit=GRAD, ab=-180.…`
- `rolle: float = bereich(0.0, heisst=T('Drehung um die eigene Achse'), einheit=GRAD, a…`

#### FreiesTeilEintrag.fuer_den_kern

```python
def fuer_den_kern(self, nummer: int) -> Teil
```

### TeilendeEintrag

```python
@dataclass
class TeilendeEintrag(Beschreibung)
```

Ein Ende eines Teils.

- `teil: str = ''` – Seine Kennung; leer: noch keines.
- `ende: Teilende = Teilende.ANFANG`

### LastendeEintrag

```python
@dataclass
class LastendeEintrag(TeilendeEintrag)
```

Ein Ende, an dem etwas wirkt.

- `ende: Teilende = Teilende.ENDE`
- `weg: float = bereich(0.0, heisst=T('Abstand vom Ende'), einheit=MM, ab=0.0)` – So weit vor dem Ende gelten die Kräfte: bis zum Gelenk eines Trägers etwa.

### FreieFugeEintrag

```python
@dataclass
class FreieFugeEintrag(Beschreibung)
```

Nähte oder Schrauben zwischen zwei Teilen.

- `IM_ORT = T('Fuge')`
- `art: Fugenart = Fugenart.NAHT`
- `teil: str = ''` – Das Teil, an dessen Kanten geschweisst wird oder in dessen Mass die Schrauben sitzen.
- `an: str = ''` – Das Teil, an dem es hängt.
- `anfang: bool = True`
- `ende: bool = False`
- `oben: bool = False` – Nur an einem Blech, wie `unten`.
- `unten: bool = False`
- `a: float = bereich(5.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8`
- `fuge: Scherfuge = Scherfuge.GEWINDE`
- `bohrung: Bohrung = Bohrung.QUER`
- `x: float = bereich(100.0, heisst=T('Abstand x'), einheit=MM)` – Vom Anfang des ersten Teils bis zur Mitte des Schraubenbilds, längs.
- `neben: float = bereich(0.0, heisst=T('Neben der Achse'), einheit=MM)`
- `reihen: int = bereich(2, heisst=T('Schrauben hintereinander'), ab=1, bis=20)`
- `spalten: int = bereich(1, heisst=T('Schrauben nebeneinander'), ab=1, bis=10)`
- `p_1: float = bereich(60.0, heisst=T('Abstand p_1'), einheit=MM, ueber=0.0)`
- `p_2: float = bereich(60.0, heisst=T('Abstand p_2'), einheit=MM, ueber=0.0)`

#### FreieFugeEintrag.kanten

```python
def kanten(self) -> Tuple[Kante, ...]
```

#### FreieFugeEintrag.fuer_den_kern

```python
def fuer_den_kern(self, paar: Tuple[int, int]) -> am_knoten.Fugenangabe
```

### EndkraftEintrag

```python
@dataclass
class EndkraftEintrag(LastendeEintrag)
```

Was in einer Kombination an einem Ende sonst noch wirkt, in den Achsen des Teils.

- `IM_ORT = T('Kraft')`
- `kombination: str = ''` – Ihr Name.
- `N: float = bereich(0.0, heisst=T('Normalkraft N'), einheit=KN)` – Zug ist positiv.
- `V_z: float = bereich(0.0, heisst=T('Querkraft V_z'), einheit=KN)` – In der Höhe des Querschnitts, nach unten positiv – wie V an jedem der beiden Enden.
- `M_y: float = bereich(0.0, heisst=T('Moment M_y'), einheit=KNM)` – Mit Zug unten positiv.
- `V_y: float = bereich(0.0, heisst=T('Querkraft V_y'), einheit=KN)`
- `M_z: float = bereich(0.0, heisst=T('Moment M_z'), einheit=KNM)`
- `M_x: float = bereich(0.0, heisst=T('Torsion M_x'), einheit=KNM)`

### FreierKnotenEintrag

```python
@dataclass
class FreierKnotenEintrag(Artteil)
```

Die Teile, ihre Fugen und die Kräfte – siehe Dateikopf.

- `VORGABEN = am_knoten.VORGABEN`
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `teile: List[FreiesTeilEintrag] = field(default_factory=list)`
- `fugen: List[FreieFugeEintrag] = field(default_factory=list)`
- `gehalten: TeilendeEintrag = teil_(TeilendeEintrag, heisst=T('Gehalten'))`
- `last: LastendeEintrag = teil_(LastendeEintrag, heisst=T('Kräfte der Kombinationen'))`
- `kraefte: List[EndkraftEintrag] = field(default_factory=list)`

#### FreierKnotenEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### FreierKnotenEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit Profilen, die es gibt ([[opencivil.projekt.verbindung_frei#FreierKnotenEintrag.regeln_der_art|regeln_der_art]]) – was auf kein Teil zeigt, fehlt noch.

#### FreierKnotenEintrag.fehlt

```python
def fehlt(self, eintrag: 'VerbindungEintrag') -> str
```

Was noch auf kein Teil oder keine Kombination zeigt, ein Satzteil – sonst leer.

#### FreierKnotenEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

### nur_gerade_waende

```python
def nur_gerade_waende(name: str, wo: str) -> Iterator[ProjektFehler]
```

Das Profil gibt es, und es besteht aus ebenen Wänden: ein I-Profil oder ein Rechteckrohr.

### startknoten

```python
def startknoten() -> FreierKnotenEintrag
```

Zum Anfangen: ein Träger, der schräg an einer Stütze ankommt, mit drei Schrauben an ihrem Blech.
V, N und M gelten bei den Schrauben, wie an einem Gelenk.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt.beispiele_verbindung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.web.verbindungsdaten]]
