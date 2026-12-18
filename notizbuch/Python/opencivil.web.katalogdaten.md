---
erzeugt: 461f7179f86e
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
App sonst braucht, um ihre Maske zu bauen. Er haengt an keinem Projekt: die
Oberflaeche holt ihn einmal.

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


## Konstanten

- `_WERKSTOFFSAETZE = stellungen(Werkstoffsatz, kurz=lambda s: s.kurz)` – Die Wertesaetze und Betongesetze mit Beschriftung – dieselben in der Querschnittsanalyse und in jeder Spannung-Dehnung-Analyse. `kurz` fuer die Karte einer Analyse, in der die lange nicht Platz hat. Die Woerter stehen beim Wertesatz selbst.
- `_VERSCHMIERUNGEN = {'flaeche': (T('Stahlfläche'), T('Die Stahlfläche der ganzen Linie, v…` – Wie die Angaben einer verschmierten Stablinie heissen: kurz im Schalter, lang in seinem Titel – je Angabe, die die Beschreibung kennt.
- `_DECKENGROESSEN = {'m_x': ('m_x', T('Moment m_x')), 'm_y': ('m_y', T('Moment m_y')), 'm…` – Wie die Ergebnisbilder einer Decke heissen: kurz im Schalter, lang ueber dem Bild – je Groesse, die die Beschreibung kennt. M und V sind die eines ganzen Trägers.

## Braucht

- [[opencivil.bewehrungssuche]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.decke.modell]]
- [[opencivil.decke.schnitt]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.standort]]
- [[opencivil.erddruck.hilfe]]
- [[opencivil.erddruck.wand]]
- [[opencivil.erddruck.werk]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.geotechnik.fundamentform]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.material.arten]]
- [[opencivil.material.beton]]
- [[opencivil.material.betonstahl]]
- [[opencivil.material.holz]]
- [[opencivil.material.spannstahl]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.ueberdeckung]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.hilfe]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.querschnitt.bauweise]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.profilblech]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.spannungsanalyse]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbund.blechdecke]]
- [[opencivil.verbund.duebel]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.anzeige]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.systemkatalog]]

## Gebraucht von

- [[opencivil.web.dienst]]
