---
erzeugt: 29bc61b9a3ac
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/katalogdaten.py
> was fest steht, fuer die Masken der Oberflaeche.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/katalogdaten.py)

## VERANTWORTUNG

Der Katalog ([[opencivil.web.katalogdaten#katalog|katalog]]): Normsorten und Materialarten; je Klasse von
Eintraegen ihre Feldangaben, ihre Vorlage und ihre Vorgaben; je Schalter
seine Stellungen ([[opencivil.core.wahl#stellungen|stellungen]]); und was eine
App sonst braucht, um ihre Maske zu bauen – das sagt jede App selbst, mit
der Funktion `katalog` neben ihren Daten (`pfahldaten`, `qakatalog` …).
Er haengt an keinem Projekt: die Oberflaeche holt ihn einmal.

Wichtig: hier wird nichts gerechnet und nichts formatiert, was der Rechenkern
nicht schon bestimmt hat. Bis 2026-12-11 stand der Katalog mit den Daten
einer Loesung ([[opencivil.web.loesungsdaten]]) in `web/api.py`.

## Inhalt

### _satztitel

```python
def _satztitel() -> Dict[str, str]
```

Je Art mit Wertesatz der Titel seines Schalters, mit den Zeichen ihrer
Festigkeit: «Bemessungswert f_cd oder charakteristischer f_ck». Holz und
Fluessigkeit stehen nicht da – sie haben keinen Satz
([[opencivil.material.arten#Materialart.mit_satz|mit_satz]]), und so haben
sie keinen Schalter. Bis 2026-11-26 standen zwei Titel in der
Oberflaeche, und jeder Stahl hiess «f_yd oder f_yk», auch der Baustahl
und der Spannstahl.

### _vorlage

```python
def _vorlage(cls: type, sprache: str) -> Dict[str, Any]
```

Wie ein frischer Eintrag dieser Klasse aussieht ([[opencivil.projekt.eintraege#Beschreibung.frisch|Beschreibung.frisch]])
– ohne Kennung, Namen und Materialien: die setzt die Oberflaeche.

### _neues_projekt

```python
def _neues_projekt(sprache: str) -> Dict[str, Any]
```

Ein neues Projekt der Mappe, wie «+» oben links es anlegt: mit dem ersten
Beton und Stahl ([[opencivil.projekt.projekt#Projekt.neu|Projekt.neu]]) und mit den Sandboxen.

### _vorgaben

```python
def _vorgaben(cls: type) -> List[dict]
```

Die Gruppen der Vorgaben einer Klasse von Eintraegen (`VORGABEN`) fuer
den Katalog: je Stellung der Wahlen, nach denen sie sich richten, mit den
Werten, die die Beschreibung fuer diese Wahlen kennt.

### katalog

```python
def katalog(sprache: str='de') -> dict
```

Alles, was die Oberflaeche zum Aufbau ihrer Auswahlfelder braucht – die
Vorlagen frischer Eintraege mit den Namen, die das Werkzeug vergibt, in
`sprache`.

### _erzeugnis_dict

```python
def _erzeugnis_dict(erzeugnis: Erzeugnis, sorte: str) -> dict
```

Ein Erzeugnis einer Sorte: Art, ⌀ in mm, Fläche in mm², Bezeichnung und sein Modul.


## Braucht

- [[opencivil.bewehrungssuche]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.material.arten]]
- [[opencivil.material.beton]]
- [[opencivil.material.betonstahl]]
- [[opencivil.material.spannstahl]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.projekt]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.spannungsanalyse]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.falldaten]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.qakatalog]]
- [[opencivil.web.schneewinddaten]]
- [[opencivil.web.setzungsdaten]]
- [[opencivil.web.stuetzmauerdaten]]
- [[opencivil.web.systemkatalog]]
- [[opencivil.web.verbindungsdaten]]

## Gebraucht von

- [[opencivil.web.dienst]]
