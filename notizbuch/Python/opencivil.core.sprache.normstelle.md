---
erzeugt: 3f62824099f0
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/normstelle.py
> eine Normstelle in der Sprache der Seite.
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/normstelle.py)

## VERANTWORTUNG

Eine Normstelle, «SIA 262:2025, 4.2.1.4, Tabelle 8», steht im Code als
gewöhnlicher Text, so auch das Zusammenlegen mehrerer
([[opencivil.core.kurzform#normstellen|opencivil.core.kurzform.normstellen]]). Wo sie den Kern verlässt –
an einer Formel, einem Wert, einer Kurve –, wird sie eine
[[opencivil.core.sprache.normstelle#Normstelle|Normstelle]]: ein Satz, dessen Wörter am Ausgang aus einem festen
Wortschatz je Sprache kommen (`NORMSTELLE` in `<sprache>/woerter.py`).
Nummern, Normen, Namen und Titel ([[opencivil.core.sprache.normstelle#Konstanten|BLEIBT]]) bleiben, wie sie sind:
die SIA-Normen haben auf Französisch und Italienisch dieselbe Gliederung,
und das Buch von Lang, Huder, Amann und Puzrin gibt es nur deutsch
(Benutzer, 2026-12-17). Aus «Tabelle 8» wird «tableau 8», aus «Kap.
9.1.3» «chap. 9.1.3».

Ein neues Wort in einer Normstelle kommt zuerst in den Wortschatz, in allen
Sprachen; `tests/test_sprachen.py` liest jede Normstelle im Code und
verlangt es ([[opencivil.core.sprache.normstelle#unbekannte_woerter|unbekannte_woerter]]).

## Inhalt

### Normstelle

```python
class Normstelle(Satz)
```

Eine Normstelle, die am Ausgang ihre Wörter in der Sprache bekommt
([[opencivil.core.sprache.normstelle#normstelle_in|normstelle_in]]). Als `str` die deutsche.

### normstelle

```python
def normstelle(text: str) -> str
```

`text` als [[opencivil.core.sprache.normstelle#Normstelle|Normstelle]]; leer bleibt er gewöhnlicher Text.

### normstelle_in

```python
def normstelle_in(text: str, sprache: str) -> str
```

Die Normstelle `text` mit den Wörtern in `sprache`.

### _wortschatz

```python
@lru_cache(maxsize=None)
def _wortschatz(sprache: str) -> Tuple[Pattern[str], Dict[str, str]]
```

Das Muster aller Wörter und Wendungen des Wortschatzes, die längsten
zuerst – «nach Vorgabe, nicht nachgeschlagen» vor «nach Vorgabe» –,
und je eines seine Übersetzung. In der Prüfsprache steht es in ‹…›,
auch was bleibt ([[opencivil.core.sprache.normstelle#Konstanten|BLEIBT]]): es bleibt mit Absicht.

### unbekannte_woerter

```python
def unbekannte_woerter(text: str, deutsch: 'frozenset[str] | set[str]') -> List[str]
```

Die Wörter von `text`, die weder in `deutsch` (den Schlüsseln des
Wortschatzes) noch in [[opencivil.core.sprache.normstelle#Konstanten|BLEIBT]] stehen.


## Konstanten

- `BLEIBT = ('Stahlbeton II, 7.2 Platten', 'He, Gilbert & Song', 'Andreassen et a…` – Was in einer Normstelle in jeder Sprache bleibt: Titel und Namen.
- `_WORT = re.compile('(?<![\\w.])[^\\W\\d_]{2,}\\.?(?![\\w])')` – Ein Wort einer Normstelle: zwei Buchstaben und mehr, mit einem Punkt dahinter, wo er zur Abkürzung gehört («Kap.», «Gl.»). «A1», «B.4» und Formelzeichen wie «f_yd» sind keine.

## Braucht

- [[opencivil.core.sprache.text]]

## Gebraucht von

- [[opencivil.bewehrungssuche.bewertung]]
- [[opencivil.bewehrungssuche.buegel]]
- [[opencivil.bewehrungssuche.laengs]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.hilfe]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.wind]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.erddruck.wand]]
- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.geotechnik.erddruck]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.kippen]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.material.holz]]
- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.kennwerte]]
- [[opencivil.mauerwerk.konstruktion]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.nachweis.ueberdeckung]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.buch]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.hilfe]]
- [[opencivil.stuetzmauer.schnitte]]
- [[opencivil.stuetzmauer.unbewehrt]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.nachweise_einspannung]]
- [[opencivil.verbindungen.nachweise_fuss]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.verbund.stuetze]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.qakatalog]]
- [[opencivil.web.werkstoffkurven]]
