---
erzeugt: 6350769c5230
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/frueher.py
> der Uebergang 0 → 1: Dateien von vor dem 2026-12-04.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/frueher.py)

## VERANTWORTUNG

Bis 2026-12-04 trug eine Projektdatei keine Datenfassung, und alte
Speicherstaende mussten nicht weiter gehen (Benutzer, 2026-10-11). Wo sich
eine alte Angabe ohne Rueckfrage in die neue Form bringen liess und dasselbe
rechnete, las das Projekt sie trotzdem. Das ist seither der Uebergang
0 → 1 ([[opencivil.projekt.frueher#bis_datenfassung_1|bis_datenfassung_1]], [[opencivil.projekt.datenfassung|datenfassung]]):
ein einzelnes Projekt, wie bis 2026-11-20 gespeichert, wird eine Mappe mit
ihm, und jedes Projekt kommt durch die Umbauten unten. Vor dem strengen
Lesen nehmen sie heraus, was alt ist; danach setzen sie es in der neuen Form
ein – mit denselben Methoden, mit denen man ein Projekt in Python baut, und
mit einem Satz je Umbau, was er angepasst hat.

Damit liest der Uebergang mit dem Code von heute: er darf nur der letzte
sein ([[opencivil.projekt.datenfassung#Uebergang|mit_heutigem_code]]).


## DAS WASSER (2026-11-27)

Bis dahin hatten Grundbruch und Pfahl je eine Zahl `gamma_w`, die Raumlast
des Grundwassers, mit 10 kN/m³ als Vorgabe. Seither waehlen sie eine
Fluessigkeit aus den Materialien (`wasser`, [[opencivil.material.fluessigkeit]]).


## DIE SPANNUNGEN DER SPANNGLIEDER (2026-11-27)

Bis dahin hatte ein Spannglied die Spannungen `sigma_p0` und
`sigma_pinf` in N/mm², leer die Vorgabe. Seither die Faktoren
`anteil_p0` und `anteil_pinf` ([[opencivil.projekt.spannglieder]]).
Eine leere Spannung wird die Vorgabe ihres Faktors, eine Zahl der Faktor,
der sie ergibt – mit f_pk des Spannstahls, wie die Datei ihn nennt
([[opencivil.projekt.frueher#spannungen_als_faktoren|spannungen_als_faktoren]]). So rechnet das Glied wie zuvor, auch wo
der Faktor dann 0.7258… heisst.


## DER UMRECHNUNGSFAKTOR EINES PFAHLS (2026-11-27)

Bis dahin war η_a eines Pfahls immer eine Zahl von Hand, Vorgabe 0.7.
Seither waehlt ein Schalter (`umrechnung`), ob η_a der Grenzwert der
Grundlage ist oder von Hand kommt; neu angelegt aus der Grundlage. Ein Pfahl
ohne den Schalter behaelt seine Zahl von Hand, wo sie vom Grenzwert
abweicht, sonst nimmt er den Grenzwert – so rechnet er wie zuvor
([[opencivil.projekt.frueher#umrechnung_setzen|umrechnung_setzen]]).


## DIE WAENDE EINES GEBAEUDES (2026-11-27)

Bis dahin trug ein Gebaeude im Erdbeben Waende (`waende`): je eine
Querschnittsanalyse, `n` gleiche in der Lage 0 oder 90 Grad, mit ihrem
η_EI, ueber die ganze Hoehe; die Grundschwingzeit aus den Waenden hiess
`waende`. Seither nimmt jedes Geschoss einen Kern – eine Analyse mit
allen Waenden, wie sie im Grundriss liegen – und sein η_EI; die
Grundschwingzeit heisst `kern` ([[opencivil.projekt.erdbeben]]). Die
Waende werden ein Kern ([[opencivil.projekt.frueher#kern_einsetzen|kern_einsetzen]]): eine neue Analyse, darin
jede Wand `n` mal, die in 90 Grad gedreht, nebeneinander und 1 m
auseinander. So bleiben sie getrennte Teile, jeder zaehlt um seinen eigenen
Schwerpunkt wie zuvor jede Wand, und das Gebaeude rechnet wie zuvor – nur
zaehlt eine Analyse aus getrennten Polygonen nun auch je Teil, wie in jedem
Kern. Jedes Geschoss nimmt ihn mit dem η_EI der Waende. Waende ohne Analyse
fallen weg: sie trugen nichts bei. Verschiedene η_EI, eine Analyse, die es
nicht gibt, oder eine Wand, die sich nicht lesen laesst, gehen nicht ohne
Rueckfrage in einen Kern: die Datei meldet sich dann beim Lesen.


## DIE TRAEGER EINER DECKE (2026-11-27)

Bis dahin hiessen sie Unterzuege: die Liste `unterzuege`, die Kennungen
`U1`, `U2` … Seither heissen sie `traeger` und `T1`, `T2` …, denn
ein Traeger kann auch ein Ueberzug sein ([[opencivil.projekt.decke]]).
Jede Decke bekommt die neuen Namen, auch ein Bild, das in einem Traeger
schneidet, und die Zaehlung ihrer Kennungen: ein geloeschter `U5` heisst
danach `T5` und kommt so wenig wieder wie zuvor
([[opencivil.projekt.frueher#traeger_umbenennen|traeger_umbenennen]]). Eine Kennung, die es in der Decke schon gibt,
nimmt keiner: der Traeger behaelt dann seine alte.


## DIE RICHTUNGEN EINER DECKENPLATTE (2026-11-26)

Bis dahin trug jede Platte einer Decke in `richtung_1` und `richtung_2`,
mit 0° und 90° als Vorgabe. Seither waehlt ein Schalter
(`richtungen_von_hand`), ob sie die Richtungen selbst entlang ihrer
Raender legt – neu angelegt so ([[opencivil.decke.richtungen]]) – oder
ob sie von Hand kommen. Eine Platte ohne den Schalter legt sie mit 0° und
90°, der Vorgabe von damals, nun selbst; andere Winkel behaelt sie von Hand
([[opencivil.projekt.frueher#richtungen_setzen|richtungen_setzen]]). Bis 2026-12-10 setzte den Schalter still der
Leser, bei jedem Lesen (`DeckenplatteEintrag.ergaenzt`).

## Inhalt

### gamma_w_heraus

```python
def gamma_w_heraus(roh: Any) -> Tuple[Any, List[Alt]]
```

`roh` ohne die Zahlen `gamma_w`, dazu je Eintrag, der eine hatte, wo
er steht und welche. Was keine Zahl ist, bleibt stehen und meldet sich
beim Lesen.

### wasser_einsetzen

```python
def wasser_einsetzen(projekt: Projekt, alte: List[Alt]) -> List[str]
```

Je Zahl eine Fluessigkeit, die so viel wiegt: zu 10 kN/m³, der Vorgabe
von damals, das Wasser – das des Projekts, wenn es schon eines hat –,
zu einer anderen eine eigene Fluessigkeit mit der Dichte dazu. Jeder
Eintrag nimmt die seine; so rechnet die Datei wie zuvor. Je Eintrag ein
Satz, welche.

### _alt

```python
def _alt(eintrag: Any) -> bool
```

Ob ein Eintrag noch eine Zahl `gamma_w` hat und keine Fluessigkeit.

### umrechnung_setzen

```python
def umrechnung_setzen(roh: Any) -> Tuple[Any, List[str]]
```

`roh` mit dem Schalter η_a an jedem Pfahl, der keinen hat – siehe
Dateikopf –, und je Pfahl ein Satz, wie er steht.

### _umrechnung

```python
def _umrechnung(pfahl: Any) -> Any
```

Ein Pfahl mit dem Schalter – `pfahl` selbst, wo er ihn schon hat oder
die Grundlage keine ist: das meldet dann das Lesen.

### spannungen_als_faktoren

```python
def spannungen_als_faktoren(roh: Any) -> Tuple[Any, List[str]]
```

`roh` mit Faktoren statt der Spannungen der Spannglieder – siehe
Dateikopf –, und je Glied mit einer Spannung als Zahl ein Satz, welcher
Faktor sie ist. Was sich nicht umrechnen laesst, weil der Spannstahl
fehlt oder eine Spannung keine Zahl ist, bleibt stehen und meldet sich
beim Lesen.

### _faktorsatz

```python
def _faktorsatz(alt: Any, neu: Any) -> str
```

Was aus den Spannungen eines Glieds geworden ist – leer, wo keine eine Zahl war.

### _zugfestigkeiten

```python
def _zugfestigkeiten(materialien: Any) -> Dict[str, float]
```

Je Spannstahl der Datei sein f_pk in N/mm²: ueberschrieben, abgewichen oder der Sorte.

### _faktoren

```python
def _faktoren(glied: Any, f_pk: Mapping[str, float]) -> Any
```

Ein Glied mit Faktoren statt Spannungen – `glied` selbst, wo das nicht geht.

### traeger_umbenennen

```python
def traeger_umbenennen(roh: Any) -> Tuple[Any, List[str]]
```

`roh` mit Traegern statt Unterzuegen in jeder Decke – siehe
Dateikopf –, und je Decke mit Unterzuegen ein Satz, wie sie nun heissen;
eine ohne sagt nichts.

### _traeger

```python
def _traeger(decke: Any) -> Tuple[Any, Dict[str, str]]
```

Eine Decke mit `traeger` statt `unterzuege`, dazu die neuen Namen
der Kennungen – `decke` selbst, wo sie keine solche Liste hat oder
schon beide: das meldet dann das Lesen.

### richtungen_setzen

```python
def richtungen_setzen(roh: Any) -> Tuple[Any, List[str]]
```

`roh` mit dem Schalter der Richtungen an jeder Deckenplatte, die keinen
hat – siehe Dateikopf –, und je Platte ein Satz, wie er steht.

### _richtungen

```python
def _richtungen(platte: Any) -> Any
```

Eine Platte mit dem Schalter – `platte` selbst, wo sie ihn schon hat
oder ein Winkel keine Zahl ist: das meldet dann das Lesen.

### _winkel

```python
def _winkel(platte: Mapping[str, Any]) -> Tuple[Any, Any]
```

Die Richtungen einer Platte von frueher, ohne Angabe die Vorgabe von damals.

### _richtungssatz

```python
def _richtungssatz(platte: Mapping[str, Any]) -> str
```

Wie der Schalter einer Platte von frueher steht und was er heisst.

### waende_heraus

```python
def waende_heraus(roh: Any) -> Tuple[Any, List[Waende]]
```

`roh` ohne die Waende der Gebaeude, mit `kern` statt `waende` als
Grundschwingzeit und dem η_EI der Waende in jedem Geschoss, dazu je
Gebaeude mit Waenden, wo es steht, welche eine Analyse haben und wie
viele keine – siehe Dateikopf. Gehen die Waende eines Gebaeudes nicht
ohne Rueckfrage in einen Kern, sagt ein Fehler, warum ([[opencivil.projekt.frueher#_waende|_waende]]).

### _waende

```python
def _waende(gebaeude: Any, analysen: AbstractSet[Any]) -> Optional[Tuple[Any, List[Wand], int]]
```

Das gemeinsame η_EI der Waende eines Gebaeudes, je Wand mit Analyse,
was der Kern von ihr braucht, und wie viele keine haben – `None`, wo
es keine Waende hat. Gehen sie nicht ohne Rueckfrage in einen Kern –
verschiedene η_EI, eine Analyse, die es nicht gibt –, sagt ein Fehler,
warum: die Datei geht dann nicht auf.

### kern_einsetzen

```python
def kern_einsetzen(projekt: Projekt, alte: List[Waende]) -> List[str]
```

Je Gebaeude mit Waenden von frueher ein Kern aus ihnen, den jedes
Geschoss nimmt – eine neue Analyse «Kern …» mit dem Namen des
Gebaeudes, siehe Dateikopf –, und je Gebaeude die Saetze, was aus
seinen Waenden geworden ist.

### _kopieren

```python
def _kopieren(wand: QuerschnittsanalyseEintrag, kern: QuerschnittsanalyseEintrag, gedreht: bool, links: float) -> float
```

Polygone, Staebe und Stablinien einer Wand in den Kern – um 90 Grad
gedreht, wo sie so lag, rechts von `links` und unten auf z = 0. Gibt
zurueck, wo sie rechts endet, in mm.

### _ohne

```python
def _ohne(felder: Mapping[str, Any], *weg: str) -> Dict[str, Any]
```

Die Felder eines Elements ohne seine Kennung und ohne `weg`.

### bis_datenfassung_1

```python
def bis_datenfassung_1(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang 0 → 1 ([[opencivil.projekt.datenfassung|datenfassung]]): eine Datei
von vor dem 2026-12-04, wie sie bis dahin aufging. Ein einzelnes
Projekt, wie bis 2026-11-20 gespeichert, wird eine Mappe mit ihm; jedes
Projekt kommt durch die Umbauten oben. Je Umbau ein Satz, mit dem
Projekt davor: «Projekt 'Halle', Grundbruch 'A': statt γ_w …».

### _projekt

```python
def _projekt(roh: Any) -> Tuple[Any, List[str]]
```

Ein Projekt von vor dem 2026-12-04 in der Form der Datenfassung 1, mit
den Saetzen seiner Umbauten – `roh` selbst, wo es keinen braucht.
Setzt einer etwas ins gelesene Projekt ein, wird es einmal gelesen und
neu geschrieben. Laesst es sich nicht lesen, bleibt es, wie die Umbauten
es lassen: das Lesen der Mappe meldet den Fehler dann mit seinem Ort.


## Konstanten

- `_MIT_WASSER = ('grundbrueche', 'pfaehle')` – Die Listen, deren Eintraege bis 2026-11-27 ein `gamma_w` hatten.
- `Alt = Tuple[str, int, float]` – Wo ein Eintrag mit einer alten Zahl stand: Liste, Stelle, Zahl in kN/m³.
- `_ETA_A_BIS_DAHIN = 0.7` – η_a eines Pfahls ohne Zahl in der Datei, bis 2026-11-27.
- `_SPANNUNGEN = ('sigma_p0', 'sigma_pinf')` – Was ein Spannglied bis 2026-11-27 statt seiner Faktoren hatte.
- `_ZEICHEN = (('sigma_p0', 'anteil_p0', 'σ_p0', 'σ_p0/f_pk'), ('sigma_pinf', 'ante…` – Je Spannung von frueher ihr Faktor und wie beide in einem Satz heissen.
- `_RICHTUNGEN_BIS_DAHIN = (0.0, 90.0)` – Die Richtungen einer Deckenplatte ohne Angabe, bis 2026-11-26.
- `_ABSTAND = 1000.0` – So weit liegen die Waende von frueher im Kern auseinander, in mm: sie beruehren sich nicht und bleiben getrennte Teile.
- `Wand = Tuple[str, bool, int]` – Je Wand von frueher mit Analyse: deren Kennung, ob sie um 90 Grad gedreht lag, und wie oft sie zaehlte.
- `Waende = Tuple[int, List[Wand], int]` – Ein Gebaeude mit Waenden von frueher: seine Stelle in der Liste, seine Waende mit Analyse und wie viele ohne wegfallen.
- `VERBLEIB = (('^(?!projekte\\[)', 'projekte[0].'), ('\\.(grundbrueche|pfaehle)\\[…` – Wohin ein Wert einer Datei von vor dem 2026-12-04 geht, wo nicht an dieselbe Stelle – fuer [[opencivil.projekt.datenfassung#Uebergang|verbleib]]. Ein einzelnes Projekt wird das erste der Mappe; die Werte, die die Umbauten oben umrechnen oder weglassen, bleiben nicht, und ihre Saetze sagen es; die Unterzuege einer Decke heissen Traeger, ihre Zaehlung U wird die der Traeger.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.material.basis]]
- [[opencivil.material.fluessigkeit]]
- [[opencivil.material.spannstahl]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.spannglieder]]
- [[opencivil.querschnitt.spannglieder]]

## Gebraucht von

- [[opencivil.projekt.datenfassung]]
