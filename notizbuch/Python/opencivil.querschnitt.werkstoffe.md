---
erzeugt: 4231b51bf981
art: modul
tags: [modul]
---
> [!abstract] opencivil/querschnitt/werkstoffe.py
> die Baustoffe eines Querschnitts als Werkstoffe der Interaktion.
> Paket [[opencivil.querschnitt]] · [Quelltext](../../opencivil/querschnitt/werkstoffe.py)

## VERANTWORTUNG

Das Gesetz eines Baustoffs, die eine Stelle, die es baut: welcher Kennwert
in welche Rolle des Gesetzes geht ([[opencivil.querschnitt.werkstoffe#kennwerte|kennwerte]]) und das Gesetz daraus
([[opencivil.querschnitt.werkstoffe#stoffgesetz|stoffgesetz]]) – fuer den gezeichneten Querschnitt, die Lagen der Platte,
die Spannglieder und die Linien der Seite. Aus einem Baustoff und einer
Rechenwahl wird hier auch der Werkstoff, mit dem die Interaktion rechnet
([[opencivil.querschnitt.werkstoffe#werkstoff|werkstoff]]), und sein Gesetz schreibt sich mit seinen Werten in die
Herleitung ([[opencivil.querschnitt.werkstoffe#gesetzwerte|gesetzwerte]], [[opencivil.querschnitt.werkstoffe#gesetz_protokollieren|gesetz_protokollieren]]) – fuer den
gezeichneten Querschnitt ([[opencivil.querschnitt.analyse]]), seine
Spannungen und den Pfahl. Welche Kennwerte die Nachweise dafuer lesen, sagt
[[opencivil.querschnitt.werkstoffe#Konstanten|KENNWERTE]]. Bis 2026-12-10 stand das in
[[opencivil.querschnitt.analyse]]; bis 2026-12-11 bauten die Linien der
Seite, die Lagen der Platte und die Spannglieder ihre Gesetze selbst.


## BAUSTAHL IN EINER DICKE

Ein Baustahl rechnet mit der Spalte von SIA 263:2013, Tabelle 1, die zur
Dicke seines Teils passt ([[opencivil.querschnitt.werkstoffe#Gruppe|Gruppe]]; welche Dicke ein gezeichnetes Teil
hat, sagt [[opencivil.querschnitt.analyse#Flaechenteil.dicke|dicke]]): ueber
40 mm mit `f_y^{t>40}`, als Bemessungswert durch `γ_M1` geteilt (4.1.1,
(1); 4.1.3) – wie im Stahlbau ([[opencivil.stahlbau.querschnitt]]). Bis
2026-12-10 rechnete der gezeichnete Querschnitt jedes Blech mit `f_y`, der
Stahlbau desselben Querschnitts mit `f_y^{t>40}`. Die Grenzdehnung bleibt
die des Materials, aus `f_y` (nach Vorgabe, nicht nachgeschlagen).

## Inhalt

### kennwerte

```python
def kennwerte(stoff: Baustoff, wahl: Rechenwahl) -> Dict[str, str]
```

Je Rolle des Gesetzes eines Baustoffs
([[opencivil.querschnitt.werkstoffgesetz#Konstanten|Werte]]) der Kurzname seines
Kennwerts – die eine Stelle dafuer. Modul und Festigkeit sagen die Rollen
seiner Art ([[opencivil.material.arten#Rollen|Rollen]]), die Festigkeit im
Wertesatz des Baustoffs; der Beton haengt am Modul der Wahl
([[opencivil.querschnitt.gesetzwahl#Rechenwahl|modul]]), ohne
Kriechen. Das Holz kennt keinen Wertesatz: SIA 265:2012 nennt nur
Bemessungswerte, in Faserrichtung (Tabellen 6 und 7); dazu die
Grenzstauchung des elastisch-plastischen
([[opencivil.querschnitt.werkstoffgesetz#HolzPlastisch|HolzPlastisch]]). Bis
2026-12-11 stand das je Art am Wertesatz und in der Rechenwahl.

### kennzahlen

```python
def kennzahlen(stoff: Baustoff, wahl: Rechenwahl, wert: Callable[[str], Angabe]) -> Dict[str, Angabe]
```

Je Rolle des Gesetzes, was `wert` zur Wert-ID ihres Kennwerts
([[opencivil.querschnitt.werkstoffe#kennwerte|kennwerte]]) liefert: die Zahl in SI fuer [[opencivil.querschnitt.werkstoffe#stoffgesetz|stoffgesetz]], einen
Wert fuer die Herleitung.

### stoffgesetz

```python
def stoffgesetz(stoff: Baustoff, werte: Mapping[str, float], wahl: Rechenwahl, *, ungerissen: bool=False) -> Gesetz
```

Das Gesetz eines Baustoffs aus den Zahlen seiner Rollen
([[opencivil.querschnitt.werkstoffe#kennzahlen|kennzahlen]]), in SI. Der Beton nach seiner Rechenart, `ungerissen`
linear ([[opencivil.querschnitt.gesetzwahl#betongesetz|betongesetz]]); das Holz,
wie die Wahl es sagt ([[opencivil.querschnitt.gesetzwahl#holzgesetz|holzgesetz]]);
der Betonstahl bilinear, auf Zug und Druck getrennt begrenzt; Baustahl und
Profilblechstahl elastisch-plastisch, in Zug und Druck gleich; der
Spannstahl nach Figur 17 – ein Spannglied haengt seine Vordehnung daran.

### Gruppe

```python
@dataclass(frozen=True)
class Gruppe
```

Ein Baustoff, wie er rechnet: ein Baustahl in einer Dicke, jeder andere,
wie er ist – je Gruppe ein Werkstoff im gezeichneten Querschnitt und eine
Fliessgrenze im Stahlbau. Bis 2026-12-10 kannte nur der Stahlbau sie.

- `stoff: Baustoff`
- `dick: bool = False` – Ob die rechte Spalte von SIA 263:2013, Tabelle 1 gilt – nur beim Baustahl.

#### Gruppe.name

```python
@property
def name(self) -> str
```

«S355» – dick «S355, t > 40 mm».

#### Gruppe.kennung

```python
@property
def kennung(self) -> str
```

Fuer die Kennungen der Herleitung: die des Baustoffs, dick mit `_dick`.

#### Gruppe.kennwert

```python
def kennwert(self, kurz: str) -> str
```

Der Kennwert in dieser Dicke: `f_y` oder `f_y_dick`.

#### Gruppe.zeichen

```python
def zeichen(self, symbol: str) -> str
```

Ein Zeichen in dieser Dicke – dick mit `t>40` oben, wie die rechte Spalte.

### _streckgrenze_dick

```python
def _streckgrenze_dick(stoff: Baustoff, wahl: Rechenwahl) -> Tuple[str, Optional[str]]
```

Woraus die Streckgrenze eines Baustahls ueber 40 mm entsteht: `f_y_dick`,
mit Bemessungswerten geteilt durch `gamma_M1` (SIA 263:2013, 4.1.1,
(1)) – die eine Stelle fuer Werkstoff und Herleitung.

### werkstoff

```python
def werkstoff(gruppe: Gruppe, wert: Callable[[str], float], wahl: Rechenwahl, *, ungerissen: bool=False) -> Werkstoff
```

Ein Baustoff als Werkstoff der Interaktion – die eine Stelle, die ihn
baut, fuer den gezeichneten Querschnitt und den Pfahl. `wert` liefert
zu einer Wert-ID die Zahl in SI.

Das Gesetz kommt von [[opencivil.querschnitt.werkstoffe#stoffgesetz|stoffgesetz]]: der Beton gedrueckt bis
`-eps_c2d` samt Punkt C, verdraengt von den Staeben; jeder Stahl bis
`±eps_ud`, der Baustahl in der Dicke seiner Gruppe; das Holz bis zu
seiner Grenzstauchung und Zugdehnung. Der Wertesatz bestimmt, wo die
Plateaus liegen; Moduln und Dehnungsgrenzen bleiben
([[opencivil.querschnitt.gesetzwahl#Werkstoffsatz|Werkstoffsatz]]). Jeder
Werkstoff ausser dem Betonstahl traegt das Wort seiner Art, fuer die
Namen seiner Grenzen – ein Stab bleibt «Stahl».

Bis 2026-10-16 baute die Spannung-Dehnung-Analyse ihre Werkstoffe
selbst, und der Bruchzustand nahm den Beiwert der Parabel aus `E_cd`.

### gesetzwerte

```python
def gesetzwerte(p: Protokoll, wert: Callable[[str], Wert], gruppe: Gruppe, wahl: Rechenwahl, basis: str) -> Dict[str, Wert]
```

Je Rolle des Gesetzes einer Gruppe ihr Wert ([[opencivil.querschnitt.werkstoffe#kennzahlen|kennzahlen]]) –
`wert` liefert ihn zu einer Wert-ID. Beim Baustahl ueber 40 mm die
Streckgrenze der rechten Spalte, als Bemessungswert vorher in `p`
hergeleitet, unter `basis`.

### gesetz_protokollieren

```python
def gesetz_protokollieren(p: Protokoll, e: Eingaben, gruppe: Gruppe, gesetz: Gesetz, wahl: Rechenwahl, basis: str) -> None
```

Das Gesetz einer Gruppe in die Herleitung, mit den Kennwerten, aus denen
es gebaut ist ([[opencivil.querschnitt.werkstoffe#werkstoff|werkstoff]], [[opencivil.querschnitt.werkstoffe#gesetzwerte|gesetzwerte]]) – gelesen aus
`e`.


## Konstanten

- `KENNWERTE = {Baustoffart.BETON: ('f_ck', 'f_cd', 'eps_c1d', 'eps_c2d', 'f_ctm', '…` – Die Kennwerte, die die Nachweise eines Werkstoffs lesen – je Art alle, die eine der Wahlen braucht. Das Rechenwerk rechnet sie ohnehin. Aus `E_cm` entsteht der Beiwert der Parabel, wie bei der Platte, beim Knicken aus `E_cd`; der Gebrauchszustand rechnet mit `E_cm/(1+phi)`. Der Baustahl liest dazu, was ein Teil ueber 40 mm braucht ([[opencivil.querschnitt.werkstoffe#Gruppe|Gruppe]]).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.material.arten]]
- [[opencivil.material.basis]]
- [[opencivil.material.baustahl]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.interaktion]]
- [[opencivil.querschnitt.werkstoffgesetz]]

## Gebraucht von

- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.pfahl.innen]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.quer]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.stahlbau.querschnitt]]
- [[opencivil.verbund.querschnitt]]
- [[opencivil.web.werkstoffkurven]]
