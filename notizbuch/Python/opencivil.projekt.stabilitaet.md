---
erzeugt: 18e5efda7aa1
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/stabilitaet.py
> ein Fall von Knicken und Kippen, wie die Oberflaeche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/stabilitaet.py)

## VERANTWORTUNG

Der [[opencivil.projekt.stabilitaet#QAStabilitaetEintrag|QAStabilitaetEintrag]] einer Querschnittsanalyse aus Stahl, Holz
oder im Verbund
([[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag|QuerschnittsanalyseEintrag]]):
ein Stab mit dem gezeichneten Querschnitt, seine Druckkraft, die groessten
Momente 1. Ordnung in ihm, je Achse das Verhaeltnis ψ seiner Endmomente und
die Knick- und Kipplaengen. Gerechnet wird beim Stahl in
[[opencivil.stahlbau.stabilitaet]], die Herleitung schreibt
[[opencivil.nachweis.qa_stahl_stabilitaet]]; beim Holz beides
[[opencivil.nachweis.qa_holz_stabilitaet]]; im Verbund rechnet
[[opencivil.verbund.stuetze]], die Herleitung schreibt
[[opencivil.nachweis.qa_verbund_stuetze]]. Der Verbund braucht dazu den
staendigen Anteil der Normalkraft und die Laenge der Stuetze; die
Kipplaenge braucht er nicht.

EINE LAENGE NULL heisst gehalten: um diese Achse knickt der Stab nicht, oder
er kippt nicht. So bleibt jede Laenge eine Zahl, und kein Schalter steht
neben ihr.

ψ gilt beim Stahl fuer `ω` (5.1.9.1) und fuer `η` beim Kippen
(Anhang B.6) – dieselben Endmomente. Mit Querlast oder bei einem
verschieblichen Stab gilt `ω = 1` (5.1.10.3): dann ist ψ eins. Das Holz
rechnet ohne ψ, dafuer mit «stossartig» (SIA 265:2012, 2.2.6).


## DIE SPALTEN DER MASKE

Welche Zahlen ein Fall zeigt, mit Zeichen, Schritt und Titel, sagt
[[opencivil.projekt.stabilitaet#Konstanten|SPALTEN]] – je Bauweise und danach, ob die Analyse einachsig ist
([[opencivil.core.vorgaben]]). Bis 2026-12-03 standen sie in
`qa_stabilitaet.js`.

## Inhalt

### _psi

```python
def _psi(achse: str) -> Any
```

Das Verhaeltnis der Endmomente um `achse`: -1 bis 1, Vorgabe 1 – das
konstante Moment und der unguenstigste Wert: mit ihm ist ω (49) am
groessten, η (94) am kleinsten und im Verbund k (24) am groessten. So
liegt ein Fall, an dessen ψ niemand denkt, auf der sicheren Seite
(Benutzer, 2026-11-27).

### _laenge

```python
def _laenge(heisst: str) -> Any
```

Eine Laenge in m, Vorgabe 3 m – als Knick- oder Kipplaenge heisst null gehalten.

### QAStabilitaetEintrag

```python
@dataclass
class QAStabilitaetEintrag(Beschreibung)
```

Ein Fall von Knicken und Kippen – siehe Dateikopf. kN, kNm und m.

- `IM_ORT = 'Stabilitätsnachweis'`
- `name: str`
- `N_Ed: float = bereich(0.0, heisst='Normalkraft N_Ed (Druck negativ)', einheit=KN, b…` – Druck negativ – Zug traegt der Querschnitt, das prueft die Tragsicherheit.
- `M_y_Ed: float = bereich(0.0, heisst='Moment M_y,Ed', einheit=KNM)` – Das groesste Moment 1. Ordnung um y im Stab; positiv zieht es unten.
- `M_z_Ed: float = bereich(0.0, heisst='Moment M_z,Ed', einheit=KNM)` – Das groesste um z; positiv zieht es links.
- `psi_y: float = _psi('y')`
- `psi_z: float = _psi('z')`
- `L_K_y: float = _laenge('Knicklänge L_K,y')` – Fuer das Knicken um y.
- `L_K_z: float = _laenge('Knicklänge L_K,z')`
- `L_D: float = _laenge('Kipplänge L_D')` – Der Abstand der Punkte, an denen der Druckgurt seitlich gehalten ist – beim Holz `a` in (41), der Abstand der seitlichen Halterungen.
- `stossartig: bool = False` – Nur beim Holz: η_t = 1.4 bei stossartiger Einwirkung (SIA 265:2012, 2.2.6).
- `staendig: float = bereich(100.0, heisst='Ständiger Anteil N_G,Ed/N_Ed', einheit=PROZENT…` – Nur im Verbund: welcher Teil der Normalkraft staendig wirkt und kriecht (SIA 264, (19)).
- `L: float = _laenge('Stützenlänge L')` – Nur im Verbund: die Laenge der Stuetze zwischen ihren Enden – fuer `k` (24) und die Ersatzimperfektion der Tabelle 7.
- `aktiv: bool = True` – Ob der Fall gerechnet wird. Ausgeschaltet bleibt er stehen.

#### QAStabilitaetEintrag.stabfall

```python
def stabfall(self) -> Stabfall
```

Der Fall in SI, aus der Einheit seiner Felder.

### _spalte

```python
def _spalte(kurz: str, zeichen: str, beschreibung: str, schritt: float, hinweis: str='', *, referenz: str='', leer: Optional[float]=None) -> Feld
```

Eine Spalte, in der Einheit ihres Feldes – der, in der die Maske die Zahl zeigt.

### _spalten

```python
def _spalten(bauweise: Bauweise, einachsig: bool) -> Tuple[Feld, ...]
```

Die Spalten eines Falls, auf einer Zeile von N bis ψ: einachsig ohne M_z
und ψ_z, beim Holz ohne ψ, im Verbund mit dem ständigen Anteil und der
Länge der Stütze statt der Kipplänge. Eine Last, die man leert, ist keine
Last; eine Länge, ein Anteil oder ein ψ behält seine Zahl, denn null
heisst dort etwas: gehalten, nichts ständig, ein dreieckiges Moment.


## Konstanten

- `STABILE = (Bauweise.STAHL, Bauweise.HOLZ, Bauweise.VERBUND)` – Die Bauweisen, deren Stab knickt und kippt – je mit eigener Kachel.
- `GEHALTEN = 'null: gehalten'` – Was hinter einer Knick- oder Kipplänge steht.
- `PSI_HINWEIS = 'konstantes Moment, Querlast oder verschieblich: 1. Die Vorgabe 1 ist…` – Was hinter ψ steht ([[opencivil.projekt.stabilitaet#_psi|_psi]]).
- `SPALTEN = (Gruppe('Fall', _spalten, nach=('bauweise', 'einachsig'), stellungen=…` – Die Spalten eines Falls je Bauweise und danach, ob die Analyse einachsig ist – die Maske gibt beides aus der Analyse (`qa_stabilitaet.js`).

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.vorgaben]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.querschnitt.bauweise]]
- [[opencivil.stahlbau.stabilitaet]]

## Gebraucht von

- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.web.api]]
