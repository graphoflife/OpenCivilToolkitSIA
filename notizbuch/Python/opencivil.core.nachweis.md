---
erzeugt: b5687421c291
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/nachweis.py
> der Nachweis: Einwirkung gegen Widerstand, mit Urteil.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/nachweis.py)

## VERANTWORTUNG

Die Berechnung, die einen Vergleich zieht und ein Urteil faellt
([[opencivil.core.nachweis#Nachweis|Nachweis]]), und was sie dafuer braucht: den Vergleich selbst mit
Erfuellungsgrad und Zeile der Herleitung ([[opencivil.core.nachweis#Vergleich|Vergleich]],
[[opencivil.core.nachweis#KeinVergleich|KeinVergleich]] fuer Faelle ohne Vergleich), das Urteil mit seinem
Stand ([[opencivil.core.nachweis#NachweisUrteil|NachweisUrteil]], [[opencivil.core.nachweis#Stand|Stand]], [[opencivil.core.nachweis#Fallausgang|Fallausgang]]), das
massgebende von mehreren ([[opencivil.core.nachweis#massgebend|massgebend]]), die Definition eines
Erfuellungsgrads ([[opencivil.core.nachweis#grad_def|grad_def]]) und den Befund eines Nachweises, der je
Fall rechnet ([[opencivil.core.nachweis#Fallbefund|Fallbefund]]).

Ein Grad, den kein Urteil traegt, ist unbeschraenkt: das setzt
[[opencivil.core.nachweis#Nachweis.rechne|Nachweis.rechne]] fuer jeden Nachweis. Was eine Berechnung allgemein
ist, steht in [[opencivil.core.berechnung]]; bis 2026-11-10 stand der
Nachweis dort mit, und die Datei war ueber tausend Zeilen lang.

## Inhalt

### Fallbefund

```python
@dataclass
class Fallbefund
```

Der Befund eines Nachweises, der je Fall oder je Lage rechnet: was er
dabei fand, in der Reihenfolge seiner Urteile.

- `ergebnisse: list = field(default_factory=list)`

### grad_def

```python
def grad_def(id: str, symbol: str, beschreibung: str, referenz: str='') -> WertDef
```

Die Definition eines Erfuellungsgrads – fuer jeden Nachweis dieselbe.

Frueher legte jeder Nachweis seine eigene an, mit eigener Stellenzahl, und
die Werttabelle rundete an [[opencivil.core.wert#grad_als_text|grad_als_text]] vorbei: dort stand 0.996
als «1», neben «nicht erfuellt».

### fallgrad

```python
def fallgrad(basis: str, kennung: str, name: str, zeichen: str, beschreibung: str, referenz: str='', *, endung: str='erfuellungsgrad') -> WertDef
```

Der Erfuellungsgrad eines Falls, nach einem Muster fuer jeden Nachweis,
der je Fall urteilt – je Lastfall, Kombination, Seite oder Stelle: die
Kennung `<basis>.<kennung>.<endung>`, das Zeichen
`alpha_{<zeichen>,<name>}`, der Text «\<beschreibung> – \<name>».

### grade_je_fall

```python
def grade_je_fall(basis: str, faelle: Iterable[Any], zeichen: str, beschreibung: str, referenz: str='', *, endung: str='erfuellungsgrad') -> Dict[str, WertDef]
```

Je Fall sein Erfuellungsgrad ([[opencivil.core.nachweis#fallgrad|fallgrad]]), unter seinem Namen –
ein Fall hat `name` und `kennung`. Bis 2026-12-10 schrieb jeder
Nachweis das Muster selbst, an 28 Stellen.

### Stand

```python
class Stand(Wahl)
```

Wie ein Nachweis ausging: einer von vier Staenden, je mit seinem Wort,
ob statt des Grads ein Strich steht, und seinem Rang – von mehreren
Urteilen ist das mit dem kleinsten massgebend ([[opencivil.core.nachweis#massgebend|massgebend]]). Der
Text des Stands geht so an die Oberflaeche, `"verfehlt"`, und ihre
Klassen heissen nach ihm, `ist-verfehlt`.

Bis 2026-12-10 trug ein Urteil dafuer drei Schalter, `erfuellt`,
`offen` und `ohne_nachweis`. Sie liessen Unmoegliches zu, und jede
Stelle, die ein Urteil las, setzte den Stand selbst daraus zusammen –
die Mauerwerk-App mit eigener Rangfolge, die Zeichnung der Boeschung
aus eigener Rechnung.

- `VERFEHLT = 'verfehlt'` – Gefuehrt und nicht aufgegangen: rot.
- `OFFEN = 'offen'` – Nicht gefuehrt: nichts steht gegeneinander, weil etwas fehlt ([[opencivil.core.nachweis#Konstanten|NICHT_FUEHRBAR]]) – kein Produkt passt in die Platte, auf der gezogenen Seite liegt keine Bewehrung. Nicht erfuellt, aber auch nicht verfehlt: grau, mit «–» statt des Grads (Benutzer, 2026-11-27; bis dahin rot mit 0.00).
- `ERFUELLT = 'erfuellt'` – Gefuehrt und aufgegangen: gruen.
- `OHNE = 'ohne'` – Nichts nachzuweisen: nichts wirkt ein, oder nichts, was der Widerstand begrenzt – kein Druck beim Knicken ([[opencivil.core.nachweis#Konstanten|UNBESCHRAENKT]]). Der Satz dazu steht als Hinweis unter der Tabelle, «Keine Einwirkung → kein Nachweis.»; in ihr ein Strich statt des Grads, weder gruen noch grau. Bis 2026-12-03 stand dort «∞» und «erfüllt», gegen die Regel vom 2026-11-19. Es zaehlt als erfuellt: am Gesamturteil aendert es nichts.

#### Stand.wort

```python
@property
def wort(self) -> str
```

«nicht erfüllt», «nicht geführt», «erfüllt» oder «kein Nachweis» – an jeder Stelle dasselbe.

#### Stand.erfuellt

```python
@property
def erfuellt(self) -> bool
```

Ob er aufgeht: erfuellt, oder es gab nichts nachzuweisen – was sich nicht fuehren liess, nicht.

#### Stand.strich

```python
@property
def strich(self) -> bool
```

Ob statt des Grads ein Strich steht: wo nichts gegeneinander stand.

#### Stand.rang

```python
@property
def rang(self) -> int
```

Wie schwer er wiegt, 0 am schwersten – die Folge oben.

#### Stand.verglichen

```python
@staticmethod
def verglichen(erfuellt: bool) -> 'Stand'
```

Der Stand eines Vergleichs: erfuellt oder verfehlt.

### Vergleich

```python
@dataclass(frozen=True)
class Vergleich
```

Was ein Nachweis gegeneinander haelt: die Einwirkung gegen den Widerstand.

Die Regeln dazu stehen hier, fuer jeden Nachweis dieselben. Der
Erfuellungsgrad ist R / E: um welchen Faktor die Einwirkung noch wachsen
duerfte. Der Widerstand gibt die Richtung vor, in der begrenzt wird; wirkt
nichts in dieser Richtung – E ist null oder wirkt ihr entgegen, etwa ein
gedrueckter Stahl unter der Grenze seiner Zugspannung –, ist der Grad
unbeschraenkt, ∞. Erfuellt ist ein Grad ab eins.

Bis 2026-10-25 schrieb jeder Nachweis beides selbst; zwei setzten statt ∞
eine 1e9, und in der Zusammenfassung stand «1000000000.00».

- `einwirkung: Wert`
- `widerstand: Wert`
- `entscheid: Optional[bool] = None` – Das Urteil, wo nicht der Grad entscheidet, sondern die Geometrie: bei Biegung mit Normalkraft, ob die Einwirkung innerhalb der Resistenzlinie liegt – der Grad misst dort nur, wie weit. Sonst `None`.

#### Vergleich.grad

```python
@property
def grad(self) -> float
```

#### Vergleich.erfuellt

```python
@property
def erfuellt(self) -> bool
```

#### Vergleich.stand

```python
@property
def stand(self) -> Stand
```

#### Vergleich.benannt

```python
def benannt(self, *, einwirkung: Optional[Wert]=None, widerstand: Optional[Wert]=None) -> 'Vergleich'
```

Derselbe Vergleich unter anderen Zeichen – in der Tabelle steht der
Widerstand mit seiner Bedingung, `M_Rd,x(N_Ed = -300 kN)`, in der
Herleitung kurz. Die Zahlen bleiben; wer andere unterschiebt, bekommt
einen Fehler.

#### Vergleich.bedingung

```python
def bedingung(self, p: Protokoll, titel: str) -> None
```

«E ≤ R» als Zeile, ohne Urteil – das steht in der Zeile des Grads ([[opencivil.core.nachweis#Vergleich.zeile|zeile]]).

#### Vergleich.zeile

```python
def zeile(self, p: Protokoll, definition: WertDef) -> None
```

Die Zeile mit dem Erfuellungsgrad und dem Urteil – in jedem Nachweis
dieselbe Form, Widerstand durch Einwirkung, «⇒ erfüllt» dahinter.
Bis 2026-11-20 stand das Urteil je nach Nachweis hier oder in der
Zeile davor, entschieden von zwei Schaltern mit entgegengesetzter
Vorgabe; in «Sprödes Versagen je Richtung» stand darum keines.

Der Grad setzt sich selbst ([[opencivil.core.wert#grad_als_text|grad_als_text]]). Stuende im Nenner
eine Null, bleibt es bei den Symbolen. Ohne Normverweis – den traegt
die Zeile, aus der Widerstand und Einwirkung kommen.

### KeinVergleich

```python
@dataclass(frozen=True)
class KeinVergleich
```

Der Ausgang eines Falls, in dem nichts gegeneinander steht, mit seinem
Stand: der Nachweis liess sich nicht fuehren ([[opencivil.core.nachweis#Konstanten|NICHT_FUEHRBAR]]) –
es fehlt der Widerstand, etwa an einer Lage ohne Bewehrung –, es gibt
nichts zu begrenzen ([[opencivil.core.nachweis#Konstanten|UNBESCHRAENKT]]), etwa ohne Druck beim
Knicken, oder das Bauteil kann gar nicht, was verlangt ist
([[opencivil.core.nachweis#Konstanten|VERFEHLT]]). Was sich trotzdem zeigen laesst, darf mitkommen.
Der Grad folgt aus dem Stand: unbeschraenkt, wo er aufgeht, sonst null.

- `stand: Stand`
- `einwirkung: Optional[Wert] = None`
- `widerstand: Optional[Wert] = None`

#### KeinVergleich.grad

```python
@property
def grad(self) -> float
```

#### KeinVergleich.erfuellt

```python
@property
def erfuellt(self) -> bool
```

### Fallausgang

```python
@dataclass(kw_only=True)
class Fallausgang
```

Wie ein Fall ausging und warum – und was ein Fallergebnis daraus liest,
fuer Herleitung, Diagramme und Urteil dieselben Zahlen. Die Erben fuehren
ihre eigenen Felder davor; diese beiden setzt man mit Namen. Bis
2026-11-21 fuehrte jeder Erbe sie selbst, zehnmal gleich.

- `ausgang: Ausgang = NICHT_FUEHRBAR` – Was gegeneinander steht – nicht fuehrbar, bis der Fall etwas findet.
- `begruendung: str = ''` – Der Satz zum Urteil.
- `weitere: Tuple[NachweisUrteil, ...] = ()` – Die Urteile weiterer Fragen desselben Falls – die Verduebelung neben Biegung und Normalkraft. [[opencivil.core.nachweis#Teilnachweis.je_teil|Teilnachweis.je_teil]] reiht sie hinter das Urteil des Falls.

#### Fallausgang.machbar

```python
@property
def machbar(self) -> bool
```

Ob etwas gegeneinander steht.

#### Fallausgang.erfuellt

```python
@property
def erfuellt(self) -> bool
```

#### Fallausgang.erfuellungsgrad

```python
@property
def erfuellungsgrad(self) -> float
```

#### Fallausgang.stand

```python
@property
def stand(self) -> Stand
```

Wie der Fall ausging – in Tabelle, Zusammenfassung und Bild derselbe
Stand. Bis 2026-12-11 setzten die Bilder ihn aus `erfuellt` selbst
zusammen, und ein Fall, der sich nicht fuehren liess, stand dort rot.

#### Fallausgang.schluss

```python
def schluss(self, p: Protokoll, ziel: WertDef) -> None
```

Die letzte Zeile des Falls in der Herleitung: wo verglichen ist, der
Erfuellungsgrad `ziel` mit «⇒ erfüllt»; sonst der Grund – als Satz,
wo es nichts zu pruefen gibt, als Hinweis, wo etwas fehlt oder nicht
aufgeht. Bis 2026-12-11 eine Funktion der Analyse; der M-N-Nachweis
der Platte schrieb seinen Grund dafuer zweimal.

### NachweisUrteil

```python
@dataclass(frozen=True)
class NachweisUrteil
```

Ergebnis eines Nachweises.

`erfuellungsgrad` ist das Verhaeltnis Widerstand/Einwirkung: um welchen
Faktor die Einwirkung noch wachsen duerfte. Werte ab 1 bedeuten erfuellt.

Bewusst nur diese eine Kennzahl – die Ausnutzung als Kehrwert waere
dieselbe Aussage in anderer Richtung und muesste an jeder Stelle mitgepflegt
und mitgelesen werden.

- `stand: Stand` – Wie er ausging – gesetzt von [[opencivil.core.nachweis#Nachweis.urteil|Nachweis.urteil]] aus dem Ausgang.
- `erfuellungsgrad: Groesse`
- `name: str = ''` – Wie das Urteil heisst: Langname, Richtung und Fall, «Biegung und Normalkraft x – Feld». Gestempelt von [[opencivil.core.nachweis#Nachweis.rechne|Nachweis.rechne]] aus [[opencivil.core.nachweis#Nachweis.langname|langname]] und [[opencivil.core.nachweis#NachweisUrteil|fall]] – ein Nachweis baut ihn nicht selbst. Frueher tat das jeder, und jeder etwas anders («M-N-Nachweis x – Feld», «Duktilität – 2. Lage», «Stahlspannung (Rissbreite) x – …»).
- `begruendung: str = ''`
- `einwirkung: Optional[Wert] = None`
- `widerstand: Optional[Wert] = None`
- `art: str = ''` – Kurzzeichen der Nachweisart – `M-N` oder `V`. Zusammen mit [[opencivil.core.nachweis#NachweisUrteil|fall]] ergibt es die knappe Bezeichnung fuer die Zusammenfassung. Getrennt gefuehrt und nicht aus [[opencivil.core.nachweis#NachweisUrteil|name]] herausgeschnitten: den langen Namen zu zerlegen hiesse, aus Anzeigetext auf Bedeutung zu schliessen – genau der Fehler, der die Nachweise mehrerer Platten schon einmal in dieselbe Tabelle gepackt hat.
- `langname: str = ''` – Die Nachweisart ausgeschrieben – `Biegung und Normalkraft (x)`. Steht in der Zusammenfassung in einer eigenen Spalte neben [[opencivil.core.nachweis#NachweisUrteil|fall]]. Sie wird hier gefuehrt und nicht in der Schnittstelle aus [[opencivil.core.nachweis#NachweisUrteil|art]] nachgeschlagen: eine Tabelle von Kuerzeln auf Klartext waere eine zweite Stelle, an der jeder neue Nachweis eingetragen werden muss – und die eine, die man vergisst. Die Tragrichtung gehoert hier hinein, wo eine da ist. In der Zeile steht sie sonst nirgends, und zwei Kombinationen gleichen Namens in x und y saehen in der Tabelle gleich aus.
- `fall: str = ''` – Bezeichnung dieses einen Falls – der eingestellte Name, wo es einen gibt. Bei einer Einwirkungskombination ist das ihr Name, bei einem Nachweis je Lage die Lage. Ohne Richtung: die steht in [[opencivil.core.nachweis#Nachweis.langname|langname]].
- `hinweis: str = ''` – Was in der Zusammenfassung sichtbar dabeistehen muss. Fuer den Fall, dass sich gar kein Widerstand bestimmen liess – keine Bewehrung auf der gezogenen Seite, eine Buegeldefinition ohne Bezug in dieser Richtung, eine Lage, die es nicht gibt. Dann steht in der Tabelle eine Null oder ein Strich, und eine Null erklaert sich nicht von selbst. Getrennt von [[opencivil.core.nachweis#NachweisUrteil|begruendung]]: die traegt jedes Urteil, auch das erfuellte, und gehoert in den Tooltip. Dieses Feld setzt nur, wer etwas zu melden hat – die Pruefung weiss es, die Schnittstelle soll es nicht aus einer Null erraten muessen.
- `ziel: str = ''` – Wert-ID des Erfuellungsgrads, der dieses Urteil traegt. Das Ziel, mit dem sich genau dieser Nachweis samt allem, was er braucht, nachrechnen laesst – das Auge in der Zusammenfassung. Gesetzt von der Pruefung: nur sie weiss, welcher ihrer Grade zu welchem Fall gehoert.
- `sammel: bool = False` – Ob dieses Urteil eines von mehreren zur selben Frage ist. Die Nachweise, die je Bewehrungslage rechnen, faellen ein Urteil je Lage. Beantwortet ist die Frage aber von der schlechtesten: geht die auf, gehen die anderen erst recht auf. In Tabelle und Bericht steht darum nur sie – siehe [[opencivil.core.nachweis#NachweisUrteil|Loesung.gefuehrte_urteile]]. Gerechnet und *gezaehlt* werden trotzdem alle. Die Bewehrungssuche misst ihren Fortschritt an der Summe der Rueckstaende; saehe sie nur das Minimum, stuende sie, sobald zwei Lagen gleich schlecht sind – kein einzelner Schritt hebt dann das Minimum, und die Suche gaebe auf, obwohl der naechste Durchmesser offensichtlich hilft.
- `frage: str = ''` – Welche Frage seines Nachweises es beantwortet, wo der mehrere hat – am Fundament je Kombination eine, beantwortet von der Richtung x oder y, die schlechter abschneidet. Zusammengezogen wird je Nachweis und Frage ([[opencivil.core.nachweis#NachweisUrteil|sammel]]); leer: der Nachweis hat nur eine.
- `still: bool = False` – Ob dieses Urteil aus einem ausgeschalteten Nachweis stammt. Es zaehlt dann nicht in der Zusammenfassung und nicht im Gesamturteil – sichtbar wird es nur als Hinweis darunter, und auch nur, wenn es nicht aufgeht.
- `raum: str = ''` – Namensraum des Nachweises, der dieses Urteil gefaellt hat. Wird von [[opencivil.core.nachweis#Nachweis.rechne|Nachweis.rechne]] gesetzt, nicht beim Erzeugen – so kann kein Nachweis ihn vergessen oder falsch angeben. Die Oberflaeche gruppiert danach; ohne ihn muesste sie aus dem Anzeigetext zurueckschliessen, welche Platte gemeint ist, und das geht schief, sobald zwei Platten dieselben Richtungen tragen.

#### NachweisUrteil.erfuellt

```python
@property
def erfuellt(self) -> bool
```

Ob er aufgeht – auch ohne Nachweis; ein offener nicht ([[opencivil.core.nachweis#Stand.erfuellt|Stand.erfuellt]]).

#### NachweisUrteil.meldenswert

```python
@property
def meldenswert(self) -> bool
```

Ob dieses stille Urteil einen Hinweis wert ist.

Nur was still ist und nicht aufgeht – und nur, wenn sich der Nachweis
fuehren liess ([[opencivil.core.nachweis#Stand|Stand.VERFEHLT]]). Ein offener (etwa an einer
unbewehrten Lage) gibt keine Auskunft ueber die Bewehrung, sondern
darueber, dass es keine gibt.

Die Regel steht hier und nicht in der Schnittstelle: Tabelle,
Konsolenbericht und LaTeX-Dokument stellen dieselbe Frage, und drei
Antworten darauf waeren drei Gelegenheiten, auseinanderzulaufen.

#### NachweisUrteil.gradtext

```python
def gradtext(self, *, latex: bool=False) -> str
```

Der Erfuellungsgrad als Text – siehe [[opencivil.core.wert#grad_als_text|grad_als_text]]; offen
und ohne Nachweis ein Strich ([[opencivil.core.nachweis#Stand.strich|Stand.strich]]).

### gesamturteil

```python
def gesamturteil(urteile: Sequence[NachweisUrteil]) -> str
```

Das Urteil ueber mehrere Nachweise als Satz – in Bericht und Konsole
derselbe: ein verfehlter macht «nicht erfüllt»; offene
([[opencivil.core.nachweis#Stand|Stand.OFFEN]]) sagen, dass sich nicht alle fuehren liessen.

### standsatz

```python
def standsatz(staende: Iterable[Stand]) -> str
```

Wie viele Nachweise nicht aufgehen: «3 Nachweise, alle erfüllt», «1 von 4
Nachweisen nicht erfüllt, 1 nicht geführt», «kein Nachweis». Wo nichts
nachzuweisen war ([[opencivil.core.nachweis#Stand|Stand.OHNE]]), zaehlt nicht mit.

### massgebend

```python
def massgebend(urteile: Iterable[NachweisUrteil]) -> Optional[NachweisUrteil]
```

Das Urteil, das von mehreren gilt: das mit dem kleinsten Rang seines
Stands ([[opencivil.core.nachweis#Stand.rang|Stand.rang]]) – ein verfehltes vor einem offenen, vor
einem erfuellten, vor einem ohne Nachweis –, im selben Stand das mit
dem kleinsten Grad, bei gleichem das erste. None ohne eines.

Bis 2026-12-10 ordnete nur die Mauerwerk-App nach dem Stand; der Rest
nahm den kleinsten Grad, und ein offenes Urteil, Grad null, verdeckte
dort ein verfehltes.

### Sammlung

```python
@dataclass(frozen=True)
class Sammlung
```

Faelle, die ein Nachweis alle rechnet, von denen er aber nur den
massgebenden zeigt – die Stellen eines Balkensystems, dessen
Kombinationen sich selbst bilden, sind rasch hundert. Gesetzt vom
Aufbau ([[opencivil.core.nachweis#Nachweis|Nachweis.sammlung]]), denn der Nachweis weiss nicht, woher
seine Faelle kommen.

- `namen: FrozenSet[str]`
- `satz: Callable[[int], str]` – Zur Zahl der gerechneten Faelle der Satz, der beim massgebenden steht.

### Nachweis

```python
class Nachweis(Berechnung)
```

Vergleicht Einwirkung und Widerstand und faellt ein Urteil.

Unterklassen implementieren [[opencivil.core.nachweis#Nachweis.pruefe|pruefe]] statt [[opencivil.core.nachweis#Nachweis.rechne|rechne]]. Die
Urteile gehen mit der [[opencivil.core.berechnung#Ausfuehrung|Ausfuehrung]] in die Loesung
([[opencivil.core.rechenwerk#Loesung|urteile]]) – der Bericht baut
daraus die Nachweistabelle. Am Objekt bleibt nichts: es beschreibt den
Nachweis, die Loesung haelt fest, wie er ausging.

- `still: bool = False` – Ob der Nachweis mitrechnet, ohne in die Herleitung zu kommen. Ausgeschaltete Nachweise verschwinden nicht, sie werden still: gerechnet wird weiter, in der Zusammenfassung stehen sie nicht, und wenn einer von ihnen nicht aufgeht, steht darunter ein Hinweis. Das ist der Unterschied zwischen «interessiert mich gerade nicht» und «gilt nicht» – und nur das erste trifft auf einen Schalter zu, den jemand umgelegt hat.
- `LANGNAME: str = ''` – Wie der Nachweis in der Zusammenfassung heisst, Spalte «Nachweis». Leer: sein Thema. Getrennt vom Thema, weil beide anders ordnen. Die Formelsammlung ordnet nach dem, was gerechnet wird – «Zwängung auf Biegung». Die Zusammenfassung ordnet nach der Frage, die beantwortet wird – «Risse: Zwängung Biegung», bei den anderen Rissnachweisen.
- `ART: str = ''` – Das Kurzzeichen der Nachweisart in jedem Urteil – siehe [[opencivil.core.nachweis#NachweisUrteil|NachweisUrteil.art]].
- `sammlung: Optional[Sammlung] = None` – Von welchen seiner Faelle er nur den massgebenden zeigt – `None`: er zeigt jeden.
- `richtung = None` – Die Tragrichtung, in der nachgewiesen wird – `None`, wo es keine gibt.

#### Nachweis.langname

```python
@property
def langname(self) -> str
```

#### Nachweis.urteilsname

```python
def urteilsname(self, langname: str, fall: str) -> str
```

«Biegung und Normalkraft x – Feld»: Langname, Richtung, Fall.

#### Nachweis.leise

```python
def leise(self, schluessel: Any) -> bool
```

Ob dieser Fall nur mitrechnet: einzeln oder mit dem ganzen Nachweis.

#### Nachweis.protokoll_massgebend

```python
def protokoll_massgebend(self, p: Protokoll, urteile: Sequence[NachweisUrteil]) -> None
```

Welcher Teil entscheidet, wo es mehrere gibt – etwa zwei Lagen.

In der Zusammenfassung steht nur der schlechteste; ohne diese Zeile
muesste man die Zahlen der Herleitung selbst vergleichen, um zu wissen,
welcher dort gelandet ist.

#### Nachweis.urteil

```python
def urteil(self, ziel: WertDef, fall: str, ausgang: Ausgang, begruendung: str, *, hinweis: str='', art: str='', langname: str='', still: bool=False) -> NachweisUrteil
```

Das Urteil eines Falls aus seinem Ausgang: erfuellt, Grad, Einwirkung
und Widerstand. `ziel` ist der Erfuellungsgrad, der es traegt.

Steht nichts gegeneinander, kommt der Grund als Hinweis in die
Zusammenfassung – dort fehlen sonst die Zahlen, und ein Strich
erklaert sich nicht von selbst. Bis 2026-10-25 baute jeder Nachweis
sein Urteil selbst, und «nicht fuehrbar» stand auf vier Arten da.

#### Nachweis.teilurteile

```python
@staticmethod
def teilurteile(urteile: Sequence[NachweisUrteil]) -> List[NachweisUrteil]
```

Dieselben Urteile, jedes als Teil derselben Frage gekennzeichnet.

Zurueck kommt alles: gezaehlt und gerechnet wird jede Lage. Erst die
Darstellung nimmt daraus das schlechteste – siehe
[[opencivil.core.nachweis#NachweisUrteil|NachweisUrteil.sammel]].

#### Nachweis.stillstellen

```python
def stillstellen(self, alle: Iterable[Any], laut: Iterable[Any]) -> None
```

Festlegen, welche Faelle in der Herleitung stehen und welche nur
mitrechnen.

Sind *alle* still, schweigt der Nachweis ganz – sonst stuende seine
Ueberschrift samt Ansatz ueber einer Herleitung ohne einen einzigen
Fall darunter.

Ein Schluessel in `laut`, den `alle` nicht kennt, ist ein
Aufbaufehler und wird gemeldet. Stillschweigend uebergangen waere er
die unangenehmste Art von Fehler: der Nachweis verschwaende aus
Tabelle und Herleitung, ohne dass irgendwo etwas danebenstuende –
und gesucht wuerde er dann beim Nachweis und nicht beim Tippfehler.

#### Nachweis.pruefe

```python
@abstractmethod
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

Fuehrt den Nachweis und liefert Ausgabewerte samt Urteilen – und
einen Befund, wo jemand nach dem Lauf mehr lesen will als Zahlen.

:return: [[opencivil.core.berechnung#Ausfuehrung|Ausfuehrung]] mit `{Wert-ID: Groesse}`, den Urteilen
und dem Befund

#### Nachweis._nur_massgebende

```python
def _nur_massgebende(self, p: Protokoll, ab: int, urteile: Sequence[NachweisUrteil]) -> List[NachweisUrteil]
```

Die Faelle der [[opencivil.core.nachweis#Nachweis|sammlung]] auf den massgebenden zusammenziehen,
je Art von Urteil: die Urteile sind Teile einer Frage
([[opencivil.core.nachweis#NachweisUrteil|NachweisUrteil.sammel]]) – sind es schon alle Faelle, auch die
uebrigen, bleibt es diese eine –, und von den Bloecken ab `ab`
bleiben neben denen der uebrigen Faelle nur seine, mit dem Satz, wie
viele gerechnet sind.

#### Nachweis.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Teilnachweis

```python
class Teilnachweis(Nachweis)
```

Ein Nachweis mit einem Urteil je Teil – je Lage, je Fall, je Seite.

Die Schleife steht hier einmal ([[opencivil.core.nachweis#Teilnachweis.je_teil|je_teil]]): je Teil sein Ergebnis
samt Herleitung, im Befund in der Folge der Urteile, seine Ausgaben
([[opencivil.core.nachweis#Teilnachweis.ausgaben_des_teils|ausgaben_des_teils]]) und sein Urteil aus Ausgang und Begruendung
([[opencivil.core.nachweis#Teilnachweis.urteil_des_teils|urteil_des_teils]], [[opencivil.core.nachweis#Fallausgang|Fallausgang]]). Was vor der Schleife
fuer alle Teile gilt, rechnet [[opencivil.core.nachweis#Nachweis.pruefe|pruefe]] selbst und gibt es dem Teil
mit. Bis 2026-11-21 baute jeder Nachweis die Schleife selbst, mit kleinen
Abweichungen: der eine fuehrte den Befund mit, der andere nicht.

Ohne eigene Angabe hat jeder Teil einen Namen (`name`) und seinen
Erfuellungsgrad in `d_ausnutzung` unter diesem Namen.

- `TEILE_EINER_FRAGE: bool = False` – Ob die Urteile Teile derselben Frage sind – die Lagen einer Platte, die Seiten eines gezeichneten Querschnitts, nicht die Lastfaelle. Dann sagt die Herleitung, welcher Teil massgebend ist, und die Zusammenfassung zeigt nur ihn ([[opencivil.core.nachweis#Nachweis.teilurteile|teilurteile]]). Welche Frage ein Teil beantwortet, wo es mehrere sind, sagt [[opencivil.core.nachweis#Teilnachweis.frage_des_teils|frage_des_teils]].
- `d_ausnutzung: Dict[Any, WertDef]`

#### Teilnachweis.je_teil

```python
def je_teil(self, p: Protokoll, teile: Iterable[Any], ein_teil: Callable[[Any], Optional[Fallausgang]], *, befund: Any=None, ausgaben: Optional[Dict[str, Groesse]]=None) -> Ausfuehrung
```

Die Schleife ueber die Teile. `ein_teil` rechnet einen und schreibt
seine Herleitung; `None` heisst: kein Urteil fuer ihn, etwa fuer eine
Seite ohne Bewehrung. Hinter dem Urteil eines Teils stehen die seiner
weiteren Fragen ([[opencivil.core.nachweis#Fallausgang|Fallausgang.weitere]]). `befund` fuehrt die
Ergebnisse in `ergebnisse`; `ausgaben` bringt mit, was vor der
Schleife gerechnet ist.

#### Teilnachweis.urteile_der_teile

```python
def urteile_der_teile(self, p: Protokoll, paare: Iterable[Tuple[Any, Fallausgang]]) -> List[NachweisUrteil]
```

Je Teil mit seinem Ergebnis sein Urteil und die seiner weiteren
Fragen. Teile derselben Frage ([[opencivil.core.nachweis#Teilnachweis.frage_des_teils|frage_des_teils]]) zieht die
Zusammenfassung zusammen; die Herleitung sagt, welcher massgebend ist.
Auch fuer wer die Teile selbst rechnet, statt mit [[opencivil.core.nachweis#Teilnachweis.je_teil|je_teil]].

#### Teilnachweis.frage_des_teils

```python
def frage_des_teils(self, teil: Any) -> Optional[str]
```

Welche Frage ein Teil beantwortet: Teile derselben zieht die
Zusammenfassung auf den massgebenden zusammen. `None`: seine eigene.
Ohne eigene Angabe alle dieselbe, wo [[opencivil.core.nachweis#Teilnachweis|TEILE_EINER_FRAGE]].

#### Teilnachweis.teilname

```python
def teilname(self, teil: Any) -> str
```

Wie ein Teil im Urteil heisst – ohne eigene Angabe sein `name`.

#### Teilnachweis.grad_des_teils

```python
def grad_des_teils(self, teil: Any) -> WertDef
```

Der Erfuellungsgrad, der sein Urteil traegt.

#### Teilnachweis.ausgaben_des_teils

```python
def ausgaben_des_teils(self, erg: Any) -> Mapping[str, Groesse]
```

Was ein Teil ausser seinem Grad ausgibt – meist nichts.

#### Teilnachweis.urteil_des_teils

```python
def urteil_des_teils(self, teil: Any, erg: Fallausgang) -> NachweisUrteil
```

Das Urteil eines Teils: sein Grad, sein Name, Ausgang und Begruendung.


## Konstanten

- `NICHT_FUEHRBAR = KeinVergleich(Stand.OFFEN)`
- `UNBESCHRAENKT = KeinVergleich(Stand.OHNE)`
- `VERFEHLT = KeinVergleich(Stand.VERFEHLT)` – Ein Fall, der ohne Vergleich nicht aufgeht: es fehlt nichts, aber das Bauteil kann nicht, was verlangt ist – etwa Zug in unbewehrtem Mauerwerk. Rot mit dem Grad 0, nicht grau wie [[opencivil.core.nachweis#Konstanten|NICHT_FUEHRBAR]]: so uebersieht man ihn nicht (Benutzer, 2026-12-03).
- `OHNE_EINWIRKUNG = T('Keine Einwirkung → kein Nachweis.')` – Der Grund zu [[opencivil.core.nachweis#Konstanten|UNBESCHRAENKT]], wo nichts einwirkt – fuer jeden Nachweis derselbe Satz statt «erfüllt, ∞» (Benutzer, 2026-11-19).
- `Ausgang = Union[Vergleich, KeinVergleich]` – Wie ein Fall ausgeht: verglichen, oder ohne Vergleich.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.bericht.projektstand]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.durchstanzen.stufenleisten]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.ergebnis]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.kippen]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.gebrauch]]
- [[opencivil.mauerwerk.konstruktion]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.schub]]
- [[opencivil.mcp.ausgabe]]
- [[opencivil.nachweis.bauteilnachweis]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.fehlende_bewehrung]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.lagennachweis]]
- [[opencivil.nachweis.lastfallnachweis]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.nachweis.qa_holz]]
- [[opencivil.nachweis.qa_holz_stabilitaet]]
- [[opencivil.nachweis.qa_stahl]]
- [[opencivil.nachweis.qa_stahl_stabilitaet]]
- [[opencivil.nachweis.qa_verbund]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.risskraftnachweis]]
- [[opencivil.nachweis.schiefe_biegung]]
- [[opencivil.nachweis.schubwandnachweis]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.sproedes_versagen]]
- [[opencivil.nachweis.sproedes_versagen_zug]]
- [[opencivil.nachweis.verformung]]
- [[opencivil.pfahl.achse]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.quer]]
- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.aufbau.vom_knoten]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.unbewehrt]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.nachweise_auflager]]
- [[opencivil.verbindungen.nachweise_ausklinkung]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_einspannung]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.verbindungen.nachweise_fuss]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_holzfuss]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.nachweise_knotenblech]]
- [[opencivil.verbindungen.nachweise_koecher]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.nachweise_rohr]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.nachweise_stoss]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.web.anzeige]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.setzungsdaten]]

## Formeln aus diesem Modul

- [[Erfüllungsgrad]] · `Vergleich.zeile`
