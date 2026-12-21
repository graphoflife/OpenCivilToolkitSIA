---
erzeugt: 9dd4040f368e
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/ebene.py
> Punkte und Vielecke in der Ebene, ohne Einheit.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/ebene.py)

## VERANTWORTUNG

Was Querschnitt, Decke, Fachwerkmodell, Durchstanzen, Stahlbau, Verbund und
Böschung an ebener Geometrie gemeinsam brauchen, einmal: Fläche,
Schwerpunkt und Umlaufsinn eines Vielecks, wo ein Punkt zu ihm liegt und
wie weit er von einer Strecke ist, wo sich zwei Geraden kreuzen, das
Abschneiden an einer Halbebene und an einem konvexen Vieleck, die konvexe
Hülle und das Stück einer Geraden in einem Rechteck. Was nur eine App
braucht, bleibt bei ihr ([[opencivil.querschnitt.geometrie]],
[[opencivil.decke.geometrie]]). Bis 2026-12-11 stand das meiste davon
zwei- bis viermal da: das Abschneiden an einer Geraden etwa in Querschnitt,
Decke, Durchstanzen und im Bild der Druckzone, mit zwei Regeln für eine
Ecke auf der Geraden.


## PUNKTE UND VIELECKE

Ein Punkt ist ein Paar `(x, y)`, x nach rechts, y nach oben – im
Querschnitt heissen sie y und z. Ein Vieleck ist eine Folge von Ecken, die
erste am Ende nicht wiederholt; gegen den Uhrzeigersinn ist seine Fläche
positiv.


## EINHEIT UND TOLERANZ

Keine Einheit: der Querschnitt rechnet in mm, Decke und Durchstanzen in m.
Was als «auf dem Rand» gilt, sagt darum, wer fragt, in seiner Einheit
([[opencivil.core.ebene#lage|lage]], [[opencivil.core.ebene#schwerpunkt|schwerpunkt]]); jede App hält ihr `TOLERANZ` an
einer Stelle. Ob zwei Geraden parallel sind, misst [[opencivil.core.ebene#kreuzung|kreuzung]] an
ihren eigenen Längen.

## Inhalt

### kanten

```python
def kanten(punkte: Sequence[Punkt]) -> Iterator[Tuple[Punkt, Punkt]]
```

Die Kanten eines Vielecks – die letzte schliesst zur ersten Ecke.

### kreuz

```python
def kreuz(o: Punkt, a: Punkt, b: Punkt) -> float
```

Das Kreuzprodukt `(a − o) × (b − o)`: positiv, wenn `b` links von `o → a` liegt.

### flaeche

```python
def flaeche(punkte: Sequence[Punkt]) -> float
```

Die Fläche mit Vorzeichen: gegen den Uhrzeigersinn positiv (Gauss).

### schwerpunkt

```python
def schwerpunkt(punkte: Sequence[Punkt], toleranz: float) -> Punkt
```

Der Flächenschwerpunkt – bei einem Vieleck, dessen Fläche kleiner ist
als `toleranz` im Quadrat, das Mittel seiner Ecken: so auch bei einem
Punkt oder einer Strecke.

### gegen_uhrzeiger

```python
def gegen_uhrzeiger(punkte: Sequence[Punkt]) -> List[Punkt]
```

Das Vieleck gegen den Uhrzeigersinn – umgedreht, wenn es andersherum läuft.

### konvexe_huelle

```python
def konvexe_huelle(punkte: Sequence[Punkt]) -> Tuple[Punkt, ...]
```

Die konvexe Hülle gegen den Uhrzeigersinn, ohne Ecken auf einer Geraden
mit ihren Nachbarn (Andrew) – bei weniger als drei Punkten die Punkte
selbst.

### halbebene

```python
def halbebene(punkte: Sequence[Punkt], r: Punkt, c: float) -> List[Punkt]
```

Was vom Vieleck in `p·r ≤ c` liegt, im selben Umlaufsinn – leer, wo
nichts davon liegt (Sutherland-Hodgman). Das gilt auch für ein Vieleck,
das nicht konvex ist: zerfällt der Teil in Stücke, verbinden sie Kanten
auf der Geraden, die hin und zurück laufen und sich in Fläche und
statischen Momenten aufheben. Eine Ecke auf der Geraden zählt einmal.

### in_konvex

```python
def in_konvex(punkte: Sequence[Punkt], konvex: Sequence[Punkt]) -> List[Punkt]
```

Was vom Vieleck im konvexen Vieleck `konvex` liegt, das gegen den
Uhrzeigersinn läuft – je seiner Kanten [[opencivil.core.ebene#halbebene|halbebene]]; leer, sobald
weniger als drei Ecken bleiben.

### kreuzung_der_geraden

```python
def kreuzung_der_geraden(a: Punkt, d: Punkt, p: Punkt, e: Punkt) -> Optional[Tuple[float, float]]
```

Wo sich die Geraden `a + u·d` und `p + k·e` schneiden, als `(u, k)`
– `None`, wenn sie parallel sind ([[opencivil.core.ebene#Konstanten|PARALLEL]]).

### kreuzung

```python
def kreuzung(a: Punkt, b: Punkt, p: Punkt, q: Punkt) -> Optional[Tuple[float, float]]
```

Wo sich die Geraden durch `a → b` und `p → q` schneiden, als
Parameter `(u, k)` mit `a + u·(b − a) = p + k·(q − p)` – `None`,
wenn sie parallel sind. Ob der Schnitt auf den Strecken liegt, sagen
`u` und `k` in `[0, 1]`.

### gerade_im_rechteck

```python
def gerade_im_rechteck(stuetz: Punkt, richtung: Punkt, rechteck: Rechteck) -> Optional[Tuple[Punkt, Punkt]]
```

Das Stück der Geraden `stuetz + s·richtung` im Rechteck – `None`,
wo keines (Liang-Barsky).

### naechster_auf_strecke

```python
def naechster_auf_strecke(p: Punkt, a: Punkt, b: Punkt) -> Punkt
```

Der Punkt der Strecke `a`–`b`, der `p` am nächsten liegt.

### abstand_zur_strecke

```python
def abstand_zur_strecke(p: Punkt, a: Punkt, b: Punkt) -> float
```

Der kürzeste Abstand von `p` zur Strecke `a`–`b`.

### abstand_zum_rand

```python
def abstand_zum_rand(p: Punkt, punkte: Sequence[Punkt]) -> float
```

Der kürzeste Abstand von `p` zum Rand des Vielecks.

### lage

```python
def lage(p: Punkt, punkte: Sequence[Punkt], toleranz: float) -> int
```

Wo `p` zum Vieleck liegt: +1 innen, 0 auf dem Rand – höchstens
`toleranz` von ihm entfernt –, -1 aussen.

Nach dem Rand ein Strahl nach rechts: jede Kante, die er kreuzt,
wechselt zwischen innen und aussen. Die Kanten sind halb offen, unten
mit und oben ohne ihre Ecke, damit ein Strahl durch eine Ecke nicht
doppelt zählt.


## Konstanten

- `PARALLEL = 1e-12` – Unter welchem Anteil des Produkts ihrer Längen das Kreuzprodukt zweier Richtungen als null gilt: dann sind sie parallel.

## Gebraucht von

- [[opencivil.boeschung.modell]]
- [[opencivil.decke.geometrie]]
- [[opencivil.durchstanzen.bereiche]]
- [[opencivil.durchstanzen.bewehrung]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.schnitt]]
- [[opencivil.durchstanzen.weg]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.pressung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.interaktion]]
- [[opencivil.querschnitt.schubwaende]]
- [[opencivil.verbund.querschnitt]]
