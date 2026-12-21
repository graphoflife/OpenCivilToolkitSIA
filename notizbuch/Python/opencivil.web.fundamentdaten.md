---
erzeugt: 0bda438f5105
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/fundamentdaten.py
> was die Oberflaeche von einem Einzel- oder Streifenfundament zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/fundamentdaten.py)

## VERANTWORTUNG

Je Fundament die Zahlen von Schnitt und Grundriss, in m und kN: der Umriss
des Betons im Schnitt durch die Achse in x – mit der Bodenplatte daneben
–, die Stuetze oder Wand, die Auflast, wo sie liegt, der Grundriss, der
Baugrund mit Terrain, Grundwasser und Schichten – in einer Bodenplatte
ohne Boden über ihr im Gebäude –, die Bewehrung mit ihren Stabenden, die
Schnitte der Nachweise und je Kombination und Gewicht die Pressung unter
der Sohle (`faelle`). Dazu die Legende unter dem Bild
([[opencivil.web.anzeige]]).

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

### _schnitt

```python
def _schnitt(g: Geometrie) -> Dict[str, Any]
```

Der Schnitt durch die Achse in x: der Umriss des Betons von der Sohle,
z nach oben – die Platte daneben je Seite als ihre Unterkante und
Oberkante ab dem Rand der Vertiefung.

### _oben_x

```python
def _oben_x(g: Geometrie) -> Tuple[float, float]
```

Wie weit der Umriss oben in x reicht, links und rechts der Achse – am Trog und neben der Platte weiter.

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
def _baugrund(aufbau: Aufbau, kennung: str, g: Geometrie) -> Dict[str, Any]
```

Terrain, Grundwasser und Schichten, in z von der Sohle nach oben: das
Terrain in z = t, das Grundwasser in t − t_1, jede Schicht von bis.
`innen`: in einer Bodenplatte, von wo bis wo in x das Gebäude ist –
dort liegt über der Platte kein Boden, `None` heisst ohne Ende –, am
Streifen mit der Platte auf einer Seite ab der Wand, sonst überall.

### _bewehrung

```python
def _bewehrung(g: Geometrie, befund: Fundamentbefund) -> List[Dict[str, Any]]
```

Die Stäbe im Schnitt durch die Achse in x, in m von der Sohle, je mit
ihrem Durchmesser: die unteren in x als Linie mit ihren Enden, wie die
Rechnung sie wählt ([[opencivil.fundament.bauteil#Stabende|Stabende]]), die
in y als Punkte im Abstand s_y; oben, wo es sie gibt, eine Linie unter
der Oberseite und Punkte im Abstand s_o darunter.

### _reihe

```python
def _reihe(rand: float, s: float, hoehe) -> List[List[float]]
```

Stäbe im Abstand `s`, um die Achse, so viele zwischen ±`rand` Platz
haben – je auf `hoehe(x)`. Sind es mehr als [[opencivil.web.fundamentdaten#Konstanten|HOECHSTENS_GEZEICHNET]],
nur jeder zweite, dritte …: eine Sohle von 1000 km gäbe 142 MB Bild.

### _stabzeilen

```python
def _stabzeilen(befund: Fundamentbefund) -> List[list]
```

Je Richtung der unteren Bewehrung eine Zeile der Legende: wie ihre Stäbe
enden – am Streifen nur quer, die Längsbewehrung sind Punkte.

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

Je Kombination und Gewicht: Name, die Pressung längs x, die gedrückte
Fläche, je Ecke der Sohle x, y und die Pressung dort, null, wo die Fuge
klafft, und die Zeile der Legende mit N an der Sohle. Ohne
Gleichgewicht – die Resultierende ausserhalb der Sohle – keine
Pressung.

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

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Wahlen eines Einzel- oder Streifenfundaments – je ein Schalter, die
Form und ihre Seiten mit Bild –, und wofuer eine Kombination gilt.


## Konstanten

- `HOECHSTENS_GEZEICHNET = 1000` – So viele Stäbe zeichnet eine Lage höchstens; dichter ist es im Bild ohnehin eine Linie.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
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

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
