---
erzeugt: 9fe65febe95e
art: modul
tags: [modul]
---
> [!abstract] opencivil/mcp/ausgabe.py
> was die Werkzeuge als Text zurueckgeben.
> Paket [[opencivil.mcp]] · [Quelltext](../../opencivil/mcp/ausgabe.py)

Kurz und in Markdown: eine KI liest es, und ein Mensch, der mitliest, soll
es auch koennen. Die Rechnung kommt nicht als ganze Antwort des Dienstes –
beim Beispiel rund 870 kB –, sondern je Bauteil als seine Karten, wie die
Zusammenfassung der Seite sie zeigt, mit dem, was der Kern dazu sagt
([[opencivil.mcp.ausgabe#rechnung|rechnung]]).

Jeder Satz ist eine Vorlage, und Zeilen verbindet [[opencivil.core.sprache.text#verbunden|verbunden]]: die
Antwort ist ein Satz, den das Werkzeug erst am Ende in die Sprache der
Sitzung bringt. Ein f-String oder `join` gäbe gewöhnlichen, deutschen
Text.

## Inhalt

### arten

```python
def arten() -> str
```

Die Apps: wie `app` sie nennt, wie ihre Felder heissen, und die Sorten der Materialien.

### ueberblick

```python
def ueberblick(sitzung: Sitzung) -> str
```

Die Mappe in einer Zeile: ihre Datei, ihre Projekte, welches gewaehlt ist.

### angepasst

```python
def angepasst(saetze: Sequence[str]) -> str
```

Was das Oeffnen an einer Datei einer aelteren Datenfassung angepasst hat,
je Satz eine Zeile – leer, wo nichts; ein Absatz für sich. Gespeichert wird in der Form von
heute; die alte Datei bleibt dabei als Sicherung.

### eintraege

```python
def eintraege(sitzung: Sitzung, listen: Iterable[str]) -> str
```

Je App die Eintraege des gewaehlten Projekts, mit Kennung – die Sandbox heisst so.

### rechnung

```python
def rechnung(daten: Mapping[str, Any], projekt: Projekt, nur: str='') -> str
```

Was `rechnen` zurueckgibt: je Bauteil von `projekt` seine Karten aus
der Antwort `daten` des Dienstes, dieselben wie auf der Seite und im
Bericht ([[opencivil.bericht.zusammenfassung#karten|karten]]), darunter
seine Hinweise – auch, was ihm fehlt. Mit `nur` dieses eine Bauteil,
ein Fundament mit den Eintraegen, die es bindet: seine Tabelle zeigt
deren Nachweise mit, und so zaehlt sie auch der Kopf (bis 2026-12-18
stand dort «2 von 25 nicht erfüllt» über vier roten Zeilen).
Ein Material nur, wo der Kern etwas zu ihm sagt: rechnet es nicht, sagt
das Bauteil, das es nimmt, nur «warum, steht bei ihm». Bis 2026-12-11
stand je Bauteil nur die Tabelle der Nachweise da, ohne Kennzahlen,
Schubfluss und Produkte.

### _mit_gebundenen

```python
def _mit_gebundenen(projekt: Projekt, gebunden: Mapping[str, Any]) -> List[Tuple[Any, str]]
```

Die Bauteile des Projekts, hinter einem Fundament die Eintraege, die es
bindet, wie die Rechnung sie gebaut hat (`gebunden` der Antwort) –
je mit der Kennung des Bauteils, zu dem sie gehoeren: ein freies zu
sich selbst, ein gebundener zu seinem Fundament.

### _bauteil

```python
def _bauteil(e: Any, karten: List[dict], urteile: List[dict], hinweise: List[dict], unfertig: bool) -> str
```

Ein Bauteil: sein Stand im Kopf, je Karte ihre Gleichungen und Tabellen
in Markdown, wie im Bericht, darunter ihre Saetze – auch, welcher
Nachweis nicht erfuellt ist und warum: eine rote Zeile gibt es hier
nicht. Zuletzt die Hinweise des Kerns zum Bauteil. Dass es keinen
Nachweis gibt, sagt schon der Kopf, und warum, sagt ein Hinweis; der
Satz der Karte stuende doppelt da.

### _stand

```python
def _stand(urteile: List[dict]) -> str
```

«3 Nachweise, alle erfüllt», «1 von 4 Nachweisen nicht erfüllt, 1 nicht
geführt», «kein Nachweis» – je Stand, der nicht aufgeht, seine Zahl
mit seinem Wort ([[opencivil.core.nachweis#Stand|Stand]]).

### _je_eintrag

```python
def _je_eintrag(stuecke: Iterable[dict]) -> Dict[str, List[dict]]
```

Urteile oder Hinweise nach dem Eintrag, dem ihr Namensraum gehoert (`raum`).


## Braucht

- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.material.arten]]
- [[opencivil.mcp.sitzung]]
- [[opencivil.projekt]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.mcp.werkzeuge]]
