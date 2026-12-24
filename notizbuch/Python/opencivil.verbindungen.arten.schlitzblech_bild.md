---
erzeugt: dd7139b5335b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/schlitzblech_bild.py
> Ansicht und Schnitt eines Holzes an Blechen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/schlitzblech_bild.py)

## VERANTWORTUNG

Aus dem [[opencivil.verbindungen.arten.holzende#Holzende|Holzende]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht von
der Seite, darunter der waagrechte Schnitt durch eine Reihe Stifte. Bleche in
Schlitzen ([[opencivil.verbindungen.arten.schlitzblech_bild#bild|bild]]) sind in der Ansicht verdeckt, Bleche aussen
([[opencivil.verbindungen.arten.schlitzblech_bild#bild_aussen|bild_aussen]]) verdecken das Holz. Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form: 0 am Gelenk, in das Holz hinein. In der Ansicht 0 an der
Achse des Holzes, im Schnitt 0 in der Mitte seiner Breite.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### bild_aussen

```python
def bild_aussen(f: 'Aussenform') -> List[Sicht]
```

Dasselbe mit den Blechen aussen.

### _lagen

```python
def _lagen(f: 'Holzende')
```

In mm: das Hirnholz, die Spalten, das Ende der Bleche, das des Holzes im Bild.

### _ansicht

```python
def _ansicht(f: 'Holzende', vorne: bool) -> Sicht
```

Von der Seite – `vorne`: das Blech liegt vor dem Holz.


## Konstanten

- `MUTTER = 1.4` – Wie weit ein Bolzen im Schnitt über Blech und Mutter hinausreicht, mal seinem Durchmesser.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.schlitzblech]]
