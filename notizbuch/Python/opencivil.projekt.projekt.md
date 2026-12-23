---
erzeugt: ae841d9d47e7
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/projekt.py
> das Projekt als Ganzes.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/projekt.py)

## VERANTWORTUNG

Das [[opencivil.projekt.projekt#Projekt|Projekt]] haelt Materialien und Bauteile zusammen und ist das, was
gespeichert, geoeffnet und gerechnet wird. Hier stehen der Zugriff auf die
Teile, das Rechnen ohne Oberflaeche, die Pruefungen ueber mehrere Teile
hinweg (eindeutige Kennungen und Materialnamen), die Sandbox jeder App,
Speichern und Laden. Womit ein Skript Materialien und Bauteile anlegt, erbt
das Projekt vom [[opencivil.projekt.baukasten|baukasten]]. Das Beispiel, mit dem die Oberflaeche
startet, und das Pruefprojekt «Jeder Nachweis» baut
[[opencivil.projekt.beispiele]].

Gebaut wird in [[opencivil.projekt.aufbau]]; [[opencivil.projekt.projekt#Projekt.aufbauen|Projekt.aufbauen]]
reicht nur weiter.

## Inhalt

### Projekt

```python
@dataclass
class Projekt(Baukasten, Beschreibung)
```

Die vollstaendige, speicherbare Beschreibung eines Projekts.

- `STAMM = T('Projekt')`
- `name: str = 'Neues Projekt'`
- `materialien: List[MaterialEintrag] = field(default_factory=list)`
- `querschnitte: List[QuerschnittEintrag] = field(default_factory=list)`
- `querschnittsanalysen: List[QuerschnittsanalyseEintrag] = field(default_factory=list)` – Gezeichnete Querschnitte: Polygone, Bewehrung, Schubwände.
- `schnee_wind: List[SchneeWindEintrag] = field(default_factory=list)` – Gebäude an ihrem Ort, für ihre Lasten aus Schnee nach SIA 261.
- `balkensysteme: List[BalkensystemEintrag] = field(default_factory=list)` – Ebene Rahmen: Knoten, Stäbe, Lager, Lasten, Lastfälle.
- `balkensysteme3d: List[Balkensystem3dEintrag] = field(default_factory=list)` – Rahmen im Raum: wie die ebenen, mit x, y und z und Torsion.
- `balkensysteme_analytisch: List[BalkensystemAnalytischEintrag] = field(default_factory=list)` – Ebene Rahmen in Zeichen – Vielfache von L, EI, EA, q, F und M –, mit Formeln als Ergebnis.
- `decken: List[DeckeEintrag] = field(default_factory=list)` – Stahlbetondecken nach der Streifenmethode: Platten, Lager, Stützen, Träger.
- `durchstanzstellen: List[DurchstanzEintrag] = field(default_factory=list)` – Stützen und Wände, an denen das Durchstanzen nachgewiesen wird.
- `fachwerkmodelle: List[FachwerkmodellEintrag] = field(default_factory=list)` – Scheiben mit Lagern und Lasten, für die ein Fachwerk gesucht wird – eben, ohne Bemessung.
- `verbindungen: List[VerbindungEintrag] = field(default_factory=list)` – Verbindungen: ein Träger an einer Stütze oder einem Hauptträger, ein Holz an Schlitzblechen.
- `mauerwerke: List[MauerwerkEintrag] = field(default_factory=list)` – Wände aus unbewehrtem Mauerwerk, in der Ansicht mit Türen, Fenstern und Stürzen.
- `grundbrueche: List[GrundbruchEintrag] = field(default_factory=list)` – Flachfundamente mit Grundbruch und Gleiten.
- `setzungen: List[SetzungEintrag] = field(default_factory=list)` – Flachfundamente auf geschichtetem Baugrund, mit ihrer Setzung.
- `einzelfundamente: List[EinzelfundamentEintrag] = field(default_factory=list)` – Einzelfundamente aus Stahlbeton unter einer Stütze, mit ihrem Baugrund – jedes bindet einen Grundbruch und Setzungen ([[opencivil.projekt.projekt#Projekt.gebundene|gebundene]]).
- `streifenfundamente: List[StreifenfundamentEintrag] = field(default_factory=list)` – Streifenfundamente aus Stahlbeton unter einer Wand, je Meter – wie die Einzelfundamente.
- `pfaehle: List[PfahlEintrag] = field(default_factory=list)` – Einzelpfähle: Bohr- und Mikropfähle mit äusserem und innerem Widerstand.
- `boeschungen: List[BoeschungEintrag] = field(default_factory=list)` – Böschungen im Schnitt, aus Schichten und Grundwasser – für ihre Stabilität.
- `erddruecke: List[ErddruckEintrag] = field(default_factory=list)` – Wände mit dem Boden dahinter, für ihren Erddruck – Schichten, Grundwasser und Auflast.
- `stuetzmauern: List[StuetzmauerEintrag] = field(default_factory=list)` – Winkelstützmauern mit ihrem Boden, je Meter – sie binden Grundbruch und Setzung.
- `erdbeben: List[ErdbebenEintrag] = field(default_factory=list)` – Gebäude im Erdbeben, nach dem Ersatzkraftverfahren – Geschosse, jedes mit seinem Kern.
- `skripte: List[SkriptEintrag] = field(default_factory=list)` – Die Python-Skripte der App «Python» – gespeichert, nicht gerechnet.
- `sandboxen: Dict[str, str] = field(default_factory=dict)` – Je Liste einer App ([[opencivil.projekt.projekt#Konstanten|APPLISTEN]]) die Kennung ihrer Sandbox, des Eintrags zum Ausprobieren – siehe [[opencivil.projekt.projekt#Projekt.sandbox_zuruecksetzen|sandbox_zuruecksetzen]]. Hier und nicht an den Eintraegen: so steht die Regel an einer Stelle, und eine Kopie der Sandbox ist von selbst ein gewoehnlicher Eintrag.
- `vergeben: Dict[str, int] = field(default_factory=dict)` – Je Vorsilbe die hoechste Nummer, die das Projekt je vergeben hat – an Materialien, Bauteile, Skripte: eine Kennung kommt nie wieder ([[opencivil.projekt.netz#neue_kennung|neue_kennung]]).

#### Projekt.material

```python
def material(self, kennung: str) -> MaterialEintrag
```

#### Projekt.querschnitt

```python
def querschnitt(self, kennung: str) -> QuerschnittEintrag
```

#### Projekt.querschnittsanalyse

```python
def querschnittsanalyse(self, kennung: str) -> QuerschnittsanalyseEintrag
```

#### Projekt.bauteile

```python
def bauteile(self) -> List[Any]
```

Alle Bauteile in der Reihenfolge der Beschreibung – siehe [[opencivil.projekt.aufbau#Konstanten|BAUTEILE]].

#### Projekt.nur

```python
def nur(self, kennung: str) -> 'Projekt'
```

Eine Kopie, in der von den Bauteilen nur dieses eine steht – mit
denen, deren Querschnitt es nimmt (`bezuege`), auch ueber mehrere
Stufen; die Materialien bleiben. So rechnet die Bewehrungssuche: die
anderen Bauteile kann sie nicht beeinflussen, und ihre Urteile
zaehlten sonst mit. Und so holt der MCP-Zugang die Herleitung eines
Bauteils – ein Stab, dessen Querschnitt eine Analyse ist, rechnete
ohne sie nicht. Fuer einen gebundenen Eintrag bleibt sein Fundament:
aus ihm entsteht er.

#### Projekt.bezuege_von

```python
def bezuege_von(self, kennung: str) -> List[str]
```

Die Bauteile, deren Werte dieses liest, auch ueber mehrere Stufen –
ohne es selbst, in der Folge der Bauteile. Eine Analyse, die die
Stellen eines Systems nimmt, liest auch die Analysen, die seine Staebe
als Querschnitt haben: aendert sich eine davon, gilt ihr Ergebnis
nicht mehr. Ein Kreis endet, wo er sich schliesst – eine Analyse kann
die Stellen eines Systems nehmen, dessen Staebe sie selbst als
Querschnitt haben. Die eine Stelle fuer diese Regel: fuer
[[opencivil.projekt.projekt#Projekt.nur|nur]] und fuer den Zwischenspeicher
([[opencivil.web.speicher#Lauf.abdruck|abdruck]]).

#### Projekt.bauteil

```python
def bauteil(self, kennung: str) -> Any
```

Ein Bauteil gleich welcher Art – eine Platte, eine Analyse, ein System.

#### Projekt.freie_kennung

```python
def freie_kennung(self, vorsilbe: str) -> str
```

Eine Kennung, die es im Projekt nie gab – siehe [[opencivil.projekt.netz#neue_kennung|neue_kennung]].

#### Projekt.gebundene

```python
def gebundene(self) -> Dict[str, Any]
```

Je Kennung eines gebundenen Eintrags der Eintrag, der ihn bindet.

#### Projekt.gebundene_vergeben

```python
def gebundene_vergeben(self) -> None
```

Jedem gebundenen Eintrag, dem sie fehlt, eine Kennung – nach jeder
Tat am Projekt, wo die Sandboxen entstehen, und beim Anlegen
([[opencivil.projekt.fundament#Fundamenteintrag.gebundene_vergeben|gebundene_vergeben]]).

#### Projekt.bauteilkennungen

```python
def bauteilkennungen(self) -> List[str]
```

Die Kennungen aller Bauteile, dazu die der gebundenen – fuer die Zwischenspeicher.

#### Projekt.kennung_fuer

```python
def kennung_fuer(self, liste: str) -> str
```

Eine neue Kennung fuer einen Eintrag der App mit dieser Liste ([[opencivil.projekt.projekt#Konstanten|APPLISTEN]]).

#### Projekt.gebundener

```python
def gebundener(self, kennung: str) -> Tuple[str, Any]
```

Ein gebundener Eintrag, wie sein Fundament ihn heute bindet, mit der
Liste seiner App – gebaut aus dem Fundament allein. Rechnet es nicht,
gibt es ihn nicht, und der Fehler sagt es am Fundament.

#### Projekt._gebunden_kopieren

```python
def _gebunden_kopieren(self, kennung: str, sprache: str) -> Any
```

⧉ an einem gebundenen Eintrag: er wird ein freier seiner App, mit den
Zahlen, die das Fundament ihm heute gibt, am Ende ihrer Liste.

#### Projekt.verweise

```python
def verweise(self, kennung: str) -> List[Any]
```

Die Bauteile, die auf diese Kennung zeigen – als Material oder als
Querschnitt ([[opencivil.projekt.projekt#Projekt|materialien]] und [[opencivil.projekt.projekt#Projekt|bezuege]] jedes Eintrags).
Solange hier etwas steht, loescht [[opencivil.projekt.projekt#Projekt.eintrag_loeschen|eintrag_loeschen]] sie nicht.

Eine Sandbox haelt nichts fest: zeigt sie auf etwas Geloeschtes, sagt
sie es selbst, und zurueckgesetzt nimmt sie wieder das erste Material.
Sonst liesse sich der einzige Beton nicht loeschen, weil die Sandbox
der Platten ihn nimmt.

#### Projekt.eigener_name

```python
def eigener_name(self, art: str) -> str
```

Der erste freie Name eines eigenen Materials: BE1, BE2 ..., S1 ..., ST1 ...,
SP1 ..., H1 ..., PB1 ... oder FL1 ...

#### Projekt.rechnen

```python
def rechnen(self) -> Ergebnis
```

Alles rechnen, was die Oberflaeche auch rechnet – ohne sie.

Dieselben Ziele in derselben Reihenfolge ([[opencivil.projekt.aufbau.kern#Aufbau.alle_ziele|Aufbau.alle_ziele]]),
also derselbe Bericht – ohne die Sandboxen, wie dort
([[opencivil.projekt.projekt#Projekt.ohne_sandboxen|ohne_sandboxen]]). Ohne Zwischenspeicher: der lohnt sich erst,
wenn man dieselbe Platte hundertmal rechnet.

#### Projekt.eintrag_anlegen

```python
def eintrag_anlegen(self, liste: str, sprache: str='de') -> Any
```

«+» einer App: ein frischer Eintrag nach der Vorlage seiner Klasse und
mit dem ersten Material jeder Art, die er nimmt
([[opencivil.projekt.eintraege#Beschreibung.frisch|frisch]]), unter einer
Kennung, die es im Projekt nie gab, am Ende der Liste – und mit dem
Namen, den «+» gibt: «Platte 1» ([[opencivil.projekt.namen#naechster_name|naechster_name]]). Fehlt ein
Material, das er nimmt, rechnet er erst, wenn eines da ist, wie die
Sandbox. Was das Werkzeug an ihm benennt, heisst in `sprache`.

#### Projekt.eintrag_kopieren

```python
def eintrag_kopieren(self, kennung: str, sprache: str='de') -> Any
```

⧉: eine Kopie gleich hinter dem Original, alles wie dort, nur Kennung
und Name neu – «Decke über EG (Kopie)» ([[opencivil.projekt.namen#kopie_name|kopie_name]]), in
`sprache`. Die Kopie der Sandbox ist ein gewoehnlicher Eintrag und
heisst wie ein neuer, «Platte 1».

Die Kopie eines Materials ist immer ein eigenes (Benutzer,
2026-10-19): eine Normsorte gibt es im Projekt nur einmal. Sie heisst
wie jedes eigene, BE2, S3 … ([[opencivil.projekt.projekt#Projekt.eigener_name|eigener_name]]), und nimmt die
Sorte des Originals als Vorlage und seine Abweichungen mit.

Die Kopie eines Fundaments bindet eigene Eintraege, unter neuen
Kennungen. Die Kopie eines gebundenen Eintrags ist ein freier seiner
App ([[opencivil.projekt.projekt#Projekt._gebunden_kopieren|_gebunden_kopieren]]).

#### Projekt.eintrag_loeschen

```python
def eintrag_loeschen(self, kennung: str) -> Any
```

×: ein Eintrag einer App oder ein Material geht – nicht die Sandbox,
die nur zurueckgesetzt wird, nicht ein gebundener Eintrag, der zu
seinem Fundament gehoert, und nicht, solange ein Bauteil auf ihn
zeigt ([[opencivil.projekt.projekt#Projekt.verweise|verweise]]); der Fehler nennt dann die Bauteile. Gibt den
geloeschten Eintrag zurueck.

#### Projekt._app

```python
def _app(self, liste: str) -> Tuple[type, str]
```

Klasse und Vorsilbe der App mit dieser Liste ([[opencivil.projekt.projekt#Konstanten|APPLISTEN]]).

#### Projekt._ort

```python
def _ort(self, kennung: str) -> Tuple[str, int]
```

In welcher Liste der Eintrag steht – der Materialien oder einer App – und wo darin.

#### Projekt.ist_sandbox

```python
def ist_sandbox(self, kennung: str) -> bool
```

Ob dieser Eintrag die Sandbox seiner App ist.

#### Projekt.sandbox_zuruecksetzen

```python
def sandbox_zuruecksetzen(self, liste: str, sprache: str='de') -> Any
```

Die Sandbox einer App, frisch: nach der Vorlage ihrer Klasse und mit
dem ersten Material jeder Art, das sie nimmt, wie ein neuer Eintrag
der Oberflaeche ([[opencivil.projekt.eintraege#Beschreibung.frisch|frisch]]),
in `sprache`. Sie selbst heisst in jeder «Sandbox» ([[opencivil.projekt.projekt#Konstanten|SANDBOX]]).
Eine vorhandene wird an ihrem Platz ersetzt und behaelt ihre Kennung
– wer auf sie zeigt, zeigt weiter auf sie. Eine fehlende kommt
zuoberst in die Liste.

#### Projekt.sandboxen_anlegen

```python
def sandboxen_anlegen(self, *, frisch: bool=False, sprache: str='de') -> None
```

Jede Sandbox, die fehlt – in einem neuen Projekt, in einer Datei, die
noch keine kennt. Mit `frisch` beginnt auch jede vorhandene neu: so
startet die Seite (Benutzer, 2026-11-20). Dazu die Kennungen der
Eintraege, die ein Fundament bindet, wo sie fehlen
([[opencivil.projekt.projekt#Projekt.gebundene_vergeben|gebundene_vergeben]]).

#### Projekt.ohne_sandboxen

```python
def ohne_sandboxen(self) -> 'Projekt'
```

Eine Kopie ohne die Sandboxen – das Projekt, wie es im Bericht steht.

#### Projekt.pruefen

```python
def pruefen(self) -> None
```

Prueft die Form der Beschreibung – vor jedem Rechnen und beim Oeffnen
einer Datei: jedes Feld gegen das, was an ihm steht
([[opencivil.projekt.lesen#felder_pruefen|felder_pruefen]]), eine Kennung je
Eintrag und die Sorte jedes Materials. Was in Python gebaut wurde,
geht so durch dieselbe Tuer wie eine Datei.

Den Inhalt – Bereiche, die Regeln der Bauteile und Materialien, ihre
Namen – prueft erst das Rechnen
([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]): ein abgelegtes
Projekt mit zwei gleich benannten Materialien soll sich oeffnen und
korrigieren lassen.

#### Projekt.regeln

```python
def regeln(self, wo: str) -> Iterator[ProjektFehler]
```

Die Namen der Materialien, vor dem Rechnen – je Material einer. Die
Meldung nennt nur den Namen: bis 2026-12-03 standen die Kennungen
dabei, «(b77 und b78)», die der Benutzer nirgends sieht.

#### Projekt.inhalt_pruefen

```python
def inhalt_pruefen(self) -> None
```

Prueft den Inhalt, vor jedem Rechnen und vor jeder Suche: Bereiche
und Regeln jedes Eintrags ([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]).
Die Form prueft [[opencivil.projekt.projekt#Projekt.pruefen|pruefen]].

#### Projekt.aufbauen

```python
def aufbauen(self, **wie: Any) -> Aufbau
```

Baut aus der Beschreibung ein vollstaendiges Rechenwerk.

Die Arbeit steht in [[opencivil.projekt.aufbau#aufbauen|opencivil.projekt.aufbau.aufbauen]], neben
dem [[opencivil.projekt.aufbau.kern#Aufbau|Aufbau]], der dabei herauskommt; `wie` sind deren
Angaben, etwa `schnell`. Fehlt einem gebundenen
Eintrag die Kennung – wer in Python baut, legt Kombinationen ohne an
–, bekommt er sie zuerst ([[opencivil.projekt.projekt#Projekt.gebundene_vergeben|gebundene_vergeben]]): die Seite hat
sie schon, jede Tat am Projekt vergibt sie.

#### Projekt.speichern

```python
def speichern(self, pfad: str | Path) -> Path
```

Schreibt das Projekt als Projektdatei, wie «Speichern» der
Oberflaeche: eine Mappe mit ihm allein, mit ihrer Datenfassung
([[opencivil.projekt.datenfassung|datenfassung]]) – geprueft wie beim Lesen
([[opencivil.projekt.mappe#Mappe.pruefen|pruefen]]): was hier
gespeichert ist, geht auch wieder auf. Geschrieben wie jede
Projektdatei ([[opencivil.projekt.datei#schreiben|schreiben]]): bricht
etwas ab, bleibt die alte heil.

#### Projekt.laden

```python
@classmethod
def laden(cls, pfad: str | Path) -> 'Projekt'
```

Das Projekt einer Projektdatei mit einem einzigen, aus jeder
Datenfassung ([[opencivil.projekt.mappe#Mappe.oeffnen|oeffnen]]). Was
dabei an einer aelteren angepasst ist, sagt eine Warnung; die Datei
selbst bleibt, wie sie ist.

#### Projekt.neu

```python
@classmethod
def neu(cls, name: str='', *, sprache: str='de') -> 'Projekt'
```

Ein neues Projekt, wie es «+» in der Oberflaeche anlegt: je
Materialart eine Sorte ([[opencivil.projekt.projekt#Konstanten|NEUES_PROJEKT]]) und ohne Bauteile. So
rechnet das erste Bauteil jeder App gleich. Die Sandboxen legt die
Oberflaeche dazu an ([[opencivil.projekt.projekt#Projekt.sandboxen_anlegen|sandboxen_anlegen]]); wer in Python
rechnet, braucht sie nicht. Ohne `name` heisst es «Neues Projekt»,
in `sprache`.

#### Projekt.beispiel

```python
@classmethod
def beispiel(cls) -> 'Projekt'
```

Das Beispiel, mit dem die Oberflaeche startet – gebaut in [[opencivil.projekt.beispiele|.beispiele]].

#### Projekt.jeder_nachweis

```python
@classmethod
def jeder_nachweis(cls) -> 'Projekt'
```

Jeder Nachweis einmal laut – gebaut in [[opencivil.projekt.beispiele|.beispiele]].


## Konstanten

- `APPLISTEN = {**{art.liste: (art.eintrag, art.vorsilbe) for art in BAUTEILE}, 'skr…` – Die Listen der Apps ausser den Materialien, je mit der Klasse ihrer Eintraege und der Vorsilbe ihrer Kennungen: die Bauteilarten ([[opencivil.projekt.aufbau#Konstanten|BAUTEILE]]) und die Skripte der App «Python». Was «+» in ihnen anlegt, steht im Katalog (`neu`); jede hat eine Sandbox.
- `SANDBOX = 'Sandbox'` – Wie die Sandbox jeder App heisst (Benutzer, 2026-11-20).
- `NEUES_PROJEKT = {**{name: art.anlegen[0] for name, art in MATERIALARTEN.items()}, 'ho…` – Womit ein neues Projekt anfaengt: je Materialart eine Sorte, damit jede App gleich rechnet (Plan vom 2026-11-27; bis dahin nur Beton und Betonstahl) – die erste, die das Fenster «Neues Material» anbietet. Nur das Holz ist GL24h, wie im Plan, nicht C24. Bis 2026-12-11 stand hier je Art ihre Sorte; eine neue Art haette fehlen koennen.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.ergebnis]]
- [[opencivil.material.arten]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.datei]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.mappe]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.namen]]
- [[opencivil.projekt.netz]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.skript]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.projekt.verbindung]]

## Gebraucht von

- [[opencivil.mcp.sitzung]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.beispiele_boeschung]]
- [[opencivil.projekt.beispiele_einfach]]
- [[opencivil.projekt.beispiele_fundament]]
- [[opencivil.projekt.beispiele_mauerwerk]]
- [[opencivil.projekt.beispiele_stuetzmauer]]
- [[opencivil.projekt.beispiele_verbindung]]
- [[opencivil.projekt.beispielsammlung]]
- [[opencivil.projekt.mappe]]
- [[opencivil.web.katalogdaten]]
