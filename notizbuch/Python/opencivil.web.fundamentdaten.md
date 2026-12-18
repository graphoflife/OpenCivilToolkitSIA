---
erzeugt: 2cc53684692f
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/fundamentdaten.py
> was die Oberflaeche von einem Einzel- oder Streifenfundament zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/fundamentdaten.py)

## VERANTWORTUNG

Je Fundament die Zahlen von Schnitt und Grundriss, in m und kN: der Umriss
des Betons im Schnitt durch die Achse in x – mit der Bodenplatte daneben
–, die Stuetze oder Wand, der Grundriss, der Baugrund mit Terrain,
Grundwasser und Schichten, die Schnitte der Nachweise und je Kombination
und Gewicht die Pressung unter der Sohle (`faelle`). Dazu die Legende
unter dem Bild ([[opencivil.web.anzeige]]).

Gerechnet wird hier nichts, was nicht der Kern schon weiss: die Schnitte
legen dieselben Funktionen wie die Nachweise
([[opencivil.fundament.schnitte#biegestellen|biegestellen]],
[[opencivil.fundament.schnitte#querkraftstellen|querkraftstellen]],
[[opencivil.fundament.schnitte#rundschnitte|rundschnitte]]), die Pressung ist die
des Befunds, und ihr Verlauf laengs x steht an den Raendern der Sohle und
dort, wo die Fuge zu klaffen beginnt – dazwischen ist er gerade.

## Inhalt

### situation

```python
def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was Schnitt und Grundriss eines Fundaments brauchen – ohne Befund nur die Legende.

### leer

```python
def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]
```

Ohne Befund: nichts zu zeichnen, nur, warum ([[opencivil.web.zeichendaten#unfertig|opencivil.web.zeichendaten.unfertig]]).

### _seite_mit_platte

```python
def _seite_mit_platte(g: Geometrie, seite: int) -> bool
```

Ob auf der Seite `seite` (+1, −1) in x eine Bodenplatte liegt.

### _schnitt

```python
def _schnitt(g: Geometrie) -> Dict[str, Any]
```

Der Schnitt durch die Achse in x: der Umriss des Betons von der Sohle,
z nach oben – die Platte daneben je Seite als ihre Unterkante und
Oberkante ab dem Rand der Vertiefung.

### _grundriss

```python
def _grundriss(g: Geometrie) -> Dict[str, Any]
```

Der Grundriss, um die Achse: die Sohle, oben der Umriss – am Trog und
in der Vertiefung breiter –, beim Anzug der ebene Absatz um die Stütze.
Der Streifen gilt je Meter: y ist dort seine Länge, und gezeichnet wird
ein Stück.

### _baugrund

```python
def _baugrund(aufbau: Aufbau, kennung: str) -> Dict[str, Any]
```

Terrain, Grundwasser und Schichten, in z von der Sohle nach oben: das
Terrain in z = t, das Grundwasser in t − t_1, jede Schicht von bis.

### _schnitte

```python
def _schnitte(g: Geometrie, befund: Fundamentbefund, d_P: float) -> Dict[str, Any]
```

Wo die Nachweise schneiden: Biegung und Querkraft als Abstand von der
Achse, je Richtung – auf beiden Seiten –, das Durchstanzen als
geschlossene Vielecke um die Stütze, in der Bodenplatte ihr Schnitt.

### _punkte

```python
def _punkte(polygon) -> List[List[float]]
```

Die Ecken eines Schnitts, auf den Zehntelmillimeter – fürs Bild genug.

### _verlauf

```python
def _verlauf(p: Pressung) -> List[List[float]]
```

Die Pressung längs x in y = 0, in kN/m²: an den Rändern der Sohle und,
wo die Fuge zu klaffen beginnt, dort – dazwischen ist sie gerade.

### _faelle

```python
def _faelle(befund: Fundamentbefund, streifen: bool) -> List[Dict[str, Any]]
```

Je Kombination und Gewicht: Name, die Kräfte an der Sohle in kN und
kNm – am Streifen je Meter –, die Pressung längs x, die gedrückte
Fläche und je Ecke der Sohle x, y und die Pressung dort, null, wo die
Fuge klafft. Ohne Gleichgewicht – die Resultierende ausserhalb der
Sohle – keine Pressung.

### _fallzeile

```python
def _fallzeile(name: str, faktor: str, N: float, p: Optional[Pressung], streifen: bool) -> List[dict]
```

Die Zeile der gezeigten Kombination: N an der Sohle und die grösste Pressung.

### _legende

```python
def _legende(g: Geometrie, befund: Fundamentbefund) -> List[list]
```

Die Zeilen, die für jede Kombination gelten: was die Schnitte zeigen,
beim Anzug auch die auf der Schräge, in der Bodenplatte ihr Schnitt,
am Streifen die Länge.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.pressung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.meldung]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.zeichendaten]]
