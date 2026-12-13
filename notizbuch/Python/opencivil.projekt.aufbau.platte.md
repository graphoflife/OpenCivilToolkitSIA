---
erzeugt: 4b369d789e73
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/platte.py
> eine Platte wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/platte.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.platte#QuerschnittEintrag|QuerschnittEintrag]] der
Plattenquerschnitt und alle Nachweise, die an ihm haengen: M-N, Querkraft,
die Nachweise je x-Lage, die Stahlspannungen, Verformung und Knicken, die
konstruktiven Regeln, dazu Vergroesserungsfaktor und Kennzahlen.
Nachgewiesen wird nur die Tragrichtung x ([[opencivil.projekt.aufbau.platte#bauen|bauen]]); allein die
konstruktiven Regeln sehen auch die y-Lagen an.

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: QuerschnittEintrag, aufbau: Aufbau) -> Bauteil
```

Eine Platte: der Querschnitt und alle Nachweise, die an ihm haengen –
ohne jede Bewehrung keiner, nur ein Hinweis ([[opencivil.projekt.aufbau.kern#Aufbau.unfertig|Aufbau.unfertig]]).

Nachgewiesen wird nur die Tragrichtung x. Die y-Lagen stehen im
Querschnitt – sie tragen zum Bewehrungsgehalt bei und druecken die
statische Hoehe von x nach innen –, aber kein Nachweis fragt nach ihnen.
Vorher lief hier alles doppelt, einmal je Richtung, und die Haelfte der
Tabelle handelte von einer Richtung, fuer die niemand Schnittgroessen
hatte.

### _lagennachweise

```python
def _lagennachweise(eintrag: QuerschnittEintrag, querschnitt: Plattenquerschnitt, richtung: Richtung, nachweis: BiegungNormalkraft, aufbau: Aufbau, teil: Bauteil) -> None
```

Die Nachweise je x-Lage: sproedes Versagen unter Biegung und unter Zug,
Zwaengung auf Biegung und auf Normalkraft, Duktilitaet.

Die x-Lagen von unten nach oben; in die Zusammenfassung kommt die
unguenstigere. Ausgeschaltet heisst still – gerechnet wird trotzdem,
damit ein Hinweis stehen kann.

**Eine Lage ohne Stahl lassen sproedes Versagen, Zwaengung auf Biegung
und Duktilitaet weg** (Benutzer, 2026-10-19): sie wird nicht
nachgewiesen und steht nicht in der Tabelle. Bis dahin bekam sie ein
Urteil «ohne Bewehrung → kein Nachweis», das als nicht erfuellt zaehlte –
eine Platte nur mit unterer Bewehrung galt so als nicht erfuellt. Die
Zwaengung auf Normalkraft und das sproede Versagen unter Zug waehlen
ihre Lagen selbst und pruefen jede.

### _querschnitt

```python
def _querschnitt(eintrag: QuerschnittEintrag, baustoffe: Mapping[str, Baustoff], *, praefix: str) -> Optional[Plattenquerschnitt]
```

Der Querschnitt der Platte – `None` ohne jede Bewehrung: ohne sie
gibt es keinen Widerstand.

Passen Ueberdeckungen und Lagen nicht in die Dicke, rechnet die Platte
nicht und sagt es (Benutzer, 2026-11-19). Bis dahin rechnete sie mit
h = 80 mm und ⌀12 in jeder Lage: die oberen und unteren Lagen kreuzten
sich, dastand «Höhe der Distanzhalter −28 mm», und M_Rd wurde gerechnet.
Geprueft beim Bauen und nicht in den Regeln der Platte: vor der
Bewehrungssuche prueft niemand das (`vorab_pruefen` baut nicht) – sie
soll eine zu dicke Bewehrung ersetzen koennen, und eine, die nicht
passt, ist fuer sie ein Nein.

### _verformungsfall

```python
def _verformungsfall(f: VerformungsfallEintrag) -> Verformungsfall
```

Ein Verformungsfall aus seiner Beschreibung – jede Zahl in der Einheit ihres Feldes.

### _ausgefallene

```python
def _ausgefallene(kombinationen: Sequence[KombinationEintrag], richtung: Richtung) -> List[Ausgefallen]
```

Welche Nachweise in dieser unbewehrten Richtung ausfallen.

Je Kombination der M-N-Nachweis, und wo eine Querkraft angegeben ist,
auch der Querkraftnachweis: ohne Bewehrung gibt es keine statische
Hoehe, also auch keinen Querkraftwiderstand. Beide Zeilen gehoeren in
die Tabelle – eine davon wegzulassen hiesse, die Luecke nur zur
Haelfte zu schliessen.

### _kombination

```python
def _kombination(eintrag: KombinationEintrag) -> Schnittgroessen
```

Eine Einwirkung – welche Massstaebe es gibt, prueft ihr Feld.


## Konstanten

- `FELDER = ('nachweise', 'querkraft', 'duktilitaet', 'fehlende', 'rissnormalkraf…` – Die Felder ihrer Nachweise, in der Folge der Herleitung ([[opencivil.projekt.aufbau#Bauteilart|felder]]). Der Schluessel ist die Kennung, `q1` oder je Richtung `q1.x` – die Richtung steht noch darin, damit Wert-IDs in abgelegten Berichten nicht wechseln. `fehlende` rechnet nichts: eine Richtung ohne Bewehrung mit Einwirkungen bekommt so eine Zeile mit Erfuellungsgrad null statt gar keiner.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.material.basis]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.fehlende_bewehrung]]
- [[opencivil.nachweis.kennzahlen]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.nachweis.resistenzlinie]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.sproedes_versagen]]
- [[opencivil.nachweis.sproedes_versagen_zug]]
- [[opencivil.nachweis.verformung]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.platte]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
