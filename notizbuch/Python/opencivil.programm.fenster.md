---
erzeugt: bec12d4bc332
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/fenster.py
> das Fenster des Programms.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/fenster.py)

## VERANTWORTUNG

Oeffnet die Oberflaeche in einem eigenen Fenster, ohne Adressleiste und
Reiter: mit einem Browser aus der Familie von Chromium – Chrome, Chromium,
Edge oder Brave – ueber `--app`. Ist keiner da, in einem Reiter des
Standardbrowsers. Sonst spielt der Browser keine Rolle: ob das Fenster noch
offen ist, sagt die Seite selbst ([[opencivil.programm.anwesenheit]]).


## JE SYSTEM ([[opencivil.programm.system|system]])

Unter Linux findet es die Browser ueber ihren Befehl ([[opencivil.programm.fenster#Konstanten|CHROMIUM]]),
unter Windows an ihren gewohnten Orten ([[opencivil.programm.fenster#_windows|_windows]]) – Edge ist dort
immer da –, auf dem Mac als Programm unter `/Applications`
([[opencivil.programm.fenster#Konstanten|MAC]]), das `open` startet: ein Browser, der schon laeuft, oeffnet
dann nur das Fenster.


## KEIN EIGENES PROFIL

Das Fenster gehoert zum gewohnten Profil des Browsers. An dessen
Einstellungen aendert das Programm nichts, und ein Chromium als Snap duerfte
ein eigenes Profil in einem versteckten Ordner gar nicht anlegen.

## Inhalt

### befehl

```python
def befehl(adresse: str, finden: Callable[[str], Optional[str]]=None) -> Optional[List[str]]
```

Der Befehl fuer ein eigenes Fenster an `adresse` – `None`, wo kein
Browser es kann. `finden` sagt, ob es einen Browser gibt: es bekommt
einen Befehl oder einen absoluten Pfad und gibt zurueck, was startet.

### oeffnen

```python
def oeffnen(adresse: str) -> None
```

Oeffnet `adresse` in einem eigenen Fenster, sonst im Standardbrowser.

### _finden

```python
def _finden(name: str) -> Optional[str]
```

Ein Befehl ueber den Suchpfad, ein absoluter Pfad, wo es ihn gibt.

### _windows

```python
def _windows() -> List[str]
```

Wo unter Windows Chrome, Chromium, Edge und Brave liegen – fuer alle oder nur fuer diesen Benutzer.

### _mac

```python
def _mac() -> List[str]
```

Die Browser als Programme, fuer alle und fuer diesen Benutzer – Pfade
des Mac, mit «/», auch wo ein Test die Regel auf einem anderen System prueft.


## Konstanten

- `CHROMIUM = ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-brows…` – Unter Linux: die Befehle der Browser, die ein eigenes Fenster koennen, in der Reihenfolge, in der sie gesucht werden.
- `MAC = ('Google Chrome.app', 'Chromium.app', 'Microsoft Edge.app', 'Brave Br…` – Auf dem Mac: dieselben als Programme, in derselben Reihenfolge.

## Braucht

- [[opencivil.programm.system]]

## Gebraucht von

- [[opencivil.programm.starter]]
