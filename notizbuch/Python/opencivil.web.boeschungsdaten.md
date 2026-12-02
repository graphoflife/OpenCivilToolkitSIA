---
erzeugt: a1b2dd37e2e5
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/boeschungsdaten.py
> was die Oberflaeche von einer Boeschung zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/boeschungsdaten.py)

## VERANTWORTUNG

Aus dem Befund einer Boeschung die Daten ihrer Zeichnung ([[opencivil.web.boeschungsdaten#uebersicht|uebersicht]]):
ihre Meldungen, ob sie rechnet, die Flaechen ihrer Schichten – wie weit
eine Schicht hinunter reicht, weiss der Kern
([[opencivil.boeschung.modell#Boeschung.flaechen|flaechen]]); die Seite fuellt
sie nur – und je Gleitkreis und Gleitpolygon sein Gleitkoerper als
Linienzug mit den Grenzen seiner Lamellen, F und der Erfuellungsgrad; je
Suchraster das kleinste F jedes Mittelpunkts, die Isolinien dazu, der Kreis,
den die Suche fand, und das Gleitpolygon seiner Polygonsuche; je
ausgeschlossener Kreis der Umriss seines Gleitkoerpers; je Last das Gelaende
unter ihr – sie liegt auf ihm, wo immer ihre Enden gezeichnet sind. Als
unendlich lange Boeschung statt all dessen nur, wie sicher ihr Hang ist
([[opencivil.web.boeschungsdaten#_hang|_hang]]). Dazu der Teil des Katalogs, den nur die Boeschung braucht
([[opencivil.web.boeschungsdaten#katalog|katalog]]). Die Linien, Mittelpunkte, Waende und Anker zeichnet die
Oberflaeche nach dem Projekt, die Skizze des Hangs nach seinen Feldern.


## EINHEITEN

In m, wie im Zeichenfenster.

## Inhalt

### zeichnung

```python
def zeichnung(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung einer Böschung unter ihre Linien legt – auch wenn sie nicht rechnet.

### uebersicht

```python
def uebersicht(befund: Union[Boeschungsbefund, Hangbefund, None]) -> Dict[str, Any]
```

`bereit`: ob die Böschung rechnet; `meldungen` je ``{text, elemente,
fehler, unfertig}`, auch die der Kreise; `flaechen` je `{schicht,
ecken}` mit den Ecken in m, gefüllt bis `unten`` – leer, solange sich
die Linien nicht lesen lassen; `koerper` je Gleitkreis und
Gleitpolygon mit Gleitkörper ([[opencivil.web.boeschungsdaten#_koerper|_koerper]]), `raster` je
Suchraster ([[opencivil.web.boeschungsdaten#_raster|_raster]]) und
`skala` `[von, bis]` ihrer Farben, für alle dieselbe: vom kleinsten F
bis zum [[opencivil.web.boeschungsdaten#Konstanten|SKALA]]-fachen, höchstens zum grössten – None ohne zwei
verschiedene Werte; `ausgeschlossen` je ausgeschlossener Kreis mit
Gleitkörper `{name, umriss}`; `hang` nur als unendlich lange
Böschung ([[opencivil.web.boeschungsdaten#_hang|_hang]]), dann alles Gezeichnete leer. Ohne Befund ist
alles leer.

### _hang

```python
def _hang(befund: Hangbefund) -> Optional[Dict[str, Any]]
```

Wie sicher der Hang ist – None, solange er nicht rechnet: `F` mit
Bemessungswerten, `grad` = F / γ_R und ob er `erfuellt` ist, `F_k`
mit charakteristischen Werten im selben Lastfall, und `massgebend`, in
welchem Lastfall er zählt, in Worten – None, wo es nur einen gibt. Etwas
treibt ihn immer: er ist geneigt, und sein Boden wiegt.

### _last

```python
def _last(b: Boeschung, l: Last) -> Dict[str, Any]
```

Eine Last: `name` und `linie`, das Gelände unter ihr von links nach
rechts, in m, so weit der Schnitt reicht – leer neben ihm.

### _koerper

```python
def _koerper(befund: Boeschungsbefund, k: Gleitergebnis) -> Dict[str, Any]
```

Ein Gleitkreis oder Gleitpolygon mit Gleitkörper: `name`; beim Kreis
`mitte` und `r` in m, beim Polygon None; `linie`, die Gleitfläche
als Linienzug von ihrem linken Ende zum rechten, in m; `lamellen`, die
Grenzen zwischen ihnen je `[x, y unten, y oben]`; `F` nach dem
Verfahren mit Bemessungswerten – None, wo nichts treibt oder Wände und
Anker allein halten (`gehalten`) –, `grad` = F / γ_R und ob er
`erfuellt` ist; `halt` je Wand und Anker, die ihn halten, ``{name,
ort, delta_R}` mit `ort``, wo die Gleitfläche sie kreuzt, in m, und
ΔR_d in kN/m; `massgebend`, in welchem Lastfall er zählt, in Worten
– None im ersten, ohne Erdbeben und mit allen Lasten.

### _linie

```python
def _linie(k: Gleitkoerper) -> List[List[float]]
```

Die Gleitfläche als Linienzug, in m – der Bogen eines Kreises aus [[opencivil.web.boeschungsdaten#Konstanten|BOGENSTUECKE]] Stücken.

### _umriss

```python
def _umriss(b: Boeschung, k: Gleitkoerper) -> List[List[float]]
```

Der Umriss eines Gleitkörpers: seine Gleitfläche, dann das Gelände
zurück, in m – mit seinen Enden im Gelände, auch über einem senkrechten
Stück der Gleitfläche.

### _endlich

```python
def _endlich(werte: List[List[Optional[float]]]) -> List[List[Optional[float]]]
```

Die Werte eines Rasters, None auch, wo nichts treibt.

### _raster

```python
def _raster(befund: Boeschungsbefund, s: Suchergebnis, werte: List[List[Optional[float]]], skala: Optional[List[float]]) -> Dict[str, Any]
```

Ein Suchraster: `name`; `text`, was es rechnet und wie viele Kreise
zählen; `punkte` die Mittelpunkte `[j][i]` in m und `werte` je
das kleinste F seiner Radien – None, wo keiner zählt oder nichts
treibt; `isolinien` je Stufe der `skala` `{F, linien}`;
`kreis`, den die Suche fand, wie bei [[opencivil.web.boeschungsdaten#_koerper|_koerper]] – None, wo
keiner zählt –, ebenso `polygon`, das Gleitpolygon seiner
Polygonsuche; `ausschluss` `{mitte, r}`,
der Gleitkreis, der ihn ausschliesst
([[opencivil.boeschung.suche#ausschliessend|ausschliessend]]) – None, wo keiner taugt;
`rand`: ob der ungünstigste Kreis des Rasters an dessen Rand liegt.

### _unten

```python
def _unten(b: Boeschung) -> float
```

Bis wohin das Bild die unterste Schicht füllt, in m – siehe [[opencivil.web.boeschungsdaten#Konstanten|UNTEN_ANTEIL]].

### katalog

```python
def katalog() -> Dict[str, Any]
```

Womit die Kennungen der Teile beginnen, je Liste, welche Werte ein Boden
je Verhalten liest – die Felder einer Schicht in der Seitenleiste –,
welche Verfahren es für einen Kreis gibt – ein Polygon rechnet nach
Janbu –, die Stellungen der Schalter einer Last und einer Wand,
welche Werte eine Wand je Widerstand liest, die Stellungen der
Schalter des Erdbebens: ob mit Erdbeben, und q_a – Zone, Baugrund und
Bauwerksklasse wählt man wie im Erdbeben eines Gebäudes –, die Arten
einer Böschung und ob Wasser im Hang strömt.


## Konstanten

- `UNTEN_ANTEIL = 0.25` – Wie weit das Bild die unterste Schicht unter den tiefsten Punkt der Zeichnung füllt: ein Viertel ihrer Höhe, mindestens 2 m – nur fürs Auge.
- `UNTEN_MINDESTENS = 2.0`
- `BOGENSTUECKE = 48` – Aus wie vielen Strecken das Bild einen Bogen zeichnet.
- `SKALA = 2.0` – Bis wohin die Farben der Raster reichen: zum Doppelten des kleinsten F – nur fürs Auge.
- `LEER = {'unten': None, 'flaechen': [], 'koerper': [], 'raster': [], 'skala':…` – Was die Zeichnung einer Böschung bekommt, solange es nichts Gezeichnetes zu füllen gibt.

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.isolinien]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt]]
- [[opencivil.projekt.boeschung]]

## Gebraucht von

- [[opencivil.web.api]]
- [[opencivil.web.dienst]]
- [[opencivil.web.zeichendaten]]
