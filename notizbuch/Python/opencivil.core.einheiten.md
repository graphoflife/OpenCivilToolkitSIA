---
erzeugt: 595efe97b054
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/einheiten.py
> Dimensionen, Einheiten und Groessen.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/einheiten.py)

## VERANTWORTUNG

Stellt den physikalischen Zahlentyp des gesamten Toolkits bereit. Eine
`Groesse` traegt immer ihren Wert *und* ihre Dimension mit sich. Rechnen mit
inkompatiblen Groessen (z.B. `mm + MPa`) wirft sofort einen Fehler, statt
still eine falsche Zahl zu liefern.

Intern wird jede Groesse in SI-Basiseinheiten (m, kg, s, K) gespeichert. Die
Anzeige-Einheit ist reine Darstellung und beeinflusst das Resultat nie.


## EMPIRISCHE NORMFORMELN

Viele SIA-Formeln sind dimensionell inhomogen, z.B.

```
tau_cd = 0.3 * sqrt(f_ck) / gamma_c        (SIA 262:2025, 2.4.2.4)
```

Hier ist stillschweigend vorausgesetzt, dass `f_ck` in N/mm^2 eingesetzt wird
und das Resultat in N/mm^2 herauskommt. Solche Formeln duerfen nicht ueber die
normale Arithmetik laufen. Dafuer gibt es [[opencivil.core.einheiten#empirisch|empirisch]]: dort muss man
explizit deklarieren, in welcher Einheit jeder Eingabewert einzusetzen ist und
welche Einheit das Resultat traegt. Damit wird die implizite Einheiten-Konvention
der Norm sichtbar, pruefbar und im Bericht darstellbar.


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.core.einheiten import Groesse, MM, MPA, KN
h = Groesse(300, MM)
print(h.formatiert(0))            # '300'
print((h * h).in_einheit(MM**2))  # 90000.0
```

## Inhalt

### Dimension

```python
@dataclass(frozen=True)
class Dimension
```

Physikalische Dimension als Exponentenvektor ueber den SI-Basisgroessen.

Die Exponenten sind `Fraction`, damit auch Wurzeln darstellbar bleiben
(z.B. `sqrt(Kraft/Flaeche)`). Das ist noetig, damit empirische Formeln
nicht schon beim Zwischenschritt abstuerzen.

- `laenge: Fraction = Fraction(0)`
- `masse: Fraction = Fraction(0)`
- `zeit: Fraction = Fraction(0)`
- `temperatur: Fraction = Fraction(0)`

#### Dimension.ist_dimensionslos

```python
@property
def ist_dimensionslos(self) -> bool
```

### Einheit

```python
@dataclass(frozen=True)
class Einheit
```

Eine benannte Einheit: Dimension plus Umrechnungsfaktor auf SI-Basis.

`faktor` ist so definiert, dass gilt:

```
wert_in_SI = wert_in_dieser_Einheit * faktor
```

Einheiten lassen sich multiplizieren, dividieren und potenzieren, sodass
zusammengesetzte Einheiten wie `KN / M` direkt entstehen. Zusammengesetzte
Einheiten bekommen einen mechanisch erzeugten Namen; wo ein bestimmter Name
gewuenscht ist (z.B. `kNm/m`), wird die Einheit unten explizit definiert.

- `name: str` – Maschinenlesbarer Name, zugleich Schluessel im Katalog: `N/mm^2`.
- `dimension: Dimension`
- `faktor: float = 1.0`
- `latex: Optional[str] = None`
- `klebt: bool = False` – Ob das Zeichen unmittelbar an der Zahl haengt, ohne schmalen Abstand. Der Regelfall ist der Abstand: `30\,\mathrm{mm}`. Das Gradzeichen gehoert dagegen an die Zahl – `30°`, nicht `30 °`.
- `beschriftung: Optional[str] = None` – Lesbare Schreibweise fuer die Oberflaeche: `N/mm²`. Der `name` bleibt ASCII, weil er als Schluessel dient und in IDs vorkommt. Wo eine Zahl ohne LaTeX-Satz neben ihrer Einheit steht – in der Werteliste, an den Eingabefeldern –, gehoert die lesbare Form hin. Andernfalls stuende dort `N/mm^2`, waehrend die Herleitung daneben `N/mm²` setzt.

#### Einheit.als_latex

```python
def als_latex(self) -> str
```

LaTeX-Fragment der Einheit, mit vorangestelltem schmalem Abstand.

### _name_zu_latex

```python
def _name_zu_latex(name: str) -> str
```

Baut aus einem einfachen Einheitennamen ein aufrechtes LaTeX-Fragment.

### _name_zu_text

```python
def _name_zu_text(name: str) -> str
```

Macht aus dem ASCII-Namen die lesbare Schreibweise: `mm^2` -> `mm²`.

Nur die Potenzen, und nur solange jede Ziffer ein hochgestelltes Zeichen
hat. Fuer alles Weitere – `‰` etwa – gibt die Einheit ihre
`beschriftung` selbst an; mechanisch ableiten liesse sich das nicht.

### einheit

```python
def einheit(name: str) -> Einheit
```

Sucht eine benannte Einheit im Katalog.

### EinheitenFehler

```python
class EinheitenFehler(Exception)
```

Basisklasse fuer alle Einheiten- und Dimensionsfehler.

### DimensionsFehler

```python
class DimensionsFehler(EinheitenFehler)
```

Zwei Groessen mit unvertraeglichen Dimensionen wurden verknuepft.

### UnbekannteEinheitFehler

```python
class UnbekannteEinheitFehler(EinheitenFehler)
```

Eine Einheit wurde ueber einen unbekannten Namen angefordert.

### glatt

```python
def glatt(zahl: float, ziffern: int=12) -> float
```

Eine Zahl auf `ziffern` geltende Ziffern – ohne den Rest, den jedes
Rechnen in der letzten Stelle laesst.

Sinus und Potenz geben unter Windows, Linux und auf dem Mac dort nicht
immer dieselbe Ziffer. Wo eine Zahl genau auf einer Grenze liegt –
24.75 auf eine Stelle, zwei gleich knappe Nachweise –, entschiede sonst
der Rechner, was dasteht. Mit ihr runden und waehlen alle gleich.

### kleinstes

```python
def kleinstes(dinge: Iterable[_Ding], mass: Callable[[_Ding], float], **ohne: Any) -> _Ding
```

Von mehreren das mit dem kleinsten `mass`, bei gleichem das erste –
gleich heisst gleich bis auf den Rest des Rechnens ([[opencivil.core.einheiten#glatt|glatt]]). Wer
das Massgebende waehlt, waehlt hier oder bei [[opencivil.core.einheiten#groesstes|groesstes]], nie mit
`min` und `max`: darueber wacht `tests/test_massgebend.py`.
`default` wie dort: was gilt, wo es keines gibt.

### groesstes

```python
def groesstes(dinge: Iterable[_Ding], mass: Callable[[_Ding], float], **ohne: Any) -> _Ding
```

Das mit dem groessten `mass`, sonst wie [[opencivil.core.einheiten#kleinstes|kleinstes]].

### fest

```python
def fest(zahl: float, stellen: int) -> str
```

Eine Zahl mit fester Stellenzahl, fuer Tabellenspalten – ohne «-0.0».

Was auf null rundet, hat kein Vorzeichen; ein Minus vor einer Null sieht
nach etwas aus, das es nicht gibt. Die Regel gilt fuer jede Zahl, die
dasteht: auch [[opencivil.core.einheiten#Groesse.formatiert|Groesse.formatiert]] rundet hierueber.

### knapp

```python
def knapp(zahl: float, stellen: int) -> str
```

Wie [[opencivil.core.einheiten#fest|fest]], ohne nachlaufende Nullen: 18.70 als «18.7», 2.00 als
«2» – wie [[opencivil.core.einheiten#Groesse.formatiert|Groesse.formatiert]] und `zahlText` der Seite.

### Groesse

```python
class Groesse
```

Ein physikalischer Zahlenwert mit Dimension.

Der Wert wird intern immer in SI-Basiseinheiten gehalten ([[opencivil.core.einheiten#Groesse|si]]).
`anzeige` merkt sich lediglich, in welcher Einheit die Groesse dargestellt
werden soll – das Rechenergebnis haengt nie davon ab.

Beispiele:

```python
h = Groesse(300, MM)
b = Groesse(1.0, M)
flaeche = h * b                    # Dimension L^2
print(flaeche.in_einheit(MM2))     # 300000.0

h + Groesse(30, MPA)               # -> DimensionsFehler
```

#### Groesse.aus_si

```python
@classmethod
def aus_si(cls, si_wert: Zahl, anzeige: Einheit) -> 'Groesse'
```

Baut eine Groesse aus einem bereits in SI-Basis vorliegenden Wert.

#### Groesse.dimension

```python
@property
def dimension(self) -> Dimension
```

#### Groesse.in_einheit

```python
def in_einheit(self, ziel: Einheit) -> float
```

Gibt den Zahlenwert in der gewuenschten Einheit zurueck.

#### Groesse.zahl

```python
@property
def zahl(self) -> float
```

Zahlenwert in der aktuellen Anzeige-Einheit.

#### Groesse.als

```python
def als(self, ziel: Einheit) -> 'Groesse'
```

Gleiche physikalische Groesse, andere Anzeige-Einheit.

#### Groesse.wurzel

```python
def wurzel(self) -> 'Groesse'
```

Quadratwurzel. Halbiert die Dimensionsexponenten.

#### Groesse.nahe

```python
def nahe(self, andere: 'Groesse', rel: float=1e-09, abs_: float=0.0) -> bool
```

Toleranter Vergleich – fuer Tests und Iterationsabbrueche.

#### Groesse.formatiert

```python
def formatiert(self, stellen: int=2, einheit_: Optional[Einheit]=None) -> str
```

Formatiert den Zahlenwert (ohne Einheit) mit fester Nachkommastellenzahl.

Nachlaufende Nullen werden entfernt, damit `18.70` als `18.7`
erscheint – so wie es im Bericht gelesen werden soll. Eine Zahl, die
es nicht gibt (NaN), steht als «–»: ein Schubfluss ohne
Gleichgewichtslage ([[opencivil.nachweis.qa_schubfluss]]).

#### Groesse.als_latex

```python
def als_latex(self, stellen: int=2, einheit_: Optional[Einheit]=None) -> str
```

Formatierter Zahlenwert samt Einheit als LaTeX-Fragment – ohne Zahl ein Strich.

#### Groesse._pruefe_dimension

```python
def _pruefe_dimension(self, andere: Dimension, aktion: str) -> None
```

Strenge Dimensionspruefung – fuer Vergleiche und Umrechnungen.

#### Groesse._vertraegliche_anzeige

```python
def _vertraegliche_anzeige(self, andere: 'Groesse', aktion: str) -> Einheit
```

Prueft Addierbarkeit und waehlt die Anzeige-Einheit des Resultats.

Eine dimensionslose Null gilt als neutrales Element und darf zu jeder
Groesse addiert werden – sonst waere `summe([])` oder das Aufsummieren
einer anfangs leeren Liste unnoetig umstaendlich. Die Anzeige-Einheit
kommt dann vom dimensionsbehafteten Operanden.

### null

```python
def null(anzeige: Einheit=EINHEITSLOS) -> Groesse
```

Nullgroesse in der gewuenschten Einheit.

### summe

```python
def summe(groessen: Iterable[Groesse], anzeige: Optional[Einheit]=None) -> Groesse
```

Summiert Groessen und liefert bei leerer Eingabe eine passende Null.

`sum()` von Python startet bei `0` und funktioniert deshalb nicht
zuverlaessig mit Groessen.

### EmpirischeEinsetzung

```python
@dataclass(frozen=True)
class EmpirischeEinsetzung
```

Protokolliert, in welcher Einheit ein Wert in eine Normformel einging.

- `name: str`
- `groesse: Groesse`
- `erwartete_einheit: Einheit`

#### EmpirischeEinsetzung.zahlenwert

```python
@property
def zahlenwert(self) -> float
```

### EmpirischesErgebnis

```python
@dataclass(frozen=True)
class EmpirischesErgebnis
```

Resultat einer empirischen Formel samt der getroffenen Annahmen.

- `wert: Groesse`
- `einsetzungen: Tuple[EmpirischeEinsetzung, ...]`
- `ergebnis_einheit: Einheit`

#### EmpirischesErgebnis.einheiten

```python
@property
def einheiten(self) -> Dict[str, Einheit]
```

Je Eingabe die Einheit, in der sie als blanke Zahl einging.

### empirisch

```python
def empirisch(funktion: Callable[..., float], *, ergebnis: Einheit, **eingaben: Tuple[Groesse, Einheit]) -> EmpirischesErgebnis
```

Wertet eine dimensionell inhomogene Normformel kontrolliert aus.

Jede Eingabe wird als Paar `(Groesse, erwartete Einheit)` uebergeben. Die
Groesse wird in genau diese Einheit umgerechnet (mit Dimensionspruefung!),
als blanke Zahl in `funktion` eingesetzt, und das Resultat bekommt die
deklarierte Ergebnis-Einheit.

So bleibt die Einheiten-Konvention der Norm explizit und nachvollziehbar,
statt als unsichtbare Annahme im Code zu verschwinden.

Beispiel – SIA 262:2025, 2.4.2.4:

```python
erg = empirisch(
    lambda f_ck, gamma_c: 0.3 * math.sqrt(f_ck) / gamma_c,
    ergebnis=N_PRO_MM2,
    f_ck=(f_ck_groesse, N_PRO_MM2),
    gamma_c=(gamma_c_groesse, EINHEITSLOS),
)
print(erg.wert)            # z.B. '1.0 N/mm^2'
print(erg.einheiten)       # {'f_ck': N/mm^2, 'gamma_c': -}
```


## Konstanten

- `DIMENSIONSLOS = Dimension()`
- `LAENGE = Dimension(laenge=1)`
- `MASSE = Dimension(masse=1)`
- `ZEIT = Dimension(zeit=1)`
- `TEMPERATUR = Dimension(temperatur=1)`
- `FLAECHE = LAENGE ** 2`
- `VOLUMEN = LAENGE ** 3`
- `KRAFT = MASSE * LAENGE / ZEIT ** 2`
- `SPANNUNG = KRAFT / FLAECHE`
- `MOMENT = KRAFT * LAENGE`
- `KRAFT_PRO_LAENGE = KRAFT / LAENGE`
- `MOMENT_PRO_LAENGE = MOMENT / LAENGE`
- `DICHTE = MASSE / VOLUMEN`
- `BESCHLEUNIGUNG = LAENGE / ZEIT ** 2`
- `FLAECHE_PRO_LAENGE = FLAECHE / LAENGE`
- `KRUEMMUNG = DIMENSIONSLOS / LAENGE`
- `_HOCHGESTELLT = {'1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷'…` – Hochgestellte Ziffern, soweit es sie als eigenes Zeichen gibt.
- `EINHEITSLOS = Einheit('-', DIMENSIONSLOS, 1.0, latex='')`
- `PROZENT = Einheit('%', DIMENSIONSLOS, 0.01, latex='\\%')`
- `PROMILLE = Einheit('promille', DIMENSIONSLOS, 0.001, latex='\\text{‰}', beschrif…`
- `M = Einheit('m', LAENGE, 1.0)`
- `DM = Einheit('dm', LAENGE, 0.1)`
- `CM = Einheit('cm', LAENGE, 0.01)`
- `MM = Einheit('mm', LAENGE, 0.001)`
- `KM = Einheit('km', LAENGE, 1000.0)`
- `M2 = Einheit('m^2', FLAECHE, 1.0)`
- `CM2 = Einheit('cm^2', FLAECHE, 0.0001)`
- `MM2 = Einheit('mm^2', FLAECHE, 1e-06)`
- `M3 = Einheit('m^3', VOLUMEN, 1.0)`
- `MIO_MM3 = Einheit('10^6 mm^3', LAENGE ** 3, 0.001, latex='\\cdot 10^{6}\\,\\mat…` – Widerstandsmoment in Millionen mm^3 – aus demselben Grund wie darunter.
- `MIO_MM4 = Einheit('10^6 mm^4', LAENGE ** 4, 1e-06, latex='\\cdot 10^{6}\\,\\mat…` – Flaechenmoment zweiten Grades in Millionen mm^4. Bei Betonquerschnitten stuende in mm^4 eine zehnstellige Zahl; so heisst es «5400 · 10⁶ mm⁴».
- `CM4 = Einheit('cm^4', LAENGE ** 4, 1e-08)` – Dasselbe in cm⁴ – so stehen die Stahlprofile in ihren Tabellen.
- `M4 = Einheit('m^4', LAENGE ** 4, 1.0)` – Und in m⁴ – so steht der Kern eines Gebaeudes im Erdbeben: 2.6 m⁴ statt 2 604 167 · 10⁶ mm⁴.
- `CM3 = Einheit('cm^3', LAENGE ** 3, 1e-06)` – Ein Widerstandsmoment in cm³, wie in denselben Tabellen.
- `N = Einheit('N', KRAFT, 1.0)`
- `KN = Einheit('kN', KRAFT, 1000.0)`
- `MN = Einheit('MN', KRAFT, 1000000.0)`
- `PA = Einheit('Pa', SPANNUNG, 1.0)`
- `KPA = Einheit('kPa', SPANNUNG, 1000.0)`
- `MPA = Einheit('MPa', SPANNUNG, 1000000.0)`
- `GPA = Einheit('GPa', SPANNUNG, 1000000000.0)`
- `N_PRO_MM2 = Einheit('N/mm^2', SPANNUNG, 1000000.0, latex='\\mathrm{N}/\\mathrm{mm…`
- `KN_PRO_M2 = Einheit('kN/m^2', SPANNUNG, 1000.0, latex='\\mathrm{kN}/\\mathrm{m}^{…`
- `MN_PRO_M2 = Einheit('MN/m^2', SPANNUNG, 1000000.0, latex='\\mathrm{MN}/\\mathrm{m…` – Die M_E-Werte des Baugrunds – so stehen sie im geologischen Bericht.
- `NM = Einheit('Nm', MOMENT, 1.0)`
- `NMM = Einheit('Nmm', MOMENT, 0.001)`
- `KNM = Einheit('kNm', MOMENT, 1000.0)`
- `MNM = Einheit('MNm', MOMENT, 1000000.0)`
- `KN_PRO_M = Einheit('kN/m', KRAFT_PRO_LAENGE, 1000.0, latex='\\mathrm{kN}/\\mathr…`
- `KNM_PRO_M = Einheit('kNm/m', MOMENT_PRO_LAENGE, 1000.0, latex='\\mathrm{kNm}/\\ma…`
- `N_PRO_MM = Einheit('N/mm', KRAFT_PRO_LAENGE, 1000.0, latex='\\mathrm{N}/\\mathrm…` – Was eine Schweissnaht je Länge trägt – dieselbe Zahl wie in kN/m, so steht sie in der Praxis.
- `MM2_PRO_M = Einheit('mm^2/m', FLAECHE_PRO_LAENGE, 1e-06, latex='\\mathrm{mm}^{2}/…`
- `PRO_M = Einheit('1/m', KRUEMMUNG, 1.0, latex='\\mathrm{m}^{-1}', beschriftung…`
- `KNM2 = Einheit('kNm^2', MOMENT * LAENGE, 1000.0, latex='\\mathrm{kNm}^{2}', …`
- `KNM_PRO_RAD = Einheit('kNm/rad', MOMENT, 1000.0, latex='\\mathrm{kNm}/\\mathrm{rad}…`
- `MN_PRO_M = Einheit('MN/m', KRAFT_PRO_LAENGE, 1000000.0, latex='\\mathrm{MN}/\\ma…`
- `MNM_PRO_RAD = Einheit('MNm/rad', MOMENT, 1000000.0, latex='\\mathrm{MNm}/\\mathrm{r…`
- `MNM2 = Einheit('MNm^2', MOMENT * LAENGE, 1000000.0, latex='\\mathrm{MNm}^{2}…`
- `KG = Einheit('kg', MASSE, 1.0)`
- `T = Einheit('t', MASSE, 1000.0)`
- `KG_PRO_M3 = Einheit('kg/m^3', DICHTE, 1.0, latex='\\mathrm{kg}/\\mathrm{m}^{3}')`
- `KN_PRO_M3 = Einheit('kN/m^3', KRAFT / VOLUMEN, 1000.0, latex='\\mathrm{kN}/\\math…`
- `M_PRO_S2 = Einheit('m/s^2', BESCHLEUNIGUNG, 1.0, latex='\\mathrm{m}/\\mathrm{s}^…`
- `S = Einheit('s', ZEIT, 1.0)`
- `MIN = Einheit('min', ZEIT, 60.0)`
- `H = Einheit('h', ZEIT, 3600.0)`
- `RAD = Einheit('rad', DIMENSIONSLOS, 1.0)`
- `GRAD = Einheit('Grad', DIMENSIONSLOS, math.pi / 180.0, latex='{}^{\\circ}', …`
- `MRAD = Einheit('mrad', DIMENSIONSLOS, 0.001)` – Tausendstel Radiant – die Drehungen eines Stabwerks.
- `EINHEITEN = {e.name: e for e in (EINHEITSLOS, PROZENT, PROMILLE, M, DM, CM, MM, K…` – Alle benannten Einheiten, nach Namen auffindbar.
- `_ZIFFERN = 11` – Mehr geltende Ziffern zeigt [[opencivil.core.einheiten#fest|fest]] genau, wie sie sind.

## Gebraucht von

- [[opencivil.analytisch.herleitung]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.bewehrungssuche.bewertung]]
- [[opencivil.bewehrungssuche.buegel]]
- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.bereich]]
- [[opencivil.core.formelbaum]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache.text]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.decke.aufteilung]]
- [[opencivil.decke.fem.herleitung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.durchstanzen.herleitung]]
- [[opencivil.durchstanzen.kennzahl]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.rotation]]
- [[opencivil.durchstanzen.schnitt]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.einwirkungen.wind]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.kern]]
- [[opencivil.erdbeben.standort]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.erddruck.werk]]
- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.fachwerkmodell.suche]]
- [[opencivil.fachwerkmodell.verfahren]]
- [[opencivil.fachwerkmodell.werk]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.fundament.uebersicht]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.fundamentform]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]
- [[opencivil.material.baustahl]]
- [[opencivil.material.beton]]
- [[opencivil.material.betonstahl]]
- [[opencivil.material.boden]]
- [[opencivil.material.fluessigkeit]]
- [[opencivil.material.holz]]
- [[opencivil.material.mauerwerk]]
- [[opencivil.material.profilblech]]
- [[opencivil.material.spannstahl]]
- [[opencivil.mauerwerk.gebrauch]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.knicken]]
- [[opencivil.mauerwerk.konstruktion]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.schub]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.fehlende_bewehrung]]
- [[opencivil.nachweis.gebrauchsebene]]
- [[opencivil.nachweis.groessen]]
- [[opencivil.nachweis.kennzahlen]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.lastfallnachweis]]
- [[opencivil.nachweis.linie]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.nachweis.qa_holz]]
- [[opencivil.nachweis.qa_holz_kennzahlen]]
- [[opencivil.nachweis.qa_holz_stabilitaet]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.nachweis.qa_kennzahlen]]
- [[opencivil.nachweis.qa_schubfluss]]
- [[opencivil.nachweis.qa_stahl]]
- [[opencivil.nachweis.qa_stahl_kennzahlen]]
- [[opencivil.nachweis.qa_stahl_stabilitaet]]
- [[opencivil.nachweis.qa_stahl_werte]]
- [[opencivil.nachweis.qa_verbund]]
- [[opencivil.nachweis.qa_verbund_kennzahlen]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.nachweis.resistenzlinie]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.schiefe_biegung]]
- [[opencivil.nachweis.schubwandnachweis]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.spannungsgrenzen]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.nachweis.verformung]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.erdwiderstand]]
- [[opencivil.pfahl.hilfe]]
- [[opencivil.pfahl.innen]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.quer]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.pfahl.uebersicht]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.aufbau.vom_knoten]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.aus_schnee_wind]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.qa_lastfaelle]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.projekt.schubfluss]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.spannglieder]]
- [[opencivil.projekt.stabilitaet]]
- [[opencivil.projekt.staebe]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.projekt.verbindung_holz_beton]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.fachwerk]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.spannungsanalyse.herleitung]]
- [[opencivil.spannungsanalyse.modul]]
- [[opencivil.spannungsanalyse.platte]]
- [[opencivil.spannungsanalyse.riss]]
- [[opencivil.stabwerk.felder]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.querschnitte]]
- [[opencivil.stabwerk.raum]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stabende]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stabwerk.umhuellende]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.uebersicht]]
- [[opencivil.stuetzmauer.unbewehrt]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.blechform]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.feuchte]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holz_beton]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.nebentraeger]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.formteil]]
- [[opencivil.verbindungen.mittel.holz_an_holz]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.verbindungen.nachweise_fuss]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.nachweise_koecher]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.nachweise_rohr]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.uebersicht]]
- [[opencivil.verbund.stuetze]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.anzeige]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.loesungsdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.schneewinddaten]]
- [[opencivil.web.setzungsdaten]]
- [[opencivil.web.stuetzmauerdaten]]
- [[opencivil.web.werkstoffkurven]]
