---
erzeugt: 972b21ceb53b
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/zeichendaten.py
> was die Oberflaeche je Bauteil zeichnet, nach seiner Art.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/zeichendaten.py)

## VERANTWORTUNG

Je Bauteilart ([[opencivil.projekt.aufbau#Konstanten|BAUTEILE]]) die Funktion,
die aus Aufbau und Loesung die Zeichendaten eines Eintrags macht. Die
Bilder der Platte kommen anders, aus den Linien und Kurven der Antwort und
aus eigenen Anfragen – sie bekommt hier nur, was sie bei ihrer Bewehrung
sagt; ebenso die Querschnittsanalyse nur, was sie aus einem Balkensystem
nimmt. Die
Schnittstelle legt sie unter einem Schluessel ab, `zeichendaten[kennung]`
([[opencivil.web.zeichendaten#zeichendaten|zeichendaten]]). Fehlt hier eine Art, meldet sich das beim Laden –
nicht erst als leeres Bild. Bis 2026-11-10 stand je Art ein eigener
Schluessel in der Antwort.

## Inhalt

### _balkensystem

```python
def _balkensystem(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Eben wie im Raum: die knappe Uebersicht, je Querschnitt sein Umriss und
die Achse, um die sich sein Profil biegt, und je Linie ihre Achsen, die
die Oberflaeche nicht selbst legt – auch wenn das System nicht rechnet.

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
die Saetze, die grau dastehen, und je Stelle ihr Name, wofuer sie
massgebend ist und ihre Werte als Lastfall, in kN und kNm
([[opencivil.projekt.aufbau.aus_system|aus_system]]). Ihre Bilder holt die
Analyse anders.

### zeichendaten

```python
def zeichendaten(aufbau: Aufbau, loesung: Loesung) -> Dict[str, Any]
```

Je Bauteil, nach Kennung, seine Zeichendaten.


## Konstanten

- `ZEICHENDATEN = {PLATTE.name: _platte, ANALYSE.name: _analyse, BALKENSYSTEM.name: _ba…` – Je Bauteilart, nach ihrem Namen, was die Oberflaeche von einem Eintrag zeichnet. Bis 2026-12-03 stand bei der Platte `None`: ihre Bilder kommen anders, und gesagt hatte sie hier nichts.

## Braucht

- [[opencivil.core.rechenwerk]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.setzungsdaten]]

## Gebraucht von

- [[opencivil.web.api]]
- [[opencivil.web.dienst]]
