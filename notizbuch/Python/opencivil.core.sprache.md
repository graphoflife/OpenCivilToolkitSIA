---
erzeugt: 26231c4eeafc
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/__init__.py
> in welchen Sprachen das Werkzeug spricht, und wie
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/sprache/__init__.py)

es Wörter in einen Satz setzt.


## VERANTWORTUNG

Das Werkzeug spricht Deutsch, Englisch, Französisch und Italienisch
([[opencivil.core.sprache.text#Konstanten|SPRACHEN]]); massgebend ist die deutsche Fassung. Im Kern ist jeder
Satz deutsch. Was übersetzt werden soll, ist ein
[[opencivil.core.sprache.text#T|T]]: ein deutscher Satz, der seine
Vorlage und seine Werte kennt – oder ein anderer
[[opencivil.core.sprache.text#Satz|Satz]]. Übersetzt wird erst am Ausgang, mit
[[opencivil.core.sprache.text#auf|auf]] – an die Seite, in den Bericht,
an Claude (Benutzer, 2026-12-04).

Dazu die Hilfen, mit denen ein Satz Wörter aufnimmt: «A, B und C»
([[opencivil.core.sprache.text#aufgezaehlt|aufgezaehlt]]; bis 2026-11-27 stand
dieselbe Zeile an fünf Stellen), der grosse Anfang
([[opencivil.core.sprache.text#satzanfang|satzanfang]]) und die Fachbegriffe des
Lexikons mit ihrem Artikel, «einen Beton», «de l’armature»
([[opencivil.core.sprache.lexikon#Begriff|Begriff]]).

Je Sprache ein Modul (`de.py`) oder Paket (`en/`, `fr/`, `it/`): die
Regel der Einzahl, ihre Wörter aus einem Buchstaben, die Wörter des Lexikons
und die übersetzten Sätze, diese je Gebiet in einem Teil
([[opencivil.core.sprache.teile]]). Geladen wird es erst, wenn ein Satz in
diese Sprache soll.


## FERTIG

Die Seite bietet eine Sprache erst an, wenn sie fertig ist ([[opencivil.core.sprache#Konstanten|FERTIG]]):
jeder Satz übersetzt, nichts mehr zu prüfen. Vorher nur, wer
`?sprachen=alle` an die Adresse hängt – so lässt sich jeder Stand
freigeben, auch mitten in der Arbeit an den Sprachen (Benutzer, 2026-12-12).

## Module

- [[opencivil.core.sprache.de]] – Deutsch, die Sprache, in der jeder Satz
- [[opencivil.core.sprache.en]] – die Sätze auf Englisch.
- [[opencivil.core.sprache.formen]] – wie ein Wort mit seinem Artikel heisst,
- [[opencivil.core.sprache.fr]] – die Sätze auf Französisch.
- [[opencivil.core.sprache.it]] – die Sätze auf Italienisch.
- [[opencivil.core.sprache.lexikon]] – die Fachbegriffe, damit jeder Satz
- [[opencivil.core.sprache.normstelle]] – eine Normstelle in der Sprache der Seite.
- [[opencivil.core.sprache.teile]] – die Sätze einer Sprache, aus ihren Teilen.
- [[opencivil.core.sprache.text]] – ein Satz, der deutsch ist und weiss, wie

## Inhalt

### vorgabe

```python
def vorgabe() -> str
```

Die Sprache einer Ausgabe, die keine nennt ([[opencivil.ergebnis]]):
Deutsch, in der App «Python» die der Seite – ihr Faden setzt sie mit
jeder Anfrage ([[opencivil.konsole.dienst#bearbeite_json|opencivil.konsole.dienst.bearbeite_json]]).

### vorgabe_setzen

```python
def vorgabe_setzen(sprache: str) -> None
```

Setzt die Sprache einer Ausgabe, die keine nennt ([[opencivil.core.sprache#vorgabe|vorgabe]]), im laufenden Faden.


## Konstanten

- `FERTIG = ('de', 'en', 'fr', 'it')` – Die Sprachen, die fertig sind: alle vier seit dem 2026-12-17 – auf Wunsch des Benutzers vor dem Gegenlesen durch eine Fachperson; was dafür ansteht, steht in TODO.
- `_vorgabe = ContextVar('sprache_vorgabe', default='de')` – Je Faden und je Aufgabe eigen: setzte ein Faden des Servers sie, sähe ein anderer, der gleichzeitig rechnet, nicht seine Sprache (bis 2026-12-17 eine Variable des Moduls).

## Braucht

- [[opencivil.core.sprache.lexikon]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.sprache.text]]

## Gebraucht von

- [[opencivil.algebra.gauss]]
- [[opencivil.algebra.nullstellen]]
- [[opencivil.algebra.polynom]]
- [[opencivil.algebra.quotient]]
- [[opencivil.algebra.text]]
- [[opencivil.algebra.zahl]]
- [[opencivil.analytisch.extremwerte]]
- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.analytisch.verlauf]]
- [[opencivil.analytisch.werk]]
- [[opencivil.bericht.formelsammlung]]
- [[opencivil.bericht.gliederung]]
- [[opencivil.bericht.konsole]]
- [[opencivil.bericht.latex_dokument]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.bewehrungssuche.bewertung]]
- [[opencivil.bewehrungssuche.buegel]]
- [[opencivil.bewehrungssuche.dicke]]
- [[opencivil.bewehrungssuche.laengs]]
- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.polygonsuche]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.bereich]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.suche]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.decke.aufteilung]]
- [[opencivil.decke.baender]]
- [[opencivil.decke.durchlauftraeger]]
- [[opencivil.decke.fem.belastung]]
- [[opencivil.decke.fem.herleitung]]
- [[opencivil.decke.fem.netz]]
- [[opencivil.decke.fem.rechnung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.decke.lasten]]
- [[opencivil.decke.modell]]
- [[opencivil.decke.rechnung]]
- [[opencivil.decke.streifen]]
- [[opencivil.decke.werk]]
- [[opencivil.durchstanzen.bereiche]]
- [[opencivil.durchstanzen.flaeche]]
- [[opencivil.durchstanzen.herleitung]]
- [[opencivil.durchstanzen.kennwerte]]
- [[opencivil.durchstanzen.kennzahl]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.produkte]]
- [[opencivil.durchstanzen.rotation]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.durchstanzen.stufenleisten]]
- [[opencivil.durchstanzen.systeme]]
- [[opencivil.durchstanzen.weg]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.kern]]
- [[opencivil.erdbeben.standort]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.erddruck.wand]]
- [[opencivil.ergebnis]]
- [[opencivil.fachwerkmodell.grundstruktur]]
- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.fachwerkmodell.modell]]
- [[opencivil.fachwerkmodell.pruefen]]
- [[opencivil.fachwerkmodell.simp]]
- [[opencivil.fachwerkmodell.suche]]
- [[opencivil.fachwerkmodell.verfahren]]
- [[opencivil.fachwerkmodell.werk]]
- [[opencivil.fassung]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.nachweise]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.erddruck]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.profil]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.tragfaehigkeit]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.haftung]]
- [[opencivil.konsole.dienst]]
- [[opencivil.konsole.pakete]]
- [[opencivil.konsole.sitzung]]
- [[opencivil.konsole.zeichnen]]
- [[opencivil.material.arten]]
- [[opencivil.material.basis]]
- [[opencivil.material.baustahl]]
- [[opencivil.material.beton]]
- [[opencivil.material.betonstahl]]
- [[opencivil.material.boden]]
- [[opencivil.material.fluessigkeit]]
- [[opencivil.material.holz]]
- [[opencivil.material.mauerwerk]]
- [[opencivil.material.profilblech]]
- [[opencivil.material.spannstahl]]
- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.gebrauch]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.kennwerte]]
- [[opencivil.mauerwerk.konstruktion]]
- [[opencivil.mauerwerk.lasten]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.produkte]]
- [[opencivil.mauerwerk.pruefen]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.schub]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.mcp.ausgabe]]
- [[opencivil.mcp.server]]
- [[opencivil.mcp.sitzung]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.mcp.zeiger]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.fehlende_bewehrung]]
- [[opencivil.nachweis.gebrauchsebene]]
- [[opencivil.nachweis.handrechnung]]
- [[opencivil.nachweis.kennzahlen]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.lagennachweis]]
- [[opencivil.nachweis.lastfallnachweis]]
- [[opencivil.nachweis.linie]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.nachweis.qa_holz]]
- [[opencivil.nachweis.qa_holz_kennzahlen]]
- [[opencivil.nachweis.qa_holz_stabilitaet]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.nachweis.qa_kennzahlen]]
- [[opencivil.nachweis.qa_knicken]]
- [[opencivil.nachweis.qa_schubfluss]]
- [[opencivil.nachweis.qa_stahl]]
- [[opencivil.nachweis.qa_stahl_kennzahlen]]
- [[opencivil.nachweis.qa_stahl_stabilitaet]]
- [[opencivil.nachweis.qa_stahl_werte]]
- [[opencivil.nachweis.qa_verbund]]
- [[opencivil.nachweis.qa_verbund_kennzahlen]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.nachweis.querschnittsloeser]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.resistenzlinie]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.risskraftnachweis]]
- [[opencivil.nachweis.schiefe_biegung]]
- [[opencivil.nachweis.schubwandnachweis]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.spannungsgrenzen]]
- [[opencivil.nachweis.sproedes_versagen]]
- [[opencivil.nachweis.sproedes_versagen_zug]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.nachweis.ueberdeckung]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.nachweis.verformung]]
- [[opencivil.nachweis.zustand2]]
- [[opencivil.notizbuch.lexikonseite]]
- [[opencivil.pfahl.achse]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.bettung]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.buch]]
- [[opencivil.pfahl.erdwiderstand]]
- [[opencivil.pfahl.hilfe]]
- [[opencivil.pfahl.innen]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.quer]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.pfahl.uebersicht]]
- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.arbeitsstand]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.einstellungen]]
- [[opencivil.programm.freigaben]]
- [[opencivil.programm.menue]]
- [[opencivil.programm.starter]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.durchstanzen]]
- [[opencivil.projekt.aufbau.erdbeben]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.aufbau.setzung]]
- [[opencivil.projekt.aufbau.zeichnung]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.beispiele]]
- [[opencivil.projekt.beispiele_boeschung]]
- [[opencivil.projekt.beispiele_einfach]]
- [[opencivil.projekt.beispielsammlung]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.boden]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.datei]]
- [[opencivil.projekt.datenfassung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.mappe]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.namen]]
- [[opencivil.projekt.netz]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.profile]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.qa_lastfaelle]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schubfluss]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.skript]]
- [[opencivil.projekt.spannglieder]]
- [[opencivil.projekt.stabilitaet]]
- [[opencivil.projekt.staebe]]
- [[opencivil.projekt.uebergang_boden]]
- [[opencivil.querschnitt.abtrennen]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.bauweise]]
- [[opencivil.querschnitt.bewehrungselemente]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.interaktion]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.plastisch]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.schubwaende]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.torsion]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.querschnitt.werkstoffe]]
- [[opencivil.querschnitt.werkstoffgesetz]]
- [[opencivil.querschnitt.zeichnung]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.spannungsanalyse.analysen]]
- [[opencivil.spannungsanalyse.art]]
- [[opencivil.spannungsanalyse.bild]]
- [[opencivil.spannungsanalyse.herleitung]]
- [[opencivil.spannungsanalyse.linie]]
- [[opencivil.spannungsanalyse.modul]]
- [[opencivil.spannungsanalyse.platte]]
- [[opencivil.spannungsanalyse.riss]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.spannungsanalyse.schnitt]]
- [[opencivil.stabwerk.art]]
- [[opencivil.stabwerk.eben]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.matrix]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.querschnitte]]
- [[opencivil.stabwerk.raumstab]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stabwerk.system]]
- [[opencivil.stahlbau.querschnitt]]
- [[opencivil.stahlbau.schub]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.stahlbau.widerstand]]
- [[opencivil.stahlprofile.bleche]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbund.blechdecke]]
- [[opencivil.verbund.duebel]]
- [[opencivil.verbund.querschnitt]]
- [[opencivil.verbund.stuetze]]
- [[opencivil.verbund.widerstand]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.anfrage]]
- [[opencivil.web.anzeige]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.bruecke]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.dienst]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.loesungsdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.seitensprache]]
- [[opencivil.web.server]]
- [[opencivil.web.setzungsdaten]]
- [[opencivil.web.systemkatalog]]
- [[opencivil.web.werkstoffkurven]]
- [[opencivil.web.zeichendaten]]
- [[opencivil.web.zeichengeometrie]]
