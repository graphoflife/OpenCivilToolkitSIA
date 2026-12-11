---
erzeugt: f25413b7e3f7
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/windows.py
> was das Programm nur unter Windows braucht.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/windows.py)

## VERANTWORTUNG

Was Python unter Windows nicht von sich aus kann, ueber `ctypes` aus der
Standardbibliothek: wo die Dokumente des Benutzers liegen
([[opencivil.programm.windows#dokumente|dokumente]]), eine Verknuepfung im Startmenue schreiben und lesen
([[opencivil.programm.windows#verknuepfung_schreiben|verknuepfung_schreiben]], [[opencivil.programm.windows#verknuepfung_lesen|verknuepfung_lesen]]), und die Marke
«aus dem Internet» von den Dateien des Pakets nehmen
([[opencivil.programm.windows#herkunft_entfernen|herkunft_entfernen]]).

Das Modul laedt auf jedem System, damit ein Test unter Linux die Wege
ersetzen kann, die hierher fuehren; rufen laesst sich nur unter Windows,
was das System selbst tun muss. Geprueft wird es auf den Rechnern von
GitHub ([[opencivil.programm.system|system]]).

DIE MARKE «AUS DEM INTERNET»:
Was der Browser laedt und der Explorer auspackt, traegt sie, in einem
zweiten Datenstrom jeder Datei («Zone.Identifier»). Startet man so eine
Datei, fragt Windows, ob man sie wirklich ausfuehren will – einmal ist
das richtig, beim ersten Start des Pakets. Danach fragte es bei jedem
Start aus dem Startmenue wieder. Darum nimmt das Programm sie seinem Paket
ab, sobald es einmal laeuft, wie `Unblock-File` es taete – nur seinem
eigenen Ordner, nie einem anderen.

## Inhalt

### dokumente

```python
def dokumente() -> Optional[Path]
```

Der Ordner der Dokumente des Benutzers – `None`, wo Windows ihn nicht nennt.

### herkunft_entfernen

```python
def herkunft_entfernen(ordner: Path) -> int
```

Nimmt jeder Datei unter `ordner` die Marke «aus dem Internet»
(Dateikopf) und gibt zurueck, wie vielen. Anderswo als unter Windows
gibt es sie nicht: 0.

### hat_herkunft

```python
def hat_herkunft(datei: Path) -> bool
```

Ob `datei` die Marke «aus dem Internet» traegt.

### verknuepfung_schreiben

```python
def verknuepfung_schreiben(datei: Path, ziel: str, argumente: str, ordner: str, zeichen: str, beschreibung: str) -> None
```

Schreibt die Verknuepfung `datei`: sie startet `ziel` mit
`argumente` im Ordner `ordner`, mit dem Zeichen aus der Datei
`zeichen`. Was nicht geht, sagt ein `OSError`.

### verknuepfung_lesen

```python
def verknuepfung_lesen(datei: Path) -> Optional[Tuple[str, str]]
```

Was die Verknuepfung `datei` startet und mit welchen Argumenten – `None`, wo keine taugt.

### _com

```python
@contextmanager
def _com() -> Iterator[None]
```

COM fuer diesen Faden – jeder Faden des Servers braucht es, und jeder gibt es wieder frei.

### _Objekt

```python
class _Objekt
```

Ein COM-Objekt: seine Methoden, nach ihrer Stelle in seiner Tabelle aufgerufen.

#### _Objekt.erzeugen

```python
@classmethod
def erzeugen(cls, klasse: str, seite: str) -> '_Objekt'
```

#### _Objekt.rufen

```python
def rufen(self, stelle: int, typen: List[type], *argumente, ergebnis=None) -> int
```

#### _Objekt.abfragen

```python
def abfragen(self, seite: str) -> '_Objekt'
```

#### _Objekt.freigeben

```python
def freigeben(self) -> None
```


## Konstanten

- `HERKUNFT = ':Zone.Identifier'` – Wo der zweite Datenstrom mit der Herkunft einer Datei liegt.
- `FOLDERID_DOCUMENTS = '{FDD39AD0-238F-46AF-ADB4-6C85480369C7}'` – Der Ordner der Dokumente, wie Windows ihn kennt – auch, wo OneDrive ihn verlegt hat.
- `CLSID_SHELLLINK = '{00021401-0000-0000-C000-000000000046}'` – Eine Verknuepfung als COM-Objekt, und die beiden Seiten, ueber die das Programm sie anspricht.
- `IID_ISHELLLINKW = '{000214F9-0000-0000-C000-000000000046}'`
- `IID_IPERSISTFILE = '{0000010B-0000-0000-C000-000000000046}'`
- `_SLGP_RAWPATH = 4` – Den Pfad lesen, wie er dasteht, ohne ihn aufzuloesen; nur lesen.
- `_STGM_READ = 0`
- `_LAENGE = 32768` – Wie lang ein Pfad in einer Verknuepfung sein kann, in Zeichen.

## Gebraucht von

- [[opencivil.programm.menue]]
- [[opencivil.programm.starter]]
- [[opencivil.programm.system]]
