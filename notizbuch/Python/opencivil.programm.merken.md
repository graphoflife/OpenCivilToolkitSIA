---
erzeugt: 4cb7c7268130
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/merken.py
> kleine JSON-Dateien, die sich das Programm merkt.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/merken.py)

## VERANTWORTUNG

Die Einstellungen des Programms (`einstellungen.json`, ob es beim ersten
Start gefragt hat und wie Updates kommen), was es ueber seine Updates weiss
(`aktualisierung.json`) und was ein Paket ueber sich sagt
([[opencivil.programm.paketordner|paketordner]]) sind je ein JSON-Objekt. Gelesen
wird es nachsichtig – fehlt die Datei oder steht darin nichts Lesbares,
ist es leer –, ergaenzt mit [[opencivil.programm.merken#ergaenzen|ergaenzen]]: was schon dasteht, bleibt.

## Inhalt

### lesen

```python
def lesen(pfad: Path) -> Dict[str, Any]
```

Das Objekt in `pfad` – leer, wo die Datei fehlt oder kein JSON-Objekt enthaelt.

### ergaenzen

```python
def ergaenzen(pfad: Path, **werte: Any) -> None
```

Schreibt `werte` in das Objekt in `pfad`; was sonst darin steht, bleibt.

### als_text

```python
def als_text(daten: Dict[str, Any]) -> str
```

Wie das Programm ein Objekt schreibt: eingerueckt, Umlaute, wie sie sind.


## Braucht

- [[opencivil.projekt.datei]]

## Gebraucht von

- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.einrichtung]]
