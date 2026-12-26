---
erzeugt: 2e8e7a28e672
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/wert.py
> Benannte Werte im Rechenmodell.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/wert.py)

## VERANTWORTUNG

Trennt sauber zwischen der *Definition* eines Wertes (Symbol, Einheit,
Beschreibung, Normreferenz – statisch) und seiner *Belegung* (Zahlenwert,
Herkunft – dynamisch). Diese Trennung ist bewusst: im alten Code waren
Definition und Instanz dasselbe veraenderliche Objekt, was zu global
mutierbaren Vorlagen und schwer nachvollziehbarem Zustand fuehrte.


## NAMENSRAEUME

Wert-IDs sind punktgetrennt und global eindeutig:

```
beton.C30_37.f_cd
stahl.B500B.f_yd
querschnitt.decke1.lage.3.a_s
querschnitt.decke1.M_Rd
```

Das erlaubt mehrere Materialien und Bauteile im selben Modell, ohne dass sich
Werte gegenseitig ueberschreiben.

## Inhalt

### kennung_aus

```python
def kennung_aus(text: str) -> str
```

Ein Name, wie er in einer Wert-ID stehen darf.

Alles ausser Buchstaben und Ziffern wird zum Unterstrich. Damit bilden
«Feld A» und «Feld-A» auf dieselbe Kennung ab – wer Namen prueft, muss
darum auch die Kennungen pruefen, nicht nur die Namen.

Die eine Stelle fuer diese Regel. Sie stand einmal neunmal da, in jedem
Nachweis als eigene Kopie; eine davon anders zu aendern haette Wert-IDs
ergeben, die nicht mehr zu den Namen in der Pruefung passen.

### Quelle

```python
class Quelle(str, Enum)
```

Woher ein Wert stammt – entscheidend fuer die Nachvollziehbarkeit.

- `EINGABE = 'eingabe'` – Direkt vom Benutzer eingegeben.
- `VORGABE = 'vorgabe'` – Normvorgabe oder Vorlagenwert (z.B. f_ck aus der Betonsorte).
- `BERECHNET = 'berechnet'` – Von einer Berechnung erzeugt.
- `UEBERSCHRIEBEN = 'ueberschrieben'` – Waere berechenbar, wurde aber vom Benutzer von Hand gesetzt.

#### Quelle.beschriftung

```python
@property
def beschriftung(self) -> str
```

### grad_als_text

```python
def grad_als_text(grad: float, erfuellt: bool, *, latex: bool=False) -> str
```

Ein Erfuellungsgrad als Text – knapp, aber nie gerundet bis zur Luege.

Zwei Stellen genuegen fast immer. Nur wo ein Nachweis knapp nicht
aufgeht, zeigen sie `1.00` und sagen damit das Gegenteil des Urteils
daneben. Dann kommt eine Stelle dazu, abgeschnitten statt gerundet: der
Grad soll kleiner als eins bleiben, weil er das ist.

Die eine Stelle fuer diese Regel. Zuerst stand sie nur in der
Schnittstelle, und Konsolenbericht, LaTeX-Dokument und die Tooltips der
Diagramme rundeten weiter selbst – dort stand bei 0.9966 «1» neben
«nicht erfuellt».

`latex` sagt, in welcher Sprache die Unendlichkeit geschrieben wird:
`\infty` fuer eine Formel, `∞` fuer Fliesstext. Die Zahl selbst ist
in beiden dieselbe.

### WertDef

```python
@dataclass(frozen=True)
class WertDef
```

Statische Definition eines Wertes.

Enthaelt alles, was zur Darstellung noetig ist, aber keinen Zahlenwert.
Unveraenderlich, damit Definitionen gefahrlos geteilt werden koennen.

