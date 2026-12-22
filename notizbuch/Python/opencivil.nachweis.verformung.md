---
erzeugt: 653ea7a93314
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/verformung.py
> die Durchbiegung der Platte.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/verformung.py)

## VERANTWORTUNG

Haelt je Verformungsfall die wirksame Durchbiegung gegen ihren Grenzwert:

```
omega_I  = 1 + phi
omega_II = (1 - 20 rho') / (10 rho^0.7) · (0.75 + 0.1 phi) · (h/d)^3
omega_w  = max(omega_I; omega_II)
w_eff   = omega_w · w
w_max   = L / 350
alpha   = w_max / w_eff
```

`w` gibt der Benutzer an, ermittelt mit der Steifigkeit E_cm. Der
Vergroesserungsfaktor omega_w – in der Norm w/w_c – fuehrt sie auf die
Durchbiegung unter Dauerlast.


## UNGERISSEN UND GERISSEN, DAS GROESSERE

Ungerissen vergroessert nur das Kriechen (SIA 262:2025, 4.4.3.2.4, (103)),
weitgehend gerissen gilt (104) in 4.4.3.2.5; die wahre Durchbiegung liegt
dazwischen (4.4.3.2.6). Gehalten wird darum das Groessere. Stark bewehrt ist
das (103): bei phi = 2, h/d = 1.2 und ohne Gegenbewehrung ab rho = 1.6 %.
Bis 2026-12-22 galt immer (104), dort zu guenstig.


## DIE NORMALKRAFT

Beide Gleichungen kennen sie nicht. Druck verkleinert die Durchbiegung, Zug
vergroessert sie (4.4.3.2.5); um wie viel, sagt die Norm nicht. Druck liegt
damit sicher; hat eine Kombination Zug, steht es als Hinweis unter der Tabelle.


## EIN FAKTOR JE SEITE, NICHT JE FALL

