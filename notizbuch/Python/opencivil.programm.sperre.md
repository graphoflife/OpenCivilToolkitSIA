---
erzeugt: 5d6dc5b95eb7
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/sperre.py
> was nur einer zugleich tun darf.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/sperre.py)

## VERANTWORTUNG

Das Programm laufen lassen ([[opencivil.programm.starter|starter]]), eine
Fassung holen ([[opencivil.programm.aktualisieren|aktualisieren]]), eine weglegen
([[opencivil.programm.paketordner#weglegen|weglegen]]): wer es tut, haelt eine
Sperre auf eine Datei ([[opencivil.programm.sperre#sperren|sperren]]). Das System loest sie, wenn die
Datei zu ist oder der Prozess endet – auch nach einem Absturz bleibt keine
stehen.


## JE SYSTEM

Unter Linux und macOS mit `flock`. Windows sperrt nicht Dateien, sondern
Bytes darin, und jede Sperre gilt fuer einen allein: wer sperrt, haelt
alle Bytes von 0 bis [[opencivil.programm.sperre#Konstanten|SPANNE]]. Eine geteilte Sperre – die von
`start.py`, solange eine Fassung laeuft – ist dort ein einziges Byte in
dieser Spanne, fuer jeden Prozess ein anderes: wer alle will, bekommt sie
nicht, solange einer eines haelt. Welches System, fragt hier Python selbst
und nicht [[opencivil.programm.system|system]]: eine Sperre laesst sich nicht
vortaeuschen.

## Inhalt

### Sperre

```python
class Sperre
```

Eine gehaltene Sperre, bis [[opencivil.programm.sperre#Sperre.freigeben|freigeben]] – oder bis `with` endet.

#### Sperre.freigeben

```python
def freigeben(self) -> None
```

### sperren

```python
def sperren(pfad: Path) -> Optional[Sperre]
```

Sperrt die Datei `pfad` – `None`, wenn ein anderer sie oder einen
Teil von ihr haelt. Die Sperre gilt, bis sie freigegeben ist oder der
Prozess endet.


## Konstanten

- `SPANNE = 1 << 30` – Unter Windows: die Bytes, die eine Sperre haelt. Eine geteilte haelt eines davon (`start.py`); mehr laesst `msvcrt.locking` nicht zu.

## Gebraucht von

- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.paketordner]]
- [[opencivil.programm.starter]]
