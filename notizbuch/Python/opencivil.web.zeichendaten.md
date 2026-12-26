---
erzeugt: c40b5371b410
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/zeichendaten.py
> was die Oberflaeche je Bauteil zeichnet, nach seiner Art.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/zeichendaten.py)

## VERANTWORTUNG

Je Bauteilart ([[opencivil.projekt.aufbau#Konstanten|BAUTEILE]]) ihre
[[opencivil.web.zeichendaten#Zeichnung|Zeichnung]]: was aus Aufbau und Loesung die Zeichendaten eines
Eintrags macht, was sie zeigen, solange ihm noch etwas fehlt, und wo es sie
gibt, die Bilder in einem Fall. Die Bilder der Platte kommen anders, aus
den Linien und Kurven der Antwort und aus eigenen Anfragen – sie bekommt
hier nur, was sie bei ihrer Bewehrung sagt; ebenso die Querschnittsanalyse
nur, was sie aus einem Balkensystem nimmt.

Die Rechnung legt die Zeichendaten jedes Bauteils unter seiner Kennung ab,
`zeichendaten[kennung]` ([[opencivil.web.zeichendaten#zeichendaten|zeichendaten]]); ein Zeichenfenster fragt
nach jeder Aenderung nach seinen ([[opencivil.web.dienst#zeichnung|opencivil.web.dienst.zeichnung]]).
Beide Wege bringen dazu die Materialien des Bauteils ([[opencivil.web.zeichendaten#zeichnung|zeichnung]]).
Fehlt hier eine Art, meldet sich das beim Laden – nicht erst als leeres
Bild. Bis 2026-11-10 stand je Art ein eigener Schluessel in der Antwort,
bis 2026-12-10 hatte jedes Zeichenfenster seine eigene Anfrage, und nur
zwei davon zeigten grau, was fehlt.

## Inhalt

### Fallbilder

```python
@dataclass(frozen=True)
class Fallbilder
```

Die Bilder eines Bauteils in einem Fall – gross, und nur gebraucht,
wenn jemand hinsieht. `faelle`: aus seinem Befund, welche Faelle
gerechnet sind, keiner, wenn es nicht rechnet; `bilder`: die in einem
davon.

- `faelle: Callable[[Any], List[str]]`
- `bilder: Callable[[Bauteil, Any, str], Dict[str, Any]]`

### Zeichnung

```python
@dataclass(frozen=True)
class Zeichnung
```

Was die Oberflaeche von einem Bauteil einer Art zeichnet. `daten`: aus
Aufbau und Loesung, auch wenn es nicht rechnet. `leer`: solange ihm
etwas fehlt, ohne das es gar nicht gebaut wird, etwa ein Material –
dieselben Schluessel, leer, darin nur die Meldungen, die das sagen
([[opencivil.web.zeichendaten#unfertig|unfertig]]). `im_fall`: wo es sie gibt, die Bilder in einem Fall.
`trotzdem`: was aus dem Eintrag allein auch dann dasteht, wenn er nicht
rechnet – eine Verbindung, deren Abstände zu klein sind, zeigt welche.

- `daten: Callable[[Aufbau, str, Loesung], Dict[str, Any]]`
- `leer: Callable[[Meldungen], Dict[str, Any]] = _nur_meldungen`
- `im_fall: Optional[Fallbilder] = None`
- `trotzdem: Optional[Callable[[Any, Any], Dict[str, Any]]] = None`

### _leer

```python
def _leer(uebersicht: Callable[[None], Dict[str, Any]]) -> Callable[[Meldungen], Dict[str, Any]]
```

Die Uebersicht ohne Befund – alles leer –, darin die Meldungen, warum.

### _balkensystem

```python
def _balkensystem(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Eben wie im Raum: die knappe Uebersicht, je Querschnitt sein Umriss und
die Achse, um die sich sein Profil biegt, und je Linie ihre Achsen, die
die Oberflaeche nicht selbst legt – auch wenn das System nicht rechnet –,
und was die Lasten aus Schnee und Wind sind.

### _analytisch

```python
def _analytisch(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Ein Balkensystem analytisch: die knappe Uebersicht und je Linie ihre
Achsen und ihre Laenge – auch wenn das System nicht rechnet.

### _balkensystem_leer

```python
def _balkensystem_leer(meldungen: Meldungen) -> Dict[str, Any]
```

Die Uebersicht eines Systems ohne Befund, darin die Meldungen. Ohne
Achsen: das Fenster behaelt die der letzten Antwort, und die Faser
springt nicht weg, solange etwa ein Material fehlt. Die Umrisse nimmt es
aus der Rechnung.

### _platte

```python
def _platte(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Platte bei ihrer Bewehrung sagt, `meldungen` je ``{text,
fehler}``: rot, was eine konstruktive Regel verletzt, grau, was die Norm
nur mit Ausnahmen zulaesst
([[opencivil.nachweis.konstruktive_regeln|konstruktive_regeln]]). Ausgeschaltet nichts –
dann steht ein Mangel als stiller unter der Zusammenfassung.

### _analyse

```python
def _analyse(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Kachel «Aus dem Balkensystem» vom Kern braucht – `None` ohne
System: welches gerechnet ist (die Oberflaeche zeigt es nur, solange es
das gewaehlte ist), welche Staebe sich waehlen lassen und welche zaehlen,
die Saetze, die grau dastehen, und je Art der Kombination ihre Stellen
([[opencivil.projekt.aufbau.aus_system|aus_system]]): wie viele, und die
aeussersten je mit Name, Grund und Werten als Lastfall, in kN und kNm.
`gebrauch` sagt je Liste einer Stahlspannung, wie viele Stellen in sie
gehen – `None`, wo das System die Art nicht hat und die Analyse
schaetzt. Ihre Bilder holt die Analyse anders.

### _stellengruppe

```python
def _stellengruppe(aus: AusDemSystem, art: Grenzzustand) -> Dict[str, Any]
```

Die Stellen einer Art: wie sie heisst, wie viele gerechnet sind, und die aeussersten.

### zeichnung

```python
def zeichnung(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Die Zeichendaten eines Bauteils nach seiner Art, dazu die Materialien,
auf die es zeigt, wo sie wirken, wie der Kern sie zaehlt
(`materialien`): fuer sie waehlt der Querschnitt eines Balkensystems
seine Werte je Material, aus der Platte oder Analyse, aus der er kommt.
Wo sich Kombinationen selbst bilden können, auch diese (`automatik`).
Bis 2026-12-11 baute das Balkensystem dafuer das Zeichenfenster der
Analyse, ungesehen, und schrieb die Regel der Platte selbst.

### zeichendaten

```python
def zeichendaten(aufbau: Aufbau, loesung: Loesung) -> Dict[str, Any]
```

Je Bauteil, nach Kennung, seine Zeichendaten ([[opencivil.web.zeichendaten#zeichnung|zeichnung]]) – auch
eines, das nicht rechnet und trotzdem etwas zeigt ([[opencivil.web.zeichendaten#unfertig|unfertig]]).

### unfertig

```python
def unfertig(fehlt: Unfertiges) -> Dict[str, Any]
```

Die Zeichendaten eines Bauteils, dem etwas fehlt, ohne das es nicht
gebaut wird: leer, darin nur, was fehlt – grau, rot, wo es sich
widerspricht, etwa ein Beton als Wasser –, und was sein Eintrag
allein schon zeigt (`trotzdem`).


## Konstanten

- `Meldungen = List[Dict[str, Any]]` – Die Meldungen einer Zeichnung, je `{text, elemente, fehler, unfertig}`.
- `_VERLAEUFE = Fallbilder(balkendaten.faelle, lambda teil, befund, fall: balkendaten…` – Die Verlaeufe eines Balkensystems in einem Fall, eben wie im Raum.
- `_FORMELBILDER = Fallbilder(analytischdaten.faelle, lambda teil, befund, fall: analyti…` – Die Bilder eines Balkensystems analytisch in einem Fall.
- `_DECKENBILDER = Fallbilder(deckendaten.faelle, lambda teil, befund, fall: deckendaten…` – Die Bilder einer Decke in einem Fall, auch laengs ihrer Schnitte.
- `ZEICHNUNGEN = {PLATTE.name: Zeichnung(_platte), ANALYSE.name: Zeichnung(_analyse), …` – Je Bauteilart, nach ihrem Namen, was die Oberflaeche von einem Eintrag zeichnet. Bis 2026-12-03 stand bei der Platte `None`: ihre Bilder kommen anders, und gesagt hatte sie hier nichts.

## Braucht

- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stabwerk.system]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.falldaten]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.schneewinddaten]]
- [[opencivil.web.setzungsdaten]]
- [[opencivil.web.stuetzmauerdaten]]
- [[opencivil.web.verbindungsdaten]]

## Gebraucht von

- [[opencivil.web.dienst]]
- [[opencivil.web.loesungsdaten]]
