---
erzeugt: 3e4494a8e822
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/qa_elemente.py
> die Elemente einer Querschnittsanalyse, wie der Kern sie sieht.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/qa_elemente.py)

## VERANTWORTUNG

Die Teile, aus denen eine Analyse gezeichnet ist, soweit sie keine eigene
Datei haben – Knoten, Polygone, Staebe, Stablinien, Schubwaende und
Hilfslinien –, und [[opencivil.projekt.qa_elemente#elemente|elemente]]: aus allen Teilen einer Analyse die
Elemente mit Name, Kennung und Koordinaten in mm ([[opencivil.projekt.qa_elemente#Elemente|Elemente]]). Wie
die Teile auf Knoten verweisen, sagt der Kopf von
[[opencivil.projekt.querschnittsanalyse|querschnittsanalyse]].


## EINE TAFEL

Je Art eine Zeile in [[opencivil.projekt.qa_elemente#Konstanten|ARTEN]]: aus welcher Liste der Analyse, in
welche Liste der Elemente, wie sie auf Knoten verweist – ein Polygon mit
seinen Ecken, ein Punkt mit seinem Knoten, eine Linie mit Anfang und Ende
–, mit welcher Vorsilbe ihre Kennungen beginnen, und wo noetig ein Haken
fuer das, was ein Element dazu traegt: das Profil seine Umrisse, die
Blechverbunddecke ihre Form. Die Vorsilben nimmt die Seite aus dem Katalog
([[opencivil.projekt.qa_elemente#Konstanten|VORSILBEN]]); bis 2026-12-11 standen sie dort ein zweites Mal. Alle uebrigen
Felder der Beschreibung kommen mit, ohne dass jemand sie abschreibt. Bis
2026-12-11 stand je Art eine eigene Schleife da, Feld fuer Feld, und ein
neues Feld kam erst an, wenn es jemand nachtrug – sonst brach die Rechnung
mit einem KeyError ab.

## Inhalt

### KnotenEintrag

```python
@dataclass
class KnotenEintrag(Beschreibung)
```

Ein Punkt der Zeichnung, in mm. Die Elemente verweisen mit seiner Kennung auf ihn.

- `IM_ORT = T('Knoten')`
- `kennung: str = ''`
- `y: float = bereich(0.0, heisst='y', einheit=MM)`
- `z: float = bereich(0.0, heisst='z', einheit=MM)`

### FlaecheEintrag

```python
@dataclass
class FlaecheEintrag(Beschreibung)
```

Ein Polygon des Querschnitts. Ohne Material ist es eine Aussparung.

- `IM_ORT = T('Polygon')` – In der Zeichnung heisst eines ohne Material «Aussparung» ([[opencivil.projekt.qa_elemente#Konstanten|ARTEN]]).
- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)` – Die Ecken als Knoten, der Reihe nach; die erste wird am Ende nicht wiederholt.
- `material: str = materialfeld('beton', 'baustahl', 'holz')` – Kennung des Materials – Beton, Baustahl oder Holz; leer heisst Aussparung. Woraus die Flaechen sind, bestimmt die Bauweise der Analyse ([[opencivil.querschnitt.bauweise|bauweise]]).
- `ueberdeckung: float = bereich(0.0, heisst=T('Überdeckung c'), einheit=MM, ab=0.0)` – Die Ueberdeckung der Bewehrung in mm, eine Hilfe beim Zeichnen: ueber null zeigt das Zeichenfenster das Polygon so weit nach innen gerueckt – bei einer Aussparung nach aussen – und «Überdeckung beachten» schiebt Bewehrung hinein ([[opencivil.querschnitt.geometrie#stab_in_ueberdeckung|stab_in_ueberdeckung]]). Gerechnet wird mit ihr nicht.

#### FlaecheEintrag.ist_aussparung

```python
@property
def ist_aussparung(self) -> bool
```

### StabEintrag

```python
@dataclass
class StabEintrag(Beschreibung)
```

Ein einzelner Bewehrungsstab, an einem Knoten.

- `IM_ORT = T('Stab')`
- `kennung: str = ''`
- `knoten: str = ''`
- `durchmesser: float = bereich(16.0, heisst=T('Durchmesser'), einheit=MM, ueber=0.0)`
- `stahl: str = materialfeld('betonstahl')`

### StablinieEintrag

```python
@dataclass
class StablinieEintrag(Beschreibung)
```

Eine Linie von Staeben – oder eine verschmierte Stahlflaeche.

Je Art ein eigenes Feld fuer die Menge: wer die Art wechselt und wieder
zurueck, findet seine Zahl noch vor. Welche gilt, sagt `art`.

- `IM_ORT = T('Linie')`
- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''` – Anfang und Ende als Knoten.
- `art: Linienart = Linienart.TEILUNG`
- `durchmesser: float = bereich(16.0, heisst=T('Durchmesser'), einheit=MM, ueber=0.0)` – Bei Anzahl und Teilung – und bei verschmierten Staeben – der Stabdurchmesser in mm.
- `flaeche: float = bereich(1000.0, heisst=T('Stahlfläche'), einheit=MM2, ueber=0.0)` – Bei Art «Fläche» die ganze Stahlflaeche der Linie in mm² – von Hand.
- `verschmiert: str = einer_von(VERSCHMIERT, 'flaeche')` – Bei Art «Fläche», wie die Stahlflaeche angegeben ist: `flaeche` von Hand – oder `staebe`: Staebe `durchmesser` im Abstand `teilung` ueber `laenge`, verschmiert (Benutzer, 2026-10-24).
- `laenge: Optional[float] = bereich(None, heisst=T('Länge'), einheit=MM, ueber=0.0)` – Bei verschmierten Staeben die Laenge in mm, ueber die sie liegen – leer: die der Linie.
- `anzahl: float = bereich(5.0, heisst=T('Stabzahl'), ab=1.0)`
- `teilung: float = bereich(150.0, heisst=T('Teilung'), einheit=MM, ueber=0.0)` – Bei Art «Teilung» der Wunschabstand in mm – gerundet auf einen, der aufgeht; bei verschmierten Staeben ihr Abstand, wie er ist.
- `starteisen: bool = True`
- `endeisen: bool = True`
- `stahl: str = materialfeld('betonstahl')`

### SchubwandEintrag

```python
@dataclass
class SchubwandEintrag(Beschreibung)
```

Eine Schubwand: eine Linie ueber dem Querschnitt, mit Dicke und Buegeln.

Ihre Laenge ist der Hebelarm des Fachwerks – gezeichnet wird sie darum
von Gurt zu Gurt. Die Teilung `s` gilt in Laengsrichtung des Bauteils;
im Schnitt ist sie nicht zu sehen.

- `IM_ORT = T('Wand')`
- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''` – Anfang und Ende als Knoten. Die Richtung zaehlt: sie gibt dem Schubfluss sein Vorzeichen.
- `dicke: float = bereich(200.0, heisst=T('Dicke b_w'), einheit=MM, ueber=0.0)`
- `durchmesser: float = bereich(10.0, heisst=T('Bügeldurchmesser'), einheit=MM, ab=0.0)` – Null: ohne Buegel.
- `teilung: float = bereich(150.0, heisst=T('Bügelteilung'), einheit=MM, ueber=0.0)` – In Laengsrichtung.
- `schnitte: int = einer_von(SCHNITTE, 2)` – Wie viele Buegelschenkel die Wand kreuzen, 1 bis 8.
- `stahl: str = materialfeld('betonstahl')`

### HilfslinieEintrag

```python
@dataclass
class HilfslinieEintrag(Beschreibung)
```

Eine Linie, die nur der Konstruktion dient: an ihr fangen, an ihr messen.
Gerechnet wird mit ihr nicht. Geschlossene Hilfslinien lassen sich im
Zeichenfenster zu einer Flaeche machen.

- `IM_ORT = T('Hilfslinie')`
- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''`

### Elemente

```python
@dataclass(frozen=True)
class Elemente
```

Die Elemente einer Analyse, so wie der Kern sie prueft und rechnet:
Koordinaten in mm, und je Element `name` und `kennung`.

Der Name zaehlt je Art ab 1 – «Polygon 1», «Aussparung 2», «Profil 1»,
«Stab 1», «Linie 1», «Wand 3» – und steht so in Berichten und Meldungen. Die
Kennung ist die des Elements (`F1`, `L4`); an ihr erkennt die
Oberflaeche, welches gemeint ist. Die Namen werden hier vergeben und
nirgends sonst – vorher entstanden sie an fuenf Stellen.

Ein Element, das auf einen Knoten verweist, den es nicht gibt, steht in
keiner Liste, sondern in `fehler`. Sein Name bleibt reserviert: die
Elemente danach heissen weiter so wie vorher.

- `polygone: List[dict]` – Je Polygon `punkte`, `material` (leer: Aussparung) und `ueberdeckung`.
- `staebe: List[dict]` – Je Stab `lage`, `durchmesser` und `stahl`.
- `linien: List[dict]` – Je Stablinie die Felder der Beschreibung, `von` und `bis` als Punkte.
- `waende: List[dict]` – Je Schubwand die Felder der Beschreibung, `von` und `bis` als Punkte.
- `spannglieder: List[dict] = field(default_factory=list)` – Je Spannglied die Felder der Beschreibung, `lage` als Punkt.
- `hilfslinien: List[dict] = field(default_factory=list)` – Je Hilfslinie `von` und `bis` – gerechnet wird mit ihnen nichts.
- `schnitte: List[dict] = field(default_factory=list)` – Je Schnitt `von` und `bis` als Punkte und `seite`, die des Pfeils.
- `profile: List[dict] = field(default_factory=list)` – Je Stahlprofil die Felder der Beschreibung, `lage` als Punkt – die Mitte –, dazu `umrisse` in der Zeichnung (der erste aussen, dann die Loecher), `beschreibung`: «HEB 300, um 90° gedreht», und all das in einem: `profillage` ([[opencivil.stahlprofile.lage#Profillage|Profillage]]).
- `blechdecken: List[dict] = field(default_factory=list)` – Je Blechverbunddecke `beton`, `blech`, `lage` als Punkt – die Ecke links unten – und `form` ([[opencivil.querschnitt.profilblech#Blechform|Blechform]]), dazu `namen`: je Materialfeld, wie Meldungen und Bericht den Teil nennen, «Blechverbunddecke 1, Beton» – die Decke hat zwei Materialien, und «Blechverbunddecke 1: noch kein Material gewählt» sagte nicht, welches.
- `fehler: List[dict] = field(default_factory=list)` – Was sich nicht aufloesen liess: `text` und `elemente` (Kennungen), wie eine Meldung.

#### Elemente.flaechen

```python
@property
def flaechen(self) -> List[dict]
```

Jede Flaeche, wie Pruefung und Rechnung sie sehen: erst die Polygone,
in ihrer Folge, dann je Profil sein Umriss aus Baustahl und seine
Loecher als Aussparungen, «Profil 1, innen», dann je
Blechverbunddecke ihr Beton ueber dem Blech. Je Flaeche `name`,
`kennung` (beim Profil auch die des Lochs), `punkte`,
`aussparung`, `material`, `stoffe` – die Arten von Material,
die das Element nimmt –, `ueberdeckung` (beim Profil null) und
`profil`: beim Umriss eines Profils seine Lage, sonst `None`. Ein
Polygon ohne Material ist eine Aussparung, ein Profil ohne Baustahl
nicht: ihm fehlt die Wahl. Gerechnet wird mit Flaechen; ein Profil ist
eine wie jede, nur kennt der Stahlbau aus seiner Lage seine Bleche.

### Verweis

```python
@dataclass(frozen=True)
class Verweis
```

Wie ein Element auf Knoten verweist – in der Form jeder Zeichnung
([[opencivil.projekt.netz#Form|Form]]; bis 2026-12-11 stand sie hier ein
zweites Mal) – und wie seine Lagen im Element heissen.

- `form: netz.Form` – Statt der Felder, die auf Knoten verweisen, kommen die Lagen mit.
- `lagen: Callable[[List[Lage]], Dict[str, Any]]` – Ihre Lagen, wie das Element sie traegt.

### Unaufloesbar

```python
class Unaufloesbar(Exception)
```

Ein Element, das sich nicht zeichnen laesst: sein Satz kommt in `fehler`.

### Elementart

```python
@dataclass(frozen=True)
class Elementart
```

Eine Zeile der Tafel: woher, wohin, wie verwiesen – und was ein Element dazu traegt.

- `liste: str` – Die Liste der Analyse: `flaechen`, `staebe`, …
- `ziel: str` – Die Liste der [[opencivil.projekt.qa_elemente#Elemente|Elemente]]: `polygone`, `staebe`, …
- `verweis: Verweis`
- `vorsilbe: str` – Womit ihre Kennungen beginnen; Arten mit derselben zaehlen gemeinsam – alle Linien «L».
- `wort: Callable[[Any], str] = lambda e: e.IM_ORT` – Das Wort im Namen, wie in Meldungen ueber seine Felder (`IM_ORT`).
- `dazu: Optional[Callable[[str, Any, List[Lage]], Dict[str, Any]]] = None` – Was ein Element ausser seinen Feldern traegt, aus Name, Beschreibung und Lagen.
- `zuletzt: Optional[Callable[[List[dict]], List[dict]]] = None` – Was ueber alle Elemente der Art zu sagen ist, als Saetze wie in `fehler`.

### _profil

```python
def _profil(name: str, p: ProfilEintrag, lagen: List[Lage]) -> Dict[str, Any]
```

Die Umrisse eines Profils in der Zeichnung – ein unbekanntes laesst sich nicht legen.

### _blechdecke

```python
def _blechdecke(name: str, d: BlechdeckeEintrag, lagen: List[Lage]) -> Dict[str, Any]
```

Die Form einer Blechverbunddecke und die Namen ihrer beiden Teile.

### _eine_blechdecke

```python
def _eine_blechdecke(decken: List[dict]) -> List[dict]
```

Eine Analyse rechnet eine Blechverbunddecke – mehr sind ein Fehler an allen.

### _felder

```python
def _felder(e: Any, verweis: Verweis) -> Dict[str, Any]
```

Die Felder der Beschreibung ausser Kennung und Verweisen, wie sie dastehen.

### elemente

```python
def elemente(analyse: Any) -> Elemente
```

Die Elemente einer Analyse
([[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag|QuerschnittsanalyseEintrag]])
mit Name und Kennung, Koordinaten in mm – siehe [[opencivil.projekt.qa_elemente#Elemente|Elemente]].


## Konstanten

- `SCHNITTE = range(1, 9)` – Schnitte eines Buegels durch eine Schubwand: so viele Schenkel kreuzen sie.
- `Lage = Tuple[float, float]` – Eine Lage in der Zeichnung, `(y, z)` in mm.
- `ECKEN = Verweis(netz.FLAECHE, lambda o: {'punkte': tuple(o)})` – Ein Polygon: seine Ecken, `punkte`.
- `PUNKT = Verweis(netz.PUNKT, lambda o: {'lage': o[0]})` – Ein Punkt – ein Stab, ein Profil in seiner Mitte, eine Decke an ihrer Ecke: `lage`.
- `LINIE = Verweis(netz.LINIE, lambda o: {'von': o[0], 'bis': o[1]})` – Eine Linie: Anfang und Ende, `von` und `bis`.
- `ARTEN = (Elementart('flaechen', 'polygone', ECKEN, 'F', wort=lambda f: f.IM_O…` – Je Art eine Zeile, in der Folge, in der die Namen vergeben und Fehler gemeldet werden. Ein Polygon ohne Material ist eine Aussparung.
- `VORSILBEN = {art.liste: art.vorsilbe for art in ARTEN}` – Je Liste der Analyse die Vorsilbe der Kennungen ihrer Elemente – fuer den Kern (`_kennung` der Analyse) und die Seite, ueber den Katalog.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.netz]]
- [[opencivil.projekt.profile]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.stahlprofile.lage]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichengeometrie]]
