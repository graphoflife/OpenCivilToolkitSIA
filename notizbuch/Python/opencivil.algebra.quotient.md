---
erzeugt: 8a03269b3eaa
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/quotient.py
> Brueche zweier Polynome, immer gekuerzt.
> Paket [[opencivil.algebra]] · [Quelltext](../../opencivil/algebra/quotient.py)

## VERANTWORTUNG

Was das Gleichungssystem des Balkensystems analytisch liefert, ist ein
Bruch zweier Polynome in den Verhaeltnissen der Steifigkeiten, etwa
(α + 12)/(α + 3). Ein [[opencivil.algebra.quotient#Quotient|Quotient]] haelt ihn gekuerzt und in einer
festen Form ([[opencivil.algebra.quotient#_normalform|_normalform]]): Zaehler und Nenner teilerfremd; ist der
Nenner konstant, ist er 1, sonst sind alle Koeffizienten ganz und zusammen
teilerfremd, der des Leitglieds im Nenner positiv – mit Wurzeln ist er 1.
Null ist 0/1. Gleiche Brueche sind damit gleich geschrieben, und `==`
vergleicht sie; und mit ganzen Koeffizienten rechnet es sich schnell.


## KUERZEN, WO ES NOETIG IST

Den ggT braucht nur, wer zwei verschiedene Nenner zusammenlegt oder einen
Zaehler gegen einen fremden Nenner haelt. a/b + c/d mit g = ggT(b, d) ist
(a·d/g + c·b/g)/(b·d/g), und kuerzen laesst es sich danach nur noch durch
einen Teiler von g. Beim Malnehmen kuerzt jeder Zaehler gegen den anderen
Nenner, und das Produkt ist gekuerzt.


## GRENZWERT

Ein unendlich steifer Stab rechnet mit Ω, am Ende Ω → ∞
([[opencivil.algebra.quotient#Quotient.grenzwert|Quotient.grenzwert]]): der Bruch der Leitkoeffizienten, wo Zaehler
und Nenner in Ω gleich hoch sind, null, wo der Nenner hoeher ist. Ist der
Zaehler hoeher, waechst er ueber alle Grenzen ([[opencivil.algebra.quotient#Unendlich|Unendlich]]).


## SICHERES VORZEICHEN

Die Verhaeltnisse der Steifigkeiten sind positiv. Haben alle Koeffizienten
des Zaehlers ein Vorzeichen und alle des Nenners eines, steht das des
Bruchs fest ([[opencivil.algebra.quotient#Quotient.sicheres_vorzeichen|Quotient.sicheres_vorzeichen]]). Sonst heisst es None,
auch wo es feststuende: nur was sicher ist, wird ein Groesst- oder
Kleinstwert.

## Inhalt

### Unendlich

```python
class Unendlich(ArithmeticError)
```

Ein Grenzwert waechst ueber alle Grenzen.

### Quotient

```python
class Quotient
```

`zaehler/nenner` – gekuerzt, der Nenner normiert.

#### Quotient._roh

```python
@classmethod
def _roh(cls, zaehler: Polynom, nenner: Polynom) -> 'Quotient'
```

Aus Zaehler und Nenner, die schon teilerfremd sind – in die feste Form gebracht.

#### Quotient.kehrwert

```python
def kehrwert(self) -> 'Quotient'
```

#### Quotient.variablen

```python
@property
def variablen(self) -> FrozenSet[str]
```

#### Quotient.ist_polynom

```python
@property
def ist_polynom(self) -> bool
```

#### Quotient.ist_konstant

```python
@property
def ist_konstant(self) -> bool
```

#### Quotient.konstante

```python
def konstante(self) -> Koeffizient
```

Der Wert eines konstanten Bruchs.

#### Quotient.groesse

```python
def groesse(self) -> int
```

Wie viele Glieder Zaehler und Nenner zusammen haben – das Mass der Grenze in [[opencivil.algebra.gauss|gauss]].

#### Quotient.sicheres_vorzeichen

```python
def sicheres_vorzeichen(self) -> Optional[int]
```

+1 oder −1, wenn es fuer jeden positiven Wert der Veraenderlichen gilt,
0 fuer null – sonst None (SICHERES VORZEICHEN).

#### Quotient.einsetzen

```python
def einsetzen(self, werte: Mapping[str, object]) -> 'Quotient'
```

Setzt Veraenderliche ein: je Name ein Koeffizient oder ein Polynom.

#### Quotient.wert

```python
def wert(self, werte: Mapping[str, object]) -> Koeffizient
```

Der genaue Wert, alle Veraenderlichen eingesetzt.

#### Quotient.zahlwert

```python
def zahlwert(self, werte: Mapping[str, float]) -> float
```

Der Wert als Kommazahl – zum Zeichnen, nie fuer eine Rechnung.

#### Quotient.grenzwert

```python
def grenzwert(self, name: str) -> 'Quotient'
```

Der Grenzwert fuer `name` → +∞ (GRENZWERT).

#### Quotient.ableitung

```python
def ableitung(self, name: str) -> 'Quotient'
```

#### Quotient.stammfunktion

```python
def stammfunktion(self, name: str) -> 'Quotient'
```

Die Stammfunktion in `name`, null bei `name = 0` – nur, wo der Nenner `name` nicht enthaelt.

### _normalform

```python
def _normalform(z: Polynom, n: Polynom) -> Tuple[Polynom, Polynom]
```

Zaehler und Nenner, teilerfremd, mal einem Faktor in der festen Form:
ein konstanter Nenner ist 1, sonst normiert beide zusammen
[[opencivil.algebra.polynom#normierer|normierer]] am Leitglied des Nenners.

### grenzwert

```python
def grenzwert(zaehler: Polynom, nenner: Polynom, name: str) -> Quotient
```

Der Grenzwert von `zaehler/nenner` fuer `name` → +∞, gekuerzt – die
beiden muessen es nicht sein: ein gemeinsamer Teiler hebt sich in den
Leitkoeffizienten auf (GRENZWERT).

### als_quotient

```python
def als_quotient(x) -> Quotient
```

`x` als Quotient: ein Polynom, ein Bruch, eine Zahl mit Wurzel.


## Konstanten

- `NULLQ = Quotient._roh(NULL, EINS)`
- `EINSQ = Quotient._roh(EINS, EINS)`

## Braucht

- [[opencivil.algebra.polynom]]
- [[opencivil.algebra.zahl]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.algebra]]
- [[opencivil.algebra.gauss]]
