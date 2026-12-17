---
erzeugt: faddba25027e
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/kennwerte.py
> mit welchen Werten ihres Mauerwerks eine Wand rechnet.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/kennwerte.py)

## VERANTWORTUNG

Die eine Regel, wie die Wahl der Wand die Bemessungswerte ihres Mauerwerks
ändert ([[opencivil.mauerwerk.kennwerte#wandwerte|wandwerte]]): im Verband gelten alle Werte der Tabelle 7 und
der Gl. (3) mal 0.85 (SIA 266:2015, 4.2.1.1) – f_xd, f_yd, E_xd und G_d;
μ_d nicht, es steht nicht dort (4.2.1.3). Sind die Stossfugen vollfugig
vermauert, gilt f_yd dieser Zeile der Tabelle 7. Für den Gebrauch rechnet
die Wand mit den kennzeichnenden Moduln E_xk und G_k und dem Endkriechwert
φ (4.2.2.1); im Verband auch die Moduln mal 0.85, wie E_xd und G_d – nach
Vorgabe, nicht nachgeschlagen: 4.2.1.1 nennt nur die Bemessungswerte. Dazu,
was deklariertes Mauerwerk mindestens haben muss ([[opencivil.mauerwerk.kennwerte#unter_mindestwerten|unter_mindestwerten]], 3.1.3.1) –
gemessen an den Werten, mit denen die Wand rechnet, also auch an
abweichenden oder überschriebenen eines Standardmauerwerks.


## EINHEITEN

Wie im Material: Festigkeiten und Moduln in N/mm², μ_d ohne Einheit.

## Inhalt

### tabellenwerte

```python
def tabellenwerte(gebrauch: bool) -> Tuple[Tuple[str, str, int], ...]
```

Die Zeilen der Tabelle: die Bemessungswerte, mit `gebrauch` auch die des Gebrauchs.

### wertetitel

```python
def wertetitel(gebrauch: bool) -> str
```

Wie die Tabelle heisst – mit `gebrauch` nennt sie die Werte des Gebrauchs.

### Wandwerte

```python
@dataclass(frozen=True)
class Wandwerte
```

Die Werte, mit denen eine Wand rechnet: die Bemessungswerte und die des
Gebrauchs – in N/mm², `mu_d` und `phi` ohne Einheit.

- `faktor: float` – 0.85 im Verband, sonst 1.
- `f_xd: float`
- `f_yd: float` – Wie die Stossfugen vermauert sind: nicht vollfugig oder vollfugig.
- `E_xd: float`
- `G_d: float`
- `mu_d: float`
- `E_xk: float` – Für den Gebrauch, wie G_k.
- `G_k: float`
- `phi: float` – Der Endkriechwert, ohne Einheit.

### quelle

```python
def quelle(kurz: str, vollfugig: bool) -> str
```

Aus welchem Wert des Mauerwerks der Wert `kurz` kommt: vollfugig f_yd aus f_yd_v.

### wandwerte

```python
def wandwerte(werte: Mapping[str, float], verband: bool, vollfugig: bool) -> Wandwerte
```

Siehe Dateikopf – `werte` je Kurzname des Materials seine Zahl.

### unter_mindestwerten

```python
def unter_mindestwerten(werte: Mapping[str, float], name: str) -> List[Meldung]
```

Je kennzeichnender Wert unter dem Mindestwert deklarierten Mauerwerks
eine rote Meldung – `name` ist der des Mauerwerks.


## Konstanten

- `REFERENZ_VERBAND = 'SIA 266:2015, 4.2.1.1'` – Wo die Regel des Verbands steht.
- `GELESEN = ('f_xd', 'f_yd', 'f_yd_v', 'E_xd', 'G_d', 'mu_d', 'G_k', 'phi', *(k f…` – Was die Wand von ihrem Mauerwerk liest: die Bemessungswerte, die Werte des Gebrauchs und die kennzeichnenden Werte, die deklariertes Mauerwerk mindestens haben muss – E_xk ist beides.
- `BEMESSUNGSWERTE = (('f_xd', 'f_{xd}', 2), ('f_yd', 'f_{yd}', 2), ('E_xd', 'E_{xd}', 0),…` – Die Zeilen der Tabelle ihrer Werte, je mit Zeichen und Stellen – über den Nachweisen ([[opencivil.mauerwerk.uebersicht|.uebersicht]]) wie in der Herleitung: die Bemessungswerte und, wo die Wand im Gebrauch rechnet, die Werte dazu ([[opencivil.mauerwerk.kennwerte#tabellenwerte|tabellenwerte]]).
- `GEBRAUCHSWERTE = (('E_xk', 'E_{xk}', 0), ('G_k', 'G_k', 0), ('phi', '\\varphi', 1))`
- `OHNE_FAKTOR = ('mu_d', 'phi')` – Was der Faktor des Verbands nicht trifft.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.material.mauerwerk]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.mauerwerk.werk]]
