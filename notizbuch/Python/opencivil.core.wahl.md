---
erzeugt: 7c44ff8852b3
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/wahl.py
> was ein Wahlfeld annehmen kann.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/wahl.py)

## VERANTWORTUNG

Die Grundlage jeder Wahl im Projekt: Rechenart, Wertesatz, Zugseite,
Rissanforderung und die übrigen. Ein Mitglied ist zugleich sein Text –
`Rechenart.BLOCK == "block"`, und `json.dumps` schreibt `"block"` –,
und es gibt sich als dieser Text aus, in Meldungen und in Formeln. Ein
Text, den es nicht gibt, meldet sich mit den möglichen Werten.

Bis 2026-10-17 trug jede Wahl ihr eigenes `__str__` oder keines: acht von
zwölf schrieben sich in einer Meldung als «Rechenart.BLOCK».

Wie die Oberfläche die Stellungen ihres Schalters bekommt, sagt
[[opencivil.core.wahl#stellungen|stellungen]], für jede Wahl gleich.

## Inhalt

### Wahl

```python
class Wahl(StrEnum)
```

Eine Wahl: das Mitglied ist sein Text. Dahinter dürfen das Wort auf dem
Knopf und die Erklärung stehen, `MIT = "mit", T("mit"), T("Dazu …")`;
`None` als Wort heisst: der Text selbst. Was dahinter noch steht, nimmt
das `__init__` der Wahl, etwa die Klasse und die Paarung einer Art
([[opencivil.verbindungen.arten#Verbindungsart|Verbindungsart]]). Bis 2026-12-20 stand beides
je Wahl in einer eigenen Tabelle, `{Wahl.MIT: …}[self]`.

#### Wahl.beschriftung

```python
@property
def beschriftung(self) -> str
```

Das Wort auf dem Knopf; ohne eigenes der Text selbst, etwa die Zone «Z2».

#### Wahl.erklaerung

```python
@property
def erklaerung(self) -> str
```

Was die Stellung heisst, im Titel ihres Knopfs; ohne eigene keine.

### stellungen

```python
def stellungen(wahlen: Iterable[Wahl], bild: str='', **mehr: Callable[[Any], Any]) -> List[Dict[str, Any]]
```

Die Stellungen eines Schalters, wie die Oberfläche sie bekommt –
`wahlen` eine Wahl oder einige ihrer Stellungen: je der Text, das Wort
auf dem Knopf und, wo es eine gibt, die Erklärung als Titel. Mit
`bild` zeigt jede ihr Sinnbild, `bild-text` (`zeichen`): «halt»
gibt «halt-fest» (`web/js/sinnbilder.js`). Dazu je Schlüssel in
`mehr`, was die Funktion zur Stellung sagt, etwa ``kurz=lambda w:
w.kurz`; ein Schlüssel in `mehr`` ersetzt einen der übrigen.

Bis 2026-12-11 baute jede Stelle diese Liste selbst, gut vierzigmal, und
an drei Orten stand dafür eine eigene Funktion; den Namen des Bilds
setzte die Seite zusammen, und welche es geben muss, stand im Test noch
einmal.


## Gebraucht von

- [[opencivil.analytisch.modell]]
- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.nachweis]]
- [[opencivil.decke.modell]]
- [[opencivil.durchstanzen.bereiche]]
- [[opencivil.durchstanzen.flaeche]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.durchstanzen.systeme]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.nutzlast]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.wind]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.standort]]
- [[opencivil.erddruck.wand]]
- [[opencivil.erddruck.werk]]
- [[opencivil.fachwerkmodell.modell]]
- [[opencivil.fachwerkmodell.verfahren]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.geotechnik.fundamentform]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.tragfaehigkeit]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.material.basis]]
- [[opencivil.material.holz]]
- [[opencivil.material.spannstahl]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.programm.aktualisieren]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.schubfluss]]
- [[opencivil.projekt.staebe]]
- [[opencivil.querschnitt.bauweise]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.spannungsanalyse.art]]
- [[opencivil.stabwerk.eben]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.umhuellende]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.stahlprofile.bleche]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.holzfuss]]
- [[opencivil.verbindungen.koecher]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.mittel.formteil]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.mittel.vollgewinde]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbund.blechdecke]]
- [[opencivil.verbund.duebel]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.anfrage]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.falldaten]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.qakatalog]]
- [[opencivil.web.schneewinddaten]]
- [[opencivil.web.setzungsdaten]]
- [[opencivil.web.stuetzmauerdaten]]
- [[opencivil.web.systemkatalog]]
- [[opencivil.web.verbindungsdaten]]
