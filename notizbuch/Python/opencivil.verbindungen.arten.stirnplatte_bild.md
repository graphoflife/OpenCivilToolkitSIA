---
erzeugt: d4c1196383db
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stirnplatte_bild.py
> Ansicht und Schnitt einer kurzen Stirnplatte.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stirnplatte_bild.py)

## VERANTWORTUNG

Aus der [[opencivil.verbindungen.arten.stirnplatte#Form|Form]] das Bild in
den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht
auf den Steg des Trägers, darunter der Blick auf die Platte, vom tragenden
Bauteil zum Träger hin. Gerechnet wird hier nichts.


## ACHSEN

In der Ansicht x wie in der Form, 0 an der Fläche des tragenden Bauteils; im
Blick auf die Platte liegt die Mitte des Stegs so, dass sie unter dem Träger
steht. Lotrecht 0 an der Achse des Trägers.

## Inhalt

### bild

```python
def bild(f: 'Form') -> List[Sicht]
```

Die Ansicht und darunter der Blick auf die Platte.

### _reihen_z

```python
def _reihen_z(f: 'Form') -> List[float]
```

Die Höhe jeder Reihe über der Achse des Trägers, mm, von oben.

### tragendes_von_der_seite

```python
def tragendes_von_der_seite(s: Sicht, anschluss: Auflage, tragend: Profil, traeger: Traegerende) -> None
```

Das tragende Bauteil in der Ansicht: der Hauptträger geschnitten, die Stütze von der Seite.

### auflage_im_raum

```python
def auflage_im_raum(r: Raumbild, anschluss: Auflage, tragend: Profil, traeger: Traegerende) -> None
```

Dasselbe tragende Bauteil im Raum.

### raum

```python
def raum(f: 'Form') -> Raumbild
```


## Konstanten

- `TRAEGERSTUECK = 260.0` – Wie viel vom Träger die Ansicht zeigt, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.winkelanschluss_bild]]
