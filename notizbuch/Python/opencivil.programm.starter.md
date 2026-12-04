---
erzeugt: f171834b5a8f
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/starter.py
> das Programm starten.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/starter.py)

## VERANTWORTUNG

`python3 -m opencivil.programm` startet den Server der Oberflaeche
([[opencivil.web.server]]) mit den Wegen des Programms
([[opencivil.programm.starter#Programm|Programm]]), oeffnet ein Fenster ([[opencivil.programm.fenster]])
und endet, wenn keines mehr offen ist
([[opencivil.programm.anwesenheit]]). Den Arbeitsstand legt die Seite
ueber ihn auf die Platte ([[opencivil.programm.arbeitsstand]]), in den
Ordner des Benutzers fuer seine Dokumente ([[opencivil.programm.pfade#dokumente|pfade.dokumente]]) –
dorthin auch einen Bericht mit PDF, nicht ins Programm.


## EINMAL JE BENUTZER

Laeuft das Programm schon, startet ein zweiter Aufruf keinen zweiten Server:
er bittet den laufenden um ein neues Fenster ([[opencivil.programm.starter#anklopfen|anklopfen]]). Wer laeuft,
haelt eine Sperre auf eine Datei im Zustandsordner ([[opencivil.programm.starter#sperren|sperren]]) und
schreibt seine Adresse daneben. Die Sperre loest das System, wenn der Prozess
endet – auch nach einem Absturz bleibt keine stehen.


## PORT

[[opencivil.programm.starter#Konstanten|PORT]], immer derselbe: was die Seite sich merkt, legt der Browser je
Adresse ab, und unter einer anderen faende sie es nicht wieder. Ist er
besetzt, nimmt der Server den naechsten freien
([[opencivil.web.server#binden|opencivil.web.server.binden]]).

## Inhalt

### Programm

```python
class Programm
```

Das laufende Programm: der Server mit seinen Wegen, wer gerade
hinschaut, und was es in `dokumente` ablegt – ohne einen eigenen
Ordner im Ordner des Benutzers fuer seine Dokumente.

#### Programm.steckbrief

```python
def steckbrief(self, _rumpf: Any=None) -> Antwort
```

Wer hier laeuft, und wo sein Arbeitsstand liegt – fuer die Seite und einen zweiten Start.

#### Programm.bericht

```python
def bericht(self, rumpf: Any) -> Antwort
```

Ein Bericht mit PDF, in den Dokumenten – nicht im Ordner des Programms, den ein Update ersetzt.

#### Programm.hier

```python
def hier(self, rumpf: Any) -> Antwort
```

Eine Seite meldet sich: sie ist offen.

#### Programm.weg

```python
def weg(self, rumpf: Any) -> Antwort
```

Eine Seite meldet sich ab.

#### Programm.neues_fenster

```python
def neues_fenster(self, _rumpf: Any=None) -> Antwort
```

Oeffnet ein Fenster – beim Start, und fuer jeden weiteren.

#### Programm.betreiben

```python
def betreiben(self, ordner: Path, *, mit_fenster: bool=True) -> None
```

Bedient die Oberflaeche, bis kein Fenster mehr offen ist – oder Strg+C.

### sperren

```python
def sperren(pfad: Path) -> Optional[BinaryIO]
```

Die Sperre des laufenden Programms: die Datei `pfad`, offen und gesperrt
– `None`, wenn ein anderer Prozess sie haelt. Sie gilt, bis die Datei
zu ist oder der Prozess endet.

### anklopfen

```python
def anklopfen(ordner: Path, *, mit_fenster: bool=True) -> Optional[str]
```

Die Adresse des laufenden Programms, das auf Wunsch ein neues Fenster
oeffnet – `None`, wenn keines antwortet.

### main

```python
def main(argumente: Optional[Sequence[str]]=None) -> None
```


## Konstanten

- `BERICHTE = 'Berichte'` – Der Ordner fuer Berichte mit PDF, in den Dokumenten des Benutzers.
- `NAME = 'OpenCivilToolkitSIA'` – Wie das Programm sich nennt, wenn ein zweiter Start fragt, wer da laeuft.
- `PORT = 8262` – Der Port des Programms – 262 wie die SIA 262.
- `ANKLOPFEN_S = 15.0` – So lange klopft ein zweiter Start beim laufenden Programm an, das vielleicht eben erst startet oder gerade endet, in Sekunden.
- `TAKT_S = 1.0` – Wie oft das Programm nachsieht, ob noch ein Fenster offen ist.
- `SPERRE = 'laeuft.lock'` – Die Datei im Zustandsordner, auf die das laufende Programm seine Sperre haelt.
- `ADRESSE = 'laeuft.json'` – Die Datei daneben, in der steht, wo es laeuft.
- `EIGENE_ADRESSE = re.compile('http://127\\.0\\.0\\.1:\\d+/')` – Was in [[opencivil.programm.starter#Konstanten|ADRESSE]] als Adresse taugt: nur eine auf diesem Rechner.
- `_DIREKT = urllib.request.build_opener(urllib.request.ProxyHandler({}))` – Ohne Proxy: eine Anfrage an 127.0.0.1 geht nie ueber einen.

## Braucht

- [[opencivil.programm.anwesenheit]]
- [[opencivil.programm.arbeitsstand]]
- [[opencivil.programm.fenster]]
- [[opencivil.programm.pfade]]
- [[opencivil.web.dienst]]
- [[opencivil.web.server]]
- [[opencivil.web.umschlag]]

## Gebraucht von

- [[opencivil.programm.__main__]]
