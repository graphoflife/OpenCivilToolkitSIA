---
erzeugt: b68e3c5746f6
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/felder.py
> was an einem Feld einer Beschreibung steht.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/felder.py)

## VERANTWORTUNG

Was ein Feld annehmen darf, steht an ihm selbst:

* sein Typ – Text, Zahl, ganze Zahl, Schalter, Liste, Zuordnung, Eintrag,
  oder eine Wahl ([[opencivil.core.wahl#Wahl|Wahl]]), deren Mitglieder es
  annimmt;
* eine Teilmenge davon ([[opencivil.projekt.felder#einer_von|einer_von]]) – die Werte, die es gibt;
* bei der Kennung eines Materials die Arten, die es nehmen darf
  ([[opencivil.projekt.materialfelder#materialfeld|materialfeld]]) – geprueft erst
  beim Aufbau, denn welches Material welche Art hat, weiss nur das Projekt;
* ein Text ohne Vorgabe ist Pflicht und darf nicht leer sein – ausser einem
  Namen: ohne ihn haelt erst das Rechnen sein Bauteil an
  ([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]);
* ein Bereich ([[opencivil.projekt.felder#bereich|bereich]]) – wo seine Zahl liegen muss;
* eine genaue Zahl als Text ([[opencivil.projekt.felder#bruchfeld|bruchfeld]]) – «1/3», «0.25», wo es
  geht «∞»; der Kern liest sie ohne Rundung
  ([[opencivil.algebra.text#bruch|bruch]]).

Hier stehen die Merkmale und wie man sie liest: Typen, Wahlen, Bereiche und
Vorgaben, je Klasse einmal gesucht ([[opencivil.projekt.felder#feld_von|feld_von]]). Was der Leser daraus
macht, steht in [[opencivil.projekt.lesen|lesen]], was Masken und Zugang
erfahren, in [[opencivil.projekt.feldkatalog|feldkatalog]]. Bis 2026-12-11 stand
alles in [[opencivil.projekt.lesen|lesen]], und ein Feld wurde an vier
Stellen der Reihe nach unter allen gesucht.


## WAHLEN SIND MITGLIEDER

Ein Wahlfeld haelt das Mitglied seiner Wahl, nicht den Text: aus «hoch» in
der Datei wird `Rissanforderung.HOCH`, und wer im Code einen Text
zuweist, bekommt ebenso das Mitglied ([[opencivil.projekt.felder#wahl_aus_text|wahl_aus_text]], aufgerufen von
`Beschreibung.__setattr__`). Geschrieben wird der Text – `json.dumps`
schreibt eine Wahl als ihren Wert, die Dateien bleiben Zeichen fuer Zeichen
gleich. Bis 2026-10-17 hielten die Felder Text, und rund dreissig Stellen
machten daraus wieder das Mitglied. Dasselbe gilt fuer jeden Wert einer
Zuordnung von Wahlen, etwa den Wertesatz je Material ([[opencivil.projekt.felder#je_material|je_material]]).

## Inhalt

### _felder

```python
@functools.lru_cache(maxsize=None)
def _felder(cls: type) -> Dict[str, dataclasses.Field]
```

Die Felder einer Datenklasse nach Namen – je Klasse einmal.

### feld_von

```python
def feld_von(cls: type, name: str) -> dataclasses.Field
```

Das Feld `name` einer Datenklasse.

### einer_von

```python
def einer_von(moeglich: Iterable[Any], vorgabe: Any=dataclasses.MISSING) -> Any
```

Ein Feld, das nur einen dieser Werte annimmt – die Pruefung kennt sie von hier.

### teil

```python
def teil(fabrik: Callable[[], Any], *, heisst: str) -> Any
```

Ein Feld, das einen ganzen Eintrag haelt – die Grundbewehrung einer Lage,
die Rechenwahl der Tragsicherheit –, mit dem Wort, unter dem es in
Meldungen steht: wie die Maske es nennt, «Lage 2, Grund», nicht wie die
Datei, «Lage 2, grund» (Benutzer, 2026-11-21). Ein Element einer Liste
nennt seine Klasse (`IM_ORT`, [[opencivil.projekt.meldung#_ort|_ort]]).

### im_ort

```python
def im_ort(f: dataclasses.Field) -> str
```

Wie das Feld `f` als Teil eines Orts heisst – sein Wort ([[opencivil.projekt.felder#teil|teil]]), sonst sein Name.

### je_material

```python
def je_material(vorgabe: Any, moeglich: Optional[Iterable[Any]]=None) -> Any
```

Ein Feld, das je Material eine Wahl haelt, unter der Kennung des
Materials – den Wertesatz etwa. Ein Material ohne eigene Wahl waehlt
`vorgabe` ([[opencivil.projekt.felder#vorgabe_je_material|vorgabe_je_material]]); `moeglich` begrenzt die Wahl
wie bei [[opencivil.projekt.felder#einer_von|einer_von]]. Eine Zuordnung und keine Liste: zwei Wahlen
fuer dasselbe Material kann es so nicht geben. Bis 2026-11-20 hielt die
Querschnittsanalyse eine Liste und wies doppelte Eintraege eigens ab.

### vorgabe_je_material

```python
def vorgabe_je_material(cls: type, feld: str) -> Any
```

Was ein Material im Feld `feld` ([[opencivil.projekt.felder#je_material|je_material]]) waehlt, solange es keine eigene Wahl hat.

### bereich

```python
def bereich(vorgabe: Any=dataclasses.MISSING, *, heisst: str, einheit: Optional[Einheit]=None, ueber: Optional[float]=None, ab: Optional[float]=None, bis: Optional[float]=None, unter: Optional[float]=None, bis_feld: Optional[str]=None, unter_feld: Optional[str]=None, bis_faktor: float=1.0, quer_zu: Optional[Tuple[str, float]]=None, fabrik: Optional[Callable[[], Any]]=None, zeichen: Optional[str]=None) -> Any
```

Ein Feld, dessen Zahl in einem [[opencivil.core.bereich#Bereich|Bereich]] liegen muss – eine
Kriechzahl ab null etwa. Bei einer Liste von Zahlen gilt er fuer jede,
und leer ist sie nie ([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]); ihre Vorgabe kommt dann
aus `fabrik`. `bis_feld` nennt ein Feld, dessen Zahl diese nicht
uebersteigt, `unter_feld` eines, unter dessen Zahl sie bleibt
([[opencivil.core.bereich#Bereich|Bereich.bis_offen]]) – wie `bis` und `unter`. `zeichen`
steht in einer engen Maske statt des Namens, der dann ihr Titel ist:
«h_p» statt «Höhe der Rippe h_p» ([[opencivil.projekt.feldkatalog#feldangaben|feldangaben]]).

### Bruchfeld

```python
@dataclasses.dataclass(frozen=True)
class Bruchfeld
```

Was an einem Feld fuer eine genaue Zahl steht ([[opencivil.projekt.felder#bruchfeld|bruchfeld]]): wie
es heisst und wo seine Zahl liegen muss, als [[opencivil.core.bereich#Bereich|Bereich]] ohne
Einheit – und ob es «∞» nimmt.

- `bereich: Bereich`
- `unendlich: bool = False`

#### Bruchfeld.heisst

```python
@property
def heisst(self) -> str
```

#### Bruchfeld.angabe

```python
def angabe(self) -> Dict[str, Any]
```

Fuer die Masken: ein Textfeld, das Brueche nimmt – und, wo es geht, «∞».

### bruchfeld

```python
def bruchfeld(vorgabe: Optional[str], *, heisst: str, unendlich: bool=False, ueber: Optional[float]=None, ab: Optional[float]=None, bis: Optional[float]=None) -> Any
```

Ein Feld fuer eine genaue Zahl, als Text gespeichert: «1/3» bleibt ein
Drittel, in der Datei wie in der Rechnung ([[opencivil.algebra.text]]).
`unendlich`: es nimmt auch «∞». Die Grenzen wie bei [[opencivil.projekt.felder#bereich|bereich]];
geprueft wird vor dem Rechnen
([[opencivil.projekt.lesen#widersprueche|widersprueche]]) – und vom Feld, bevor
es einen Text nimmt (`eintrag_pruefen` im Dienst). Ein `Optional`
darf leer bleiben, `None`.

### als_groesse

```python
def als_groesse(eintrag: Any, feld: str) -> Groesse
```

Die Zahl eines Feldes als Groesse, in der Einheit seines Bereichs – der,
in der die Maske sie zeigt ([[opencivil.projekt.feldkatalog#feldangaben|feldangaben]]); ohne Einheit
einheitslos. So steht die Einheit einer Eingabe nur an ihrem Feld.

### bereiche_der_felder

```python
@functools.lru_cache(maxsize=None)
def bereiche_der_felder(cls: type) -> Dict[str, Bereich]
```

Die Bereiche der Felder einer Klasse, nach Feldnamen – je Klasse einmal.

### vorgabe_von

```python
def vorgabe_von(f: dataclasses.Field) -> Any
```

Die Vorgabe eines Feldes – auch eine aus `default_factory` –, sonst [[opencivil.projekt.felder#Konstanten|KEINE]].

### typen_der_felder

```python
@functools.lru_cache(maxsize=None)
def typen_der_felder(cls: type) -> Dict[str, Any]
```

Die Typen der Felder, aufgeloest – je Klasse einmal.

### ist_wahl

```python
def ist_wahl(typ: Any) -> bool
```

### _wahlfelder

```python
@functools.lru_cache(maxsize=None)
def _wahlfelder(cls: type) -> Dict[str, type]
```

Je Wahlfeld einer Datenklasse seine Wahl – je Klasse einmal.

### _wahlzuordnungen

```python
@functools.lru_cache(maxsize=None)
def _wahlzuordnungen(cls: type) -> Dict[str, type]
```

Je Feld, das eine Zuordnung von Wahlen haelt ([[opencivil.projekt.felder#je_material|je_material]]), die Wahl seiner Werte.

### wahl_von

```python
def wahl_von(cls: type, feld: str) -> tuple
```

Was ein Wahlfeld annehmen kann – seine Teilmenge, sonst jedes Mitglied seiner Wahl.

### wahl_aus_text

```python
def wahl_aus_text(cls: type, feld: str, wert: Any) -> Any
```

Text in einem Wahlfeld wird sein Mitglied – beim Lesen einer Datei und
wo Python einen Text zuweist. Ein Text, den es nicht gibt, bleibt Text:
die Pruefung meldet ihn dann mit seinem Ort ([[opencivil.projekt.lesen#felder_pruefen|felder_pruefen]]).

### _mitglied

```python
def _mitglied(wahl: type, wert: Any) -> Any
```

Ein Text als Mitglied der Wahl – ein Text, den es nicht gibt, bleibt Text.

### art_von

```python
def art_von(typ: Any)
```

Was fuer ein Feld es ist: `optional`, `liste`, `zuordnung`,
`eintrag` – mit dem Typ darin – oder ein Blatt.


## Konstanten

- `KEINE = object()` – Ein Feld ohne Vorgabe.

## Braucht

- [[opencivil.core.bereich]]
- [[opencivil.core.einheiten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.bindung]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.durchstanzen]]
- [[opencivil.projekt.aufbau.erdbeben]]
- [[opencivil.projekt.aufbau.erddruck]]
- [[opencivil.projekt.aufbau.fachwerkmodell]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.aufbau.schnee_wind]]
- [[opencivil.projekt.aufbau.setzung]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.aus_schnee_wind]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.profile]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.qa_lastfaelle]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.projekt.schubfluss]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.spannglieder]]
- [[opencivil.projekt.stabilitaet]]
- [[opencivil.projekt.staebe]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.projekt.verbindung_holz_beton]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.web.dienst]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.systemkatalog]]
