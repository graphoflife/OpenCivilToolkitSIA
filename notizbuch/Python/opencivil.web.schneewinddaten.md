---
erzeugt: e183e666c35b
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/schneewinddaten.py
> was die Oberflaeche von Schnee und Wind zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/schneewinddaten.py)

## VERANTWORTUNG

Je Gebäude die Zahlen seines Bilds, wie der Kern sie gerechnet hat
([[opencivil.einwirkungen.schnee#Schneebefund|Schneebefund]]), in kN und m: je
Lastbild die Last über jeder Dachseite von `von` bis `bis`, das Dreieck
am Höhensprung, dazu die Legende und die Hinweise. Masse und Form des Dachs
liest die Oberfläche aus dem Eintrag: so steht das Gebäude auch da, solange
es nicht rechnet. Gerechnet wird hier nichts.

## Inhalt

### leer

```python
def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]
```

Was die Zeichnung eines Gebäudes bekommt, das nicht rechnet: nur, warum.

### situation

```python
def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung eines Gebäudes braucht – leer, solange der Lauf es nicht gerechnet hat.

### _legende

```python
def _legende(befund: Schneebefund) -> List[Any]
```

Unter dem Bild: s_k, was die Lastbilder heissen, Dreieck und Überhang, die ψ.

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Wahlen eines Gebäudes, je ein Schalter, die Form des Dachs mit ihrem Bild, und die Hilfe.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.hilfe]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.projekt]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
