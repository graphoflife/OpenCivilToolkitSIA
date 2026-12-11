---
erzeugt: 6274e409cd17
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


## JE SYSTEM

Welche Browser es sucht und wie es sie startet, sagt das System
([[opencivil.programm.system#System.browser|browser]],
[[opencivil.programm.system#System.fenster|fenster]]): unter Linux ueber ihren
Befehl, unter Windows an ihren gewohnten Orten, auf dem Mac als Programm,
das `open` startet.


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


## Braucht

- [[opencivil.programm.system]]

## Gebraucht von

- [[opencivil.programm.starter]]
