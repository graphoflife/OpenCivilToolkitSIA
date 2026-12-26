---
erzeugt: f381a27a0990
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/meldung.py
> was an einer Beschreibung nicht stimmt, und wo.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/meldung.py)

## VERANTWORTUNG

Der [[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]] mit Grund und Ort, und wie ein Ort heisst: ein
Eintrag fuer sich, «Platte 'Decke'» ([[opencivil.projekt.meldung#ort|ort]], [[opencivil.projekt.meldung#ort_von|ort_von]]), ein
Element darin, «Platte 'Decke', Lage 2» ([[opencivil.projekt.meldung#element_ort|element_ort]] aus der
Datei, [[opencivil.projekt.meldung#gebauter_ort|gebauter_ort]] aus Python), ein Projekt einer Mappe
([[opencivil.projekt.meldung#projekt_ort|projekt_ort]], [[opencivil.projekt.meldung#im_projekt|im_projekt]]). Dazu der Satz zu einem Feld, das
es nicht gibt ([[opencivil.projekt.meldung#unbekanntes_feld|unbekanntes_feld]]).

Wer nur melden will, braucht den Leser nicht. Bis 2026-12-11 stand das
alles in [[opencivil.projekt.lesen|lesen]], und wer nur einen Fehler werfen
wollte, hing am ganzen Leser.


## DER ORT

Ein [[opencivil.projekt.meldung#Ort|Ort]] ist ein Text, «Pfahl 'P', Schicht 2», der seine Stufen
behält: (Pfahl 'P', Schicht 2). Als `str` deutsch wie bisher; in einer
anderen Sprache je Stufe übersetzt, «Pieu «P», couche 2». Wer den Grund an
seiner Stelle braucht ([[opencivil.projekt.meldung#ProjektFehler.grund_bei|ProjektFehler.grund_bei]]) oder ein Projekt
voranstellt ([[opencivil.projekt.meldung#im_projekt|im_projekt]]), vergleicht Stufen. Bis 2026-12-12 war
der Ort fertiger deutscher Text, und beide schnitten darin.

## Inhalt

### Ort

```python
class Ort(Verbunden)
```

Wo etwas steht, Stufe für Stufe: «Platte 'Decke'», «Pfahl 'P', Schicht
2». Leer, wo es das ganze Projekt betrifft.

#### Ort.stufen

```python
@property
def stufen(self) -> Tuple[str, ...]
```

### ort_aus

```python
def ort_aus(wo: str) -> Ort
```

`wo` als [[opencivil.projekt.meldung#Ort|Ort]]. Ein gewöhnlicher Text hat seine Stufen
zwischen «, », wie ein Ort als Text: «Pfahl 'P', Schicht 2».

### ort_unter

```python
def ort_unter(wo: str, stufe: str) -> Ort
```

Der Ort einer Stufe unter `wo`: unter «Pfahl 'P'» «Pfahl 'P', Schicht 2».

### gemeldet

```python
def gemeldet(wo: str, grund: str) -> str
```

«{wo}: {grund}» – ohne Ort der Grund allein.

### ProjektFehler

```python
class ProjektFehler(Exception)
```

Die Projektbeschreibung ist in sich nicht stimmig. `grund` sagt, was
nicht stimmt, als Satz mit Punkt; `wo`, wo – wie der Eintrag in
Meldungen heisst ([[opencivil.projekt.meldung#ort|ort]]), «Platte 'Decke'», tiefer «Pfahl 'P',
Schicht 2» –, leer, wo es das ganze Projekt betrifft. Die Meldung ist
beides: «Platte 'Decke': noch keine Bewehrung.»

Bis 2026-11-20 stand der Ort nur im Text, und wer den Grund an seiner
Stelle brauchte, schnitt ihn wieder heraus.

`falsch`: die Beschreibung widerspricht sich – ein Stahl, wo ein Beton
hingehört, eine Platte dünner, als Überdeckung und Stäbe brauchen –,
statt dass nur etwas fehlt. Das steht rot, was nur fehlt grau (Benutzer,
2026-11-19). Falsch ist, wo man ändern muss, was dasteht: eine Zahl
ausserhalb ihres Bereichs ([[opencivil.projekt.meldung#anhalten|anhalten]]), zwei gleiche Namen, Stäbe
ohne Platz. Es fehlt nur etwas, wo man ergänzt: ein Name, eine Zahl,
eine Schicht, eine Wahl – auch eine neue, wo es die gewählte nicht mehr
gibt. Seit 2026-12-03 sagt es jede Regel (Benutzer: «Rot für alle
Widersprüche»); bis dahin nur einige.

`form`: was gebaut war, als es nicht aufging – ein Bild zeigt es, auch
wo nichts rechnet, etwa zwei Anschlüsse, die sich überdecken.

#### ProjektFehler.grund_bei

```python
def grund_bei(self, wo: str) -> str
```

Der Fehler, wie er an der Stelle `wo` steht, ohne Punkt am Ende:
dort nur der Grund, unter ihr mit dem Rest des Orts – «Schicht 2:
…» bei «Pfahl 'P'» –, anderswo die ganze Meldung.

### abbruch

```python
def abbruch(fehler: BaseException) -> ProjektFehler
```

Eine gescheiterte Rechnung als Fehler des Bauteils, das sie anhält: der
Rest rechnet weiter. Sagt die Ursache einen Satz – «Der Pfahl ist nicht
gehalten» –, ist er der Grund; sonst ist es ein Fehler des Programms,
und der Grund sagt auch das, mit dem, was Python meldet.

### falsch_wenn

```python
def falsch_wenn(grund: str, wo: str) -> Iterator[ProjektFehler]
```

Was ein [[opencivil.core.bereich#Bereich|Bereich]] abweist, an der Stelle
`wo` als [[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]], falsch – keiner, wenn `grund` leer
ist: eine Zahl ausserhalb ihres Bereichs oder gegen das Feld, das sie
begrenzt, α_min über α_max. Keine Vorgabe liegt ausserhalb ihres
Bereichs; abgewiesen wird also nur, was jemand eingab.

### anhalten

```python
def anhalten(grund: str, wo: str) -> None
```

Haelt mit dem Fehler an, den [[opencivil.projekt.meldung#falsch_wenn|falsch_wenn]] meldet – nichts, wenn `grund` leer.

### unbekanntes_feld

```python
def unbekanntes_feld(wo: str, name: Any, felder: Iterable[str]) -> ProjektFehler
```

Der Fehler zu einem Feld, das es nicht gibt – mit dem ähnlichsten, das
es gibt. Beim Lesen einer Datei und bei einer Zuweisung aus Python
derselbe Satz.

### ort

```python
def ort(cls: type, roh: Any) -> Ort
```

Wie ein Eintrag fuer sich in Meldungen heisst: «Platte 'Decke'», ohne
Namen mit seiner Kennung, sonst nur seine Art.

### benannter_ort

```python
def benannter_ort(bezeichnung: str, roh: Any) -> Ort
```

[[opencivil.projekt.meldung#ort|ort]] mit dem Wort der Art statt ihrer Klasse: «Grundbruch 'G1'» –
fuer einen Uebergang der Datenfassung, der die rohe Datei liest und
keine Klasse von heute nimmt.

### projekt_ort

```python
def projekt_ort(roh: Any, i: int) -> Ort
```

Wie das Projekt an Stelle `i` einer Mappe in Meldungen heisst, aus der
Datei: «Projekt 'Halle'», ohne Namen «Projekt 2». Fuer die Fehler der
Mappe ([[opencivil.projekt.mappe|mappe]]) und die Saetze eines Uebergangs
([[opencivil.projekt.datenfassung|datenfassung]]).

### im_projekt

```python
@contextmanager
def im_projekt(wer: str) -> Iterator[None]
```

Ein Fehler darin nennt sein Projekt zuerst – «Projekt 'Halle', Platte
'Decke': …»: in einer Mappe steht eine Platte 'Decke' vielleicht in
jedem Projekt. Wo der Ort schon das Projekt ist, steht es einmal.
`wer` wie [[opencivil.projekt.meldung#projekt_ort|projekt_ort]].

### ort_von

```python
def ort_von(eintrag: Any) -> Ort
```

[[opencivil.projekt.meldung#ort|ort]] eines gelesenen Eintrags – ein Material heisst nach seiner
Anzeige, ohne eigenen Namen nach der Sorte.

### element_ort

```python
def element_ort(element: Any, cls: type, wo: str, feld: str, i: int) -> Ort
```

Wie das Element `i` der Liste `feld` in Meldungen heisst – aus der
Datei, vor dem Lesen. Auch fuer ein neues, das Python anlegt
(`MitStaeben._gelesen`): bis 2026-11-21 hiess es dort nach seiner
Liste, «linien».

### gebauter_ort

```python
def gebauter_ort(element: Any, wo: str, feld: str, i: int) -> Ort
```

Wie ein gebautes Listenelement in Meldungen heisst – wie [[opencivil.projekt.meldung#element_ort|element_ort]] vor dem Lesen.

### _ort

```python
def _ort(cls: type, name: Any, kennung: Any, wo: str, feld: str, i: int) -> Ort
```

Ein Bauteil oder Material heisst wie in der Oberflaeche – «Platte 'Decke'»,
und dort beginnt der Ort neu; alles darin mit seinem Namen, davor das
Wort seiner Klasse (`IM_ORT`: «Geschoss 'EG'» im Erdbeben, «Kombination
'GZT'»). Bis 2026-11-21 stand ohne Wort das Feld der Datei davor,
«kombinationen 'GZT'»; ein Test wacht, dass jede Klasse eines hat. Nur
Leerzeichen sind kein Name.

Ohne Namen heisst ein Element, wie die Maske es nennt: mit dem Wort
seiner Klasse und seiner Nummer (`IM_ORT`: «Lage 2», «Linie 3» wie in
der Zeichnung einer Querschnittsanalyse), sonst mit seiner Kennung
(«A1», wie im Balkensystem), sonst nach Feld und Nummer. Bis 2026-11-20
hiess es immer nach Feld und Nummer: «lagen 2», «lager 1».

### _nummer

```python
def _nummer(art: str, i: int) -> str
```

«Lage 2»: das Element `i` einer Liste, nach seinem Wort und seiner Nummer.

### _benannt

```python
def _benannt(bezeichnung: str, name: Any, kennung: Any) -> Optional[str]
```

«Platte 'Decke'», ohne Namen «Platte q1» – `None` ohne beides.


## Konstanten

- `PROJEKT = T('Projekt')` – Wie ein Projekt in einem Ort heisst, ohne Namen und Nummer.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.text]]

## Gebraucht von

- [[opencivil.bewehrungssuche.bewertung]]
- [[opencivil.mcp.ausgabe]]
- [[opencivil.mcp.sitzung]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.mcp.zeiger]]
- [[opencivil.projekt]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.aus_schnee_wind]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.bindung]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.durchstanzen]]
- [[opencivil.projekt.aufbau.erdbeben]]
- [[opencivil.projekt.aufbau.erddruck]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.aufbau.schnee_wind]]
- [[opencivil.projekt.aufbau.setzung]]
- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.aufbau.vom_knoten]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.beispielsammlung]]
- [[opencivil.projekt.datei]]
- [[opencivil.projekt.datenfassung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.mappe]]
- [[opencivil.projekt.netz]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.staebe]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.projekt.uebergang_boden]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.web.dienst]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.speicher]]
