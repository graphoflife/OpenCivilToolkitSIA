---
erzeugt: c1769bbf3e33
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/sperre.py
> was nur einer zugleich tun darf.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/sperre.py)

## VERANTWORTUNG

Das Programm laufen lassen ([[opencivil.programm.starter|starter]]), eine
Fassung holen ([[opencivil.programm.aktualisieren|aktualisieren]]): wer es tut, haelt
eine Sperre auf eine Datei ([[opencivil.programm.sperre#sperren|sperren]]). Das System loest sie, wenn die
Datei zu ist oder der Prozess endet – auch nach einem Absturz bleibt keine
stehen.

## Inhalt

### sperren

```python
def sperren(pfad: Path) -> Optional[BinaryIO]
```

Die Datei `pfad`, offen und gesperrt – `None`, wenn ein anderer
Prozess sie haelt. Die Sperre gilt, bis die Datei zu ist oder der Prozess
endet.


## Gebraucht von

- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.starter]]
