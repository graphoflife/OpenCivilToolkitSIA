---
erzeugt: ba7832a5258c
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/nachweis.py
> der Nachweis des Geländebruchs, je Gleitkreis, Gleitpolygon und Suchraster.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/nachweis.py)

## VERANTWORTUNG

Je Gleitkreis und Gleitpolygon von Hand, je Suchraster und je seine
Polygonsuche der Nachweis im Grenzzustand Typ 3 nach SIA 267:2013, 5.2.1
und 5.4.4.1, Gl. (19) ([[opencivil.boeschung.nachweis#Gelaendebruch|Gelaendebruch]]). Er liest den Befund der
Böschung ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund]]) und schreibt
je Gleitkörper seine Lamellen als Tabelle, wie F gefunden ist, und das
Urteil – beim Raster zuerst, was es rechnete und wie die Suche den Kreis
fand, bei seiner Polygonsuche, von wo sie ausging. In der Zusammenfassung
steht der ungünstigste Fall; einer ohne Gleitkörper urteilt nicht – seine
Meldung steht an ihm –, ausser keiner urteilt.

E_d UND R_d:
E_d ist die Summe der Kräfte, die den Gleitkörper treiben: sein Gewicht,
ohne Faktor wie die Raumlast nach Tabelle 1, die Lasten darauf – die
ständigen 1.0-fach, die veränderlichen γ_Q-fach oder, wo es ungünstiger
ist, gar nicht ([[opencivil.boeschung.rechner|rechner]]) –, im Erdbeben die
Ersatzkraft je Lamelle ([[opencivil.boeschung.erdbeben|erdbeben]]) und das Wasser
an seinen Enden: beim Kreis die Scherkräfte längs der Gleitfläche, aus den
Momenten um seinen Mittelpunkt, beim Polygon nach Janbu die waagrechten
Kräfte. ΔR_d ist, was Wände und Anker halten ([[opencivil.boeschung.halt|halt]]).
R_d ist die Summe der Widerstände der Lamellen mit den Bemessungswerten der
Festigkeit, geteilt durch γ_R (5.3.5.1, Gl. (11)) – bei Bishop und Janbu
mit dem F, bei dem der Körper im Gleichgewicht ist. So ist R_d / (E_d −
ΔR_d) = F(X_d) / γ_R: der Faktor, durch den sich die Bemessungswerte der
Festigkeit noch teilen liessen, über γ_R.


## DIE UNENDLICH LANGE BÖSCHUNG

Ihr einziger Fall ist der Hang ([[opencivil.boeschung.unendlich|unendlich]]):
seine Lamelle je Lastfall als Tabelle, E_d = T, R_d = R / γ_R, ΔR_d = 0.


## EINHEITEN

Kräfte in kN je m Böschung, Orte in m, Drücke in kPa.

## Inhalt

### Gleitausgang

```python
@dataclass(kw_only=True)
class Gleitausgang(Fallausgang)
```

Wie ein Fall des Geländebruchs ausging – und welcher.

- `fall: str`

### Gelaendebruch

```python
class Gelaendebruch(Teilnachweis)
```

Siehe Dateikopf.

- `LANGNAME = T('Geländebruch')`
- `ART = 'GB'`
- `FELD = 'gelaendebruch'`
- `TEILE_EINER_FRAGE = True`

#### Gelaendebruch.teilname

```python
def teilname(self, teil: str) -> str
```

#### Gelaendebruch.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Gelaendebruch.ansatz

```python
def ansatz(self, p: Protokoll, befund: Union['Boeschungsbefund', Hangbefund]) -> None
```

Was für jeden Gleitkörper gilt, einmal vor ihnen – für Kreise und
Polygone, wo es sie gibt, oder für den Hang.

#### Gelaendebruch.fall

```python
def fall(self, p: Protokoll, befund: Union['Boeschungsbefund', Hangbefund], fall: 'Fall') -> Gleitausgang
```

Ein Fall unter seinem Namen aufgeschrieben: ein Raster, seine
Polygonsuche, ein Gleitkörper von Hand – oder der Hang.

#### Gelaendebruch.hang

```python
def hang(self, p: Protokoll, befund: Hangbefund, erg: Hangergebnis) -> Gleitausgang
```

