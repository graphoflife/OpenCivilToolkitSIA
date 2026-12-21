---
erzeugt: 8ca5d4535ec5
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/loesungsdaten.py
> eine Loesung als JSON, fuer die Oberflaeche.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/loesungsdaten.py)

## VERANTWORTUNG

Bildet [[opencivil.core.rechenwerk#Loesung|Loesung]], Protokoll, Zusammenfassung und Zuordnung auf
schlichte JSON-Strukturen ab. Zusammen mit [[opencivil.web.diagrammdaten]],
das die Punktfolgen der Diagramme liefert, ist das die einzige Stelle, die
beide Welten kennt.

Wichtig: hier wird nichts gerechnet und nichts formatiert, was der Rechenkern
nicht schon bestimmt hat. Die Oberflaeche bekommt fertige LaTeX-Zeichenketten
und fertig formatierte Zahlen – sie soll die Darstellung nicht ein zweites Mal
erfinden, sonst laufen Bericht und Bildschirm auseinander. Bis 2026-12-11
stand das mit dem Katalog ([[opencivil.web.katalogdaten]]) in `web/api.py`.

## Inhalt

### wert_dict

```python
def wert_dict(wert: Wert) -> dict
```

### protokoll_liste

```python
def protokoll_liste(protokoll: Protokoll, sprache: str='de') -> List[dict]
```

Die Herleitung, wie die Oberflaeche sie bekommt – in `sprache`, weil
jeder Block auch als Markdown und LaTeX mitkommt, fuer die Kopierknoepfe:
die sind gesetzt und lassen sich danach nicht mehr uebersetzen.

### kurzform_liste

```python
def kurzform_liste(protokoll: Protokoll, ziele: Sequence[str], sprache: str='de') -> List[dict]
```

Die Kurzform je Ziel ([[opencivil.core.kurzform#kurzform|opencivil.core.kurzform.kurzform]]) – ihre
Zeilen als Gleichungen, wie die Herleitung sie bekommt.

### loesung_dict

```python
def loesung_dict(loesung: Loesung, aufbau: Optional[Aufbau]=None, *, spannungsanalysen: Optional[dict]=None, sprache: str='de') -> dict
```

Vollstaendige Abbildung eines Rechenlaufs. `spannungsanalysen` sind die
Zeichendaten der Analysen, wo der Aufrufer sie schon hat – aus dem
Zwischenspeicher ([[opencivil.web.dienst#rechnen|opencivil.web.dienst.rechnen]]); sonst werden sie
hier gerechnet. In `sprache` gesetzt ist nur, was als Markdown oder
LaTeX mitkommt ([[opencivil.web.loesungsdaten#protokoll_liste|protokoll_liste]]); jeden anderen Satz uebersetzt
der Dienst am Ausgang. Der Zwischenspeicher kennt so keine Sprache.

### gebunden

```python
def gebunden(aufbau: Aufbau) -> Dict[str, Any]
```

Je Kennung eines Eintrags, den ein Fundament bindet: seine Liste, er
selbst, wie das Fundament ihn heute bindet – in der Form der Datei;
die Seite zeigt ihn gesperrt –, und wer ihn bindet (`von`): Liste,
Kennung und Name, dazu die Sätze, die die Seite an ihm zeigt: woher
er kommt, kurz in der Liste («aus Einzelfundament «F1»») und ganz über
seinen Eingaben, und wo er sich ändern lässt, wenn jemand es versucht.
Gespeichert wird er nie ([[opencivil.projekt.aufbau.kern#Aufbau|gebunden]]).

### stand

```python
def stand(projekt, aufbau: Aufbau, loesung: Loesung) -> dict
```

Wie es um das Projekt und jeden Eintrag steht
([[opencivil.bericht.projektstand|projektstand]]): die Kopfzeile, der Punkt an
jedem Eintrag links und die Uebersicht. `nachweis` und `grad` sind
die des massgebenden Nachweises.

### obergrenzen

```python
def obergrenzen(projekt) -> Dict[str, str]
```

Je Platte die Obergrenze der automatischen Bewehrung, fertig als Text –
«4712 mm²/m» oder «keine». Die Oberflaeche zeigt sie neben den Eingaben,
ohne selbst zu rechnen.

### warnungen

```python
def warnungen(aufbau: Aufbau) -> List[dict]
```

Die Hinweise des Aufbaus, je mit dem Namensraum seines Eintrags: die
Oberflaeche grenzt ihn ein wie alles andere ([[opencivil.projekt.aufbau.kern#Warnung|Warnung]]).

### zusammenfassungen

```python
def zusammenfassungen(loesung: Loesung, aufbau: Aufbau, sprache: str='de') -> dict
```

Je Bauteil seine Karten, dieselben wie im Bericht
([[opencivil.bericht.zusammenfassung#karten|karten]]): Gleichungen und
Tabellen wie in der Herleitung, mit LaTeX und Markdown fuer die
Kopierknoepfe, je Tabellenzeile ihr Auge, darunter die Saetze. Die
Oberflaeche faerbt eine Zeile nach dem Stand ihres Urteils und haengt
die Erklaerung als Tooltip an. Bis 2026-12-11 kamen die Nachweise, die
Kennzahlen, der Schubfluss, die Produkte und der Grund, warum es keinen
Nachweis gibt, je fuer sich, und die Seite legte daraus ihre Karten.

### zuordnung

```python
def zuordnung(aufbau: Aufbau) -> dict
```

Verbindet die Kennungen der Oberflaeche mit den Wert-IDs des Rechenwerks:
die Materialien und je Bauteilart unter ihrer Liste die Bauteile – je
Namensraum, Name und was [[opencivil.web.loesungsdaten#Konstanten|_ZUORDNUNG]] fuer ihre Art sagt.

### _werte

```python
def _werte(teil) -> dict
```

Wo die Werte eines Bauteils stehen, nach Kurzname.

### _systemzuordnung

```python
def _systemzuordnung(teil) -> dict
```

Je Querschnitt eines Systems, wo A und I stehen – und je Paar aus
Querschnitt und Material EA und EI.


## Konstanten

- `TAFEL = {TitelBlock: _titel_dict, TextBlock: _text_dict, GleichungBlock: _gle…` – Je Blockart, wie die Oberflaeche sie bekommt – jede als JSON-Objekt.
- `_ZUORDNUNG = {'platte': _plattenzuordnung, 'balkensystem': _systemzuordnung, 'balk…` – Was eine Bauteilart in der Zuordnung mehr hat als Namensraum und Name – ohne Eintrag ihre Werte ([[opencivil.web.loesungsdaten#_werte|_werte]]). Bis 2026-10-25 stand die Zuordnung je Art von Hand da, zwei Bloecke wortgleich.

## Braucht

- [[opencivil.bericht.formelsammlung]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bericht.projektstand]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.kurzform]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.projekt]]
- [[opencivil.web.anzeige]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.werkstoffkurven]]
- [[opencivil.web.zeichendaten]]

## Gebraucht von

- [[opencivil.web.dienst]]
