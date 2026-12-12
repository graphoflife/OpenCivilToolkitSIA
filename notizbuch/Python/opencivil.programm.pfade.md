---
erzeugt: 0a3fa4fa2b8a
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/pfade.py
> wo das Programm seine Dateien hat.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/pfade.py)

## VERANTWORTUNG

Die Ordner des Programms im Benutzerordner: je einer «OpenCivil» an den
Orten, die das System ([[opencivil.programm.system|system]]) dafuer hat –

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

Was dem Benutzer gehoert, etwa der Arbeitsstand: «OpenCivil» unter seinen Dokumenten.


## Konstanten

- `NAME = 'OpenCivil'` – Der Name des Ordners, den das Programm an jedem seiner Orte anlegt.
- `EINSTELLUNGEN = 'einstellungen.json'` – Was der Benutzer eingestellt hat, im Ordner [[opencivil.programm.pfade#einstellungen|einstellungen]]: ob das Programm beim ersten Start gefragt hat, wie Updates kommen.

## Braucht

- [[opencivil.programm.system]]

## Gebraucht von

- [[opencivil.mcp.server]]
- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.starter]]
