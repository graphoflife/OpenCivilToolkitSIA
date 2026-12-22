---
erzeugt: c9064b2c3fa6
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/herleitung.py
> was die Rechnung des Fundaments aufschreibt.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/herleitung.py)

## VERANTWORTUNG

Die Herleitung der Prozedur ([[opencivil.fundament.bauteil#Betonfundament|rechnung]]): Volumen
und Gewicht je Form, je Kombination die Kräfte an der Sohle mit jedem
Lastbeiwert, ihre Ausmitte und die Pressung – eben im Kern, als Dreieck auf
einer Achse, zweiachsig klaffend aus dem Gleichgewicht über der gedrückten
Fläche. Dazu, was die Nachweise teilen: die Zeilen der Pressung
([[opencivil.fundament.herleitung#pressung_schreiben|pressung_schreiben]]).

Jede Formel rechnet mit den Zahlen, die sie zeigt, dasselbe wie der Code
(`tests/test_fundament.py`, wie im Schnappschuss).

## Inhalt

### einheiten

```python
def einheiten(streifen: bool) -> Tuple
```

Kraft und Moment: beim Streifen je Meter.

### kraft

```python
def kraft(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool, stellen: int=1) -> Wert
```

### moment

```python
def moment(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool, stellen: int=1) -> Wert
```

### meter

```python
def meter(w: Zwischenwerte, name: str, symbol: str, si: float, stellen: int=3) -> Wert
```

### pressung

```python
def pressung(w: Zwischenwerte, name: str, symbol: str, si: float) -> Wert
```

### stuetze

```python
def stuetze(e: 'Eingaben', r_x: bool) -> Wert
```

Die Breite der Stütze in x oder y – bei einer runden ihr Durchmesser.

### _anzug_teile

```python
def _anzug_teile(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', r_x: bool) -> Tuple[Wert, Wert]
```

Am Anzug je Richtung: p, wie weit die ebene Oberseite reicht, und L, die Länge der Schräge.

### _u_schreiben

```python
def _u_schreiben(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', g: Geometrie) -> Optional[Wert]
```

Was eine geneigte Seite oben mehr ausgreift: u = Höhe/tan α – senkrecht nichts.

### volumen_schreiben

```python
def volumen_schreiben(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', g: Geometrie) -> Wert
```

Das Volumen des Betons – beim Streifen sein Querschnitt, je Meter.

### gewicht_schreiben

```python
def gewicht_schreiben(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', f: 'Betonfundament', b: 'Fundamentbefund') -> Wert
```

Gewicht von Fundament und Auflast; zurück kommt die Summe G.

### _stuetzenflaeche

```python
def _stuetzenflaeche(w: Zwischenwerte, g: Geometrie) -> Wert
```

Was die Stütze oder Wand von der Auflast wegnimmt – beim Streifen je Meter.

### pressung_schreiben

```python
def pressung_schreiben(p: Protokoll, w: Zwischenwerte, druck: Optional[Pressung], *, N: Wert, M_x: Wert, M_y: Optional[Wert], B_x: Wert, B_y: Optional[Wert], index: str='', kurz: str='sigma') -> Optional[Wert]
```

Die Pressung unter der Sohle mit ihren Zeilen: im Kern Trapez, auf einer
Achse ausserhalb das Dreieck, zweiachsig klaffend das Ergebnis des
Gleichgewichts. Zurück kommt die grösste – `None` ohne Gleichgewicht.
`index` kommt vor «max» und «min» in den Index: «N» gibt σ_{N,max}.

### steifigkeit_schreiben

```python
def steifigkeit_schreiben(p: Protokoll, K: Wert, e: 'Eingaben', d: Wert, l: Wert) -> None
```

Die Zeile der relativen Steifigkeit ([[opencivil.fundament.pressung#steifigkeit|steifigkeit]]), mit E_cm und M_E.

### rechnung_schreiben

```python
def rechnung_schreiben(f: 'Betonfundament', b: 'Fundamentbefund', e: 'Eingaben', p: Protokoll) -> None
```

Die ganze Herleitung der Prozedur.

### _sohlmoment

```python
def _sohlmoment(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', M_si: float, V_si: float, k: str, streifen: bool, h: float) -> Wert
```

Das Moment der Stütze an der Sohle: `M + V·h`.


## Konstanten

- `REFERENZ_DREIECK = 'Kap. 11.4'` – Die Pressung, wo die Fuge einachsig klafft: das Dreieck des Buchs.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.pressung]]

## Gebraucht von

- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.unbewehrt]]

## Formeln aus diesem Modul

- [[Ausgriff der geneigten Seite]] · `_u_schreiben`
- [[Ausmitte an der Sohle]] · `_fall_schreiben`
- [[Fläche der Sohle]] · `gewicht_schreiben`
- [[Gewicht an der Sohle]] · `gewicht_schreiben`
- [[Gewicht der Auflast]] · `gewicht_schreiben`
- [[Gewicht des Fundaments]] · `gewicht_schreiben`
- [[Grösste Pressung bei klaffender Fuge]] · `pressung_schreiben`
- [[Grösste Pressung im Kern]] · `pressung_schreiben`
- [[Kleinste Pressung im Kern]] · `pressung_schreiben`
- [[Mittlere Pressung]] · `_fall_schreiben`
- [[Moment an der Sohle]] · `_sohlmoment`
- [[Normalkraft an der Sohle]] · `_fall_schreiben`
- [[Querschnittsfläche der Auflast]] · `gewicht_schreiben`
- [[Querschnittsfläche des Fundaments]] · `volumen_schreiben`
- [[Relative Steifigkeit]] · `steifigkeit_schreiben`
- [[Volumen]] · `volumen_schreiben`
- [[Volumen der Auflast]] · `gewicht_schreiben`
