---
erzeugt: 9015fda248b4
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/netz.py
> Knoten mit Kennungen, und wie neue dazukommen.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/netz.py)

## VERANTWORTUNG

Eine Zeichnung aus Knoten und Elementen, die auf sie verweisen, braucht zwei
Regeln. Jede steht hier einmal:

1. **Eine Kennung kommt nie wieder** (Benutzer, 2026-11-19). Wer Kennungen
   vergibt – das Projekt, ein Bauteil –, merkt sich je Vorsilbe die
   hoechste je vergebene Nummer (`vergeben`); die neue liegt darueber. Nach
   K1, K2, K7 kommt K8, nicht K3 – und nach dem Loeschen von K8 kommt K9,
   nicht wieder K8. Bis 2026-11-19 zaehlte nur, was noch da war. Eine
   Meldung, eine Auswahl oder eine Diagrammzeile, die auf ein geloeschtes
   Element zeigt, zeigt dann ins Leere – und nicht auf ein anderes, das
   zufaellig dieselbe Kennung erbte. Wer Kennungen selbst schreibt, statt
   sie vergeben zu lassen – der MCP-Zugang –, haelt sich an dieselbe
   Regel ([[opencivil.projekt.netz#von_hand|von_hand]]).
2. **Gleiche Koordinaten sind ein Knoten.** Wer einen Punkt anlegt, der genau
   auf einem bestehenden Knoten liegt, bekommt diesen. So haengen Elemente,
   die sich in einem Punkt treffen, am selben Knoten und bewegen sich
   gemeinsam.

Dazu, wie ein Teil auf Knoten zeigt ([[opencivil.projekt.netz#Form|Form]]), und die Tafel der
Teile eines Bauteils mit Zeichnung ([[opencivil.projekt.netz#Teilart|Teilart]], `TEILE`): ihre
Listen, Vorsilben und Namen, fuer Kern und Zeichenfenster einmal.

Genau gleich, nicht beinahe: was zusammengehoert, faengt das Zeichenfenster
beim Zeichnen. Eine Toleranz hier wuerde zwei Punkte, die jemand absichtlich
einen Hundertstelmillimeter auseinander gesetzt hat, stillschweigend vereinen.

Allgemein gehalten: der Baukasten kennt weder Beton noch Querschnitt, nur
Knoten mit Kennung und Koordinaten – zwei in der Ebene, drei im Raum. Das Zeichenfenster im Browser folgt
denselben Regeln (`web/js/cad_modell.js`), damit es nichts anlegt, was der
Kern anders saehe; der Kern haengt von ihm nicht ab.

## Inhalt

### nummer

```python
def nummer(kennung: str, vorsilbe: str) -> Optional[int]
```

Die Zahl hinter der Vorsilbe – `None`, wenn die Kennung anders gebaut ist.

### neue_kennung

```python
def neue_kennung(besitzer: Any, vorsilbe: str, vorhandene: Iterable[str]) -> str
```

Eine neue Kennung mit dieser Vorsilbe – ueber jeder, die `besitzer` je
vergeben hat, und ueber jeder der `vorhandene`n: eine Datei, die noch
keine Zaehlung kennt, hat nur sie. Der Besitzer merkt sich die neue.

### von_hand

```python
def von_hand(alt: Any, neu: Any, wo: str) -> None
```

Regel 1 fuer ein Bauteil, das jemand als Ganzes selbst schreibt, mit den
Kennungen seiner Elemente – ueber den MCP-Zugang ([[opencivil.mcp]]):
jede Kennung in `neu`, die `alt` nicht hat, liegt ueber jeder Nummer,
die `alt` je vergeben hat. Sonst traefe ein Diagramm, das noch auf
einen geloeschten Lastfall zeigt, einen neuen. `neu` merkt sich danach
je Vorsilbe die hoechste Nummer. Eine Kennung anderer Form als `LF3`
vergibt [[opencivil.projekt.netz#neue_kennung|neue_kennung]] nie; sie zaehlt hier nicht.

### _hoechste

```python
def _hoechste(vergeben: Mapping[str, int], kennungen: Iterable[str]) -> Dict[str, int]
```

`vergeben`, hochgezaehlt auf die Nummer jeder dieser Kennungen, wo sie darueber liegt.

### _kennungen

```python
def _kennungen(eintrag: Any) -> Iterator[str]
```

Die Kennungen der Elemente unter `eintrag`, auch tiefer – nicht seine eigene.

### Netz

```python
class Netz
```

Die Knoten einer Zeichnung – mit dem Zusammenfuehren gleicher Koordinaten.

`besitzer` ist das Bauteil: neue Knoten werden an seine Liste
`knoten` angehaengt, ihre Kennung zaehlt es ([[opencivil.projekt.netz#neue_kennung|neue_kennung]]).
Jeder Knoten hat `kennung` und seine Koordinaten – wie sie
heissen, sagt `achsen`: `y` und `z` im Querschnitt, `x` und `z`
im Balkensystem, `x`, `y` und `z` im 3D-Balkensystem. `neu` baut
einen aus Kennung und Lage – so bleibt der Baukasten bei der Klasse, die
die Beschreibung speichert, ohne sie zu kennen. `zahl` macht aus einer
Koordinate, wie sie gespeichert ist, die Zahl, die verglichen wird: eine
Kommazahl – im Balkensystem analytisch einen Bruch aus «1/3», und
«0.5» ist dort derselbe Ort wie «1/2».

#### Netz.an

```python
def an(self, *koordinaten: Any) -> str
```

Die Kennung des Knotens an diesen Koordinaten – angelegt, wenn es dort noch keinen gibt.

#### Netz.bei

```python
def bei(self, ort: Ort) -> str
```

Die Kennung an `ort` – steht dort keine, ein Punkt: der Knoten dort ([[opencivil.projekt.netz#Netz.an|an]]).

#### Netz.lage

```python
def lage(self, kennung: str) -> Optional[Tuple[Any, ...]]
```

Wo der Knoten liegt – `None`, wenn es ihn nicht gibt.

### Form

```python
@dataclass(frozen=True)
class Form
```

Wie ein Teil auf Knoten zeigt – in jeder Zeichnung gleich, auch im
Zeichenfenster (`web/js/cad_modell.js`, unter demselben `wort`).

- `wort: str` – Wie die Seite sie nennt: `punkt`, `linie`, `zug` oder `flaeche`.
- `felder: Tuple[str, ...]` – Die Felder, die auf Knoten zeigen.
- `knoten: Callable[[Any], Tuple[str, ...]]` – Die Knoten eines Teils, der Reihe nach.
- `verweise: Callable[[Callable[[Ort], str], Any], Dict[str, Any]]` – Die Felder eines neuen Teils, die auf Knoten zeigen, aus seinen Orten – einem bei einem Punkt, sonst der Reihe nach –, je Ort mit seinem Knoten.

### Teilart

```python
@dataclass(frozen=True)
class Teilart
```

Eine Zeile der Tafel `TEILE` eines Bauteils mit Zeichnung: eine Liste
seiner Teile. Daraus folgen ihre Kennungen, die Meldungen über doppelte
Kennungen und Verweise ins Leere
([[opencivil.projekt.aufbau.zeichnung]]) und im Zeichenfenster Arten,
Vorlagen, Anlegen und Titel, über den Katalog (`teile`). Bis
2026-12-11 stand das je App in bis zu sieben Listen, in Python und
JavaScript.

- `liste: str` – Die Liste des Bauteils: `platten`, `gleitkreise`, …
- `klasse: type` – Die Klasse ihrer Teile – unter deren Namen stehen im Katalog Vorlage und Felder.
- `vorsilbe: str` – Womit ihre Kennungen beginnen: «P» – P1, P2.
- `heisst: str` – Wie eines heisst: «Platte P2».
- `mehrzahl: str` – Wie mehrere heissen: «3 Platten».
- `form: Optional[Form]` – Wie eines auf Knoten zeigt – `None`, wenn man es nicht zeichnet: die Querlast.

#### Teilart.als_dict

```python
def als_dict(self) -> Dict[str, Any]
```

Für die Seite: `vorlage` ist der Name der Klasse im Katalog, `form` ihr Wort.

### teilart

```python
def teilart(teile: Sequence[Teilart], liste: str) -> Teilart
```

Die Art der Teile der Liste `liste` – aus der Tafel `TEILE` eines Bauteils.

### ZeichnungInDerEbene

```python
class ZeichnungInDerEbene
```

Zeichnen ohne Oberflaeche fuer ein Bauteil, das in der Ebene `x`, `y`
gezeichnet wird: Decke, Mauerwerk, Fachwerkmodell und Boeschung in m,
Durchstanzen in mm. Bis 2026-12-03 stand das in jeder der vier Klassen
woertlich gleich, beim Durchstanzen bis 2026-12-11.

- `KNOTEN: type` – Die Klasse der Knoten – gebaut aus Kennung, `x` und `y`.
- `TEILE: Tuple[Teilart, ...]` – Die Arten seiner Teile, in der Folge, in der ein Klick im Zeichenfenster trifft: ein Punkt vor einer Linie vor einer Fläche, und was auf anderem liegt – eine Last, ein Loch – vor diesem.
- `knoten: List[Any]`

#### ZeichnungInDerEbene.lagen

```python
def lagen(self) -> Dict[str, Tuple[float, float]]
```

Kennung -> `(x, y)` jedes Knotens, in m.

#### ZeichnungInDerEbene.netz

```python
def netz(self) -> Netz
```

Die Knoten zum Weiterzeichnen: gleiche Koordinaten sind ein Knoten.

#### ZeichnungInDerEbene._zeichnen

```python
def _zeichnen(self, liste: str, orte: Any, felder: Mapping[str, Any]) -> Any
```

Ein neues Teil der Liste `liste` an `orte` – einem bei einem
Punkt, sonst der Reihe nach –, wie [[opencivil.projekt.netz#ZeichnungInDerEbene._anlegen|_anlegen]].

#### ZeichnungInDerEbene._anlegen

```python
def _anlegen(self, liste: str, felder: Mapping[str, Any]) -> Any
```

Ein neues Teil der Liste `liste` mit der naechsten Kennung, gelesen
aus `felder` wie aus der Datei, und angehaengt. Eine Meldung nennt
das Bauteil und die Art: «Decke 'EG': Platte».


## Konstanten

- `Ort = Union[str, Sequence[float]]` – Ein Ort beim Zeichnen ohne Oberflaeche: die Kennung eines Knotens oder seine Koordinaten, in den Achsen und der Einheit des Bauteils – `(x, y)` in m in der Decke, `(y, z)` in mm im Querschnitt.
- `_GEBAUT = re.compile('(\\D+)(\\d+)')` – Wie eine Kennung gebaut ist, die [[opencivil.projekt.netz#neue_kennung|neue_kennung]] vergibt: Vorsilbe und Nummer, `LF3`.
- `PUNKT = Form('punkt', ('knoten',), lambda t: (t.knoten,), lambda knoten, ort:…` – An einem Knoten – eine Stütze, ein Lager, ein Gleitkreis um seinen Mittelpunkt.
- `LINIE = Form('linie', ('von', 'bis'), lambda t: (t.von, t.bis), lambda knoten…` – Von einem Knoten zum anderen.
- `ZUG = Form('zug', ('knoten',), lambda t: tuple(t.knoten), _reihe)` – Ein offener Linienzug, Knoten um Knoten – eine Schicht der Böschung.
- `FLAECHE = Form('flaeche', ('knoten',), lambda t: tuple(t.knoten), _reihe)` – Ein Umriss aus Knoten – eine Platte, eine Öffnung.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.mcp.sitzung]]
- [[opencivil.projekt.aufbau.zeichnung]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.staebe]]
