---
erzeugt: 52965570352c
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


## KEIN EIGENES PROFIL

Das Fenster gehoert zum gewohnten Profil des Browsers. An dessen
Einstellungen aendert das Programm nichts, und ein Chromium als Snap duerfte
ein eigenes Profil in einem versteckten Ordner gar nicht anlegen.

## Inhalt

### befehl

```python
def befehl(adresse: str, suchen: Callable[[str], Optional[str]]=shutil.which) -> Optional[List[str]]
```

Der Befehl fuer ein eigenes Fenster an `adresse` – `None`, wo kein Browser es kann.

### oeffnen

```python
def oeffnen(adresse: str) -> None
```

Oeffnet `adresse` in einem eigenen Fenster, sonst im Standardbrowser.


## Konstanten

- `CHROMIUM = ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-brows…` – Die Browser, die ein eigenes Fenster koennen, in der Reihenfolge, in der sie gesucht werden.

## Gebraucht von

- [[opencivil.programm.starter]]
