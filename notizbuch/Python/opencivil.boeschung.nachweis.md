---
erzeugt: 819cd208d626
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/nachweis.py
> der Nachweis des Geländebruchs, je Gleitkreis und Suchraster.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/nachweis.py)

## VERANTWORTUNG

Je Gleitkreis von Hand und je Suchraster der Nachweis im Grenzzustand Typ 3
nach SIA 267:2013, 5.2.1 und 5.4.4.1, Gl. (19) ([[opencivil.boeschung.nachweis#Gelaendebruch|Gelaendebruch]]). Er
liest den Befund der Böschung ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund]])
und schreibt je Kreis seine Lamellen als Tabelle, wie F gefunden ist, und
das Urteil – beim Raster zuerst, was es rechnete und wie die Suche den
Kreis fand. In der Zusammenfassung steht der ungünstigste Fall; ein Kreis,
der keinen Gleitkörper schneidet, und ein Raster, in dem keiner zählt,
urteilen nicht – ihre Meldung steht rot an ihnen –, ausser keiner urteilt.

E_d UND R_d:
E_d ist die Summe der Scherkräfte, die den Gleitkörper längs der
Gleitfläche treiben: sein Gewicht, ohne Faktor wie die Raumlast nach
Tabelle 1, und das Wasser an seinen Enden. R_d ist die Summe der
Scherwiderstände längs der Gleitfläche mit den Bemessungswerten der
Festigkeit, geteilt durch γ_R (5.3.5.1, Gl. (11)) – bei Bishop mit dem F,
bei dem der Körper im Gleichgewicht ist. So ist R_d / E_d = F(X_d) / γ_R:
der Faktor, durch den sich die Bemessungswerte der Festigkeit noch teilen
liessen, über γ_R. ΔR_d, was Wand und Anker tragen, gibt es noch nicht.


## EINHEITEN

Kräfte in kN je m Böschung, Orte in m, Drücke in kPa.

## Inhalt

### Kreisausgang

```python
@dataclass(kw_only=True)
class Kreisausgang(Fallausgang)
```

Wie ein Gleitkreis ausging – und welcher.

- `kreis: str`

### Gelaendebruch

```python
class Gelaendebruch(Teilnachweis)
```

Siehe Dateikopf.

- `LANGNAME = 'Geländebruch'`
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
def ansatz(self, p: Protokoll, befund: 'Boeschungsbefund') -> None
```

Was für jeden Kreis gilt, einmal vor ihnen.

#### Gelaendebruch.kreis

```python
def kreis(self, p: Protokoll, befund: 'Boeschungsbefund', k: 'Kreisergebnis') -> Kreisausgang
```

Ein Gleitkreis von Hand gerechnet und aufgeschrieben.

#### Gelaendebruch.raster

```python
def raster(self, p: Protokoll, befund: 'Boeschungsbefund', s: Suchergebnis) -> Kreisausgang
```

Ein Suchraster: was es rechnete, sein ungünstigster Kreis, wie die
Suche weiterging – dann der Kreis, den sie fand, wie einer von Hand.

#### Gelaendebruch._gleitkreis

```python
def _gleitkreis(self, p: Protokoll, befund: 'Boeschungsbefund', k: 'Kreisergebnis') -> Kreisausgang
```

Ein Gleitkreis gerechnet und aufgeschrieben: Mittelpunkt, Lamellen, Urteil.

### lamellentabelle

```python
def lamellentabelle(k: Gleitkoerper, s: Sicherheit) -> tuple
```

Kopf und Zeilen der Lamellen: wo, wie breit und geneigt, was sie wiegen
und tragen, die Festigkeit an ihrer Sohle – V und u nur, wo es sie gibt,
m_α nur bei Bishop. Die letzte Zeile summiert.

### _grenzen

```python
def _grenzen(p: Protokoll, s: Sicherheit) -> None
```

Was an den Grenzen der Formeln geschah – und wie Bishop sein F fand.

### _lamellen

```python
def _lamellen(nummern: List[int]) -> str
```

«Lamelle 3» oder «den Lamellen 1, 2 und 7».

### _auskunft

```python
def _auskunft(k: 'Kreisergebnis') -> str
```

Was F mit charakteristischen Werten und nach dem anderen Verfahren ist – zur Auskunft.

### _m

```python
def _m(x: float) -> str
```

Eine Koordinate in m im Text, mit echtem Minus: «x = −0.02».


## Konstanten

- `SUCHE = f'Von dort suchte ein Simplex nach Nelder und Mead weiter: vier Kreis…` – Wie die Suche weitergeht, in eigenen Worten – nach Vorgabe, nicht nachgeschlagen.
- `KAP_FELLENIUS = 'Buch, Kap. 9.1.3'` – Wo die Formeln der Verfahren stehen.
- `KAP_BISHOP = 'Buch, Kap. 9.1.5'`

## Braucht

- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.projekt.aufbau.boeschung]]

## Formeln aus diesem Modul

- [[Geländebruch, Grenzzustand Typ 3]] · `Gelaendebruch.ansatz`
- [[Scherwiderstand eines Gleitkreises]] · `Gelaendebruch._gleitkreis`
- [[Sicherheit eines Gleitkreises nach Bishop]] · `Gelaendebruch.ansatz`
- [[Sicherheit eines Gleitkreises nach Fellenius]] · `Gelaendebruch.ansatz`
- [[Treibende Kräfte eines Gleitkreises]] · `Gelaendebruch.ansatz`
