---
erzeugt: 5aad098984ec
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/schlitzblech_bild.py
> Ansicht und Schnitt eines Schlitzblechs.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/schlitzblech_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.schlitzblech#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht von
der Seite, die Bleche im Holz verdeckt, darunter der waagrechte Schnitt durch
eine Reihe Stabdübel. Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form: 0 am Gelenk, in das Holz hinein. In der Ansicht 0 an der
Achse des Holzes, im Schnitt 0 in der Mitte seiner Breite.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Schnitt.

### _lagen

```python
def _lagen(f: 'Form')
```

In mm: das Hirnholz, die Spalten, das Ende der Bleche, das des Holzes im Bild.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.schlitzblech]]
