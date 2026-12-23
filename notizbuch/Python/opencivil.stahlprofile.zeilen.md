---
erzeugt: 8b7f3fd9eae8
art: modul
tags: [modul]
---
> [!abstract] opencivil/stahlprofile/zeilen.py
> die Masse der Stahlprofile, Zeile fuer Zeile.
> Paket [[opencivil.stahlprofile]] · [Quelltext](../../opencivil/stahlprofile/zeilen.py)

## VERANTWORTUNG

Nur Daten: je Reihe ein Textblock, je Groesse eine Zeile, die Masse in mm.
Was eine Zeile heisst und welches Profil daraus wird, sagt
[[opencivil.stahlprofile.tabelle]]. Die Daten stehen in einer
`.py`-Datei, weil die Seite in Pyodide nur die `.py`-Dateien von
`opencivil/` laedt. Bis 2026-12-11 standen sie in tabelle.py, das damit
an die 1000 Zeilen kam.


## QUELLE

Die Tabelle des Benutzers, «Festigkeitsnachweise I-Standardprofile Stahl» vom
2019-04-15, Blatt «Querschnitte» – dieselben Groessen in derselben Folge
(Benutzer, 2026-11-15). Die warmgefertigten Rechteckrohre (RRW) hat sie
nicht: ihre Groessen kommen aus dem Katalog «Hollow Structural Sections» von
ArcelorMittal Tubular Products Europe, 2024, Rohre nach EN 10210 – jede
Wanddicke, die er fuer ein Mass h × b als lieferbar zeigt (geholt am
2026-11-27 mit Erlaubnis des Benutzers). L, INP, T und HEAA hat der Benutzer
am 2026-11-27 zurueckgestellt; INP, T und HEAA stehen im Notizbuch unter TODO.

Die Winkel kamen mit den Verbindungen dazu (Benutzer, 2026-12-22): die Masse
aus dem «Orange Book» von ArcelorMittal, orangebook.arcelormittal.com, Tafeln
der gleich- und der ungleichschenkligen L, als Webseite gelesen am 2026-12-23.
Von den ungleichschenkligen stehen nur die da, die es dort gibt.

## Konstanten

- `I_PROFILE = '\nIPE 80 80 46 3.8 5.2 5\nIPE 100 100 55 4.1 5.7 7\nIPE 120 120 64 4…` – I-Profile: Name, h, b, t_w, t_f, r.
- `UPE = '\nUPE 80 80 50 4 7 10\nUPE 100 100 55 4.5 7.5 10\nUPE 120 120 60 5 8…` – UPE: Name, h, b, t_w, t_f, r.
- `UNP = '\nUNP 65 65 42 5.5 7.5 7.5 4\nUNP 80 80 45 6 8 8 4\nUNP 100 100 50 6…` – UNP: Name, h, b, t_w, t_f, r_1, r_2.
- `RRK = '\n 20 20 2\n 25 25 2\n 25 25 2.5\n 25 25 3\n 30 30 2\n 30 30 2.5\n 3…` – RRK: h, b, t – erst die quadratischen, dann die rechteckigen.
- `RRW = '\n 80 80 5 6 6.3 7.1 8 10 12 12.5\n 90 90 5 6 6.3 7.1 8 10 12 12.5\n…` – RRW: h, b und dahinter jede lieferbare Wanddicke t – je Zeile, wie im Katalog: erst die quadratischen, dann die rechteckigen.
- `ROR = '\n 21.3 2.3\n 21.3 2.6\n 21.3 3.2\n 26.9 2.3\n 26.9 2.6\n 26.9 3.2\n…` – ROR: D, t.
- `WINKEL = '\n 40 40 4 6 3\n 45 45 4.5 7 3.5\n 45 45 5 7 3.5\n 50 50 5 7 3.5\n 5…` – Winkel: h, b, t, r_1 zwischen den Schenkeln, r_2 an den Spitzen.

## Gebraucht von

- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.stahlprofile.winkel]]
