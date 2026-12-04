---
erzeugt: 56949a4afd4e
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/pfade.py
> wo das Programm seine Dateien hat.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/pfade.py)

## VERANTWORTUNG

Die Ordner des Programms im Benutzerordner, nach den Regeln des Systems –
unter Linux nach der XDG Base Directory Specification. Windows und macOS
folgen mit ihren Paketen.

## Inhalt

### zustand

```python
def zustand() -> Path
```

Was das Programm ueber sich selbst festhaelt – ob und wo es laeuft:
`$XDG_STATE_HOME/OpenCivil`, sonst `~/.local/state/OpenCivil`.

### xdg

```python
def xdg(variable: str, vorgabe: str) -> Path
```

Der Ordner, den die Umgebungsvariable `variable` nennt – fehlt sie
oder ist ihr Pfad nicht absolut, `~/vorgabe`, wie die Spezifikation
es will.


## Konstanten

- `NAME = 'OpenCivil'` – Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.

## Gebraucht von

- [[opencivil.programm.starter]]