Die unendlich lange Böschung: ihre Lamelle je Lastfall, welcher zählt, und das Urteil.

#### Gelaendebruch._urteil

```python
def _urteil(self, p: Protokoll, name: str, gamma_R: float, E: float, R: float, *, titel_E: str, titel_R: str, R_als: Tuple[str, str]=('\\sum R_i', T('Scherwiderstand der Lamellen')), halt: Optional[float]=None) -> Tuple[Vergleich, str]
```

E_d gegen R_d = R / γ_R – mit `halt`, was Wände und Anker halten,
wo es sie gibt: E_d − ΔR_d. Die Werte, das Kriterium und die Zeile
des Erfüllungsgrads, dazu das Urteil als Satz: «R_d = 120.3 kN/m ≥
E_d = 100.0 kN/m». `titel_E` und `titel_R` sagen, woher E und R
kommen, `R_als` Zeichen und Wort von R.

#### Gelaendebruch.raster

```python
def raster(self, p: Protokoll, befund: 'Boeschungsbefund', s: Suchergebnis) -> Gleitausgang
```

Ein Suchraster: was es rechnete, sein ungünstigster Kreis, wie die
Suche weiterging – dann der Kreis, den sie fand, wie einer von Hand.

#### Gelaendebruch.polygonsuche

```python
def polygonsuche(self, p: Protokoll, befund: 'Boeschungsbefund', s: Polygonsuchergebnis) -> Gleitausgang
```

Die Polygonsuche eines Rasters: von welchem Kreis sie ausging und wie
sie weiterging – dann das Gleitpolygon, das sie fand, wie eines von Hand.

#### Gelaendebruch._gleitkoerper

```python
def _gleitkoerper(self, p: Protokoll, befund: 'Boeschungsbefund', k: 'Gleitergebnis') -> Gleitausgang
```

Ein Gleitkreis oder Gleitpolygon gerechnet und aufgeschrieben: wo es liegt, Lamellen, Urteil.

### _schnittansatz

```python
def _schnittansatz(p: Protokoll, befund: 'Boeschungsbefund', beben: bool) -> None
```

Die Formeln der gezeichneten Böschung: ihrer Gleitkreise und
Gleitpolygone, wo es sie gibt, der Lasten, des Erdbebens, der Wände und
Anker – `beben`: mit Erdbeben.

### _kreisansatz

```python
def _kreisansatz(p: Protokoll, verfahren: Lamellenverfahren, beben: bool) -> None
```

Die Formeln der Gleitkreise: was treibt und das gewählte Verfahren – `beben`: mit Erdbeben.

### _bebenansatz

```python
def _bebenansatz(p: Protokoll) -> None
```

Wie das Erdbeben an einer Lamelle zählt – einmal vor den Gleitkörpern.

### _haltansatz

```python
def _haltansatz(p: Protokoll, anker: Sequence, waende: Sequence) -> None
```

Wie Anker und Wände halten – einmal vor den Gleitkörpern, wo es sie gibt.

### _haltetext

```python
def _haltetext(k: Gleitkoerper, h: Haltekraft) -> str
```

Was eine Wand oder ein Anker dem Gleitkörper `k` entgegenhält, als Satz – oder, warum nichts.

### _ankertext

```python
def _ankertext(k: Gleitkoerper, h: Ankerhalt) -> str
```

Was ein Anker hält: R_d, wo die Gleitfläche ihn kreuzt, welcher Teil zählt und ΔR_d.

### _wandtext

```python
def _wandtext(h: Wandhalt) -> str
```

Was eine Wand hält: wo die Gleitfläche sie kreuzt, wie sie als Dübel bricht und ΔR_d.

### _lastfaelle

```python
def _lastfaelle(k: 'Gleitergebnis', rechner: 'Rechner') -> str
```

Wie sicher der Gleitkörper in jedem Lastfall ist – ohne und im
Erdbeben, je mit und ohne die veränderlichen Lasten, wo es sie gibt –
und welcher zählt: «Vier Lastfälle – ohne Erdbeben, mit den
veränderlichen Lasten γ_Q-fach: F = 1.51; …».

### _lage

```python
def _lage(f: Gleitflaeche) -> str
```

Wo die Gleitfläche liegt: Mittelpunkt und Radius des Kreises, die Punkte des Polygonzugs.

### _wasser

