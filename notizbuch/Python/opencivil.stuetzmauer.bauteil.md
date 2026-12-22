---
erzeugt: 6d53423f3cda
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/bauteil.py
> eine Winkelstützmauer im Rechenwerk.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/bauteil.py)

## VERANTWORTUNG

Was eine Stützmauer im Rechenwerk anmeldet: ihre Zahlen ([[opencivil.stuetzmauer.bauteil#Konstanten|VORGABEN]],
je Gruppe eine Kachel der Maske und ein Kasten der Herleitung), je Schicht
ihre Dicke und was sie von ihrem Boden liest – wie beim Erddruck
([[opencivil.erddruck.werk]]) –, die Raumlast des Wassers, M_E des
Bodens unter der Sohle und g; dazu die Prozedur, die daraus die Mauer des
Kerns baut ([[opencivil.stuetzmauer.kraefte#Mauer|Mauer]]), sie rechnet und die Herleitung
schreibt ([[opencivil.stuetzmauer.herleitung|.herleitung]]). Ihr Befund ([[opencivil.stuetzmauer.kraefte#Befund|Befund]]) kommt
in die Lösung: die Nachweise, die Einträge, die sie bindet, und die
Zeichnung lesen ihn dort.


## EINHEITEN

Die Vorgaben in den Einheiten ihrer Felder, der Kern in m und kN.

## Inhalt

### Stuetzmauer

```python
class Stuetzmauer(Rechenobjekt)
```

Eine Winkelstützmauer mit ihrem Boden, fertig für das Rechenwerk.
`vorgaben` je Feld der [[opencivil.stuetzmauer.bauteil#Konstanten|VORGABEN]] seine Zahl, wie sie eingegeben
ist; `unter_der_sohle` der Boden, der die Sohle trägt, `verhalten`,
womit er trägt.

- `WAS = T('Stützmauer')`

#### Stuetzmauer.baustoffe

```python
@property
def baustoffe(self) -> Sequence[Baustoff]
```

#### Stuetzmauer.abschnitt

```python
@property
def abschnitt(self) -> Abschnitt
```

#### Stuetzmauer.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Was die Rechnung und die Nachweise lesen: alle Vorgaben und die Kennwerte des Betons.

#### Stuetzmauer.mauer

```python
def mauer(self, e: Eingaben) -> Mauer
```

Die Mauer des Kerns, aus den Zahlen des Rechenwerks – mit Überschreibungen.

#### Stuetzmauer.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Befund
```

Die Mauer gerechnet, dazu ihre Steifigkeit gegenüber dem Boden, und aufgeschrieben.


## Konstanten

- `THEMA = T('Stützmauer')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `REFERENZ_GAMMA_INF = 'SIA 267:2013, 12.5.2.4, (82)'`
- `REFERENZ_WASSER = 'SIA 267:2013, 12.5.2.1, (80), (81)'`
- `BETON = ('E_cm', 'rho_sb')` – Was die Rechnung vom Beton liest.
- `BAUGRUND = Gruppe(T('Baugrund'), _baugrund)` – M_E des Bodens unter der Sohle, für die Steifigkeit – er kommt aus dem Boden, nicht aus einem Feld, und steht darum für sich.
- `VORGABEN = (Gruppe(T('Form'), _form), Gruppe(T('Gelände und Auflast'), _gelaende…` – Die Zahlen einer Stützmauer, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.erddruck.wand]]
- [[opencivil.erddruck.werk]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.pressung]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.erddruck]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.hilfe]]
- [[opencivil.stuetzmauer.uebersicht]]
