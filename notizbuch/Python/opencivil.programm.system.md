---
erzeugt: 66bd306582c8
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/system.py
> auf welchem System das Programm laeuft.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/system.py)

## VERANTWORTUNG

Eine Stelle, die es sagt ([[opencivil.programm.system#welches|welches]]): Linux, Windows oder macOS. Was
je System anders ist, fragt hier: die Ordner
([[opencivil.programm.pfade|pfade]]), das Fenster
([[opencivil.programm.fenster|fenster]]), das Menue
([[opencivil.programm.menue|menue]]) und der Zugang fuer Claude
([[opencivil.programm.einrichtung|einrichtung]]). Ein Test stellt ein anderes
System ein, indem er [[opencivil.programm.system#welches|welches]] ersetzt.

Nur was das System selbst tun muss – eine Datei sperren
([[opencivil.programm.sperre|sperre]]), eine Verknuepfung schreiben
([[opencivil.programm.windows|windows]]) –, fragt das System, auf dem Python
wirklich laeuft, und nicht hier: das laesst sich nicht vortaeuschen. Es
pruefen die Rechner von GitHub, bei jeder Freigabe auf jedem System
(`.github/workflows/freigabe.yml`).

Was weder Windows noch macOS ist, etwa ein BSD, gilt als Linux: dieselben
Ordner nach XDG, dasselbe Menue.

## Inhalt

### welches

```python
def welches() -> str
```

Das System, auf dem das Programm laeuft: [[opencivil.programm.system#Konstanten|LINUX]], [[opencivil.programm.system#Konstanten|WINDOWS]] oder [[opencivil.programm.system#Konstanten|MAC]].


## Konstanten

- `LINUX = 'linux'`
- `WINDOWS = 'windows'`
- `MAC = 'mac'`

## Gebraucht von

- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.fenster]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.paketordner]]
- [[opencivil.programm.pfade]]
