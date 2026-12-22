---
erzeugt: 5cc166810ab3
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/faelle.py
> Lastfaelle und Kombinationen eines Bauteils.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/faelle.py)

## VERANTWORTUNG

Was Balkensystem, Decke und Wand an Faellen gleich fuehren: der Lastfall –
eine Kennung, auf die die Lasten zeigen, ein Name, und ob er das
Eigengewicht bekommt – und die Kombination mit je Lastfall einem Beiwert.
Dazu der Baukasten, mit dem ein Bauteil seine Faelle anlegt und loescht
([[opencivil.projekt.faelle#MitFaellen|MitFaellen]]) – in Python wie mit «+» und × der Seite –, samt den
Faellen, die ein frisches Bauteil mitbringt, und wo seine Lasten stehen
(`LASTEN`). Geprueft werden sie beim Bauen
([[opencivil.projekt.aufbau.faelle]]).

## Inhalt

### kennung_von

```python
def kennung_von(eintrag: Any) -> str
```

Die Kennung eines Eintrags – oder die Kennung selbst.

### LastfallEintrag

```python
@dataclass
class LastfallEintrag(Beschreibung)
```

Ein Lastfall: eine Kennung, auf die die Lasten zeigen, und ein Name.

- `IM_ORT = T('Lastfall')`
- `kennung: str = ''`
- `name: str = ''`
- `eigengewicht: bool = False` – Ob der Lastfall das Eigengewicht bekommt – von selbst, aus Dichte und Querschnitt (Benutzer, 2026-10-23). Ein Bauteil hat einen davon.

### LastkombinationEintrag

```python
@dataclass
class LastkombinationEintrag(Beschreibung)
```

Eine Kombination: je Lastfall (Kennung) ein Beiwert, von Hand.

- `IM_ORT = T('Kombination')`
- `kennung: str = ''`
- `name: str = ''`
- `faktoren: Dict[str, float] = field(default_factory=dict)`

### MitFaellen

```python
class MitFaellen
```

Der Baukasten der Faelle – fuer ein Bauteil mit `lastfaelle` und `kombinationen`.

- `LASTFALL: type = LastfallEintrag`
- `KOMBINATION: type = LastkombinationEintrag` – Die Klassen seiner Faelle – mit Einwirkung und Art, wo sich die Kombinationen selbst bilden ([[opencivil.projekt.einwirkungen]]).
- `LASTEN: Tuple[str, ...]` – Wo seine Lasten stehen, je ein Pfad: eine Liste des Bauteils oder, mit Punkt, je Eintrag einer Liste dessen Liste – «platten.lasten». Danach zaehlt auch die Seite die Lasten je Lastfall (Katalog, `lastorte`); bis 2026-12-11 zaehlte jede App selbst, und jede Klasse hatte ihr eigenes [[opencivil.projekt.faelle#MitFaellen.alle_lasten|alle_lasten]].
- `lastfaelle: List[LastfallEintrag]`
- `kombinationen: List[LastkombinationEintrag]`

#### MitFaellen.lastfall

```python
def lastfall(self, name: str, *, eigengewicht: bool=False, **felder: Any) -> LastfallEintrag
```

Ein Lastfall; was die Klasse sonst hat, als Stichwort: `einwirkung="schnee"`.

#### MitFaellen.kombination

```python
def kombination(self, name: str, *faktoren: Tuple[Any, float], **felder: Any) -> LastkombinationEintrag
```

Eine Kombination – je Lastfall (Eintrag oder Kennung) ein Beiwert:
`(g, 1.35), (w, 1.5)`; was die Klasse sonst hat, als Stichwort.

#### MitFaellen._fall_mit

```python
def _fall_mit(self, liste: str, felder: Dict[str, Any], fall: Any) -> Any
```

`fall` am Ende der Liste `liste`, mit den Feldern `felder` dazu – gelesen wie aus der Datei.

#### MitFaellen.alle_lasten

```python
def alle_lasten(self) -> List[Any]
```

Jede Last des Bauteils, gleich wo sie steht – jede zeigt mit `lastfall` auf ihren.

#### MitFaellen.lastfall_anlegen

```python
def lastfall_anlegen(self, sprache: str='de') -> LastfallEintrag
```

«+ Lastfall»: ohne Last, mit dem ersten freien Namen in `sprache`: «Lastfall 4».

#### MitFaellen.kombination_anlegen

```python
def kombination_anlegen(self, sprache: str='de') -> LastkombinationEintrag
```

«+ Kombination»: «Kombination 2» in `sprache`, jeder Lastfall mit
1.0 – was die Klasse sonst hat, nach ihrer Vorgabe: die Kombination
einer Wand gilt der Tragsicherheit.

#### MitFaellen.kombination_uebernehmen

```python
def kombination_uebernehmen(self, name: str, faktoren: Dict[str, float], sprache: str='de', **felder: Any) -> LastkombinationEintrag
```

⧉ an einer Kombination, die sich selbst bildete: dieselbe von Hand,
zum Ändern – «GZT: Nutzlast (Kopie)», in `sprache`.

#### MitFaellen.fall_loeschen

```python
def fall_loeschen(self, kennung: str) -> Any
```

× an einem Lastfall oder einer Kombination; gibt ihn zurueck. Ein
Lastfall geht nicht, solange eine Last zu ihm gehoert, und der mit dem
Eigengewicht nie: das kommt von selbst, umbenennen laesst er sich
(Benutzer, 2026-10-23). Mit dem Lastfall gehen seine Beiwerte in den
Kombinationen. Bis 2026-12-11 stand das in der Seite.

#### MitFaellen._loeschen_pruefen

```python
def _loeschen_pruefen(self, lastfall: LastfallEintrag, wo: str) -> None
```

Ein Fehler, wenn der Lastfall bleibt – mit dem Grund, an seinem Ort `wo`.

#### MitFaellen._standardlastfaelle

```python
def _standardlastfaelle(self, sprache: str) -> List[LastfallEintrag]
```

Eigengewicht, Auflast und Nutzlast – die beiden ohne Last.

#### MitFaellen.standardfaelle

```python
def standardfaelle(self, sprache: str='de') -> LastkombinationEintrag
```

Die Faelle eines Bauteils mit Kombinationen von Hand (Benutzer, 2026-10-23): Eigengewicht
– es kommt von selbst –, Auflast und Nutzlast, die beiden ohne Last,
und die Kombination GZT mit 1.35, 1.35 und 1.5. Dazu «GZT günstig»
fuer die Stellen, an denen die staendigen Lasten entlasten – etwa am
Kragarm oder gegen Abheben –: beide mit 0.80, ohne Nutzlast
(Benutzer, 2026-11-27). Die Beiwerte sind die des Typs 2 nach
SIA 260:2013, 4.4.3.4, Tabelle 1; nach ihrer Fussnote 1 nimmt die
ganze staendige Last den einen oder den anderen. Zurueck kommt die
GZT. Sie heissen in `sprache`.

#### MitFaellen.gebrauchskombination

```python
def gebrauchskombination(self, sprache: str='de') -> LastkombinationEintrag
```

Die Kombination GZG von Hand, in `sprache`: jeder
Lastfall mit 1.0 (Benutzer, 2026-10-23).


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.namen]]
- [[opencivil.projekt.netz]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.staebe]]
- [[opencivil.web.dienst]]
- [[opencivil.web.katalogdaten]]
