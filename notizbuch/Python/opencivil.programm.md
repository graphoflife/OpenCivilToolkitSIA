---
erzeugt: 64d3a62778e6
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/__init__.py
> das Programm auf dem eigenen Rechner.
> Paket [[opencivil]] · [Quelltext](../../opencivil/programm/__init__.py)

## VERANTWORTUNG

Was die Oberflaeche braucht, um als Programm zu laufen, das man aus dem Menue
startet: ein eigenes Fenster ([[opencivil.programm.fenster]]), ein
laufendes Programm je Benutzer, das sich beendet, wenn kein Fenster mehr offen
ist ([[opencivil.programm.starter]], [[opencivil.programm.anwesenheit]]),
den Arbeitsstand als Datei ([[opencivil.programm.arbeitsstand]]), seine
Ordner im Benutzerordner ([[opencivil.programm.pfade]]) und, aus seinem
Paket, den Eintrag ins Menue und in Claude Desktop
([[opencivil.programm.einrichtung]]) und neue Fassungen von GitHub
([[opencivil.programm.aktualisieren]], [[opencivil.programm.freigaben]]).
Wie das Paket aufgebaut ist, sagt [[opencivil.programm.paketordner]].

Gerechnet wird hier nichts: das Programm ist der Server der Oberflaeche
([[opencivil.web.server]]) mit einigen Wegen mehr.

WARUM «PROGRAMM»:
Im Plan hiess es «die App». Im Code heissen aber schon Platte, Durchstanzen
und die anderen so – daher hier «Programm», wie das Zip einer Freigabe.


## AUFRUF


```
python3 -m opencivil.programm
```

## Module

- [[opencivil.programm.__main__]] – startet das Programm: `python3 -m opencivil.programm`.
- [[opencivil.programm.aktualisieren]] – neue Fassungen des Programms holen.
- [[opencivil.programm.anwesenheit]] – ob noch ein Fenster offen ist.
- [[opencivil.programm.arbeitsstand]] – der Arbeitsstand auf der Platte.
- [[opencivil.programm.einrichtung]] – das Programm im Menue und in Claude Desktop.
- [[opencivil.programm.einstellungen]] – die Einstellungen des Programms: je Tat ein Weg.
- [[opencivil.programm.fenster]] – das Fenster des Programms.
- [[opencivil.programm.freigaben]] – welche Freigaben es auf GitHub gibt, und eine laden.
- [[opencivil.programm.menue]] – der Eintrag des Programms im Menue, je System.
- [[opencivil.programm.merken]] – kleine JSON-Dateien, die sich das Programm merkt.
- [[opencivil.programm.paketordner]] – wie das Paket des Programms aufgebaut ist.
- [[opencivil.programm.pfade]] – wo das Programm seine Dateien hat.
- [[opencivil.programm.sperre]] – was nur einer zugleich tun darf.
- [[opencivil.programm.starter]] – das Programm starten.
- [[opencivil.programm.system]] – was das Programm je System anders macht.
- [[opencivil.programm.windows]] – was das Programm nur unter Windows braucht.

## Konstanten

- `NAME = 'OpenCivilToolkitSIA'` – Wie das Programm sich nennt: im Menue, und wenn ein zweiter Start fragt, wer da laeuft.

## Gebraucht von

- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.freigaben]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.starter]]
