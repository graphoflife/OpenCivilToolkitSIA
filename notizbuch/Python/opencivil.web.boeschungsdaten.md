---
erzeugt: c0ab852f4d6b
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
sie nur – und je Gleitkreis sein Gleitkoerper als Bogen mit den Grenzen
seiner Lamellen, F und der Erfuellungsgrad; je Suchraster das kleinste F
jedes Mittelpunkts, die Isolinien dazu und der Kreis, den die Suche fand;
je ausgeschlossener Kreis der Umriss seines Gleitkoerpers. Dazu der Teil
des Katalogs, den nur die Boeschung braucht ([[opencivil.web.boeschungsdaten#katalog|katalog]]). Die Linien
und Mittelpunkte zeichnet die Oberflaeche nach dem Projekt.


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
def uebersicht(befund: Optional[Boeschungsbefund]) -> Dict[str, Any]
```

`bereit`: ob die Böschung rechnet; `meldungen` je ``{text, elemente,
fehler, unfertig}`, auch die der Kreise; `flaechen` je `{schicht,
ecken}` mit den Ecken in m, gefüllt bis `unten`` – leer, solange sich
die Linien nicht lesen lassen; `kreise` je Gleitkreis mit Gleitkörper
([[opencivil.web.boeschungsdaten#_kreis|_kreis]]), `raster` je Suchraster ([[opencivil.web.boeschungsdaten#_raster|_raster]]) und
`skala` `[von, bis]` ihrer Farben, für alle dieselbe: vom kleinsten F
bis zum [[opencivil.web.boeschungsdaten#Konstanten|SKALA]]-fachen, höchstens zum grössten – None ohne zwei
verschiedene Werte; `ausgeschlossen` je ausgeschlossener Kreis mit
Gleitkörper `{name, umriss}`. Ohne Befund ist alles leer.

### _kreis

```python
def _kreis(befund: Boeschungsbefund, k: Kreisergebnis) -> Dict[str, Any]
```

Ein Gleitkreis mit Gleitkörper: `name`; `mitte` und `r` in m;
`bogen`, die Gleitfläche als Linienzug von ihrem linken Ende zum
rechten, in m; `lamellen`, die Grenzen zwischen ihnen je ``[x, y
unten, y oben]`; `F`` nach dem Verfahren mit Bemessungswerten – None,
wo nichts treibt –, `grad` = F / γ_R und ob er `erfuellt` ist.

### _bogen

```python
def _bogen(kreis: Gleitkreis, von: float, bis: float) -> List[List[float]]
```

Der untere Bogen des Kreises von x = `von` bis `bis` als Linienzug, in m.

### _umriss

```python
def _umriss(b: Boeschung, k: Kreisergebnis) -> List[List[float]]
```

Der Umriss eines Gleitkörpers: sein Bogen, dann das Gelände zurück, in m.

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
`kreis`, den die Suche fand, wie bei
[[opencivil.web.boeschungsdaten#_kreis|_kreis]] – None, wo keiner zählt; `ausschluss` `{mitte, r}`,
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
je Verhalten liest – die Felder einer Schicht in der Seitenleiste – und
welche Verfahren es für einen Kreis gibt.


## Konstanten

- `UNTEN_ANTEIL = 0.25` – Wie weit das Bild die unterste Schicht unter den tiefsten Punkt der Zeichnung füllt: ein Viertel ihrer Höhe, mindestens 2 m – nur fürs Auge.
- `UNTEN_MINDESTENS = 2.0`
- `BOGENSTUECKE = 48` – Aus wie vielen Strecken das Bild einen Bogen zeichnet.
- `SKALA = 2.0` – Bis wohin die Farben der Raster reichen: zum Doppelten des kleinsten F – nur fürs Auge.

## Braucht

- [[opencivil.boeschung.isolinien]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.suche]]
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
