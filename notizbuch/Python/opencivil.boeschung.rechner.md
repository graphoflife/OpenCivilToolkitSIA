---
erzeugt: ca569e3bca05
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/rechner.py
> womit jeder Gleitkörper einer Böschung gerechnet wird.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/rechner.py)

## VERANTWORTUNG

Der [[opencivil.boeschung.rechner#Rechner|Rechner]] einer Böschung schneidet eine Gleitfläche zum
Gleitkörper ([[opencivil.boeschung.lamellen#gleitkoerper|gleitkoerper]]) und rechnet,
wie sicher er ist ([[opencivil.boeschung.verfahren|verfahren]]) – mit allem, was
dazu gehört, an einer Stelle geregelt, für den Gleitkörper von Hand wie für
jeden der Suche:

- das Wasser, mit seiner Raumlast γ_w;
- die Lasten auf dem Gelände: die ständigen 1.0-fach wie das Gewicht des
  Bodens, die veränderlichen γ_Q-fach (SIA 260:2013, 4.4.3.4, Tabelle 1,
  Typ 3; [[opencivil.boeschung.verfahren#Konstanten|REFERENZ_GAMMA_Q]]). Ist ein
  Gleitkörper ohne die veränderlichen ungünstiger – sie liegen etwa auf
  seinem Fuss –, gilt das: ein zweiter Lastfall ohne sie
  ([[opencivil.boeschung.rechner#Rechner|Rechner.faelle]]), und das kleinere F zählt. Die veränderlichen
  zählen alle zusammen oder keine – nach Vorgabe, nicht nachgeschlagen;
- das Erdbeben, wo es verlangt ist: ein Lastfall mehr, mit der Ersatzkraft
  k_h und den veränderlichen Lasten ψ_2-fach statt γ_Q-fach, und wo es
  veränderliche gibt, auch er ohne sie
  ([[opencivil.boeschung.erdbeben|erdbeben]]). Das kleinste F aller Lastfälle
  zählt: im Erdbeben gelten dieselben Partialfaktoren und dasselbe γ_R
  (SIA 267:2013, 7.5.3.1);
- Wände und Anker: was sie halten, ΔR_d ([[opencivil.boeschung.halt|halt]]),
  zieht sich vom Treiben ab: F = Σ R_i / (E − ΔR_d).

## Inhalt

### lastfaelle

```python
def lastfaelle(faktoren: Teilfaktoren, ersatzkraft: Optional[Ersatzkraft], veraenderliche: bool) -> Tuple[Teilfaktoren, ...]
```

Die Lastfälle: mit den veränderlichen Lasten – und, wo es welche gibt
(`veraenderliche`), ohne sie –, mit Erdbeben (`ersatzkraft`) ebenso
im Erdbeben, die veränderlichen dort ψ_2-fach.

### lastfallname

```python
def lastfallname(f: Teilfaktoren, faelle: Sequence[Teilfaktoren], veraenderliche: bool) -> str
```

Der Lastfall `f` unter `faelle` in Worten: «im Erdbeben, mit den
veränderlichen Lasten ψ_2-fach» – leer, wo es nur einen gibt. Die
Zahlen der Faktoren stehen bei den Vorgaben.

### Rechner

```python
class Rechner
```

Siehe Dateikopf.

#### Rechner.koerper

```python
def koerper(self, flaeche: Gleitflaeche) -> Union[Gleitkoerper, str]
```

Der Gleitkörper der Gleitfläche – oder, warum es keinen gibt, als Satzteil.

#### Rechner.zahl

```python
def zahl(self, k: Gleitkoerper, verfahren: Lamellenverfahren) -> float
```

Nur F im ungünstigeren Lastfall, wie die Suche es braucht.

#### Rechner.lastfaelle

```python
def lastfaelle(self, k: Gleitkoerper, verfahren: Lamellenverfahren, halt: Optional[float]=None) -> Tuple[Sicherheit, ...]
```

Wie sicher `k` ist, je Lastfall ([[opencivil.boeschung.rechner#Rechner|faelle]]) – mit `halt`,
was Wände und Anker halten, wo es schon gerechnet ist.

#### Rechner.sicherheit

```python
def sicherheit(self, k: Gleitkoerper, verfahren: Lamellenverfahren, halt: Optional[float]=None) -> Sicherheit
```

Wie sicher `k` ist, im ungünstigeren Lastfall – siehe [[opencivil.boeschung.rechner#Rechner.lastfaelle|lastfaelle]].

#### Rechner.lastfall

```python
def lastfall(self, f: Teilfaktoren) -> str
```

Der Lastfall `f` in Worten, wie es ihn hier gibt – siehe [[opencivil.boeschung.rechner#lastfallname|lastfallname]].

#### Rechner.charakteristisch

```python
@staticmethod
def charakteristisch(k: Gleitkoerper, s: Sicherheit) -> Sicherheit
```

Wie `s`, aber mit den charakteristischen Werten, im selben Lastfall
– siehe [[opencivil.boeschung.verfahren#Teilfaktoren.charakteristisch|charakteristisch]].

#### Rechner.anders

```python
@staticmethod
def anders(k: Gleitkoerper, s: Sicherheit, verfahren: Lamellenverfahren) -> Sicherheit
```

Wie `s`, aber nach `verfahren` – zum Vergleich, im selben Lastfall.


## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.polygonsuche]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.werk]]
