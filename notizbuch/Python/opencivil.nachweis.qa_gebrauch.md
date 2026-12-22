---
erzeugt: fbac376c339e
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/qa_gebrauch.py
> Gebrauchsnachweise des gezeichneten Querschnitts.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/qa_gebrauch.py)

## VERANTWORTUNG

Was die Platte unter Gebrauchslast nachweist, am gezeichneten Querschnitt:

* die Stahlspannung – unter quasi-staendiger Einwirkung aus der Rissbreite
  begrenzt, unter haeufiger gegen das Fliessen: derselbe Nachweis wie bei
  der Platte ([[opencivil.nachweis.spannungsbegrenzung#Spannungsbegrenzung|Spannungsbegrenzung]]),
  hier mit den Staeben als Stellen ([[opencivil.nachweis.qa_gebrauch#AnalyseStellen|AnalyseStellen]]);
* die Zwaengung auf Normalkraft, am ganzen Querschnitt
  ([[opencivil.nachweis.qa_gebrauch#ZwaengungNormalkraftQA|ZwaengungNormalkraftQA]]), und auf Biegung, je Richtung
  ([[opencivil.nachweis.qa_gebrauch#ZwaengungBiegungQA|ZwaengungBiegungQA]]).

Die Grenzen sind die der Platte, aus denselben Funktionen
([[opencivil.nachweis.mindestbewehrung#zulaessige_stahlspannung|zulaessige_stahlspannung]],
`f_yd - 80 N/mm²`), und die Woerter, unter denen die Stahlspannungen
erscheinen, aus denselben Grenzen ([[opencivil.nachweis.spannungsbegrenzung|spannungsbegrenzung]]).
Anders ist, woran sie gemessen werden.


## JE STAB

Die Platte haelt je Lage den dicksten Stab gegen die Rissbreite. Hier haelt
jeder gezogene Stab gegen seine eigene Grenze, und massgebend ist der
kleinste Erfuellungsgrad (Benutzer, 2026-10-15) – wie ein Stab zu seiner
Grenze kommt, steht in [[opencivil.nachweis.stabgrenzen]], wie die Ebene
unter Gebrauchslast gefunden wird, in [[opencivil.nachweis.gebrauchsebene]].


## ZWAENGUNG AUF NORMALKRAFT

Es reisst der ganze Querschnitt, und die Bewehrung muss aufnehmen, was der
Beton dabei abgibt (Benutzer, 2026-10-15):

```
t        = min(b; h; t_w)             kleinste Abmessung des Betons, t_w die
                                      duennste Wand, wenn er Waende hat,
                                      wahlweise hoechstens 500 mm
k_t      = 1 / (1 + 0.5 · t)
N_Riss   = Σ A_c · k_t · f_ctm        je Beton
N_s,adm  = Σ A_s,i · sigma_s,adm,i   >=  N_Riss
```

Bei der Platte nimmt jede Lage die Haelfte – zusammen derselbe Gedanke. Die
Risskraft beider steht in [[opencivil.nachweis.rissgroessen]], der Ablauf
am ganzen Querschnitt, den das sproede Versagen unter Zug teilt, in
[[opencivil.nachweis.risskraftnachweis]].
Mit der Begrenzung fuer massige Bauteile zaehlt nur der Beton bis 250 mm vom
Rand, und `t` ist hoechstens 500 mm (SIA 262:2025, 4.4.2.3.7): unter
zentrischem Zug sind alle Raender gezogen ([[opencivil.querschnitt.randzone]]).
Bis 2026-11-14 begrenzte der Schalter nur `t` und liess die ganze Flaeche
stehen – er verlangte damit mehr Bewehrung statt weniger.


## ZWAENGUNG AUF BIEGUNG

Je Richtung wie das sproede Versagen: dasselbe Rissmoment
([[opencivil.nachweis.rissgroessen#rissmoment|rissmoment]]), gehalten gegen
das Moment, bei dem der erste gezogene Stab sein `sigma_s,adm` erreicht –
am gerissenen Querschnitt, praezise, ohne Normalkraft, mit eigenem φ
(Benutzer, 2026-10-15; bis 2026-11-25 elastisch). Die Platte rechnet dasselbe von Hand, mit dem
Hebelarm `d - x/3` und ohne die gedrueckte Bewehrung; hier wirkt sie mit.


## DIE NORM

Beide Zwaengungen begrenzen die Rissbreite beim Erreichen von `f_ct,eff`
(SIA 262:2025, 4.4.2.3.4, Tabelle 17, Zeile 2); gerechnet wird gerissen,
ohne Zug im Beton (4.1.4.1.4), und praezise mit der Parabel – bis
2026-11-25 linear, «elastisch». `t` ist nach 4.4.1.3 die
kleinste Abmessung des Zuggurts, bei Rechtecken unter Biegung `h/3`, bei
Stegen und Platten die duennste Wand ([[opencivil.nachweis.rissgroessen]]).

NACH VORGABE, IN SIA 262:2025 NICHT GEFUNDEN:
`t` aus dem umschreibenden Rechteck bei vollen Formen, die kein Rechteck
sind, die Grenze je Stab und der fiktive Durchmesser. Siehe
`notizbuch/Notizen/TODO.md`.


## EINHEITEN

SI-Basis wie im ganzen Querschnittsmodul; die Zeichnung in mm.

## Inhalt

### _Analysezustand

```python
@dataclass(frozen=True)
class _Analysezustand(Stahlzustand)
```

Dazu der Querschnitt nach der Wahl und je Stab seine Angaben.

- `querschnitt: Querschnitt`
- `staebe: Tuple[Stabangabe, ...]`

### AnalyseStellen

```python
class AnalyseStellen(Stahlspannungsort)
```

Der gezeichnete Querschnitt fuer die Stahlspannung
([[opencivil.nachweis.spannungsbegrenzung#Spannungsbegrenzung|Spannungsbegrenzung]]):
Stellen sind seine Staebe, und jeder gezogene haelt gegen seine eigene
Grenze (siehe Dateikopf). Die Ebene eines Lastfalls traegt N, M_y und M_z
mit gedrehter Nulllinie ([[opencivil.nachweis.gebrauchsebene#gebrauchsebene|gebrauchsebene]]);
«einachsig» bleibt sie waagrecht.

- `messung = T('Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Z…`
- `regel_der_rissbreite = GRENZE_JE_STAB`

#### AnalyseStellen.basis

```python
def basis(self, grenze: Type[Spannungsgrenze]) -> str
```

#### AnalyseStellen.bezuege

```python
def bezuege(self, wahl: Rechenwahl) -> List[Eingabebezug]
```

#### AnalyseStellen.zustand

```python
def zustand(self, e: Eingaben, wahl: Rechenwahl) -> _Analysezustand
```

#### AnalyseStellen.aus_rissbreite

```python
def aus_rissbreite(self, zustand: _Analysezustand, e: Eingaben, p: Protokoll, anforderung: Rissanforderung, basis: str) -> Grenzen
```

#### AnalyseStellen.ebene

```python
def ebene(self, zustand: _Analysezustand, fall: Lastfall) -> Gebrauchsebene
```

#### AnalyseStellen.keine_ebene

```python
def keine_ebene(self, fall: Lastfall) -> str
```

#### AnalyseStellen.begruendung

```python
def begruendung(self, zustand: _Analysezustand, erg: Fallergebnis) -> str
```

#### AnalyseStellen.dehnungsgrenze

```python
def dehnungsgrenze(self, basis: str, werte: Zwischenwerte, erg: Fallergebnis) -> Wert
```

#### AnalyseStellen.protokoll_gesetze

```python
def protokoll_gesetze(self, p: Protokoll, e: Eingaben, zustand: _Analysezustand, wahl: Rechenwahl, basis: str) -> None
```

#### AnalyseStellen.protokoll_verfahren

```python
def protokoll_verfahren(self, p: Protokoll, zustand: _Analysezustand, wahl: Rechenwahl) -> None
```

#### AnalyseStellen.protokoll_einwirkung

```python
def protokoll_einwirkung(self, p: Protokoll, fall: Lastfall, index: str) -> None
```

#### AnalyseStellen.protokoll_ebene

```python
def protokoll_ebene(self, p: Protokoll, werte: Zwischenwerte, zustand: _Analysezustand, grenzen: Grenzen, erg: Fallergebnis) -> None
```

### glieder_im_gleichgewicht

```python
def glieder_im_gleichgewicht(p: Protokoll, analyse: Querschnittsanalyse) -> None
```

Was eine Stahlspannung ueber die Spannglieder sagt: sie tragen im
Gleichgewicht mit, geprueft wird nur der Betonstahl – grau, denn es
fehlt etwas, nichts ist falsch.

### _tabelle_gezogen

```python
def _tabelle_gezogen(p: Protokoll, staebe: Sequence[Stabangabe], grenzen: Grenzen, ebene: Gebrauchsebene) -> None
```

Je Element mit gezogenen Staeben der unguenstigste: Dehnung, Spannung,
Grenze – bei einer verschmierten Linie das Stueck, das seiner Grenze
am naechsten kommt.

### ZwaengungNormalkraftQA

```python
class ZwaengungNormalkraftQA(Normalzwang, Risskraftnachweis)
```

Der ganze Querschnitt reisst: seine Risskraft gegen alle Staebe zusammen,
je Gruppe bis zu ihrer zulaessigen Spannung
([[opencivil.nachweis.risskraftnachweis#Risskraftnachweis|Risskraftnachweis]]).

- `AM_QUERSCHNITT = T('Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe…`
- `SPANNGLIEDER = T('hier nicht mitgezählt – N_Riss gilt ohne Vorspannung, N_s,adm nur …`
- `WIDERSTAND = ('N_s_adm', 'N_{s,adm}', 'N_s,adm')`
- `TITEL_WIDERSTAND = T('Aufnehmbare Risskraft')`
- `REFERENZ_WIDERSTAND = REFERENZ_TABELLE`

#### ZwaengungNormalkraftQA.glieder

```python
def glieder(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte, staebe: Sequence[Stabangabe]) -> List[Tuple[Wert, Wert]]
```

Je Gruppe von Staeben mit derselben Grenze ihre Flaeche und `sigma_s,adm`.

### ZwaengungBiegungQA

```python
class ZwaengungBiegungQA(Biegezwang, Richtungsnachweis)
```

Je Richtung das Rissmoment gegen das Moment, bei dem der erste gezogene
Stab sein `sigma_s,adm` erreicht.

#### ZwaengungBiegungQA.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll)
```

#### ZwaengungBiegungQA._an_der_grenze

```python
def _an_der_grenze(self, q: Querschnitt, staebe: Sequence[Stabangabe], grenzen: Grenzen, M_y: float, M_z: float, M_start: float) -> Optional[Tuple[float, Gebrauchsebene, int]]
```

Das Moment ohne Normalkraft, bei dem der erste gezogene Stab seine
Grenze erreicht – samt Ebene und Stab. `None`, wo auf der gezogenen
Seite des Schwerpunkts kein Stab liegt.

Bleibt alles linear, ist es ein Dreisatz: die Spannungen wachsen mit
dem Moment. Gerechnet wird darum bei `M_start` und beim
gedreisatzten Moment; stimmt es dort nicht, weil der Beton ueber
`f_ck` kommt, sucht Illinois weiter. Eine Ebene, die sich nicht
findet, liegt jenseits der Grenze: der Stahl fliesst dort laengst.


## Konstanten

- `GRENZ_SCHRANKE = 1e-07` – Wann das Moment der Zwaengung auf Biegung gefunden ist: wie nahe der erste gezogene Stab seiner Grenze kommen muss, als Teil von ihr.
- `REFERENZ_SPANNSTAHL = 'SIA 262:2025, 4.4.2.3.10'` – Wo die Norm den Spannstahl in der Rissbreite mitzaehlen laesst: sein Spannungszuwachs gegen die zulaessige Stahlspannung, seine Spannung gegen f_pd.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.suche]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.gebrauchsebene]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.querschnittsloeser]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.risskraftnachweis]]
- [[opencivil.nachweis.schiefe_biegung]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.spannungsgrenzen]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.interaktion]]
- [[opencivil.querschnitt.zugseite]]

## Gebraucht von

- [[opencivil.projekt.aufbau.querschnittsanalyse]]

## Formeln aus diesem Modul

- [[Moment der Bewehrung bei zulässiger Stahlspannung]] · `ZwaengungBiegungQA._protokoll_ansatz`
