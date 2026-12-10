---
erzeugt: 91d8cb382d6e
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/lastfallnachweis.py
> was die Nachweise je Fall der Querschnittsanalyse teilen.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/lastfallnachweis.py)

## VERANTWORTUNG

Die Nachweise von Stahl, Holz und Verbund in der Querschnittsanalyse urteilen
je Lastfall oder je Stabfall. Was sie dabei gleich tun, steht hier einmal
([[opencivil.nachweis.lastfallnachweis#Lastfallnachweis|Lastfallnachweis]]): je Fall ein Erfuellungsgrad, ein Titel, die
Einwirkung als Tabelle ([[opencivil.nachweis.lastfallnachweis#einwirkungstabelle|einwirkungstabelle]]), ohne Einwirkung der
Satz statt eines Vergleichs, und am Ende die Zeile des Ausgangs
([[opencivil.nachweis.lastfallnachweis#schluss|schluss]]). Dazu, was mehrere von ihnen schreiben: der Ansatz des
Erfuellungsgrads bei fester Normalkraft ([[opencivil.nachweis.lastfallnachweis#ansatz_erfuellungsgrad|ansatz_erfuellungsgrad]]), der
Widerstand in der Richtung der Einwirkung ([[opencivil.nachweis.lastfallnachweis#richtungswiderstand|richtungswiderstand]]) und
die Gleichung, wenn schon die Normalkraft allein nicht traegt
([[opencivil.nachweis.lastfallnachweis#nur_normalkraft|nur_normalkraft]]).

Bis 2026-12-10 baute jeder dieser Nachweise das selbst, mit eigener Schleife,
eigener Tabelle und eigenem Ende je Fall; den Ansatz schrieben sechs, den
Widerstand in der Richtung der Einwirkung vier.

## Inhalt

### einwirkungstabelle

```python
def einwirkungstabelle(p: Protokoll, biegung: Biegung, fall: Any, groessen: Sequence[str], *, kopf: str='Einwirkung', titel: str='Einwirkung') -> None
```

Die Einwirkung eines Falls als Tabelle: je Groesse in `groessen` eine
Zeile ([[opencivil.nachweis.lastfallnachweis#Konstanten|ZEILEN]]), in ihrer Folge – einachsig ohne die Biegung um
z ([[opencivil.nachweis.lastfallnachweis#Konstanten|UM_Z]]), ψ nur neben einem Moment, das wirkt ([[opencivil.nachweis.lastfallnachweis#Konstanten|PSI]]).

### schluss

```python
def schluss(p: Protokoll, ziel: WertDef, erg: Fallausgang) -> None
```

Die letzte Zeile eines Urteils in der Herleitung: wo verglichen ist, der
Erfuellungsgrad `ziel` mit «⇒ erfüllt»; sonst der Grund – als Satz,
wo es nichts zu pruefen gibt, als Hinweis, wo etwas fehlt.

### ansatz_erfuellungsgrad

```python
def ansatz_erfuellungsgrad(p: Protokoll) -> None
```

Der Ansatz des Erfuellungsgrads: die Normalkraft bleibt, die Momente wachsen gerichtet.

### richtungswiderstand

```python
def richtungswiderstand(p: Protokoll, werte: Zwischenwerte, M_Ed: Wert, faktor: float, *, kurz: str='M_Rd', symbol: str='M_{Rd}') -> Wert
```

Der Widerstand in der Richtung der Einwirkung, wo die Momente um `λ`
wachsen, bis die Gleichung aufgeht: `λ · M_Ed`.

### nur_normalkraft

```python
def nur_normalkraft(p: Protokoll, links: str, wert: float, referenz: str) -> None
```

Wo schon die Normalkraft allein nicht traegt: die Gleichung bei `λ = 0`, mit ihrem Wert.

### Lastfallnachweis

```python
class Lastfallnachweis(Teilnachweis)
```

Ein Nachweis der Querschnittsanalyse mit einem Urteil je Fall – siehe
Dateikopf. Ein Erbe nennt das Ende seiner Kennung ([[opencivil.nachweis.lastfallnachweis#Lastfallnachweis|KURZ]]), sagt,
wann ein Fall belastet ist ([[opencivil.nachweis.lastfallnachweis#Lastfallnachweis.belastet|belastet]]) und was seine Einwirkung
zeigt ([[opencivil.nachweis.lastfallnachweis#Lastfallnachweis.einwirkung|einwirkung]]). In [[opencivil.nachweis.lastfallnachweis#Lastfallnachweis|pruefe]] rechnet er vorweg, was alle
Faelle teilen, und gibt dann jeden an [[opencivil.nachweis.lastfallnachweis#Lastfallnachweis.je_fall|je_fall]]: der Fall rechnet,
schreibt seine Herleitung und gibt seinen Ausgang zurueck – dessen
letzte Zeile schreibt [[opencivil.nachweis.lastfallnachweis#schluss|schluss]].

- `KURZ: str` – Wie die Kennung endet: `<Analyse>.nachweis.<KURZ>`.
- `ZEICHEN = 'eff'` – Das Zeichen des Grads vor dem Namen des Falls: `\alpha_{eff,Feld}`.

#### Lastfallnachweis.kennung

```python
@classmethod
def kennung(cls, analyse: Querschnittsanalyse) -> str
```

Die Kennung des Nachweises an `analyse` – auch fuer die Grade weiterer Fragen.

#### Lastfallnachweis.belastet

```python
@abstractmethod
def belastet(self, fall: Any) -> bool
```

Ob auf den Fall wirkt, was dieser Nachweis prueft – sonst: kein Nachweis.

#### Lastfallnachweis.einwirkung

```python
def einwirkung(self, p: Protokoll, fall: Any) -> None
```

Die Einwirkung eines Falls, vor seinem Nachweis – ohne eigene Angabe keine.

#### Lastfallnachweis.je_fall

```python
def je_fall(self, p: Protokoll, ein_fall: Callable[[Any, Zwischenwerte], Fallausgang]) -> Ausfuehrung
```

Die Schleife ueber die Faelle ([[opencivil.nachweis.lastfallnachweis#Lastfallnachweis|je_teil]]): je Fall sein Titel
und seine Einwirkung, ohne Einwirkung der Satz dazu, sonst
`ein_fall` mit den Zwischenwerten des Falls – und am Ende die
Zeile seines Ausgangs ([[opencivil.nachweis.lastfallnachweis#schluss|schluss]]).


## Konstanten

- `ZEILEN = {'N': ('N_Ed', 'kN', 1, lambda f: f.N / 1000.0), 'N_G': ('N_G,Ed/N_Ed…` – Je Groesse eines Falls ihre Zeile in der Einwirkung: Name, Einheit, Stellen und ihr Wert in dieser Einheit. Ein Lastfall hat N, M, V und T, ein Stabfall dazu ψ, die Laengen und den staendigen Anteil.
- `UM_Z = frozenset({'M_z', 'psi_z', 'V_y'})` – Was einachsig nicht zaehlt: die Biegung um z, ihr ψ und die Querkraft, die zu ihr gehoert.
- `PSI = {'psi_y': 'M_y', 'psi_z': 'M_z'}` – ψ beschreibt den Verlauf eines Moments: es steht nur neben einem, das wirkt.
- `ERFUELLUNGSGRAD = '\\alpha_{eff} = \\frac{M_{Rd}}{M_{Ed}} \\qquad M = \\sqrt{M_y^2 + M_…` – Der Erfuellungsgrad, wo die Normalkraft bleibt und die Momente in ihrer Richtung wachsen.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.wert]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.biegung]]

## Gebraucht von

- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_holz]]
- [[opencivil.nachweis.qa_holz_stabilitaet]]
- [[opencivil.nachweis.qa_stahl]]
- [[opencivil.nachweis.qa_stahl_stabilitaet]]
- [[opencivil.nachweis.qa_verbund]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.schiefe_biegung]]

## Formeln aus diesem Modul

- [[Erfüllungsgrad bei fester Normalkraft und fester Richtung]] · `ansatz_erfuellungsgrad`
- [[Widerstand in der Richtung der Einwirkung]] · `richtungswiderstand`