- `id: str` – Global eindeutige, punktgetrennte Kennung, z.B. `beton.C30_37.f_cd`.
- `symbol: str` – LaTeX-Symbol ohne Mathematikumgebung, z.B. `f_{cd}`.
- `einheit: Einheit = EINHEITSLOS` – Anzeige-Einheit. Beeinflusst nie das Rechenergebnis.
- `beschreibung: str = ''` – Deutscher Klartext, z.B. 'Bemessungswert der Betondruckfestigkeit'.
- `referenz: str = ''` – Normstelle, z.B. 'SIA 262:2025, 2.4.2.3'.
- `stellen: int = 2` – Nachkommastellen fuer die Darstellung.
- `erfuellungsgrad: bool = False` – Ein Erfuellungsgrad: gesetzt nach [[opencivil.core.wert#grad_als_text|grad_als_text]] statt mit `stellen` – in Herleitung, Werttabelle und Oberflaeche derselbe Text.

#### WertDef.kurzname

```python
@property
def kurzname(self) -> str
```

Letztes Segment der ID, z.B. 'f_cd' aus 'beton.C30_37.f_cd'.

#### WertDef.namensraum

```python
@property
def namensraum(self) -> str
```

Alles vor dem letzten Segment, z.B. 'beton.C30_37'.

#### WertDef.belegen

```python
def belegen(self, groesse: Groesse, quelle: Quelle=Quelle.BERECHNET, herkunft: Optional[str]=None) -> 'Wert'
```

Erzeugt einen belegten Wert zu dieser Definition.

#### WertDef.mit_praefix

```python
def mit_praefix(self, praefix: str) -> 'WertDef'
```

Kopie mit vorangestelltem Namensraum.

Erlaubt es, Wert-Vorlagen (z.B. alle Betoneigenschaften) einmal zu
definieren und pro Material zu instanziieren.

### Wert

```python
@dataclass(frozen=True)
class Wert
```

Eine Definition zusammen mit ihrem Zahlenwert.

- `definition: WertDef`
- `groesse: Groesse`
- `quelle: Quelle = Quelle.BERECHNET`
- `herkunft: Optional[str] = None` – ID der Berechnung, die diesen Wert erzeugt hat (None bei Eingaben).

#### Wert.id

```python
@property
def id(self) -> str
```

#### Wert.symbol

```python
@property
def symbol(self) -> str
```

#### Wert.einheit

```python
@property
def einheit(self) -> Einheit
```

#### Wert.stellen

```python
@property
def stellen(self) -> int
```

#### Wert.beschreibung

```python
@property
def beschreibung(self) -> str
```

#### Wert.referenz

```python
@property
def referenz(self) -> str
```

Die Normstelle, am Ausgang mit den Wörtern in der Sprache der Seite.

#### Wert.in_einheit

```python
def in_einheit(self, ziel: Einheit) -> float
```

#### Wert.formatiert

```python
def formatiert(self, latex: bool=False) -> str
```

Zahlenwert in der definierten Einheit und Genauigkeit.

Ein Erfuellungsgrad folgt [[opencivil.core.wert#grad_als_text|grad_als_text]]; ab eins gilt er als
erfuellt, so ist er definiert. `latex` sagt, wie seine
Unendlichkeit geschrieben wird.

#### Wert.zahl_latex

```python
def zahl_latex(self) -> str
```

Zahlenwert samt Einheit als LaTeX-Fragment, z.B. `18.7\,\mathrm{MPa}`.

### Kennzahl

```python
@dataclass(frozen=True)
class Kennzahl
```

Ein Wert, der ein Bauteil beschreibt, gleich welche Lastfaelle es gibt –
und wie er unter ihm steht. Wer ihn rechnet, nennt ihn: die Platte ihr
Bewehrungsmass, der Vergroesserungsfaktor sein omega_w, die Kennzahlen
ihre Widerstaende. Bis 2026-10-18 stand eine Handliste der Beschriftungen
in der Zusammenfassung, getrennt von den Werten, die sie beschriftete.

- `definition: WertDef`
- `beschriftung: str`
- `erklaerung: str = ''`
- `feste_stellen: bool = False` – Mit allen Stellen, auch nachlaufenden Nullen – der Vergroesserungsfaktor.

#### Kennzahl.text

```python
def text(self, wert: Wert) -> str
```

Die Zahl, wie sie dasteht – ohne Einheit.

### FehlendeEingabe

```python
@dataclass
class FehlendeEingabe
```

Eine Eingabe, die zur Berechnung eines Ziels noetig waere, aber fehlt.

Der Loeser sammelt diese, statt abzubrechen – so kann die Oberflaeche dem
Benutzer genau sagen, was er noch angeben muss und wofuer.

- `id: str` – ID des fehlenden Wertes.
- `benoetigt_von: str` – ID der Berechnung, die ihn braucht.
- `pfad: tuple = field(default_factory=tuple)` – Kette der Ziele, ueber die man hierher kam – fuer die Begruendung.
- `definition: Optional[WertDef] = None` – Definition, falls bekannt (dann kennt man Symbol, Einheit, Beschreibung).

#### FehlendeEingabe.beschreibung

```python
@property
def beschreibung(self) -> str
```


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]

## Gebraucht von

- [[opencivil.bericht.gliederung]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.formelbaum]]
- [[opencivil.core.kurzform]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.vorgaben]]
- [[opencivil.durchstanzen.flaeche]]
- [[opencivil.durchstanzen.herleitung]]
- [[opencivil.durchstanzen.kennwerte]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.rotation]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.durchstanzen.stufenleisten]]
- [[opencivil.durchstanzen.weg]]
- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.kern]]
- [[opencivil.erdbeben.standort]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.ergebnis]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.uebersicht]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.tragfaehigkeit]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]
- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.gebrauch]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.schub]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.fehlende_bewehrung]]
- [[opencivil.nachweis.groessen]]
- [[opencivil.nachweis.handrechnung]]
- [[opencivil.nachweis.kennzahlen]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.lagennachweis]]
- [[opencivil.nachweis.lastfallnachweis]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.nachweis.qa_holz]]
- [[opencivil.nachweis.qa_holz_kennzahlen]]
- [[opencivil.nachweis.qa_holz_stabilitaet]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.nachweis.qa_schubfluss]]
- [[opencivil.nachweis.qa_stahl]]
- [[opencivil.nachweis.qa_stahl_kennzahlen]]
- [[opencivil.nachweis.qa_stahl_stabilitaet]]
- [[opencivil.nachweis.qa_stahl_werte]]
- [[opencivil.nachweis.qa_verbund]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.resistenzlinie]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.risskraftnachweis]]
- [[opencivil.nachweis.schiefe_biegung]]
- [[opencivil.nachweis.schubwandnachweis]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.spannungsgrenzen]]
- [[opencivil.nachweis.sproedes_versagen]]
- [[opencivil.nachweis.sproedes_versagen_zug]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.nachweis.verformung]]
- [[opencivil.notizbuch.formelseiten]]
- [[opencivil.pfahl.achse]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.innen]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.pfahl.uebersicht]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.aufbau.systemkombinationen]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.werkstoffe]]
- [[opencivil.querschnitt.werkstoffgesetz]]
- [[opencivil.spannungsanalyse.herleitung]]
- [[opencivil.spannungsanalyse.linie]]
- [[opencivil.spannungsanalyse.modul]]
- [[opencivil.spannungsanalyse.platte]]
- [[opencivil.spannungsanalyse.riss]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.spannungsanalyse.schnitt]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.uebersicht]]
- [[opencivil.stuetzmauer.unbewehrt]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.mittel.blechknicken]]
- [[opencivil.verbindungen.mittel.holz_an_holz]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.mittel.krafteinleitung]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_einspannung]]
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
- [[opencivil.verbindungen.nachweise_stoss]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.verbindungen.uebersicht]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.loesungsdaten]]
