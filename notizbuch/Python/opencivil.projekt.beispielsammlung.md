---
erzeugt: 88e8c246146b
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispielsammlung.py
> Beispiele zum Laden in die Sandbox.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispielsammlung.py)

## VERANTWORTUNG

Je App einige Beispiele, die zusammen fast alles zeigen, was die App kann
(Benutzer, 2026-12-03): je ein Titel und in einfachen Worten, was es zeigt.
Gebaut sind sie nicht hier, sondern in den Projekten, aus denen sie kommen:
dem Startbeispiel, dem Prüfprojekt ([[opencivil.projekt.beispiele|.beispiele]]) und den einfachen
Beispielen ([[opencivil.projekt.beispiele_einfach|.beispiele_einfach]]). So rechnet ein Beispiel aus dem
Startbeispiel oder dem Prüfprojekt in der Sandbox, was der Schnappschuss
des Berichts prüft. Was ein Beispiel nicht aufgehen lässt und was grau
bleibt, nennt es selbst ([[opencivil.projekt.beispielsammlung#Beispiel|Beispiel]]), und `test_beispielsammlung.py`
prüft es an der Rechnung.

[[opencivil.projekt.beispielsammlung#laden|laden]] legt ein Beispiel in die Sandbox seiner App. Was es braucht –
den Querschnitt eines Riegels, den Kern eines Gebäudes –, kommt in die
Sandbox der App, in die es gehört, und ein fehlendes Material ins Projekt.

## Inhalt

### Beispiel

```python
@dataclass(frozen=True)
class Beispiel
```

Ein Beispiel der Sandbox: wie es heisst, was es zeigt und woher es kommt
– und was davon nicht aufgeht, je nach dem Namen seiner Nachweise. Das
prueft `tests/test_beispielsammlung.py` an der Rechnung: aendert sich
dort etwas, ist auch der Satz der Beschreibung nachzuziehen.

- `titel: str`
- `quelle: Callable[[], Projekt]`
- `beschreibung: str`
- `name: str = ''` – Wie der Eintrag in der Quelle heisst – ohne Angabe wie das Beispiel.
- `verfehlt: Tuple[str, ...] = ()` – Die Nachweise, die nicht aufgehen – rot.
- `grau: Tuple[str, ...] = ()` – Die Nachweise, die sich nicht fuehren lassen – grau.

#### Beispiel.schluessel

```python
@property
def schluessel(self) -> str
```

Woran man es wählt: der Titel auf Deutsch, in jeder Sprache derselbe.

### angebot

```python
def angebot(liste: str) -> List[Dict[str, Any]]
```

Die Beispiele einer App, wie die Oberfläche sie anbietet: Schlüssel,
Titel, Beschreibung und die Listen der anderen Apps, deren Sandbox es mit
füllt (`dazu`) – das sagt das Fenster, bevor man lädt.

### Geladen

```python
@dataclass
class Geladen
```

Was [[opencivil.projekt.beispielsammlung#laden|laden]] ins Projekt brachte.

- `sandboxen: Dict[str, Any]` – Je Liste einer App ihre neue Sandbox – zuerst die des Beispiels.
- `materialien: List[MaterialEintrag]` – Was das Projekt dafür an Materialien neu bekam.

### laden

```python
def laden(projekt: Projekt, liste: str, schluessel: str, sprache: str='de') -> Geladen
```

Legt das Beispiel `schluessel` ([[opencivil.projekt.beispielsammlung#Beispiel.schluessel|Beispiel.schluessel]]) der App
`liste` in ihre Sandbox: an deren Platz und mit deren Kennung, wie
[[opencivil.projekt.projekt#Projekt.sandbox_zuruecksetzen|sandbox_zuruecksetzen]].
Was es braucht, kommt in die Sandbox der App, in die es gehört – jede
App hat nur eine, darum nimmt ein Beispiel aus jeder App höchstens einen
Eintrag ([[opencivil.projekt.beispielsammlung#_teile|_teile]]). Ein Material nimmt es aus dem Projekt, wenn es
dort dasselbe gibt; sonst kommt eine Kopie dazu.

Die Verweise schreibt es um, wo sie stehen: jeder Text des Eintrags, der
gleich der Kennung eines Materials oder Bauteils der Quelle ist, und jeder
solche Schlüssel – der Wertesatz je Material etwa. Das geht, weil eine
Kennung im Projekt nur einmal vorkommt und die Kennungen in einem
Eintrag gross geschrieben sind (`L1`, `P2`).

Eine Sandbox, die es noch nicht gab, und der Satz, mit welchem Beispiel
eine kam, stehen in `sprache`. Das Beispiel selbst kommt, wie es
gebaut ist.

### _teile

```python
def _teile(beispiel: Beispiel, liste: str) -> Dict[str, Any]
```

Je Liste einer App, was das Beispiel aus ihr braucht: zuerst es selbst,
dann was es nimmt, auch über Umwege ([[opencivil.projekt.projekt#Projekt.bezuege_von|bezuege_von]]). Ein
Skript nimmt nichts, es ist kein Bauteil.

### _materialien

```python
def _materialien(projekt: Projekt, quelle: Projekt, roh: Iterable[Any]) -> Tuple[Dict[str, str], List[MaterialEintrag]]
```

Je Material der Quelle, auf das `roh` zeigt, die Kennung desselben im
Projekt – fehlt es, kommt eine Kopie dazu, unter einer freien Kennung.

### _ohne_kennung

```python
def _ohne_kennung(m: MaterialEintrag) -> Dict[str, Any]
```

Was ein Material ausmacht – alles ausser der Kennung; der Name, wie er angezeigt wird.

### _texte

```python
def _texte(wert: Any) -> Iterator[str]
```

Jeder Text in `wert`, auch jeder Schlüssel.

### _umschreiben

```python
def _umschreiben(wert: Any, karte: Dict[str, str]) -> Any
```

`wert` mit jedem Text und Schlüssel, der in `karte` steht, ersetzt.


## Konstanten

- `START = lru_cache(maxsize=None)(beispiele.beispiel)` – Die Projekte, aus denen die Beispiele kommen – je einmal gebaut. Wer lädt, kopiert daraus; geändert werden sie nie.
- `PRUEF = lru_cache(maxsize=None)(beispiele.pruefprojekt)`
- `EINFACH = lru_cache(maxsize=None)(einfache)`
- `SAMMLUNG = {'querschnitte': (Beispiel('Geschossdecke', START, 'Eine Decke von 30…` – Je Liste einer App ihre Beispiele, das einfachste zuerst.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.material.arten]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.beispiele_einfach]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.projekt]]

## Gebraucht von

- [[opencivil.web.dienst]]
