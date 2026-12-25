---
erzeugt: 000e89c2d71a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/profilstoss_bild.py
> Ansicht, Blick von oben und Schnitt eines Stosses mit Laschen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/profilstoss_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.profilstoss#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht auf
den Steg, darunter der Blick auf den oberen Flansch, zuunterst der Schnitt
durch die Schrauben. Gerechnet wird hier nichts.


## ACHSEN

x wie in der Form, 0 in der Mitte des Stosses; lotrecht 0 an der Achse des
Trägers, im Blick von oben an der Mitte des Stegs.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht, darunter der Blick von oben und der Schnitt.

### aufrecht

```python
def aufrecht(f: 'Form') -> List[Sicht]
```

Dieselben Bilder einer Stütze: Ansicht und Blick auf den Flansch stehend.

### _spalten

```python
def _spalten(f: 'Form', bild_: Schraubenbild) -> List[float]
```

Wie weit jede Spalte einer Seite von der Mitte des Stosses weg ist, mm.

### _schraube_lotrecht

```python
def _schraube_lotrecht(s: Sicht, d: float, x: float, unten: float, oben: float) -> None
```

Eine Schraube von der Seite: der Schaft von `unten` nach `oben`, mit Kopf und Mutter.

### _flanschlagen

```python
def _flanschlagen(f: 'Form', seite: float) -> Tuple[float, float]
```

Wo die Schrauben eines Flanschs beginnen und enden, mm, von unten nach oben.

### raum

```python
def raum(f: 'Form', stehend: bool=False) -> Raumbild
```

Der Stoss eines Trägers – `stehend`: einer Stütze, x wird zur Höhe.


## Konstanten

- `WEITER = 60.0` – Wie weit der Träger neben den Laschen weitergeht, nur fürs Bild, mm.
- `SEITEN = (-1.0, 1.0)`

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
