---
erzeugt: eb79220728d8
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/erddruckdaten.py
> was die Oberflaeche von einem Erddruck zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/erddruckdaten.py)

## VERANTWORTUNG

Je Wand die Zahlen ihres Bilds, wie der Kern sie gerechnet hat
([[opencivil.erddruck.wand#Befund|Befund]]), in kN, m und Grad: je Strecke
der Erddruck waagrecht aus Boden und ständiger Auflast, was die
veränderliche Auflast dazugibt, und der Wasserdruck, je an ihrer Ober- und
Unterkante; die Resultierenden, charakteristisch, mit der Tiefe ihres
Angriffspunkts und ihrem Zeichen; der Gleitkeil aus seinen Ecken – oder,
wo es keinen gibt, der Satz, der das am Ort sagt. Dazu die Legende unter
dem Bild ([[opencivil.web.anzeige]]) und die Hinweise des Kerns. Höhe,
Neigungen, Auflast, Schichten und Wasserspiegel liest die Oberfläche aus
dem Eintrag: so steht die Wand auch da, solange sie nicht rechnet.

Gerechnet wird hier nichts: alles steht im Befund. Die Sätze der Legende
sind, wo es sie dort schon gibt, die der Herleitung.

## Inhalt

### leer

```python
def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]
```

Was die Zeichnung einer Wand bekommt, die nicht rechnet: nichts vom
Kern, nur die Meldungen, warum – die Wand selbst zeichnet sie aus dem
Eintrag.

### situation

```python
def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung einer Wand braucht – leer, solange der Lauf sie nicht gerechnet hat.

### _kraft

```python
def _kraft(art: str, zeichen_h: str, zeichen_v: str, r: Resultierende) -> List[Dict[str, Any]]
```

Eine Resultierende fürs Bild: waagrecht und lotrecht in kN/m, die Tiefe
ihres Angriffspunkts ab dem Kopf der Wand in m – keine, wo nichts drückt.

### _legende

```python
def _legende(befund: Befund) -> List[Any]
```

Unter dem Bild: was die Art heisst, was die Figur zeigt, die
Resultierenden und die Bemessungswerte je Meter – wie die Kennzahlen –
und was der Keil zeigt.

### _resultierende

```python
def _resultierende(k: Kraefte, passiv: bool) -> List[Any]
```

Die Resultierende des Erddrucks, charakteristisch, und die des Wassers,
je mit ihrer Tiefe – je eine Zeile.

### _bemessung

```python
def _bemessung(d: Kraefte, passiv: bool) -> List[Any]
```

Die Bemessungswerte je Meter Wand, wie die Kennzahlen.

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Wahlen einer Wand im Erddruck – je ein Schalter, das Wort auf dem
Knopf, darüber, was es heisst –, die Art mit ihrem Bild: wie weit die
Wand nachgibt, und ob mit ihr eine Zugzone zählt, nur mit dem aktiven
Erddruck.


## Konstanten

- `OHNE_KEIL_IN_RUHE = T('Beim Ruhedruck gleitet der Boden nicht – es gibt keinen Gleitkeil.…` – Was die Zeichnung sagt, wo beim Ruhedruck der Keil stünde.
- `OHNE_KEIL_PARALLEL = T('Die Gleitfläche liefe parallel zum Gelände – der Keil endet nicht …` – Was sie sagt, wo die Gleitfläche das Gelände nie erreicht – wie die Herleitung.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.erddruck.hilfe]]
- [[opencivil.erddruck.wand]]
- [[opencivil.erddruck.werk]]
- [[opencivil.projekt]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
