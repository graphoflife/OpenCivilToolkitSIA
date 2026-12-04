---
erzeugt: f0e448258c1d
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

### einstellungen

```python
def einstellungen() -> Path
```

Was sich das Programm fuer den Benutzer merkt, etwa ob es beim ersten
Start schon gefragt hat: `$XDG_CONFIG_HOME/OpenCivil`, sonst
`~/.config/OpenCivil`.

### dokumente

```python
def dokumente() -> Path
```

Was dem Benutzer gehoert, etwa der Arbeitsstand: der Ordner «OpenCivil»
unter seinen Dokumenten. Welcher Ordner das ist, sagt
`XDG_DOCUMENTS_DIR` in `user-dirs.dirs` – auf einem deutschen
Linux meist «Dokumente» –, sonst `~/Documents`.

### _benutzerordner

```python
def _benutzerordner(variable: str, vorgabe: str) -> Path
```

Ein Ordner aus `user-dirs.dirs` – dort steht er als `"$HOME/…"` oder
als absoluter Pfad. Nur `"$HOME"` heisst: abgeschaltet, er ist der
Benutzerordner selbst (so liest es auch GLib). Fehlt er, `~/vorgabe`.

### xdg

```python
def xdg(variable: str, vorgabe: str) -> Path
```

Der Ordner, den die Umgebungsvariable `variable` nennt – fehlt sie
oder ist ihr Pfad nicht absolut, `~/vorgabe`, wie die Spezifikation
es will.


## Konstanten

- `NAME = 'OpenCivil'` – Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.
- `EINSTELLUNGEN = 'einstellungen.json'` – Was der Benutzer eingestellt hat, im Ordner [[opencivil.programm.pfade#einstellungen|einstellungen]]: ob das Programm beim ersten Start gefragt hat, wie Updates kommen.

## Gebraucht von

- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.starter]]
