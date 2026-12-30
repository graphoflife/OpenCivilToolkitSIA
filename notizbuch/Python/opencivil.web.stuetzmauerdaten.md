---
erzeugt: 5c894c078932
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/stuetzmauerdaten.py
> was die Oberfläche von einer Stützmauer zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/stuetzmauerdaten.py)

## VERANTWORTUNG

Je Mauer die Zahlen ihres Schnitts, wie der Kern sie gerechnet hat
([[opencivil.stuetzmauer.kraefte#Befund|Befund]]), in kN und m, je Meter: je
Körper sein Gewicht und wo es angreift, und je Sohlfall die Pressung unter
der Sohle – x ab der Vorderkante nach hinten –, die Resultierende und der
Erddruck, der dort gilt: je Strecke der Druck aus Boden, veränderlicher
Auflast und Wasser an der gedachten Ebene oder an der Rückseite, die Tiefe
ab der Oberkante der Mauer –, dazu die Bewehrung als Linien und Punkte,
keine in einer Schwergewichtsmauer. Dazu die Legende unter dem Bild
([[opencivil.web.anzeige]]) und die Hinweise des Kerns. Mauer, Gelände, Schichten und Wasserspiegel liest
die Oberfläche aus dem Eintrag: so steht die Mauer auch da, solange sie
nicht rechnet.

Gerechnet wird hier nichts, was nicht der Kern schon weiss.

## Inhalt

### leer

```python
def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]
```

Eine Mauer, die nicht rechnet: nichts vom Kern, nur die Meldungen, warum.

### situation

```python
def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung einer Mauer braucht – leer, solange der Lauf sie nicht gerechnet hat.

### _bewehrung

```python
def _bewehrung(b: Betonbefund) -> List[Dict[str, Any]]
```

Die Stäbe im Schnitt, in m wie die Mauer, je mit ihrem Durchmesser: je
Lage eine Linie, die der Wand gerade in die Fussplatte hinein, und die
Längseisen daran als Punkte im Abstand s_l. Wie die Stäbe enden und um
die Ecke gehen, rechnet der Kern nicht – darum zeichnet sie das Bild
gerade.

### _fall

```python
def _fall(befund: Befund, s: Sohle) -> Dict[str, Any]
```

Ein Sohlfall: sein Name, die Pressung längs x mit ihrem grössten Wert
– keine, wo die Resultierende die Sohle verlässt –, wo die
Resultierende steht, der Erddruck, der in ihm gilt, und seine Zeile der
Legende.

### _strecken

```python
def _strecken(druck: erddruck.Befund, ueber_kopf: float) -> List[Dict[str, Any]]
```

Der Druck je Strecke, charakteristisch, die Tiefe ab der Oberkante der Mauer.

### _fallzeile

```python
def _fallzeile(s: Sohle) -> List[dict]
```

Die Zeile des gezeigten Sohlfalls: N, T und M an der Sohle, Ausmitte und grösste Pressung.

### _legende

```python
def _legende(befund: Befund, fuge: Fugenflaeche) -> List[list]
```

Die Zeilen, die für jeden Sohlfall gelten.

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Wahlen einer Stützmauer – je ein Schalter – und die Hilfe je Kapitel.


## Konstanten

- `HOECHSTENS_GEZEICHNET = 400` – So viele Längseisen zeichnet eine Lage höchstens.
- `KNOPF = {Sohlfall.SUP: T('Gewicht ungünstig'), Sohlfall.INF: T('Gewicht günst…` – Der Sohlfall auf dem Schalter über dem Bild; was er heisst, steht darüber.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.erddruck.wand]]
- [[opencivil.erddruck.werk]]
- [[opencivil.projekt]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.hilfe]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