```python
def _wasser(k: Gleitkoerper, w: Wasserdruck) -> str
```

Was das Wasser an einem Ende des Gleitkörpers tut – beim Kreis mit seinem Hebelarm.

### _treibend

```python
def _treibend(k: Gleitkoerper, beben: bool) -> str
```

Woher die treibenden Kräfte kommen: aus welchen Spalten der Tabelle, und das Wasser.

### lamellentabelle

```python
def lamellentabelle(k: Gleitkoerper, s: Sicherheit) -> tuple
```

Kopf und Zeilen der Lamellen: wo, wie breit und geneigt, was sie wiegen
und tragen, die Festigkeit an ihrer Sohle – V und u nur, wo es sie gibt,
V mit den veränderlichen Lasten im Lastfall von `s`, m_α nur bei
Bishop, n_α nur bei Janbu; im Erdbeben dazu die Ersatzkraft A und, beim
Kreis, was sie treibt. Die letzte Zeile summiert.

### _grenzen

```python
def _grenzen(p: Protokoll, s: Sicherheit) -> None
```

Was an den Grenzen der Formeln geschah – und wie Bishop und Janbu ihr F fanden.

### _lamellen

```python
def _lamellen(nummern: List[int]) -> str
```

«Lamelle 3» oder «den Lamellen 1, 2 und 7».

### _auskunft

```python
def _auskunft(k: 'Gleitergebnis', veraenderliche: bool) -> str
```

Was F mit charakteristischen Werten ist und, beim Kreis, nach dem
anderen Verfahren – zur Auskunft. Im Erdbeben bleiben die Lasten, wie
sie im Nachweis zählen.

### _kn

```python
def _kn(kraft: float) -> str
```

Eine Kraft in kN/m auf eine Stelle, mit echtem Minus.


## Konstanten

- `SUCHE = T('Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Krei…` – Wie die Suche weitergeht, in eigenen Worten – nach Vorgabe, nicht nachgeschlagen.
- `POLYGONSUCHE = T('Die Suche verschob dann mit einem Simplex wie beim Kreis beide End…` – Wie die Polygonsuche weitergeht – ebenso.
- `KAP_FELLENIUS = 'Buch, Kap. 9.1.3'` – Wo die Formeln der Verfahren stehen.
- `KAP_BISHOP = 'Buch, Kap. 9.1.5'`
- `KAP_JANBU = 'Buch, Kap. 9.1.6'`
- `ERKLAERUNG = T('Ein Gleitkörper auf einem Kreis dreht sich um dessen Mittelpunkt; …` – Wie sich ein Gleitkörper bewegt und wann er hält – ein Text für jede Böschung, ob mit Kreisen, Polygonen oder beiden: so steht er unter den verwendeten Formeln nur einmal.
- `OHNE_F0 = T('Den Korrekturfaktor f_0 nach Bild 9.1.16 des Buchs, der abschätzt,…` – Was das Werkzeug an Janbu weglässt – nach Vorgabe, nicht nachgeschlagen.
- `ZAHLWORT = {2: T('Zwei'), 3: T('Drei'), 4: T('Vier')}` – Wie viele Lastfälle, als Wort.

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.polygonsuche]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.projekt.aufbau.boeschung]]

## Formeln aus diesem Modul

- [[Erdwiderstand vor einer Wand im Geländebruch]] · `_haltansatz`
- [[Ersatzkraft einer Lamelle im Erdbeben]] · `_bebenansatz`
- [[Geländebruch, Grenzzustand Typ 3]] · `Gelaendebruch.ansatz`
- [[Scherwiderstand längs der Gleitfläche]] · `Gelaendebruch._urteil`
- [[Sicherheit eines Gleitkreises nach Bishop]] · `_kreisansatz`
- [[Sicherheit eines Gleitkreises nach Fellenius]] · `_kreisansatz`
- [[Sicherheit eines Gleitpolygons nach Janbu]] · `_schnittansatz`
- [[Tragwiderstand eines Ankers im Geländebruch]] · `_haltansatz`
- [[Treibende Kräfte eines Gleitkreises]] · `_kreisansatz`
- [[Treibende Kräfte eines Gleitpolygons]] · `_schnittansatz`
- [[Widerstand einer Wand im Geländebruch]] · `_haltansatz`
