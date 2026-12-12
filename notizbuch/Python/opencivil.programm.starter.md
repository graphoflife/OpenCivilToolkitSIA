---
erzeugt: 246f1e597895
art: modul
tags: [modul]
---
> [!abstract] opencivil/programm/starter.py
> das Programm starten.
> Paket [[opencivil.programm]] · [Quelltext](../../opencivil/programm/starter.py)

## VERANTWORTUNG

`python3 -m opencivil.programm` startet den Server der Oberflaeche
([[opencivil.web.server]]) mit den Wegen des Programms
([[opencivil.programm.starter#Programm|Programm]]), oeffnet ein Fenster ([[opencivil.programm.fenster]])
und endet, wenn keines mehr offen ist
([[opencivil.programm.anwesenheit]]). Den Arbeitsstand legt die Seite
ueber ihn auf die Platte ([[opencivil.programm.arbeitsstand]]), in den
Ordner des Benutzers fuer seine Dokumente ([[opencivil.programm.pfade#dokumente|pfade.dokumente]]), nicht
ins Programm. Aus seinem Paket
traegt es sich auf Wunsch ins Menue und in Claude Desktop ein
([[opencivil.programm.einrichtung]]) und holt neue Fassungen
([[opencivil.programm.aktualisieren]]).


## AUS DEM MENUE

startet es ohne Terminal; was es meldet, ginge verloren. Mit
`--protokoll` kommt es in eine Datei im Zustandsordner
([[opencivil.programm.starter#protokollieren|protokollieren]]) – so startet es der Eintrag im Menue.


## EINMAL JE BENUTZER

Laeuft das Programm schon, startet ein zweiter Aufruf keinen zweiten Server:
er bittet den laufenden um ein neues Fenster ([[opencivil.programm.starter#anklopfen|anklopfen]]). Wer laeuft,
haelt eine Sperre auf eine Datei im Zustandsordner
([[opencivil.programm.sperre#sperren|sperren]]) und schreibt seine Adresse
daneben.


## EINE NEUE FASSUNG

Eine geholte Fassung laeuft ab dem naechsten Start. Wer das letzte Fenster
schliesst und das Programm gleich wieder oeffnet, traefe aber noch das alte,
das ein paar Sekunden nachlaeuft. Darum nennt ein zweiter Start beim
Anklopfen seinen Code ([[opencivil.programm.paketordner#Konstanten|CODE]]): ist
es ein anderer und kein Fenster mehr offen, endet das laufende Programm
sofort, und der zweite Start uebernimmt.


## PORT

[[opencivil.programm.starter#Konstanten|PORT]], immer derselbe: was die Seite sich merkt, legt der Browser je
Adresse ab, und unter einer anderen faende sie es nicht wieder. Ist er
besetzt, nimmt der Server den naechsten freien
([[opencivil.web.server#binden|opencivil.web.server.binden]]).

## Inhalt

### Programm

```python
class Programm
```

Das laufende Programm: der Server mit seinen Wegen, wer gerade
hinschaut, und was es in `dokumente` ablegt – ohne einen eigenen
Ordner im Ordner des Benutzers fuer seine Dokumente. Was es im Menue und
in Claude einrichtet, sagt `einrichtung`, wie es neue Fassungen holt,
`aktualisierung`; fehlen sie, nimmt es die seines Pakets
([[opencivil.programm.paketordner#paket|paket]]) – aus dem Quellcode
richtet es nichts ein und holt nichts. Pyodide liegt im Paket neben den
Fassungen des Programms, nicht in ihnen: der Server liefert es von dort.
Die Sprache, die die Seite wählt, merkt es sich in `einstellungsdatei`
– dort liest sie der Zugang für Claude ([[opencivil.mcp.server]]).

#### Programm.steckbrief

```python
def steckbrief(self, _rumpf: Any=None) -> Antwort
```

Wer hier laeuft, und wo sein Arbeitsstand liegt – fuer die Seite und einen zweiten Start.

#### Programm.hier

```python
def hier(self, rumpf: Any) -> Antwort
```

Eine Seite meldet sich: sie ist offen.

#### Programm.weg

```python
def weg(self, rumpf: Any) -> Antwort
```

Eine Seite meldet sich ab.

#### Programm.neues_fenster

```python
def neues_fenster(self, rumpf: Any=None) -> Antwort
```

Oeffnet ein Fenster – beim Start, und fuer jeden weiteren. Klopft ein
Programm mit anderem Code an (`{"code": …}`, Dateikopf, «Eine neue
Fassung») und ist kein Fenster mehr offen, endet dieses statt dessen.

#### Programm.sprache_merken

```python
def sprache_merken(self, rumpf: Any) -> Antwort
```

Die Seite hat eine Sprache gewählt (`{"sprache": "fr"}`): ab jetzt
antwortet auch Claude in ihr. Was sonst in den Einstellungen steht, bleibt.

#### Programm.betreiben

```python
def betreiben(self, ordner: Path, *, mit_fenster: bool=True) -> None
```

Bedient die Oberflaeche, bis kein Fenster mehr offen ist – oder Strg+C.

### anklopfen

```python
def anklopfen(ordner: Path, *, mit_fenster: bool=True) -> Optional[str]
```

Die Adresse des laufenden Programms, das auf Wunsch ein neues Fenster
oeffnet – `None`, wenn keines antwortet, oder wenn es abtritt, weil
dieser Start ein anderes Programm ist.

### protokollieren

```python
def protokollieren(pfad: Path) -> None
```

Leitet alles, was das Programm meldet, in die Datei `pfad` – auch was
Python bei einem Absturz schreibt. Jeder Start haengt an, mit Zeit und
Prozess; ab [[opencivil.programm.starter#Konstanten|PROTOKOLL_BYTES]] beginnt sie leer. Kuerzen, nicht
loeschen: ein laufendes Programm schreibt sonst in eine Datei, die es
nicht mehr gibt.

### main

```python
def main(argumente: Optional[Sequence[str]]=None) -> None
```


## Konstanten

- `PORT = 8262` – Der Port des Programms – 262 wie die SIA 262.
- `ANKLOPFEN_S = 15.0` – So lange klopft ein zweiter Start beim laufenden Programm an, das vielleicht eben erst startet oder gerade endet, in Sekunden.
- `TAKT_S = 1.0` – Wie oft das Programm nachsieht, ob noch ein Fenster offen ist.
- `SPERRE = 'laeuft.lock'` – Die Datei im Zustandsordner, auf die das laufende Programm seine Sperre haelt.
- `ADRESSE = 'laeuft.json'` – Die Datei daneben, in der steht, wo es laeuft.
- `PROTOKOLL = 'protokoll.txt'` – Wohin es mit `--protokoll` meldet, auch daneben – und ab welcher Groesse das Protokoll beim naechsten Start leer beginnt.
- `PROTOKOLL_BYTES = 1000000`
- `EIGENE_ADRESSE = re.compile('http://127\\.0\\.0\\.1:\\d+/')` – Was in [[opencivil.programm.starter#Konstanten|ADRESSE]] als Adresse taugt: nur eine auf diesem Rechner.
- `_DIREKT = urllib.request.build_opener(urllib.request.ProxyHandler({}))` – Ohne Proxy: eine Anfrage an 127.0.0.1 geht nie ueber einen.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.programm]]
- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.anwesenheit]]
- [[opencivil.programm.arbeitsstand]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.einstellungen]]
- [[opencivil.programm.fenster]]
- [[opencivil.programm.merken]]
- [[opencivil.programm.paketordner]]
- [[opencivil.programm.pfade]]
- [[opencivil.programm.sperre]]
- [[opencivil.programm.windows]]
- [[opencivil.web.dienst]]
- [[opencivil.web.server]]
- [[opencivil.web.umschlag]]

## Gebraucht von

- [[opencivil.programm.__main__]]
