---
erzeugt: d49a4bbef6f2
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/bauteil.py
> eine Stützmauer im Rechenwerk.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/bauteil.py)

## VERANTWORTUNG

Was eine Stützmauer im Rechenwerk anmeldet: ihre Zahlen ([[opencivil.stuetzmauer.bauteil#Konstanten|VORGABEN]],
je Gruppe eine Kachel der Maske und ein Kasten der Herleitung), je Schicht
ihre Dicke und was sie von ihrem Boden liest – wie beim Erddruck
([[opencivil.erddruck.werk]]) –, die Raumlast des Wassers, M_E des
Bodens unter der Sohle und g; dazu die Prozedur, die daraus die Mauer des
Kerns baut ([[opencivil.stuetzmauer.kraefte#Mauer|Mauer]]), je nach [[opencivil.stuetzmauer.geometrie#Bauart|Bauart]]
mit ihrer Bewehrung ([[opencivil.stuetzmauer.schnitte#Bewehrung|Bewehrung]]) oder ihren Fugen
([[opencivil.stuetzmauer.fugen#Fuge|Fuge]]), sie rechnet und die Herleitung schreibt
([[opencivil.stuetzmauer.herleitung|.herleitung]]). Ihr Befund ([[opencivil.stuetzmauer.kraefte#Befund|Befund]]) kommt
in die Lösung: die Nachweise, die Einträge, die sie bindet, und die
Zeichnung lesen ihn dort.


## EINHEITEN

Die Vorgaben in den Einheiten ihrer Felder, der Kern in m und kN.

## Inhalt

### Stuetzmauer

```python
class Stuetzmauer(Rechenobjekt)
```

Eine Stützmauer mit ihrem Boden, fertig für das Rechenwerk – `stahl`
nur, wo ihre `bauart` bewehrt ist. `vorgaben` je Feld der [[opencivil.stuetzmauer.bauteil#Konstanten|VORGABEN]] seine Zahl, wie sie eingegeben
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

Was die Rechnung und die Nachweise lesen: alle Vorgaben und die Kennwerte von Beton und Stahl.

#### Stuetzmauer.mauer

```python
def mauer(self, e: Eingaben) -> Mauer
```

Die Mauer des Kerns, aus den Zahlen des Rechenwerks – mit Überschreibungen.

#### Stuetzmauer.bewehrung

```python
def bewehrung(self, e: Eingaben) -> Bewehrung
```

#### Stuetzmauer.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Befund
```

Die Mauer gerechnet und aufgeschrieben: dazu, was in ihrem Beton wirkt,
in Wand und Fussplatte oder in ihren Fugen, und die Steifigkeit der
Fussplatte gegenüber dem Boden.


## Konstanten

- `THEMA = T('Stützmauer')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `REFERENZ_GAMMA_INF = 'SIA 267:2013, 12.5.2.4, (82)'`
- `REFERENZ_WASSER = 'SIA 267:2013, 12.5.2.1, (80), (81)'`
- `BETON = {Bauart.WINKEL: ('f_ck', 'f_ctm', 'f_cd', 'tau_cd', 'E_cm', 'rho_sb')…` – Was die Rechnung und die Nachweise je Bauart vom Beton und vom Betonstahl lesen.
- `STAHL = {Bauart.WINKEL: ('f_yd', 'f_yk', 'E_s'), Bauart.GEWICHT: ()}`
- `FORM = {Bauart.WINKEL: Winkelform, Bauart.GEWICHT: Gewichtsform}` – Die Form des Kerns je Bauart, und ihre Dichte.
- `DICHTE = {Bauart.WINKEL: 'rho_sb', Bauart.GEWICHT: 'rho_c'}`
- `BAUGRUND = Gruppe(T('Baugrund'), _baugrund, nach=('bauart',))` – M_E des Bodens unter der Sohle, für die Steifigkeit der Fussplatte – er kommt aus dem Boden, nicht aus einem Feld, und steht darum für sich.
- `VORGABEN = (Gruppe(T('Form'), _form, nach=('bauart',)), Gruppe(T('Gelände und Au…` – Die Zahlen einer Stützmauer, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.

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
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.nachweis.ueberdeckung]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.hilfe]]
- [[opencivil.stuetzmauer.uebersicht]]
- [[opencivil.stuetzmauer.unbewehrt]]
