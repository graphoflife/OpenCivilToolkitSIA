---
erzeugt: d58df33d0173
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/blechform_bild.py
> das Knotenblech im Bild, mit seiner Naht und dem Gurt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/blechform_bild.py)

## VERANTWORTUNG

Was jede Verbindung mit einem Knotenblech ([[opencivil.verbindungen.arten.blechform|.blechform]]) davon zeichnet:
in der Ansicht, im Schnitt längs des Stabs und im Raum. Gerechnet wird hier nichts.


## ACHSEN

Wie in der Form; im Schnitt liegt 0 in der Mitte des Blechs. In mm.

## Inhalt

### _Naht

```python
class _Naht
```

Wo die Naht im Bild liegt: ihr Anfang, ihr Schluss und die Richtungen längs und zum Blech hin.

#### _Naht.ort

```python
def ort(self, l: float, d: float) -> Punkt
```

#### _Naht.streifen

```python
def streifen(self, neben: float, dicke: float) -> 'list[Punkt]'
```

Ein Streifen längs der Naht, `neben` weiter als sie und `dicke` zum Blech hin.

### in_der_ansicht

```python
def in_der_ansicht(s: Sicht, f: Blechform) -> None
```

Der Gurt, das Blech und die Naht dazwischen.

### im_schnitt

```python
def im_schnitt(s: Sicht, f: Blechform, halb: float) -> None
```

Dasselbe von oben, in der Mitte des Blechs geschnitten, das `2 halb` dick ist.

### im_raum

```python
def im_raum(r: Raumbild, f: Blechform, halb: float) -> None
```

Dasselbe im Raum.


## Braucht

- [[opencivil.verbindungen.arten.blechform]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.knotenblech_bild]]
- [[opencivil.verbindungen.arten.rohr_bild]]
