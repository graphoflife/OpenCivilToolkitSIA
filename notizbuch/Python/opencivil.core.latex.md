---
erzeugt: 9e4219b51729
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/latex.py
> Bausteine fuer die LaTeX-Ausgabe von Berechnungen.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/latex.py)

## VERANTWORTUNG

Nimmt einer Berechnung die *mechanische* Haelfte der LaTeX-Arbeit ab. Von Hand
geschrieben wird nur die **analytische** Form einer Formel; die Fassung "mit
Zahlen und Einheiten" wird daraus automatisch erzeugt, indem die Platzhalter
durch die tatsaechlichen Werte ersetzt werden.

Damit verschwindet die schlimmste Doppelspurigkeit des alten Codes, in dem
jede Formel zweimal getippt wurde – einmal symbolisch, einmal numerisch –
und beide Fassungen unbemerkt auseinanderlaufen konnten.


## PLATZHALTER

In der Vorlage steht `@name` fuer eine Eingabe. Wo der Name an ein Zeichen
grenzt, das noch zum Namen gehoeren koennte, schreibt man `@{name}`:

```
r"\frac{@eta_fc \cdot @f_ck}{@gamma_c}"

symbolisch -> \frac{\eta_{fc} \cdot f_{ck}}{\gamma_c}
numerisch  -> \frac{0.933 \cdot 30\,\mathrm{N/mm^2}}{1.5}
```


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.core.latex import Formelzeile
zeile = Formelzeile.bauen(ergebnis, r"@a \cdot @b", {"a": wert_a, "b": wert_b})
print(zeile.einzeilig())
```

## Inhalt

### LatexFehler

```python
class LatexFehler(Exception)
```

Fehler beim Aufbau einer LaTeX-Ausgabe.

### text_latex

```python
def text_latex(text: str) -> str
```

Maskiert Sonderzeichen fuer den Fliesstext.

Umlaute bleiben unangetastet – die Praeambel des Berichts stellt UTF-8
ein, damit 'Ueberdeckung' auch als 'Überdeckung' gesetzt werden kann.

### als_text

```python
def als_text(text: str) -> str
```

Verpackt Klartext fuer die Mathematikumgebung.

**Immer hierdurch**, nie `\text{...}` von Hand um eine Zeichenkette
legen, die nicht buchstabiert im Quelltext steht. Namen kommen aus dem
Projekt oder aus einer Berechnung und enthalten Zeichen wie `_`, die auch
im Textmodus Befehle sind: `M_Rd(N=0)` bringt KaTeX zum Abbruch, und
dann steht im Bericht der rohe Quelltext statt der Beschriftung.

Ein Satz ([[opencivil.core.sprache.text#Satz|Satz]]) bleibt einer
([[opencivil.core.latex#TextInFormel|TextInFormel]]): in jeder Sprache erst uebersetzt, dann
maskiert. Bis 2026-12-17 wurde er hier gewoehnlicher, deutscher Text.
Wo er in einer Formel steht, verbindet sie [[opencivil.core.latex#formeltext|formeltext]].

### TextInFormel

```python
class TextInFormel(Satz)
```

`\text{…}` um einen Satz ([[opencivil.core.latex#als_text|als_text]]), in jeder Sprache maskiert.

- `satz: Satz`

### Formeltext

```python
class Formeltext(Satz)
```

Eine Formel aus Stuecken LaTeX, von denen manche Saetze sind
([[opencivil.core.latex#formeltext|formeltext]]): in jeder Sprache dieselben Stuecke, die Saetze
uebersetzt. Der Rahmen ist keine Vorlage – er hat keine Woerter.

- `teile: Tuple[str, ...]`
- `trenner: str`

### formeltext

```python
def formeltext(teile: Sequence[str], trenner: str='') -> str
```

`trenner.join(teile)` fuer LaTeX, das die Saetze darin behaelt – etwa
das Urteil hinter einem Nachweis, `\Rightarrow \text{erfüllt}`. Ein
f-String oder `join` gaebe gewoehnlichen, deutschen Text. Ohne Satz
unter den Teilen gewoehnlicher Text.

### masszahl

```python
def masszahl(si_wert: float, einheit: Einheit, stellen: int) -> str
```

`Zahl Einheit` in LaTeX, gerundet wie in der Herleitung.

### zahlformel

```python
def zahlformel(zeichen: str, si_wert: float, einheit: Einheit, stellen: int) -> Mathe
```

`Zeichen = Zahl Einheit` als Formel – eine Zahl im Satz einer Legende.

### ohne_namen_im_index

```python
def ohne_namen_im_index(symbol: str) -> str
```

Das Symbol ohne Sorte und Fall im Index: `f_{cd,   ext{C30/37}}` ->
`f_{cd}`. Das Gegenstueck zu [[opencivil.material.basis#mit_index|opencivil.material.basis.mit_index]]
und zu den Fallnamen, die ein Nachweis an seine Symbole haengt.

### platzhalter_namen

```python
def platzhalter_namen(vorlage: str) -> list[str]
```

Liefert alle in einer Vorlage vorkommenden Platzhalternamen.

### _ersetzen

```python
def _ersetzen(vorlage: str, ersatz) -> str
```

Ersetzt alle Platzhalter mittels `(name, hoch, nach_rechenzeichen) -> str`.

`hoch` sagt, ob hinter dem Platzhalter ein Exponent steht: `@h^{2}`
braucht mit Zahl und Einheit eine Klammer, `(300 mm)^2` und nicht
`300 mm^2`. `nach_rechenzeichen`, ob davor ein Rechenzeichen steht –
dann braucht eine negative Zahl eine. Ist ein Ersatz ein Satz – ein
Symbol mit einem Wort, `\text{OK innere untere Lage}` –, bleibt die
Formel einer ([[opencivil.core.latex#formeltext|formeltext]]).

### platzhalter_symbol

```python
def platzhalter_symbol(wert: Wert, hoch: bool) -> str
```

Wie ein Platzhalter mit seinem Symbol dasteht; `hoch`: vor einem
Exponenten. Ein Symbol mit eigenem Hochindex vertraegt keinen zweiten.

### einsetzen_symbolisch

```python
def einsetzen_symbolisch(vorlage: str, eingaben: Mapping[str, Wert], kontext: str='Formel') -> str
```

Ersetzt die Platzhalter durch die Symbole der Eingaben.

### _blank

```python
def _blank(wert: Wert, einheit: Einheit) -> str
```

Die Zahl eines Werts in einer anderen Einheit, ohne diese dazuzuschreiben.

Die Stellen wandern mit: 248.1 mm auf eine Stelle sind in Metern 0.2481,
nicht 0.2 – sonst ginge in der Herleitung Genauigkeit verloren, die die
Rechnung hatte.

### platzhalter_zahl

```python
def platzhalter_zahl(wert: Wert, empirisch: Optional[Einheit], hoch: bool, nach_rechenzeichen: bool) -> str
```

Wie ein Platzhalter mit seiner Zahl dasteht: samt Einheit, in einer
empirischen Formel als blanke Zahl in der Einheit `empirisch`.

Eine negative Zahl wird hinter einem Rechenzeichen und vor einem
Exponenten geklammert, damit nicht `a \cdot -5` entsteht; am Anfang
eines Ausdrucks waere die Klammer reine Unruhe. Vor einem Exponenten
braucht auch eine Zahl mit Einheit eine: `(300 mm)^2`, nicht `300 mm^2`.

### einsetzen_numerisch

```python
def einsetzen_numerisch(vorlage: str, eingaben: Mapping[str, Wert], kontext: str='Formel', *, empirisch: Optional[Mapping[str, Einheit]]=None) -> str
```

Ersetzt die Platzhalter durch Zahlenwerte samt Einheit
([[opencivil.core.latex#platzhalter_zahl|platzhalter_zahl]]).

`empirisch` nennt die Eingaben einer dimensionell inhomogenen
Normformel mit der Einheit, in der die Norm sie verlangt. Sie stehen als
blanke Zahl in dieser Einheit da: `\sqrt{30}` und nicht
`\sqrt{30\,\mathrm{N}/\mathrm{mm}^{2}}` – die Wurzel einer
Spannung gibt es nicht, und so zu tun waere falsch.

### einheitenhinweis

```python
def einheitenhinweis(paare: Iterable[Tuple[str, Einheit]]) -> str
```

In welchen Einheiten die blanken Zahlen einer empirischen Formel stehen,
je `(Symbol, Einheit)`: `\quad \left(d\ \text{in}\ \mathrm{mm}\right)`
– am Ende ihrer Zeile, sonst liessen sie sich nicht lesen. Leer ohne.

### _gruppe

```python
def _gruppe(s: str, i: int) -> tuple[str, int]
```

Das Argument ab `i`: eine `{...}`-Gruppe oder ein einzelnes Zeichen.

### sichtbare_breite

```python
def sichtbare_breite(latex: str) -> float
```

Ungefaehr, wie breit eine Formel gesetzt wird – in Zeichen.

Gezaehlt wird, was man sieht: ein Bruch so breit wie sein breiterer Teil,
Hoch- und Tiefgestelltes kleiner, `\alpha` oder `\cdot` als ein
Zeichen, Formatierung (`\left`, `\,`, `\mathrm`, die Klammern
einer Gruppe) fast nichts. Eine Umgebung mit Zeilen ist so breit wie ihre
breiteste Zeile.

### bruchtiefe

```python
def bruchtiefe(latex: str) -> int
```

Wie tief Brueche ineinander stehen: 0 ohne Bruch, 1 fuer `\frac{a}{b}`,
2, wenn in Zaehler oder Nenner wieder einer steht – der wird dort klein
gesetzt.

### Formelzeile

```python
@dataclass(frozen=True)
class Formelzeile
```

Die vier Bestandteile einer ausgeschriebenen Formel.

Wird strukturiert gehalten statt als fertiger String, damit der Bericht
selbst entscheiden kann, ob er ein- oder mehrzeilig setzt. Das alte
Vorgehen – den fertigen String an `" = "` wieder auseinanderzuschneiden –
ging kaputt, sobald in einer Formel ein Gleichheitszeichen vorkam.

- `symbol: str` – Linke Seite, z.B. `f_{cd}`.
- `analytisch: Optional[str]` – Von Hand geschriebene Formel mit Symbolen. None bei reinen Eingaben.
- `numerisch: Optional[str]` – Dieselbe Formel mit eingesetzten Zahlen und Einheiten.
- `ergebnis: str` – Resultat mit Einheit, z.B. `18.7\,\mathrm{MPa}`.
- `nachsatz: str = ''` – Was hinter dem Resultat steht: ein Vergleich mit Urteil, ein Hinweis.
- `vorlage: Optional[str] = None` – Die Vorlage mit `@name` – dieselbe Formel, gleich welche Zahlen.
- `einheiten: str = ''` – Bei empirischen Formeln: in welchen Einheiten die Zahlen eingehen.
- `eingaben: Tuple[Tuple[str, Wert], ...] = field(default=(), compare=False, repr=False)` – Was die Vorlage einsetzt, je `(Platzhalter, Wert)` – nur ihre Platzhalter, nicht jede Eingabe der Berechnung. Fuer das Notizbuch: welche Groessen eine Formel braucht, und welche Formel sie liefert.
- `empirisch: Tuple[Tuple[str, Einheit], ...] = field(default=(), compare=False, repr=False)` – Die Platzhalter einer empirischen Formel mit der Einheit, in der sie als blanke Zahl eingehen ([[opencivil.core.latex#einsetzen_numerisch|einsetzen_numerisch]]).
- `resultat: Optional[Wert] = field(default=None, compare=False, repr=False)` – Der Wert, den die Zeile ausrechnet – daran rechnet die Kurzform eines Nachweises ihre Formel nach ([[opencivil.core.kurzform]]). Fehlt nur einer Zeile, die nicht mit [[opencivil.core.latex#Formelzeile.bauen|bauen]] entsteht.

#### Formelzeile.bauen

```python
@classmethod
def bauen(cls, ergebnis: Wert, vorlage: Optional[str]=None, eingaben: Optional[Mapping[str, Wert]]=None, *, empirisch: Optional[Mapping[str, Einheit]]=None, nachsatz: str='') -> 'Formelzeile'
```

Baut die Zeile aus Resultat, analytischer Vorlage und Eingaben.

Ohne Vorlage entsteht die schlichte Form `symbol = wert` – passend
fuer Eingaben und Vorgabewerte. Zu `empirisch` siehe
[[opencivil.core.latex#einsetzen_numerisch|einsetzen_numerisch]]; welche Einheiten dort vorausgesetzt sind,
steht am Ende der Zeile, sonst liessen sich die blanken Zahlen nicht
lesen.

#### Formelzeile._teile

```python
def _teile(self) -> list[str]
```

Die darzustellenden Abschnitte, ohne sinnlose Wiederholungen.

#### Formelzeile._schluss

```python
def _schluss(self) -> str
```

Was hinter dem Resultat steht: Nachsatz, dann der Einheitenhinweis.

#### Formelzeile.einzeilig

```python
def einzeilig(self) -> str
```

`f_{cd} = \frac{...} = \frac{...} = 18.7\,\mathrm{MPa}`

#### Formelzeile.mehrzeilig

```python
def mehrzeilig(self) -> str
```

Dieselbe Zeile als `aligned`-Umgebung, fuer lange Formeln.

#### Formelzeile.darstellen

```python
def darstellen(self) -> str
```

Eine Zeile, solange sie gesetzt hineinpasst, sonst untereinander.

Gemessen wird, was man sieht ([[opencivil.core.latex#sichtbare_breite|sichtbare_breite]]), nicht der
Quelltext. Mit dessen Laenge standen kurze Formeln auf drei Zeilen,
weil `\left`, `\,\mathrm{mm}` und die Klammern der Gruppen
mitzaehlten.

### urteil

```python
def urteil(erfuellt: bool) -> str
```

Das Urteil hinter einem Nachweis – ein Wortlaut fuer alle, in jeder Sprache.

### angabe

```python
def angabe(wert: Wert) -> str
```

`Symbol = Zahl Einheit` – ein Wert, wie er in einem Vergleich steht.

### vergleichszeichen

```python
def vergleichszeichen(soll: str, erfuellt: bool) -> str
```

Das Zeichen eines Vergleichs: `soll`, wenn er aufgeht, sonst sein Gegenteil.

### folgerung

```python
def folgerung(erfuellt: bool) -> str
```

`⇒ erfüllt` am Ende einer Zeile – ein Wortlaut fuer alle.

### vergleich

```python
def vergleich(soll: str, rechts: str, erfuellt: bool) -> str
```

Der Nachsatz einer Formel, deren Resultat gegen etwas gehalten wird:

```
\quad \ge \quad N_{Riss} = 378.3\,\mathrm{kN}
```

`soll` ist das Zeichen, das gelten muss; geht der Vergleich nicht auf,
steht sein Gegenteil da – im Beispiel `<`. Das Urteil steht nicht hier,
sondern hinter dem Erfüllungsgrad ([[opencivil.core.nachweis#Vergleich.zeile|.nachweis.Vergleich.zeile]]).

### bedingung

```python
def bedingung(links: str, soll: str, rechts: str, erfuellt: bool) -> str
```

Ein Vergleich mit sichtbarem Ergebnis, z.B. fuer Nachweise:

```
M_{Ed} = 120\,\mathrm{kNm} \quad \le \quad M_{Rd} = 145\,\mathrm{kNm}
```

Das Urteil steht hinter dem Erfüllungsgrad, wie bei [[opencivil.core.latex#vergleich|vergleich]].

### Mathe

```python
@dataclass(frozen=True)
class Mathe(Uebersetzbar)
```

Eine Tabellenzelle, die Mathematik ist – Symbol, Einheit, Formel.

Nicht `Formel`: so heisst schon die deklarative Berechnung in
[[opencivil.core.berechnung]], und die beiden sind verschiedene Dinge.

Eine Zahl ist ebenfalls Mathe: ihr Minus ist ein Minuszeichen und kein
Bindestrich, und sie steht in derselben Schrift wie in den Gleichungen.

Jede andere Zelle ist Text: ein `str`. Vorher war jede Zelle LaTeX,
und reiner Text stand als `\text{...}` darin. Die Konsole druckte das
so ab, der Word-Knopf lieferte eine Formelmatrix statt einer Tabelle, und
die Oberflaeche las den Text per regulaerem Ausdruck wieder heraus.
Welche Art eine Zelle hat, weiss nur, wer sie schreibt – also sagt sie
es.

Steht ein Wort darin, ist `latex` ein Satz ([[opencivil.core.latex#formeltext|formeltext]]), und
die Zelle kommt am Ausgang uebersetzt an ([[opencivil.core.latex#Mathe.auf|auf]]).

- `latex: str`

#### Mathe.auf

```python
def auf(self, sprache: str) -> 'Mathe'
```

Die Zelle in `sprache` – sie selbst, wo kein Satz darin steht.

### zelle_latex

```python
def zelle_latex(zelle: Zelle) -> str
```

Eine Zelle fuer ein LaTeX-Dokument: Text maskiert, Formel in `$...$`.

### tabelle

```python
def tabelle(kopf: Sequence[Zelle], zeilen: Iterable[Sequence[Zelle]], ausrichtung: Optional[str]=None, *, lang: bool=False) -> str
```

Eine Tabelle fuer ein LaTeX-Dokument.

`ausrichtung` je Spalte `l`, `c` oder `r` wie in LaTeX, dazu
`L`: links, und die Spalte darf umbrechen. Das braucht eine Textspalte,
die sonst die Tabelle ueber den Rand schoebe – welche das ist, weiss nur,
wer die Tabelle schreibt.

Ohne `lang` ein `tabular` mit `\hline`, fuer die Kopierknoepfe:
es laeuft in jedem Dokument, ohne dass dort erst ein Paket geladen werden
muss, und `L` gilt darin als `l`. Kein `array` mehr: das ist eine
Formel und keine Tabelle, und Word und Markdown koennen damit nichts
anfangen.

Mit `lang` fuer den Bericht: die Tabelle darf ueber Seiten laufen und
wiederholt dort ihren Kopf (`longtable`). Hat sie eine `L`-Spalte,
nimmt sie die Zeilenbreite ein, und nur diese Spalten brechen um
(`xltabular`).


## Konstanten

- `PLATZHALTER = re.compile('@\\{([A-Za-z_][A-Za-z0-9_]*)\\}|@([A-Za-z_][A-Za-z0-9_]*)…` – `@name` oder `@{name}` – auch der Formelbaum liest damit.
- `_SONDERZEICHEN = {'\\': '\\textbackslash{}', '&': '\\&', '%': '\\%', '$': '\\$', '#': …`
- `_NAME_IM_INDEX = re.compile(',\\\\text\\{[^{}]*\\}')` – Ein Name im Index: `\alpha_{eff,x,\text{Feld}}`, `f_{cd,\text{C30/37}}`.
- `_RECHENZEICHEN = ('+', '-', '\\cdot', '\\times', '/', '\\sin', '\\cos', '\\tan', '\\co…` – Nach diesen Zeichen braucht eine negative Zahl eine Klammer: `a - (-5)`, `a \\cdot (-5)` – und nach einer Winkelfunktion, `\\sin(-5°)`. Am Anfang eines Ausdrucks nicht: `-300 - (-1484.6)`.
- `ZEILENBREITE = 60.0` – Wie breit eine Formel gesetzt hoechstens sein darf, damit sie auf einer Zeile steht – in Zeichen, wie [[opencivil.core.latex#sichtbare_breite|sichtbare_breite]] sie zaehlt. Etwa das, was auf einer A4-Seite und in der rechten Tafel noch Platz hat.
- `_OHNE_BREITE = {'left', 'right', 'mathrm', 'text', 'operatorname', 'mathbf', 'mathit…` – Befehle ohne eigene Breite: Formatierung, oder ihr Argument steht fuer sie.
- `_WOERTER = {'min', 'max', 'sin', 'cos', 'tan', 'cot', 'log', 'ln', 'exp', 'lim',…` – Operatoren, die mit ihren Buchstaben dastehen.
- `_RAEUME = {',': 0.2, ':': 0.25, ';': 0.3, '!': 0.0, ' ': 0.3, 'quad': 1.0, 'qqu…` – Zwischenraeume, in Zeichen.
- `_RELATIONEN = {'le', 'ge', 'leq', 'geq', 'approx', 'neq', 'equiv', 'Rightarrow', 'L…` – Relationen und Pfeile stehen mit Luft auf beiden Seiten, Rechenzeichen mit etwas weniger.
- `_BINAER = {'cdot', 'times', 'pm', 'mp'}`
- `_BEFEHL = re.compile('\\\\([A-Za-z]+|.)')`
- `_GEGENTEIL = {'\\le': '>', '\\ge': '<', '<': '\\ge', '>': '\\le'}` – Was statt des Sollzeichens dasteht, wenn der Vergleich nicht aufgeht.
- `Zelle = Union[str, Mathe]` – Eine Tabellenzelle: Text oder [[opencivil.core.latex#Mathe|Mathe]].
- `UMBRUCHSPALTE = '>{\\raggedright\\arraybackslash}X'` – Eine Spalte, die links steht und umbrechen darf – `L` in der Ausrichtung.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache.text]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.analytisch.herleitung]]
- [[opencivil.bericht.formelsammlung]]
- [[opencivil.bericht.gliederung]]
- [[opencivil.bericht.konsole]]
- [[opencivil.bericht.latex_dokument]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.core.formelbaum]]
- [[opencivil.core.kurzform]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.decke.fem.herleitung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.durchstanzen.kennwerte]]
- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.kern]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.fundament.uebersicht]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.material.basis]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.fehlende_bewehrung]]
- [[opencivil.nachweis.gebrauchsebene]]
- [[opencivil.nachweis.handrechnung]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.lastfallnachweis]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.nachweis.qa_kennzahlen]]
- [[opencivil.nachweis.qa_schubfluss]]
- [[opencivil.nachweis.qa_stahl]]
- [[opencivil.nachweis.qa_stahl_kennzahlen]]
- [[opencivil.nachweis.qa_stahl_werte]]
- [[opencivil.nachweis.qa_verbund_kennzahlen]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.resistenzlinie]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.risskraftnachweis]]
- [[opencivil.nachweis.schiefe_biegung]]
- [[opencivil.nachweis.schubwandnachweis]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.sproedes_versagen]]
- [[opencivil.nachweis.sproedes_versagen_zug]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.notizbuch.formelseiten]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.quer]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.pfahl.uebersicht]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.bewehrungselemente]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.profilblech]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.werkstoffgesetz]]
- [[opencivil.spannungsanalyse.herleitung]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.querschnitte]]
- [[opencivil.stabwerk.stabende]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.uebersicht]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.fuge]]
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
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.uebersicht]]
- [[opencivil.web.anzeige]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.schneewinddaten]]
- [[opencivil.web.setzungsdaten]]
- [[opencivil.web.stuetzmauerdaten]]
