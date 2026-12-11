---
erzeugt: 0dccee83cc21
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/api.py
> Uebersetzung der Rechenergebnisse nach JSON.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/api.py)

## VERANTWORTUNG

Bildet [[opencivil.core.rechenwerk#Loesung|Loesung]], Protokoll, Zusammenfassung und Katalogdaten auf
schlichte JSON-Strukturen ab. Zusammen mit [[opencivil.web.diagrammdaten]],
das die Punktfolgen der Diagramme liefert, ist das die einzige Stelle, die
beide Welten kennt.

Wichtig: hier wird nichts gerechnet und nichts formatiert, was der Rechenkern
nicht schon bestimmt hat. Die Oberflaeche bekommt fertige LaTeX-Zeichenketten
und fertig formatierte Zahlen – sie soll die Darstellung nicht ein zweites Mal
erfinden, sonst laufen Bericht und Bildschirm auseinander.

## Inhalt

### _rechenarten

```python
def _rechenarten(arten) -> list
```

Die Rechenarten mit Beschriftung – und ob die Kriechzahl bei ihnen wirkt.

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
def _vorlage(cls: type) -> Dict[str, Any]
```

Wie ein frischer Eintrag dieser Klasse aussieht ([[opencivil.projekt.eintraege#Beschreibung.frisch|Beschreibung.frisch]])
– ohne Kennung, Namen und Materialien: die setzt die Oberflaeche.

### _neues_projekt

```python
def _neues_projekt() -> Dict[str, Any]
```

Ein neues Projekt der Mappe, wie «+» oben links es anlegt: mit dem ersten
Beton und Stahl ([[opencivil.projekt.projekt#Projekt.neu|Projekt.neu]]) und mit den Sandboxen.

### klassen

```python
def klassen() -> Dict[str, type]
```

Jede Klasse von Eintraegen unter dem Projekt, unter ihrem Namen ohne
«Eintrag», klein: `grundbruch`, `schicht`, `kombination` – so
heissen ihre Feldangaben und ihre Vorlage im Katalog.

### _vorgaben

```python
def _vorgaben() -> Dict[str, List[dict]]
```

Je Klasse von Eintraegen, unter ihrem Namen im Katalog, die Gruppen der
Vorgaben ihres Nachweises ([[opencivil.core.vorgaben]]) – fuer jede
Stellung der Wahlen, nach denen sie sich richten, mit den Werten, die die
Beschreibung fuer diese Wahlen kennt.

### katalog

```python
def katalog() -> dict
```

Alles, was die Oberflaeche zum Aufbau ihrer Auswahlfelder braucht.

### obergrenzen

```python
def obergrenzen(projekt) -> Dict[str, str]
```

Je Platte die Obergrenze der automatischen Bewehrung, fertig als Text –
«4712 mm²/m» oder «keine». Die Oberflaeche zeigt sie neben den Eingaben,
ohne selbst zu rechnen.

### _erzeugnis_dict

```python
def _erzeugnis_dict(erzeugnis: Erzeugnis, sorte: str) -> dict
```

Ein Erzeugnis einer Sorte: Art, ⌀ in mm, Fläche in mm², Bezeichnung und der Modul, der gilt.

### wert_dict

```python
def wert_dict(wert: Wert) -> dict
```

### protokoll_liste

```python
def protokoll_liste(protokoll: Protokoll) -> List[dict]
```

### kurzform_liste

```python
def kurzform_liste(protokoll: Protokoll, ziele: Sequence[str]) -> List[dict]
```

Die Kurzform je Ziel ([[opencivil.core.kurzform#kurzform|opencivil.core.kurzform.kurzform]]) – ihre
Zeilen als Gleichungen, wie die Herleitung sie bekommt.

### loesung_dict

```python
def loesung_dict(loesung: Loesung, aufbau: Optional[Aufbau]=None, *, spannungsanalysen: Optional[dict]=None) -> dict
```

Vollstaendige Abbildung eines Rechenlaufs. `spannungsanalysen` sind die
Zeichendaten der Analysen, wo der Aufrufer sie schon hat – aus dem
Zwischenspeicher ([[opencivil.web.dienst#rechnen|opencivil.web.dienst.rechnen]]); sonst werden sie
hier gerechnet.

### warnungen

```python
def warnungen(aufbau: Aufbau) -> List[dict]
```

Die Hinweise des Aufbaus, je mit dem Namensraum seines Eintrags: die
Oberflaeche grenzt ihn ein wie alles andere ([[opencivil.projekt.aufbau.kern#Warnung|Warnung]]).

### kennzahltabellen

```python
def kennzahltabellen(aufbau: Aufbau, loesung: Loesung) -> dict
```

Je Bauteil mit Kennzahlen ihre Tabelle – dieselbe wie im Bericht
([[opencivil.bericht.zusammenfassung#kennzahlentabelle|kennzahlentabelle]]), mit LaTeX
und Markdown fuer die Kopierknoepfe. Je Zeile dazu ihr Wert als Ziel des
Auges, wie bei den Nachweisen, und ihre Erklaerung als Tooltip
(Benutzer, 2026-11-25). Auch ohne Lastfall, darum nicht in der
Zusammenfassung, die es nur mit Urteilen gibt. Welche Kennzahlen ein
Bauteil hat, sagt es selbst; die meisten haben keine.

### schubflusstabellen

```python
def schubflusstabellen(aufbau: Aufbau, loesung: Loesung) -> dict
```

Je Querschnittsanalyse mit Schnitt und Fall des Schubflusses ihre
Tabelle – dieselbe wie im Bericht
([[opencivil.bericht.zusammenfassung#schubfluss|schubfluss]]), je Zeile mit dem
Schubfluss als Ziel des Auges – und die Saetze darunter. Trennt kein
Schnitt etwas ab, gibt es nur die Saetze.

### produkttabellen

```python
def produkttabellen(aufbau: Aufbau, loesung: Loesung) -> dict
```

Je Bauteil mit Produkten ihre Stueckliste – dieselbe wie im Bericht
([[opencivil.bericht.zusammenfassung#produkte|produkte]]) – und die
Meldungen darunter. Geht keine Zeile auf, gibt es nur die Meldungen.

### zusammenfassungen

```python
def zusammenfassungen(loesung: Loesung, aufbau: Aufbau) -> dict
```

Je Platte die Nachweistabelle – Zeilen **und** ihr LaTeX.

Was darin steht, darueber und darunter, baut
[[opencivil.bericht.zusammenfassung]] – dieselben Stuecke, die auch
im Bericht stehen. Hier werden sie nur abgebildet; die Oberflaeche faerbt
ein, was `stand` sagt, und haengt die Begruendung als Tooltip an die
Zeile.

### zuordnung

```python
def zuordnung(aufbau: Aufbau) -> dict
```

Verbindet die Kennungen der Oberflaeche mit den Wert-IDs des Rechenwerks:
die Materialien und je Bauteilart unter ihrer Liste die Bauteile – je
Namensraum, Name und was [[opencivil.web.api#Konstanten|_ZUORDNUNG]] fuer ihre Art sagt.

### _werte

```python
def _werte(teil) -> dict
```

Wo die Werte eines Bauteils stehen, nach Kurzname.

### _systemzuordnung

```python
def _systemzuordnung(teil) -> dict
```

Je Querschnitt eines Systems, wo A und I stehen – und je Paar aus Querschnitt und Material EA und EI.


## Konstanten

- `_WERKSTOFFSAETZE = [{'wert': s.value, 'beschriftung': s.beschriftung, 'kurz': s.kurz} fo…` – Die Wertesaetze und Betongesetze mit Beschriftung – dieselben in der Querschnittsanalyse und in jeder Spannung-Dehnung-Analyse. `kurz` fuer die Karte einer Analyse, in der die lange nicht Platz hat. Die Woerter stehen beim Wertesatz selbst.
- `_VERSCHMIERUNGEN = {'flaeche': ('Stahlfläche', 'Die Stahlfläche der ganzen Linie, von Ha…` – Wie die Angaben einer verschmierten Stablinie heissen: kurz im Schalter, lang in seinem Titel – je Angabe, die die Beschreibung kennt.
- `_DECKENGROESSEN = {'m_x': ('m_x', 'Moment m_x'), 'm_y': ('m_y', 'Moment m_y'), 'm_xy': …` – Wie die Ergebnisbilder einer Decke heissen: kurz im Schalter, lang ueber dem Bild – je Groesse, die die Beschreibung kennt. M und V sind die eines ganzen Trägers.
- `_VERFAHREN = {Verfahren.STREIFEN: ('Streifenmethode', 'Jede Last in Streifen zweie…` – Wie die Verfahren einer Decke heissen: kurz im Schalter, lang in seinem Titel. Gerechnet wird in [[opencivil.decke]].
- `_AUFTEILUNGEN = {Aufteilung.AUTOMATISCH: ('automatisch', 'Je Stelle nach ihren Lagern…` – Wie die Aufteilungen einer Decke heissen: kurz im Schalter, lang in seinem Titel. Die Regel dahinter steht in [[opencivil.decke.aufteilung]].
- `TAFEL = {TitelBlock: _titel_dict, TextBlock: _text_dict, GleichungBlock: _gle…` – Je Blockart, wie die Oberflaeche sie bekommt – jede als JSON-Objekt.
- `_ZUORDNUNG = {'platte': _plattenzuordnung, 'balkensystem': _systemzuordnung, 'balk…` – Was eine Bauteilart in der Zuordnung mehr hat als Namensraum und Name – ohne Eintrag ihre Werte ([[opencivil.web.api#_werte|_werte]]). Bis 2026-10-25 stand die Zuordnung je Art von Hand da, zwei Bloecke wortgleich.

## Braucht

- [[opencivil.bericht.formelsammlung]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.bewehrungssuche]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.kurzform]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.wert]]
- [[opencivil.decke.modell]]
- [[opencivil.decke.schnitt]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.standort]]
- [[opencivil.fachwerkmodell.verfahren]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.material.arten]]
- [[opencivil.material.beton]]
- [[opencivil.material.betonstahl]]
- [[opencivil.material.holz]]
- [[opencivil.material.spannstahl]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.rissanforderung]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.qa_lastfaelle]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.stabilitaet]]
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
- [[opencivil.web.anzeige]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.systemkatalog]]
- [[opencivil.web.umschlag]]
- [[opencivil.web.werkstoffkurven]]
- [[opencivil.web.zeichendaten]]

## Gebraucht von

- [[opencivil.mcp.werkzeuge]]
- [[opencivil.web.dienst]]
