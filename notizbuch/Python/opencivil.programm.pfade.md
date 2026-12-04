---
erzeugt: 06cdc0368b07
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/pfade.py
> wo das Programm seine Dateien hat.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/pfade.py)

## VERANTWORTUNG

Die Ordner des Programms im Benutzerordner, nach den Regeln des Systems
([[opencivil.programm.system|system]]):

- Linux, nach der XDG Base Directory Specification: der Zustand in
  `~/.local/state/OpenCivil`, die Einstellungen in `~/.config/OpenCivil`
  – oder wo `$XDG_STATE_HOME` und `$XDG_CONFIG_HOME` hinzeigen.
- Windows: der Zustand in `%LOCALAPPDATA%\OpenCivil`, nur auf diesem
  Rechner, die Einstellungen in `%APPDATA%\OpenCivil`: sie wandern mit
  dem Benutzer von Rechner zu Rechner.
- macOS: beides in `~/Library/Application Support/OpenCivil`; die Dateien
  heissen verschieden.

Die Arbeit des Benutzers liegt unter seinen Dokumenten, im Ordner
«OpenCivil» ([[opencivil.programm.pfade#dokumente|dokumente]]).

## Inhalt

### zustand

```python
def zustand() -> Path
```

Was das Programm ueber sich selbst festhaelt: ob und wo es laeuft, sein Protokoll.

### einstellungen

```python
def einstellungen() -> Path
```

Was sich das Programm fuer den Benutzer merkt, etwa ob es beim ersten Start schon gefragt hat.

### dokumente

```python
def dokumente() -> Path
```

Was dem Benutzer gehoert, etwa der Arbeitsstand: der Ordner «OpenCivil»
unter seinen Dokumenten. Welcher Ordner das ist, sagt unter Linux
`XDG_DOCUMENTS_DIR` in `user-dirs.dirs` – auf einem deutschen
Linux meist «Dokumente» –, unter Windows das System selbst; sonst,
und auf dem Mac, `~/Documents`.

### _mac

```python
def _mac() -> Path
```

Wo ein Programm auf dem Mac ablegt, was es fuer sich braucht.

### _benutzerordner

```python
def _benutzerordner(variable: str, vorgabe: str) -> Path
```

Ein Ordner aus `user-dirs.dirs` – dort steht er als `"$HOME/…"` oder
als absoluter Pfad. Nur `"$HOME"` heisst: abgeschaltet, er ist der
Benutzerordner selbst (so liest es auch GLib). Fehlt er, `~/vorgabe`.

### aus_umgebung

```python
def aus_umgebung(variable: str, vorgabe: str) -> Path
```

Der Ordner, den die Umgebungsvariable `variable` nennt – fehlt sie
oder ist ihr Pfad nicht absolut, `~/vorgabe`, wie die Spezifikation
von XDG es will und wie es unter Windows `%APPDATA%` meint.


## Konstanten

- `NAME = 'OpenCivil'` – Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.
- `EINSTELLUNGEN = 'einstellungen.json'` – Was der Benutzer eingestellt hat, im Ordner [[opencivil.programm.pfade#einstellungen|einstellungen]]: ob das Programm beim ersten Start gefragt hat, wie Updates kommen.

## Braucht

- [[opencivil.programm.system]]
- [[opencivil.programm.windows]]

## Gebraucht von

- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.starter]]
