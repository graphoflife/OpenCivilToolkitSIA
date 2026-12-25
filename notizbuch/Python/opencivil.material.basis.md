---
erzeugt: b21d62c10ca2
art: modul
tags: [modul]
---
> [!abstract] opencivil/material/basis.py
> Gemeinsames Geruest fuer Baustoffe.
> Paket [[opencivil.material]] · [Quelltext](../../opencivil/material/basis.py)

## VERANTWORTUNG

Ein Baustoff ist im Rechenwerk kein Sonderfall, sondern nur ein Namensraum
voller Werte und Berechnungen. Diese Datei stellt das Geruest bereit, mit dem
jede Materialart ihre Werte deklariert: die Vorlagen ihrer Kennwerte, die
Zeilen ihrer Sortentabelle ([[opencivil.material.basis#Sorte|Sorte]]) und den einen Erzeuger
([[opencivil.material.basis#erzeuge|erzeuge]]), der aus beidem ein Material giesst.


## WARUM VORLAGEN UND EXEMPLARE GETRENNT SIND

Im alten Code war die Liste der Betonvariablen eine Liste veraenderlicher
Objekte auf Modulebene, die zugleich als Vorlage und als Rechenobjekt diente.
Zwei Betone im selben Projekt haetten sich gegenseitig ueberschrieben. Hier
sind Vorlagen unveraenderliche Beschreibungen; `erzeuge()` giesst daraus fuer
jedes Material ein eigenes Exemplar mit eigenem Namensraum.


## ALLES IST UEBERSCHREIBBAR

Jeder abgeleitete Kennwert ist eine gewoehnliche Berechnung. Wer ihn von Hand
setzen will, ruft `werk.setze(...)` – die Berechnung wird dann uebersprungen,
und im Bericht steht der Wert als 'vom Benutzer überschrieben'.

## Inhalt

### mit_index

```python
def mit_index(symbol: str, index: str) -> str
```

Haengt einen Materialindex an ein Symbol an.

Sind mehrere Betone oder Staehle im Spiel, traegt sonst jeder dasselbe
Symbol: im Bericht staenden dann mehrere gleich aussehende Gleichungen mit
verschiedenen Zahlen. Mit Index wird daraus `f_{yd,\text{B500B}}`.

Ein vorhandener Tiefindex wird erweitert, ein Hochgestelltes bleibt aussen:

```
f_{yd}        -> f_{yd,\text{B500B}}
E_s           -> E_{s,\text{B500B}}
\gamma_s      -> \gamma_{s,\text{B500B}}
f_{yk}^{-}    -> f_{yk,\text{B500B}}^{-}
```

### Baustoffart

```python
class Baustoffart(Wahl)
```

- `BETON = ('beton', T('Beton'))`
- `BETONSTAHL = ('betonstahl', T('Betonstahl'))`
- `BAUSTAHL = ('baustahl', T('Baustahl'))`
- `SPANNSTAHL = ('spannstahl', T('Spannstahl'))`
- `HOLZ = ('holz', T('Holz'))`
- `PROFILBLECH = ('profilblech', T('Profilblechstahl'))`
- `FLUESSIGKEIT = ('fluessigkeit', T('Flüssigkeit'))`
- `MAUERWERK = ('mauerwerk', T('Mauerwerk'))`
- `BODEN = ('boden', T('Boden'))`

### erdbeschleunigung

```python
def erdbeschleunigung(praefix: str, abschnitt: Abschnitt) -> Tuple[WertDef, Vorgabe]
```

g des Bauteils mit dem Namensraum `praefix`, als Vorgabe für sein
Eigengewicht. Bis 2026-12-20 schrieben das Decke, Mauerwerk, Fundament
und Balkensystem je selbst.

### KennwertVorlage

```python
@dataclass(frozen=True)
class KennwertVorlage
```

Beschreibung eines Baustoffkennwerts – unabhaengig vom konkreten Material.

Ist `funktion` gesetzt, wird der Kennwert gerechnet; sonst ist er eine
Eingabe, deren Zahlenwert aus der Sortenvorlage kommt.

- `kurzname: str`
- `symbol: str`
- `einheit: Einheit = EINHEITSLOS`
- `beschreibung: str = ''`
- `referenz: str = ''`
- `stellen: int = 2`
- `funktion: Optional[FormelFunktion] = None`
- `vorlage_latex: Optional[str] = None`
- `eingaben: Tuple[str, ...] = ()` – Kurznamen der Kennwerte desselben Baustoffs, die eingehen.
- `festwert: Optional[Groesse] = None` – Normvorgabe, die nicht aus der Sortentabelle kommt (z.B. gamma_c).
- `begruendung: str = ''`
- `name: str = ''` – Name der Formel im Notizbuch, wo die Beschreibung nicht taugt – siehe `GleichungBlock.name`.
- `ueber: Optional[float] = 0.0`
- `ab: Optional[float] = None`
- `unter: Optional[float] = None` – Wo eine Zahl fuer ihn liegen muss ([[opencivil.material.basis#KennwertVorlage.bereich|bereich]]): ohne Angabe ueber null. Ein Boden darf keine Kohaesion haben und keine undrainierte Scherfestigkeit, c'_k = 0 und s_u,k = 0; sein Reibungswinkel liegt unter 90° ([[opencivil.material.boden]]). Seit 2026-12-18; bis dahin galt fuer jeden Kennwert «ueber null».
- `bis_kennwert: Optional[str] = None` – Ein Kennwert desselben Materials, den dieser nicht uebersteigen darf – die feuchte Raumlast eines Bodens nicht die gesaettigte. Die Regel steht einmal, beim kleineren, wie [[opencivil.core.bereich#Bereich|bis_feld]] bei einem Feld; gefragt wird sie mit den Zahlen, die gelten ([[opencivil.projekt.eintraege#MaterialEintrag.regeln|regeln]]).
- `heisst: str = ''` – Wie er in einer Meldung heisst, wo die Beschreibung dafuer zu lang ist: «Raumlast γ» – leer: die Beschreibung.

#### KennwertVorlage.ist_berechnet

```python
@property
def ist_berechnet(self) -> bool
```

#### KennwertVorlage.bereich

```python
@property
def bereich(self) -> Bereich
```

Wo eine Zahl fuer ihn liegen muss: ohne eigene Grenzen ueber null.
Festigkeiten, Moduln, Dehnungen, Teilsicherheitsbeiwerte sind ihrer
Natur nach positiv; eine Null oder ein negativer Wert liefert keine
falsche Zahl, sondern gar keine – gamma_c = 0 endete in einem
ZeroDivisionError, ein negatives f_ck in einer komplexen Wurzel.
Beides kam als Absturzmeldung beim Benutzer an.

Gefragt vor dem Rechnen und am Feld
([[opencivil.projekt.eintraege#MaterialEintrag.regeln|regeln]]); bis zu
ihm gehen die Pfeile (`materialarten` im Katalog). Bis 2026-12-11
hiess er `kennwertbereich` und stand beim Bauen.

#### KennwertVorlage.ist_festwert

```python
@property
def ist_festwert(self) -> bool
```

#### KennwertVorlage.definition

```python
def definition(self, praefix: str, symbol_index: str='') -> WertDef
```

### tabellenwert

```python
def tabellenwert(kurzname: str, symbol: str, beschreibung: str, referenz: str, stellen: int, einheit: Einheit=N_PRO_MM2) -> KennwertVorlage
```

Ein Kennwert, dessen Zahl die Sortentabelle gibt – meist eine
Festigkeit in N/mm². Bis 2026-12-11 schrieben Baustahl, Holz und
Mauerwerk je einen eigenen Helfer dafuer.

### Baustoff

```python
@dataclass
class Baustoff(Rechenobjekt)
```

Ein konkretes Material im Modell: eigener Namensraum, eigene Berechnungen.

Beispiel:

```python
c30 = beton("C30/37")
werk.registriere(*c30.berechnungen)
werk.setze(c30.id_von("f_ck"), Groesse(32, MPA))   # abweichender Wert
loesung = werk.loese(c30.id_von("f_cd"))
```

- `WAS = T('Baustoff')`
- `id: str` – Namensraum, z.B. `beton.C30_37`.
- `name: str` – Anzeigename, z.B. `C30/37`.
- `art: Baustoffart`
- `sorte: str = ''`
- `symbol_index: str = ''` – Index, der an die Symbole dieses Baustoffs gehaengt wird – leer, solange es nur einen seiner Art gibt. Steht hier, damit auch die Nachweise ihn erreichen. Sie bauen Symbole wie `f_{cd}` selbst, und ohne den Index waere bei zwei Betonen nicht zu sehen, welcher gemeint ist. Vergeben wird er beim Aufbau des Projekts, wo sich zaehlen laesst, wie viele Baustoffe einer Art vorkommen.
- `definitionen: Dict[str, WertDef] = field(default_factory=dict)`
- `berechnungen: List[Berechnung] = field(default_factory=list)`

#### Baustoff.eingabename

```python
def eingabename(self, kurzname: str) -> str
```

Der Name, unter dem ein Nachweis einen Kennwert dieses Baustoffs
liest, z.B. `E_s__B500B` – mit der Kennung des Baustoffs, weil ein
Nachweis die Kennwerte mehrerer Baustoffe nebeneinander lesen kann.

#### Baustoff.bezug

```python
def bezug(self, kurzname: str) -> Eingabebezug
```

Ein Kennwert als Eingabe eines Nachweises, unter [[opencivil.material.basis#Baustoff.eingabename|eingabename]].

#### Baustoff.definition

```python
def definition(self, kurzname: str) -> WertDef
```

#### Baustoff.kurzname_pruefen

```python
def kurzname_pruefen(self, kurzname: str) -> str
```

#### Baustoff.kennwerte

```python
@property
def kennwerte(self) -> Tuple[str, ...]
```

#### Baustoff.ins_rechenwerk

```python
def ins_rechenwerk(self, werk) -> 'Baustoff'
```

Meldet Berechnungen und Sortenwerte beim Rechenwerk an.

Die Sortenwerte werden als [[opencivil.core.berechnung#Vorgabe|Vorgabe]]-Berechnungen registriert und
nicht als gesetzte Eingaben – so bleiben sie normale Knoten im Graphen
und der Benutzer kann sie mit `werk.setze(...)` ueberschreiben.

Mehrfaches Anmelden ist ausdruecklich erlaubt und wirkungslos: derselbe
Beton wird von jedem Querschnitt gebraucht, der ihn verwendet, und keiner
von ihnen kann wissen, ob ein anderer ihn schon angemeldet hat.

#### Baustoff.ist_angemeldet

```python
def ist_angemeldet(self, werk) -> bool
```

Prueft, ob dieser Baustoff im Rechenwerk schon bekannt ist.

### Sorte

```python
class Sorte(ABC)
```

Eine Zeile einer Sortentabelle: welche Zahlen ein Material dieser Sorte
bekommt ([[opencivil.material.basis#Sorte.werte|werte]]), und wo die Normstelle eines Kennwerts eine
andere ist als in den Vorlagen seiner Art ([[opencivil.material.basis#Sorte|referenzen]]) – beim
«Stahl II». Jede Art hat ihre Zeile; eine ohne Werte faellt schon beim
Laden ihrer Tabelle auf.

- `referenzen: Tuple[Tuple[str, str], ...] = ()`

#### Sorte.werte

```python
@abstractmethod
def werte(self) -> Dict[str, Groesse]
```

Je Kennwert der Tabelle seine Zahl, in der Einheit seiner Vorlage.

### zum_anlegen

```python
def zum_anlegen(erste: str, sorten: Iterable[str]) -> Tuple[str, ...]
```

Die Sorten in der Folge, in der das Fenster «Neues Material» sie anbietet:
`erste` vorne, die anderen wie in ihrer Tabelle – bei jeder Art ausser
dem Beton ([[opencivil.material.beton#betonsorten_zum_anlegen|betonsorten_zum_anlegen]]).
Bis 2026-12-11 schrieb jede Art das selbst.

### erzeuge

```python
def erzeuge(art: Baustoffart, sorten: Mapping[str, Sorte], vorlagen: Sequence[KennwertVorlage], sorte: str, *, name: Optional[str]=None, praefix: Optional[str]=None, abweichungen: Optional[Mapping[str, Groesse]]=None, symbol_index: str='') -> Baustoff
```

Giesst aus den Vorlagen einer Art ein Material der `sorte`, mit eigenem
Namensraum – die eine Stelle fuer jede Art; ihr Erzeuger
([[opencivil.material.beton#beton|beton]] und die anderen) nennt nur
Tabelle und Vorlagen. Die Zahlen gibt die Zeile der Tabelle
([[opencivil.material.basis#Sorte.werte|Sorte.werte]]), mit ihren eigenen Normstellen; `abweichungen`
gehen vor, etwa bei einem eigenen Material. `name` ist sonst die Sorte;
`praefix` gibt einen eigenen Namensraum, wo es mehrere derselben Sorte
gibt; `symbol_index` haengt an jedes Zeichen. Bis 2026-12-11 schrieb
jede Art diesen Rahmen selbst.


## Konstanten

- `_SYMBOL = re.compile('^(?P<basis>.+?)(?:_\\{(?P<tief_lang>[^{}]*)\\}|_(?P<tief_…` – Symbol mit optionalem Index und optionalem Hochgestellten, z.B. `f_{yk}^{-}`.
- `ERDBESCHLEUNIGUNG = Groesse(10.0, M_PRO_S2)` – Die Erdbeschleunigung, die aus einer Dichte ein Gewicht macht – 10 m/s² nach Vorgabe des Benutzers (2026-10-23): so wiegt Stahlbeton 25 kN/m³ und Wasser 10 kN/m³. Bis 2026-11-27 stand sie bei den Stabwerken; seither braucht sie auch die Fluessigkeit ([[opencivil.material.fluessigkeit]]).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.bereich]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.werk]]
- [[opencivil.decke.werk]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erddruck.werk]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.arten]]
- [[opencivil.material.baustahl]]
- [[opencivil.material.beton]]
- [[opencivil.material.betonstahl]]
- [[opencivil.material.boden]]
- [[opencivil.material.fluessigkeit]]
- [[opencivil.material.holz]]
- [[opencivil.material.mauerwerk]]
- [[opencivil.material.profilblech]]
- [[opencivil.material.spannstahl]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.handrechnung]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.nachweis.qa_verbund_kennzahlen]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.spannungsgrenzen]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.hilfe]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.bindung]]
- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.erdbeben]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.platte]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.bauweise]]
- [[opencivil.querschnitt.bewehrungselemente]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.profilblech]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.werkstoffe]]
- [[opencivil.spannungsanalyse.modul]]
- [[opencivil.spannungsanalyse.riss]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.spannungsanalyse.schnitt]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stahlbau.querschnitt]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.verbindungen.arten.feuchte]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbund.blechdecke]]
- [[opencivil.verbund.querschnitt]]
- [[opencivil.verbund.stuetze]]
- [[opencivil.verbund.widerstand]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.werkstoffkurven]]
- [[opencivil.web.zeichengeometrie]]