`rho = A_s/(b·d)` gehoert zur gezogenen Seite, `rho' = A_s'/(b·d)` zur
Gegenseite – beide mit dem `d` der gezogenen Seite (SIA 262:2025,
4.4.3.2.5). Bis 2026-11-14 bezog sich `rho'` auf die statische Hoehe der
Gegenseite; im Beispiel aenderte das omega_w um ein Promille. Der Faktor
haengt nur an der Platte und an der gezogenen Seite:
[[opencivil.nachweis.verformung#Vergroesserungsfaktor|Vergroesserungsfaktor]] rechnet ihn je Seite mit x-Bewehrung, immer
– unten omega_w, oben omega_w' –, denn die Zusammenfassung zeigt beide als
Kennzahl (Benutzer, 2026-10-16). Der Nachweis liest ihn fuer jeden Fall
seiner Seite. Die x-Posten einer Seite zaehlen zusammen, in ihrem
Schwerpunkt. Fehlt die Gegenseite, ist `rho' = 0`; fehlt die gezogene,
gibt es keinen Faktor, und der Fall laesst sich nicht nachweisen. Ab
`rho' = 5 %` waere (104) nicht mehr positiv und gilt nicht: dann gibt es
keinen Nachweis, auch nicht mit (103) allein.

Das phi gehoert der Verformung der Platte, Vorgabe 2; die Norm bestimmt es
nach 3.1.2.6.


## DIE NORM

`w` mit E_cm heisst mit `gamma_cE = 1.0` (4.2.1.16). Den Grenzwert gibt
SIA 262 an SIA 260 weiter (4.4.3.1.1): L/350 steht in SIA 260:2013,
Anhang A, Tabelle 3, unter haeufiger Last fuer Funktionstuechtigkeit und
Komfort; welches Kriterium gilt, legt das Projekt fest (4.4.3.2.1). Die
Tabelle meint dort nur einen Teil der Durchbiegung – was nach dem Einbau
der Einbauten dazukommt, oder was die veraenderlichen Lasten bewirken.
Gehalten wird die ganze samt Kriechen; das liegt sicher.


## EINHEITEN

Alles in SI-Basis; `w` in mm und `L` in m kommen als Groessen.

## Inhalt

### Verformungsfall

```python
@dataclass(frozen=True)
class Verformungsfall
```

Eine Durchbiegung, mit E_cm ermittelt, zu ihrer Spannweite.

- `name: str`
- `w: Groesse` – Die Durchbiegung mit der Steifigkeit E_cm – ein Betrag.
- `laenge: Groesse` – Die Spannweite L.
- `zugseite: Zugseite = Zugseite.UNTEN` – Welche Seite der Fall zieht – danach richten sich rho und rho'.

#### Verformungsfall.kennung

```python
@property
def kennung(self) -> str
```

### Fallergebnis

```python
@dataclass
class Fallergebnis(Fallausgang)
```

Was ein Fall ergibt – fuer Urteil und Herleitung: w_eff gegen w_max.

- `fall: Verformungsfall`

### Vergroesserungsfaktor

```python
class Vergroesserungsfaktor(Prozedur)
```

Der Vergroesserungsfaktor der Durchbiegung in x, je gezogene Seite mit
x-Bewehrung: unten omega_w, oben omega_w'. Er gehoert der Platte und
rechnet immer – als Kennzahl und fuer den Verformungsnachweis.

- `THEMA = T('Verformung')`

#### Vergroesserungsfaktor.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Dict[str, Groesse]
```

#### Vergroesserungsfaktor._bewehrungsgehalte

```python
def _bewehrungsgehalte(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte) -> Dict[Zugseite, Tuple[Wert, Wert, Wert]]
```

Je Seite mit x-Bewehrung ihr Querschnitt, ihr Bewehrungsgehalt und
ihre statische Hoehe – die gezogene Seite braucht Gehalt und Hoehe,
die Gegenseite ihren Querschnitt fuer rho'. Querschnitt, Schwerpunkt
und Hoehe der Lage schreibt
[[opencivil.querschnitt.lagenaufbau#protokoll_lage|protokoll_lage]], wie in den
Nachweisen der Lagen: dieselbe Hoehe heisst ueberall gleich, etwa
d_{2,x}. Bis 2026-10-18 hiess sie hier d_u.

### Verformung

```python
class Verformung(Teilnachweis)
```

Die Durchbiegung je Verformungsfall, in x – mit dem
Vergroesserungsfaktor der Seite, die der Fall zieht
([[opencivil.nachweis.verformung#Vergroesserungsfaktor|Vergroesserungsfaktor]]).

- `THEMA = T('Verformung')`
- `ART = 'w'`

#### Verformung.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Verformung.urteil_des_teils

```python
def urteil_des_teils(self, fall: Verformungsfall, erg: Fallergebnis) -> NachweisUrteil
```

Wie jedes, dazu unter der Tabelle, dass der Zug fehlt.


## Konstanten

- `KRIECHZAHL = 2.0` – Vorgabe der Kriechzahl phi im Vergroesserungsfaktor – Klima und Belastungsalter, eine Annahme ueber das Bauwerk.
- `GRENZE = 350.0` – `w_max = L / GRENZE` – SIA 260:2013, Anhang A, Tabelle 3 (siehe Dateikopf). Daneben stehen dort L/500 (selten, sproede Einbauten) und L/300 (quasi-staendig, Aussehen).
- `REFERENZ_UNGERISSEN = 'SIA 262:2025, 4.4.3.2.4, (103)'` – Woher Faktor und Grenzwert kommen.
- `REFERENZ_GERISSEN = 'SIA 262:2025, 4.4.3.2.5, (104)'`
- `REFERENZ_FAKTOR = 'SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104)'`
- `REFERENZ_GRENZE = 'SIA 260:2013, Anhang A, Tabelle 3'`
- `_GEHALT = {Zugseite.UNTEN: T('Bewehrungsgehalt unten'), Zugseite.OBEN: T('Beweh…` – Der Titel des Bewehrungsgehalts je Seite, ein ganzer Satz: «{seite}» setzte ein deutsches «unten» in jede Sprache.
- `SYMBOL = {Zugseite.UNTEN: '\\omega_w', Zugseite.OBEN: "\\omega_w'"}` – Wie der Faktor einer Seite heisst: omega_w fuer Zug unten, omega_w' fuer Zug oben (Benutzer, 2026-10-16). Ziehen kann ein Fall die Seiten der Platte, [[opencivil.querschnitt.zugseite#Konstanten|UM_Y]]: unten im Feld, oben am Kragarm oder ueber der Stuetze.
- `SYMBOL_GERISSEN = {Zugseite.UNTEN: '\\omega_{II}', Zugseite.OBEN: "\\omega_{II}'"}` – Der Faktor der gerissenen Platte allein, je Seite.
- `ZUG_FEHLT = T('Die Platte steht unter Zug. Er vergrössert die Durchbiegung, und d…` – Was der Faktor nicht kennt – steht, wo eine Kombination die Platte zieht.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.zugseite]]

## Gebraucht von

- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.eintraege]]

## Formeln aus diesem Modul

- [[Bewehrungsgehalt]] · `Vergroesserungsfaktor._bewehrungsgehalte`
- [[Bewehrungsgehalt der Gegenseite]] · `Vergroesserungsfaktor.rechne`
- [[Grenzwert der Durchbiegung]] · `Verformung._einen_fall`
- [[Vergrösserungsfaktor der Durchbiegung]] · `Vergroesserungsfaktor.rechne`
- [[Vergrösserungsfaktor der gerissenen Platte]] · `Vergroesserungsfaktor.rechne`
- [[Vergrösserungsfaktor der ungerissenen Platte]] · `Vergroesserungsfaktor.rechne`
- [[Wirksame Durchbiegung]] · `Verformung._einen_fall`
