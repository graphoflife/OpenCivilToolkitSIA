---
erzeugt: 2c898082df61
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/lesen.py
> was in einer Projektdatei stehen darf, und wie es gelesen wird.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/lesen.py)

## VERANTWORTUNG

Ein Leser fuer jeden Eintrag ([[opencivil.projekt.lesen#lesen|lesen]]) und eine Pruefung fuer jedes
Feld ([[opencivil.projekt.lesen#felder_pruefen|felder_pruefen]], [[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]), beide aus den Feldern
der Datenklassen: was ein Feld annehmen darf, steht an ihm selbst
([[opencivil.projekt.felder|felder]]). Was nicht stimmt, meldet ein
[[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]] mit seinem Ort. Was Masken
und Zugang ueber die Felder erfahren, sagt
[[opencivil.projekt.feldkatalog|feldkatalog]]. Bis 2026-12-11 stand das alles hier.


## STRENG

Gelesen wird, was dasteht, und nichts sonst. Ein Feld, das es nicht gibt, ein
Text statt einer Zahl, eine Wahl, die es nicht gibt – jedes meldet sich, mit
dem Ort in der Datei und dem Wert. Umgedeutet wird nichts: ein unbekanntes
Feld ist meist ein Tippfehler, und ein still uebergangener Tippfehler rechnet
mit der Vorgabe statt mit der Zahl des Benutzers. Eine Datei in einer
aelteren Form liest der Leser nicht selbst: in die heutige bringen sie die
Uebergaenge ihrer Datenfassung ([[opencivil.projekt.datenfassung|datenfassung]]), mit
einem Satz je Anpassung.

Eine genaue Zahl steht danach gekuerzt da, «0.25» als «1/4»
([[opencivil.algebra.text#gekuerzt|gekuerzt]]): dieselbe Zahl, einmal
geschrieben. Was sich nicht lesen laesst, bleibt, wie es dasteht, und
meldet sich vor dem Rechnen.

Was fehlt, bekommt die Vorgabe: die des Feldes – und bei einem Eintrag, der
in einem Eintrag steht, die eines frischen an dieser Stelle. Die Rechenwahl
des Knickens rechnet ohne Angabe praezise, nicht von Hand wie eine Rechenwahl
fuer sich.


## EINE TUER

Dieselbe Pruefung laeuft vor jedem Rechnen ueber das ganze Projekt
([[opencivil.projekt.projekt#Projekt.pruefen|pruefen]]). Was in Python gebaut
wurde, ohne Datei, geht durch dieselbe Tuer wie eine Datei: ein «festt» im
Linienlager meldet sich hier und wird nicht still zur Feder.


## FORM BEIM LESEN, INHALT VOR DEM RECHNEN

Beim Lesen zaehlt die Form: Typ, Wahl, Pflicht. Was erst das Rechnen braucht
– der Bereich eines Feldes, eine Dicke groesser als null, die Regeln ueber
mehrere Felder (`regeln`) –, prueft [[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]] vor jedem
Rechnen; das Material, auf das eine Platte zeigt, der Aufbau. Eine abgelegte
Platte mit h = 0 soll sich oeffnen und korrigieren lassen. Bis 2026-10-17
hielt eine negative Kriechzahl schon das Oeffnen auf, eine negative
Ueberdeckung erst das Rechnen.

## Inhalt

### lesen

```python
def lesen(cls: type, roh: Any, wo: str, basis: Any=None) -> Any
```

Ein Eintrag der Klasse `cls` aus `roh`, einem Woerterbuch aus der Datei.

`wo` nennt den Ort in Meldungen. `basis` ist der Eintrag, dessen Werte
fuer fehlende Felder gelten – ohne sie die Vorgaben der Klasse. Jeder
gelesene Eintrag ist danach geprueft ([[opencivil.projekt.lesen#felder_pruefen|felder_pruefen]]).

Aus Python darf `roh` auch schon ein Eintrag der Klasse sein, etwa ein
Stichwort der Fassade: er bleibt, wie er ist, und wird ganz geprueft.

### _wert_lesen

```python
def _wert_lesen(roh: Any, typ: Any, wo: str, f: dataclasses.Field, vorbild: Any) -> Any
```

Ein Feld aus der Datei. Eintraege und Listen von Eintraegen werden
gelesen; Zahlen bleiben, was sie sind – nur eine ganze Zahl aus JSON wird
dort, wo eine Zahl hingehoert, zur Gleitkommazahl, und eine ganze
Gleitkommazahl dort, wo eine ganze Zahl hingehoert, zur ganzen. Ob der
Wert passt, sagt danach [[opencivil.projekt.lesen#felder_pruefen|felder_pruefen]].

### _gekuerzt

```python
def _gekuerzt(text: str, feld: Bruchfeld) -> str
```

Eine genaue Zahl gekuerzt ([[opencivil.algebra.text#gekuerzt|gekuerzt]]) –
was sich nicht lesen laesst, wie es dasteht: das meldet vor dem Rechnen
[[opencivil.projekt.lesen#_bruch_widersprueche|_bruch_widersprueche]].

### _zahl_lesen

```python
def _zahl_lesen(roh: Any, typ: Any) -> Any
```

Eine Zahl, wie JSON sie bringt, in der Art des Feldes – alles andere unveraendert.

### felder_pruefen

```python
def felder_pruefen(eintrag: Any, wo: str, *, tief: bool=True) -> None
```

Prueft die Form jedes Feldes eines Eintrags gegen das, was an ihm steht:
Typ, Wahl, Pflicht. `tief`: auch jeden Eintrag darin.

### _nicht_moeglich

```python
def _nicht_moeglich(wert: Any, f: dataclasses.Field, moeglich: Any) -> str
```

«'x' gibt es als 'art' nicht. Möglich sind: …» – für eine Wahl.

### _blatt_pruefen

```python
def _blatt_pruefen(wert: Any, typ: Any, f: dataclasses.Field, wo: str) -> None
```

Ein Text, eine Zahl, ein Schalter, eine Wahl – und was an seinem Feld steht.

### inhalt_pruefen

```python
def inhalt_pruefen(eintrag: Any, wo: str, ohne: Iterable[str]=()) -> None
```

Haelt beim ersten der [[opencivil.projekt.lesen#widersprueche|widersprueche]] an – die anderen rechnet es
gar nicht erst.

### widersprueche

```python
def widersprueche(eintrag: Any, wo: str, ohne: Iterable[str]=()) -> Iterator[ProjektFehler]
```

Was erst das Rechnen braucht – nach der Form, vor jedem Rechnen, je
Grund ein Fehler:
jede Zahl gegen ihren Bereich ([[opencivil.projekt.felder#bereich|bereich]])
– eine Liste davon mit mindestens einer –, jeden Eintrag darin ebenso,
jede gegen das Feld, das sie begrenzt
([[opencivil.core.bereich#Bereich|bis_feld]],
[[opencivil.core.bereich#Bereich|quer_zu]]), und danach die Namen
seiner Faelle (`fallnamen()`) und die Regeln des Eintrags ueber mehrere
Felder, `regeln(wo)`. Die Form ist da schon geprueft: ein Eintrag
steht, wo einer hingehoert, eine Zahl, wo eine Zahl hingehoert. Die
Felder in `ohne` prueft, wer sie einzeln prueft – der Aufbau jedes
Material und jedes Bauteil fuer sich
([[opencivil.projekt.aufbau#aufbauen|aufbauen]]).

Zuerst der Name, wo einer Pflicht ist ([[opencivil.projekt.lesen#_ist_name|_ist_name]]): leer oder nur
Leerzeichen sagt «noch kein Name», wie das Namensfeld ihn abweist.

Jeder Grund, nicht nur der erste: hinter einem Widerspruch, der schon
dastand, saehe sonst keiner einen neuen (`eintrag_pruefen` im Dienst).
Bis 2026-12-11 hielt die Pruefung beim ersten an.

### _bruch_widersprueche

```python
def _bruch_widersprueche(feld: Bruchfeld, text: str, wo: str) -> Iterator[ProjektFehler]
```

Was an einer genauen Zahl nicht geht ([[opencivil.projekt.felder#bruchfeld|bruchfeld]]):
leer fehlt sie nur – grau –, was dasteht und sich nicht lesen laesst,
ist falsch, ebenso eine Zahl ausserhalb ihres Bereichs. Die Meldung
nennt sie, wie sie dasteht: «-1/3», nicht -0.333333.

### _ist_name

```python
def _ist_name(f: dataclasses.Field) -> bool
```

Ob ein Feld der Name seines Eintrags ist, ohne Vorgabe. Leer haelt er
nicht schon das Lesen auf, sondern erst das Rechnen seines Bauteils
([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]): bis 2026-11-19 liess ein leerer Fallname aus
einer bearbeiteten Datei das ganze Projekt nicht mehr oeffnen (Benutzer:
nur seine Platte oder Analyse rechnet nicht).

### _zeigen

```python
def _zeigen(wert: Any) -> str
```

Ein Wert, wie er in einer Meldung steht – ein Text in Anfuehrungszeichen.


## Braucht

- [[opencivil.algebra.text]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.netz]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.dienst]]
