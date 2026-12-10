---
erzeugt: b3ef13cd371e
art: modul
tags: [modul]
---
> [!abstract] opencivil/bericht/gliederung.py
> der ganze Bericht als Bloecke.
> Paket [[opencivil.bericht]] · [Quelltext](../../opencivil/bericht/gliederung.py)

## VERANTWORTUNG

Legt fest, was im Bericht steht und in welcher Folge: die Herleitung, die
Formelsammlung, die Nachweise je Platte, die Werte und die fehlenden
Eingaben. Den Haftungsausschluss zeigt die Seite, nicht der Bericht
(Benutzer, 2026-12-03). Als [[opencivil.core.protokoll#Protokoll|Protokoll]], aus denselben Bloecken, aus denen schon die Herleitung
besteht. Konsole und LaTeX-Dokument setzen nur noch dieses eine Protokoll,
jede mit ihrer Tafel.


## WARUM

Vorher baute jede Darstellung ihre Abschnitte selbst, und sie liefen
auseinander: die Konsole listete die Werte nach Kennung, das Dokument nach
Bezeichnung; die Konsole stellte die Werte vor die Nachweise, das Dokument
dahinter; und beide fassten die Nachweise flach zusammen, ohne Platten und
mit anderen Spalten als der Bildschirm. Ein Bericht in einem weiteren Format
haette eine weitere Kopie gebraucht.


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.bericht.gliederung import bericht
from opencivil.bericht.konsole import protokoll_zeilen
print("\n".join(protokoll_zeilen(bericht(loesung, titel="Decke"))))
```

## Inhalt

### bericht

```python
def bericht(loesung: Loesung, *, titel: str='Berechnung', aufbau: Optional['Aufbau']=None) -> Protokoll
```

Der vollstaendige Bericht einer Loesung; `titel` wird sein Kopftitel.

Mit `aufbau` stehen die Nachweise je Platte da, samt Angaben und
Bewehrung – wie auf dem Bildschirm –, und die Herleitung beginnt mit
den Baustoffen, die sie braucht, vor dem ersten Bauteil (Benutzer,
2026-12-03). Ohne (ein Rechenwerk, das keine Platten kennt) in einer
Tabelle ohne Plattenueberschrift.

### _abschnitt

```python
def _abschnitt(p: Protokoll, titel: str) -> None
```

Ein Abschnitt des Berichts, als oberste Ueberschrift.

Mit eigenem Namensraum: jede Darstellung ordnet die Bloecke nach
Abschnitten ([[opencivil.core.protokoll#Protokoll.nach_abschnitten|Protokoll.nach_abschnitten]]), und ein Titel ohne
Namensraum gehoerte zum letzten Bauteil der Herleitung – die Werte
stuenden dann mitten in dessen Abschnitt, sobald es darin zweimal
vorkommt.

### _nachweise

```python
def _nachweise(p: Protokoll, zusammenfassung: Zusammenfassung, aufbau: Optional['Aufbau'], loesung: Loesung) -> None
```

Je Platte dasselbe wie auf dem Bildschirm: Angaben, Bewehrung,
Nachweistabelle, darunter Hinweise und stille Maengel, zuletzt, was auch
ohne Lastfall dasteht ([[opencivil.bericht.gliederung#_darunter|_darunter]]).

Eines kommt dazu. Auf dem Bildschirm ist ein nicht erfuellter Nachweis
rot hinterlegt und traegt seine Begruendung im Tooltip – auf Papier
gibt es beides nicht. Darum steht jeder unter der Tabelle mit seiner
Begruendung, sofern ihn nicht schon ein gebuendelter Hinweis erklaert.

### _darunter

```python
def _darunter(aufbau: 'Aufbau', kennung: str, loesung: Loesung) -> List[Block]
```

Was unter den Nachweisen eines Bauteils steht, auch ohne Lastfall: die
Kennzahlen, der Schubfluss mit seinen Saetzen und die Produkte mit ihren
– als Warnung, was eine Regel des Herstellers verletzt.

### _ohne_aussage

```python
def _ohne_aussage(wert: Wert) -> bool
```

Ein unbeschraenkter Erfuellungsgrad: nichts wirkt ein, oder sein Fall kam
in dieser Rechnung nicht vor – eine Seite ohne Bewehrung, die
Regelmaessigkeit eines regelmaessigen Gebaeudes. Was er sagt, steht bei
den Nachweisen in Worten («Keine Einwirkung → kein Nachweis.»), oder er
traegt gar kein Urteil ([[opencivil.core.nachweis#Nachweis.rechne|rechne]]).
In der Werteliste stuende nur «∞» – bis 2026-11-21 etwa «Erfuellungsgrad
Regelmaessigkeit ∞» beim regelmaessigen Gebaeude. Ebenso eine Zahl, die
es nicht gibt (NaN): ein Schubfluss ohne Gleichgewichtslage – warum,
steht unter seiner Tabelle.


## Braucht

- [[opencivil.bericht.formelsammlung]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.wert]]
- [[opencivil.projekt]]

## Gebraucht von

- [[opencivil.bericht.konsole]]
- [[opencivil.bericht.latex_dokument]]
- [[opencivil.bericht.markdown]]
