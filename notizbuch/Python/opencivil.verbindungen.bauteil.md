---
erzeugt: 81795bc87844
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/bauteil.py
> eine Verbindung im Rechenwerk.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/bauteil.py)

## VERANTWORTUNG

Was jede Verbindung gleich macht, welche Art sie auch ist: sie meldet ihre
Zahlen an und die Kennwerte ihrer Baustoffe, je Stoff unter seiner Rolle
(`f_y_blech`, `f_v_d_holz`), und rechnet in einer Prozedur ihren Befund
([[opencivil.verbindungen.bauteil#Verbindungsbefund|Verbindungsbefund]]): die Form, die Bausteine der Nachweise
([[opencivil.verbindungen.bausteine|.bausteine]]) und je Kombination, was in ihnen wirkt. Eine Art
([[opencivil.verbindungen.arten|.arten]]) erbt und sagt, wie ihre Form daraus wird.


## DIE FORM EINER ART

Jede Art hat ihre eigene ([[opencivil.verbindungen.bauteil#Verbindung|Verbindung.FORM]]). Jede kann `aus` den
Wahlen und Zahlen entstehen, sich `pruefen`, ihre `zeichnung` geben und sagen,
was an ihr `nicht_geprueft` ist – so fragt sie, wer nur zeichnet.


## EINHEITEN

Die Vorgaben in den Einheiten ihrer Felder, sonst SI-Basis.

## Inhalt

### Verbindungskombination

```python
@dataclass(frozen=True)
class Verbindungskombination
```

Was eine Verbindung überträgt, als Bemessungswerte: V, N als Zug positiv
und, wo ihre Art eines trägt, M mit Zug unten positiv.

- `name: str`
- `V: Groesse`
- `N: Groesse`
- `M: Groesse`
- `stossartig: bool = False` – Nur beim Holz: η_t = 1.4 (SIA 265:2012, 2.2.6).

#### Verbindungskombination.kennung

```python
@property
def kennung(self) -> str
```

### Verbindungsbefund

```python
@dataclass
class Verbindungsbefund
```

Was die Prozedur einer Verbindung findet – ohne `bausteine`, wo die Masse nicht passen.

- `form: Any`
- `meldungen: List[str] = field(default_factory=list)` – Warum sie nicht rechnet.
- `hinweise: List[str] = field(default_factory=list)`
- `bausteine: Union[Auflager, Bausteine, Freibausteine, Fuss, Fuge, Knotenbausteine, Koecher, Stabwerk, Stoss, None] = None`
- `wirkungen: Dict[str, Union[Auflagerkraefte, Wirkung, Fusswirkung, Einspannwirkung, Fugenwirkung, Stabkraefte, Stosskraefte, Plattenkraefte, Koecherkraefte, Knotenwirkung, Kraefte]] = field(default_factory=dict)` – Je Kennung einer Kombination, was sie bewirkt.
- `je_blech: float = 1.0` – Welcher Teil der Kräfte im am stärksten belasteten Blech wirkt – eins, wo es nur eines gibt.
- `fehlt: str = ''` – Was noch fehlt, ein Satzteil – dann sind `bausteine` und `wirkungen` leer, und nichts ist nachgewiesen.
- `biegt_den_steg: bool = False` – Ob das Gelenk so liegt, dass die Naht ein Moment in den Steg bringen muss.

#### Verbindungsbefund.bereit

```python
@property
def bereit(self) -> bool
```

### Kraftspalte

```python
class Kraftspalte(NamedTuple)
```

Eine Spalte der Tabelle, was in einer Kombination wo wirkt.

- `kopf: Zelle`
- `kraft: Callable[[Any], float]` – N oder Nm.
- `stellen: int = 1`

### Verbindung

```python
class Verbindung(Rechenobjekt)
```

Eine Verbindung, fertig für das Rechenwerk. `stoffe` je Rolle ihr
Baustoff, `vorgaben` je Feld der Vorgaben seine Zahl, wie sie eingegeben
ist; `wahlen` die Wahlen, nach denen sich die Vorgaben richten, je unter
ihrem Namen.

- `WAS = T('Verbindung', zusammenhang='stahlbau')`
- `VORGABEN: ClassVar[Tuple[Gruppe, ...]] = ()`
- `HILFE: ClassVar[Mapping[str, Mapping[str, Any]]] = {}` – Je Kapitel ihrer Maske, was hinter dem Fragezeichen steht.
- `FORM: ClassVar[Any] = None` – Die Klasse ihrer Form – siehe Dateikopf.
- `WAHLEN: ClassVar[Tuple[str, ...]] = ()` – Die Wahlen, aus denen mit den Zahlen die Form wird.
- `NACHWEISE: ClassVar[Tuple[type, ...]] = ()` – Ihre Nachweise, in der Folge ihrer Herleitung.
- `MASSE: ClassVar[Tuple[str, ...]] = ()` – Welche Masse über der Nachweistabelle stehen.
- `KRAEFTE: ClassVar[Tuple[Kraftspalte, ...]] = ()` – Die Spalten der Krafttabelle neben dem Namen der Kombination.
- `NIMMT: ClassVar[Tuple[str, ...]] = ('V', 'N')` – Welche der Schnittgrössen V, N und M sie überträgt – eine andere steht rot da.
- `AM_KNOTEN: ClassVar[bool] = False` – Ob sie an einer Stütze aus Stahl sitzen kann, wie ein Stahlknoten sie zusammenfasst ([[opencivil.verbindungen.bauteil#Verbindung.am_knoten|am_knoten]]).
- `STOSSARTIG: ClassVar[bool] = False` – Ob eine Kombination stossartig sein kann: nur beim Holz ändert es etwas.

#### Verbindung.baustoffe

```python
@property
def baustoffe(self) -> Sequence[Baustoff]
```

#### Verbindung.abschnitt

```python
@property
def abschnitt(self) -> Abschnitt
```

#### Verbindung.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Was die Rechnung und die Nachweise lesen: alle Vorgaben und je Rolle die Kennwerte.

#### Verbindung.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

Was sie neben den Vorgaben liest und aus einer Wahl folgt, etwa η_w.

#### Verbindung.form

```python
def form(self, e: Eingaben) -> Any
```

Die Form aus den Zahlen des Rechenwerks – mit Überschreibungen.

#### Verbindung.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Verbindungsbefund
```

#### Verbindung.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

Bausteine, Wirkungen und Hinweise einer Form, deren Masse passen.

#### Verbindung._schreiben

```python
def _schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll) -> None
```

Die Herleitung der Prozedur: die Form, was nicht geprüft ist und was auffällt.

#### Verbindung.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Was die Form rechnet, und wovon sie ausgeht.

#### Verbindung.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```

Die Sätze unter ihrem Bild, wo sie rechnet – ihre Zahlen als Formeln.

#### Verbindung.am_knoten

```python
def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]
```

Wie sie an einer Stütze zieht ([[opencivil.verbindungen.stuetzenknoten|.stuetzenknoten]]) – `None`, wo sie an keiner sitzt.

#### Verbindung.nachweise

```python
def nachweise(self) -> List[Verbindungsnachweis]
```

Die Nachweise dieser Verbindung, in der Folge ihrer Herleitung.


## Konstanten

- `THEMA = T('Verbindungen', zusammenhang='stahlbau')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `KENNWERTE = {Baustoffart.BAUSTAHL: ('f_y', 'tau_y', 'f_u', 'f_yd', 'gamma_M1', 'g…` – Was die Nachweise je Baustoff lesen, nach seiner Art.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.material.basis]]
- [[opencivil.verbindungen.ankerplatte]]
- [[opencivil.verbindungen.auflager]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.einspannung]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.kraftweg]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.fuss]]
- [[opencivil.verbindungen.koecher]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.stabwerk]]
- [[opencivil.verbindungen.stoss]]
- [[opencivil.verbindungen.stuetzenknoten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.feuchte]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holz_beton]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.uebersicht]]
- [[opencivil.web.verbindungsdaten]]
