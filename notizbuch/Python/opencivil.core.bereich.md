---
erzeugt: 77cae89a67a3
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/bereich.py
> wo eine Zahl liegen muss.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/bereich.py)

## VERANTWORTUNG

Ein [[opencivil.core.bereich#Bereich|Bereich]] sagt von einer Zahl, die jemand eingibt, wie sie heisst,
in welcher Einheit sie gemeint ist und wo sie liegen muss – und mit welchem
Satz er sie abweist ([[opencivil.core.bereich#Bereich.grund|Bereich.grund]]). Derselbe Bereich beschreibt das
Feld eines Eintrags ([[opencivil.projekt.felder#bereich|opencivil.projekt.felder.bereich]]), den Kennwert
eines Baustoffs, das Mass einer Vorlage
([[opencivil.querschnitt.vorlagen#Mass|opencivil.querschnitt.vorlagen.Mass]]) und den Kennwert eines
Stabquerschnitts von Hand ([[opencivil.stabwerk.stabquerschnitt#Kennwert|opencivil.stabwerk.stabquerschnitt.Kennwert]]).
Die Oberflaeche bekommt von jedem dieselbe Angabe ([[opencivil.core.bereich#Bereich.angabe|Bereich.angabe]])
und weist eine Zahl schon am Feld mit dem Satz ab, der sonst beim Rechnen
kaeme.

Bis 2026-11-20 stand er bei den Feldern des Projekts, und die Vorlagen
prueften ihre Masse selbst: mit eigenen Saetzen, und die Oberflaeche mit
eigenen Mindestwerten – 1 in der Querschnittsanalyse, 0 im Balkensystem.

## Inhalt

### Bereich

```python
@dataclasses.dataclass(frozen=True)
class Bereich
```

Wo eine Zahl liegen muss – jede Grenze darf fehlen, `ueber` und
`unter` schliessen die Grenze aus, `ab` und `bis` ein.

- `heisst: str` – Wie die Zahl in der Meldung heisst – wie an der Maske: «Dicke h».
- `einheit: Optional[Einheit] = None`
- `ueber: Optional[float] = None`
- `ab: Optional[float] = None`
- `bis: Optional[float] = None`
- `unter: Optional[float] = None`
- `bis_feld: Optional[str] = None` – Ein Feld desselben Eintrags, dessen Zahl diese nicht uebersteigen darf: α_min nicht ueber α_max. Die Regel steht so einmal, beim kleineren Feld ([[opencivil.core.bereich#Bereich.grund_gegen|grund_gegen]]). Gefragt wird sie vor dem Rechnen und an beiden Feldern, bevor sie eine Zahl nehmen (`eintrag_pruefen` im Dienst).
- `bis_faktor: float = 1.0` – Das Wievielfache der Zahl von [[opencivil.core.bereich#Bereich|bis_feld]] diese hoechstens ist: der Durchmesser eines Kopfbolzenduebels ein Viertel seiner Laenge. Sonst eins.
- `bis_offen: bool = False` – Ob die Grenze von [[opencivil.core.bereich#Bereich|bis_feld]] ausgeschlossen ist: die Breite einer Rippe unten muss kleiner sein als ihr Abstand, gleich stiessen die Rippen aneinander ([[opencivil.projekt.felder#bereich|bereich]], `unter_feld`).
- `quer_zu: Optional[Tuple[str, float]] = None` – Ein Feld desselben Eintrags mit einem Winkel in Grad, und um wie viel Grad dieser hier mindestens von ihm abweicht – als Linie: 180° weiter ist dieselbe. Die zwei Richtungen einer Deckenplatte etwa liegen mindestens 5° auseinander, sonst trügen sie kaum anders als eine. Wie bei [[opencivil.core.bereich#Bereich|bis_feld]] steht die Regel einmal, an einem der beiden Felder ([[opencivil.core.bereich#Bereich.grund_quer|grund_quer]]).

#### Bereich.grund

```python
def grund(self, wert: float, text: Optional[str]=None) -> str
```

Was an `wert` nicht geht, als Satz mit Punkt – leer, wenn er im
Bereich liegt. `text`: wie die Zahl dasteht, wo sie nicht als
Kommazahl eingegeben ist – «-1/3» ([[opencivil.projekt.felder#bruchfeld|bruchfeld]]).

#### Bereich.grund_ganz

```python
def grund_ganz(self, wert: float) -> str
```

Der Satz, wenn ein Feld fuer ganze Zahlen eine Kommazahl bekommt:
«α_min muss eine ganze Zahl sein, angegeben ist 37.5°». Fuer die
Vorlage eines Querschnitts und fuer den Leser eines Eintrags, den
auch das Zahlenfeld fragt – dort stand bis 2026-12-11 die Kennung,
«'alpha_min' muss …».

#### Bereich.verlangt

```python
@property
def verlangt(self) -> str
```

Was die Grenzen verlangen: «muss grösser als null sein».

#### Bereich.grund_gegen

```python
def grund_gegen(self, wert: Optional[float], anderer: Bereich, grenze: Optional[float]) -> str
```

Was [[opencivil.core.bereich#Bereich|bis_feld]] verletzt – die Zahl ueber der des anderen
Feldes, `anderer` –, als Satz mit Punkt; leer, wenn nichts: «α_min
darf nicht grösser sein als α_max», mit einem Faktor «… als 0.25 ·
Länge h_D». Bis 2026-12-11 gab es den Satz auch vom anderen Feld
aus, fuer die Maske, die selbst pruefte.

#### Bereich.grund_quer

```python
def grund_quer(self, wert: Optional[float], anderer: Bereich, winkel: Optional[float]) -> str
```

Was [[opencivil.core.bereich#Bereich|quer_zu]] verletzt – `wert` als Linie zu nahe an
`winkel`, dem Winkel des anderen Feldes `anderer` –, als Satz
mit Punkt; leer, wenn nichts: «Richtung 2 muss um mindestens 5° von
Richtung 1 abweichen».

#### Bereich.zahl

```python
def zahl(self, wert: float) -> str
```

Eine Zahl mit der Einheit: «300 mm», «30°», «0.9».

#### Bereich.angabe

```python
def angabe(self) -> Dict[str, Any]
```

Was die Oberflaeche von ihm wissen muss – die Einheit, ob sie an der
Zahl klebt («30°»), und, hat er Grenzen, sie und seinen Namen: bis zu
ihnen gehen die Pfeile eines Feldes. Eine Zahl darueber hinaus weist
der Kern ab (`eintrag_pruefen` im Dienst); bis 2026-12-11 tat es
die Oberflaeche selbst, mit einem Satz von hier.


## Konstanten

- `_GRENZEN = (('ueber', lambda g: T('grösser als {grenze}', grenze=g)), ('ab', lam…` – Was eine Grenze verlangt, je Art, mit ihrer Zahl.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.material.basis]]
- [[opencivil.projekt.felder]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.stabwerk.stabquerschnitt]]
