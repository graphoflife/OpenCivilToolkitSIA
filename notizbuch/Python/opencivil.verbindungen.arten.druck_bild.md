---
erzeugt: 8b32191c3f96
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/druck_bild.py
> Ansicht und Schnitt, wo Holz auf Holz drückt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/druck_bild.py)

## VERANTWORTUNG

Aus den Formen von [[opencivil.verbindungen.arten.schwelle|.schwelle]], [[opencivil.verbindungen.arten.holzauflager|.holzauflager]] und [[opencivil.verbindungen.arten.versatz|.versatz]] das
Bild in den Wörtern von [[opencivil.verbindungen.zeichnung]]: oben die Ansicht, darunter
der Schnitt durch die Fuge. Gerechnet wird hier nichts.


## ACHSEN

In mm. Die Fuge liegt auf der Höhe null.

## Inhalt

### schwelle

```python
def schwelle(f: '_schwelle.Form') -> List[Sicht]
```

### _traeger

```python
def _traeger(f: 'holzauflager.Form') -> List[Punkt]
```

Der Träger von der Seite, mit seiner Ausklinkung.

### auflager

```python
def auflager(f: 'holzauflager.Form') -> List[Sicht]
```

### _stirn

```python
def _stirn(s: Sicht, von: Tuple[float, float], bis: Tuple[float, float]) -> None
```

Eine schräge Fläche, die drückt, als Streifen.

### _einschnitt

```python
def _einschnitt(f: '_versatz.Form') -> Tuple[List[Punkt], List[Punkt]]
```

Der Rand des Einschnitts von vorn nach hinten, und die ganze Strebe von der Seite.

### versatz

```python
def versatz(f: '_versatz.Form') -> List[Sicht]
```

Der Einschnitt beginnt bei null, die Oberkante des Gurts liegt auf null.

### _druckt

```python
def _druckt(r: Raumbild, x: Spanne, y: Spanne) -> None
```

Die Fläche, die drückt, so weit vor dem Holz, dass man sie sieht.

### schwelle_im_raum

```python
def schwelle_im_raum(f: '_schwelle.Form') -> Raumbild
```

### auflager_im_raum

```python
def auflager_im_raum(f: 'holzauflager.Form') -> Raumbild
```

### versatz_im_raum

```python
def versatz_im_raum(f: '_versatz.Form') -> Raumbild
```


## Konstanten

- `WEITER = 1.2` – Wie weit ein Holz weitergezeichnet ist, das weitergeht, mal seiner Höhe.
- `FUGE = 6.0` – Wie dick die Fläche gezeichnet ist, die drückt, mm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.versatz]]
