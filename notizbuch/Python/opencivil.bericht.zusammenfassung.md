---
erzeugt: 407b1cd65ee4
art: modul
tags: [modul]
---
> [!abstract] opencivil/bericht/zusammenfassung.py
> was in der Zusammenfassung steht.
> Paket [[opencivil.bericht]] · [Quelltext](../../opencivil/bericht/zusammenfassung.py)

## VERANTWORTUNG

Je Bauteil seine Karten, in ihrer Folge ([[opencivil.bericht.zusammenfassung#karten|karten]]): was ueber der
Nachweistabelle steht (Angaben, Bewehrung, die Faktoren des Grundbruchs oder
die Schichten der Setzung), die gefuehrten Urteile mit dem, was darunter
steht (Hinweise, still verfehlte), und was auch ohne Lastfall dasteht
(Kennzahlen, Schubfluss, Produkte). Als Bloecke und Saetze, nicht als
Aussehen: dieselben Karten setzen der Bericht
([[opencivil.bericht.gliederung#bericht|opencivil.bericht.gliederung.bericht]]), die Oberflaeche
([[opencivil.web.loesungsdaten#zusammenfassungen|opencivil.web.loesungsdaten.zusammenfassungen]]), der Zugang fuer Claude
([[opencivil.mcp.ausgabe#rechnung|opencivil.mcp.ausgabe.rechnung]]) und die Konsole
([[opencivil.bericht.konsole#zusammenfassung|opencivil.bericht.konsole.zusammenfassung]]), jede auf ihre Art.


## WARUM EIN EIGENES MODUL

Vorher baute jede Darstellung ihre Zeilen selbst, und sie liefen schon
auseinander, bevor jemand es merkte: die Oberflaeche nannte einen still
verfehlten Nachweis mit seinem ausgeschriebenen Namen, die Konsole mit dem
langen Urteilsnamen; die eine liess leere Platten weg, die andere nicht; der
Bericht fasste die Nachweise flach zusammen, ohne Platten, sodass zwei
Kombinationen «Feld» zweier Platten nicht zu unterscheiden waren. Welche
Urteile zu einer Platte gehoeren, wie ein Nachweis in der Spalte heisst und
was unter der Tabelle steht, steht jetzt hier und nur hier.

Bis 2026-12-11 legte trotzdem jede Darstellung ihre Karten selbst: der
Bericht sagte «Kein Nachweis geführt.», die Seite «Kein Nachweis: …» mit dem
Grund; der Zugang fuer Claude liess Kennzahlen, Schubfluss und Produkte weg,
und die Konsole zeigte nur die Tabelle der Nachweise. Eine neue Karte stand
im Bericht von selbst, auf der Seite erst mit eigenem Code, im Zugang nie.

## Inhalt

### Zeile

```python
@dataclass(frozen=True)
class Zeile
```

Ein Urteil, wie es in der Zusammenfassung steht.

- `nachweis: str` – Die Nachweisart ausgeschrieben. Jedes Urteil hat sie: [[opencivil.bericht.zusammenfassung#Zeile|Nachweis.rechne]] stempelt sie auf, aus `LANGNAME` oder dem Thema des Nachweises.
- `fall: str` – Der Fall oder die Lage; leer, wo es keinen gibt.
- `widerstand: Optional[Wert]`
- `einwirkung: Optional[Wert]`
- `urteil: NachweisUrteil` – Fuer alles Weitere: erfuellt, Grad, Begruendung, Hinweis.

#### Zeile.aus

```python
@classmethod
def aus(cls, urteil: NachweisUrteil) -> 'Zeile'
```

#### Zeile.bezeichnung

```python
@property
def bezeichnung(self) -> str
```

Nachweis und Fall in einem – fuer einen Satz, wo keine Spalten sind.

### Satzart

```python
class Satzart(str, Enum)
```

Was ein Satz unter einer Karte ist – danach setzt ihn jede Darstellung auf ihre Art.

- `HINWEIS = 'hinweis'` – Was eine Pruefung ausdruecklich meldet, nach Grund gebuendelt ([[opencivil.bericht.zusammenfassung#hinweise|hinweise]]); warum ein Schnitt keinen Schubfluss hat; was zu einer Stueckliste zu sagen ist.
- `WARNUNG = 'warnung'` – Rot: eine Regel des Herstellers ist verletzt.
- `VERFEHLT = 'verfehlt'` – Ein nicht erfuellter Nachweis mit seiner Begruendung – fuer Bericht, Konsole und Zugang, die keine Zeile rot hinterlegen und keine Begruendung beim Darueberfahren zeigen. Die Seite laesst ihn weg.
- `STILL = 'still'` – Ein ausgeschalteter Nachweis, der nicht aufgeht ([[opencivil.bericht.zusammenfassung#stiller_hinweis|stiller_hinweis]]).
- `LEER = 'leer'` – Kein Nachweis – und warum, wo es einen Grund gibt ([[opencivil.bericht.zusammenfassung#leersatz|leersatz]]).

### Kartensatz

```python
@dataclass(frozen=True)
class Kartensatz
```

Ein Satz unter einer Karte.

- `text: str`
- `art: Satzart = Satzart.HINWEIS`

#### Kartensatz.block

```python
def block(self) -> Block
```

Im Bericht: ohne Nachweis ein Text, sonst ein Hinweis – rot, wo etwas verfehlt ist.

### Auge

```python
@dataclass(frozen=True)
class Auge
```

Das Auge einer Tabellenzeile auf der Seite: wohin es in der Herleitung
zeigt, wie das Ziel dort heisst und was die Zeile beim Darueberfahren
sagt – die Begruendung eines Urteils, die Erklaerung einer Kennzahl. Ein
Urteil traegt seinen Stand: danach faerbt die Seite die Zeile.

- `ziel: str`
- `bezeichnung: str`
- `erklaerung: str = ''`
- `stand: Optional[Stand] = None`

### Karte

```python
@dataclass(frozen=True)
class Karte
```

Ein Teil der Zusammenfassung eines Bauteils: die Angaben, eine Uebersicht
(die Bewehrung einer Platte, die Faktoren eines Grundbruchs …), die
Nachweise, die Kennzahlen, der Schubfluss, die Produkte. Welche Karten
ein Bauteil hat und in welcher Folge, sagt [[opencivil.bericht.zusammenfassung#karten|karten]].

- `art: str` – Woran man sie erkennt: `angaben`, `uebersicht`, `nachweise`, `kennzahlen`, `schubfluss` oder `produkte`.
- `titel: str` – Ihr Kopf auf der Seite und auf der Konsole.
- `bloecke: Tuple[Union[GleichungBlock, TabellenBlock], ...] = ()` – Eine Gleichung oder eine Tabelle – im Bericht mit ihrem eigenen Titel.
- `augen: Tuple[Auge, ...] = ()` – Je Zeile ihrer Tabelle das Auge – leer, wo die Zeilen keines haben.
- `saetze: Tuple[Kartensatz, ...] = ()` – Was darunter steht.
- `grad_spalte: Optional[int] = None` – Welche Spalte ihrer Tabelle den Erfuellungsgrad traegt ([[opencivil.bericht.zusammenfassung#Konstanten|GRAD_SPALTE]]).
- `stapel: Tuple[int, ...] = ()` – Welche zwei Spalten die Seite uebereinander setzt ([[opencivil.bericht.zusammenfassung#Konstanten|STAPEL_SPALTEN]]).

#### Karte.leer

```python
@property
def leer(self) -> bool
```

Ob sie nur sagt, dass es keinen Nachweis gibt.

### Bauteil

```python
@dataclass(frozen=True)
class Bauteil
```

Die Zusammenfassung eines Bauteils – einer Platte oder einer Analyse.

- `kennung: str`
- `name: str` – Leer fuer die eine Gruppe eines Rechenwerks ohne Bauteile.
- `zeilen: List[Zeile]` – Die gefuehrten Urteile – je Nachweis mit Lagen nur die schlechtere.
- `stille: List[Zeile]` – Was ausgeschaltet ist und trotzdem nicht aufgeht.
- `art: str = 'platte'` – `platte` oder `querschnittsanalyse` – was ueber der Tabelle steht, haengt daran.
- `karten: Tuple[Karte, ...] = ()` – Was von ihm in der Zusammenfassung steht, in dieser Folge ([[opencivil.bericht.zusammenfassung#karten|karten]]).

#### Bauteil.leer

```python
@property
def leer(self) -> bool
```

### Zusammenfassung

```python
@dataclass(frozen=True)
class Zusammenfassung
```

Alle Bauteile, das Gesamturteil und was beim Aufbau auffiel.

- `bauteile: List[Bauteil]`
- `satz: str` – Das Gesamturteil als Satz ([[opencivil.core.nachweis#gesamturteil|gesamturteil]]): Bericht und Konsole sagen dasselbe, auch wenn sich ein Nachweis nicht fuehren liess.
- `gefuehrt: bool` – Ob ueberhaupt einer gefuehrt wurde – sonst gibt es kein Gesamturteil.
- `warnungen: List[str]`

### zusammenfassen

```python
def zusammenfassen(aufbau: Optional['Aufbau'], loesung: Loesung) -> Zusammenfassung
```

Die Zeilen und Karten je Bauteil, in der Reihenfolge der Beschreibung:
erst die Platten, dann die Querschnittsanalysen. Eine Gruppe hat jedes
Bauteil, das Nachweise fuehren kann oder etwas anderes zusammenzufassen
hat, Kennzahlen oder den Schubfluss – auch ohne Lastfall, wie auf dem
Bildschirm; ohne Nachweis sagt es das ([[opencivil.bericht.zusammenfassung#leersatz|leersatz]]) und zeigt den
Rest. Ein Balkensystem hat nichts davon und darum keine Gruppe – seine
Ergebnisse stehen in seiner Herleitung.

Die Urteile kommen fertig aus der Loesung: ohne die stillen, und je
Nachweis, der seine Lagen sammelt, nur die schlechteste. Hier zu filtern
hiesse, diese Regel ein zweites Mal zu schreiben.

Ohne Aufbau – ein Rechenwerk, das keine Bauteile kennt – stehen alle
Urteile in einer Gruppe ohne Namen. Ein Weg fuer beide Faelle, nicht zwei.

### karten

```python
def karten(aufbau: Optional['Aufbau'], bauteil: Bauteil, loesung: Loesung) -> Tuple[Karte, ...]
```

Die Karten eines Bauteils, in ihrer Folge: was es ist ([[opencivil.bericht.zusammenfassung#angaben|angaben]])
– nur mit einem Urteil: ohne steht keine Rechnung dahinter –, seine
Nachweise, zuletzt, was auch ohne Lastfall dasteht: Kennzahlen,
Schubfluss, Produkte. Ohne Aufbau nur die Nachweise. Eine Art, die keine
Nachweise führt – der Erddruck mit seinen Bemessungswerten als
Kennzahlen –, hat keine Karte der Nachweise: «Kein Nachweis geführt.»
stünde dort immer.

### leersatz

```python
def leersatz(grund: str) -> str
```

Was an der Stelle der Nachweise steht, wo es keinen gibt – mit dem Grund,
wo einer fehlt ([[opencivil.projekt.aufbau.kern#Aufbau.ohne_nachweis|ohne_nachweis]]).
Bis 2026-12-11 sagte der Bericht «Kein Nachweis geführt.», die Seite «Kein
Nachweis gerechnet.» oder den Grund.

### _nachweiskarte

```python
def _nachweiskarte(bauteil: Bauteil, grund: str, weitere: Sequence[str]=()) -> Karte
```

Die Nachweise: die Tabelle der gefuehrten, je Zeile mit ihrem Auge, und
darunter, nach Grund gebuendelt, was eine Pruefung ausdruecklich meldet
([[opencivil.bericht.zusammenfassung#hinweise|hinweise]]), die `weiteren` Hinweise des Bauteils, die kein
Nachweis sagt, jeder nicht erfuellte, den kein solcher Hinweis schon
erklaert, und die still verfehlten. Ist keiner gefuehrt, sagt es statt
der Tabelle der Leersatz – auch, wo ausgeschaltete nicht aufgehen: bis
2026-12-11 sagte das nur die Konsole, die Seite zeigte eine leere Tabelle.

### _darunter

```python
def _darunter(aufbau: 'Aufbau', kennung: str, loesung: Loesung) -> List[Karte]
```

Was unter den Nachweisen eines Bauteils steht, auch ohne Lastfall: die
Kennzahlen, der Schubfluss mit seinen Saetzen und die Produkte mit ihren
– als Warnung, was eine Regel des Herstellers verletzt. Was ein Bauteil
nicht hat, fehlt.

### _groesse

```python
def _groesse(wert: Optional[Wert]) -> Zelle
```

Feste Stellenzahl – in einer Spalte steht immer dieselbe Groesse.

### _grad

```python
def _grad(urteil: NachweisUrteil) -> Zelle
```

Der Erfuellungsgrad – liess sich der Nachweis nicht fuehren oder gab es
nichts nachzuweisen, ein Strich wie in _groesse.

### nachweistabelle

```python
def nachweistabelle(bauteil: Bauteil) -> TabellenBlock
```

Je gefuehrtes Urteil eine Zeile, in der Folge von [[opencivil.bericht.zusammenfassung#Bauteil|Bauteil.zeilen]].

### hinweise

```python
def hinweise(bauteil: Bauteil) -> List[str]
```

Was unter der Tabelle stehen muss, nach Grund gebuendelt.

Nur was eine Pruefung ausdruecklich meldet (siehe
[[opencivil.core.nachweis#NachweisUrteil|NachweisUrteil.hinweis]]): ein Widerstand von null erklaert sich
nicht von selbst. Eine ganze Tragrichtung ohne Bewehrung laesst aber jeden
ihrer Nachweise aus demselben Grund ausfallen – sechsmal derselbe Satz
waere keine Erklaerung, sondern eine Wand.

### stiller_hinweis

```python
def stiller_hinweis(zeile: Zeile) -> str
```

Ein ausgeschalteter Nachweis, der nicht aufgeht – als Satz.

Er steht weder in der Tabelle noch in der Herleitung. Die Begruendung ist
darum das Einzige, was sagt, woran es fehlt.

### angaben

```python
def angaben(aufbau: 'Aufbau', kennung: str, loesung: Loesung) -> Angaben
```

Was ueber der Nachweistabelle eines Bauteils steht: eine Zeile mit den
Angaben und eine Tabelle – bei der Platte ihre Lagen, bei der
Querschnittsanalyse ihre Staebe und Schubwaende, beim Grundbruch die
Faktoren der Tragfaehigkeitsformel, bei der Setzung die Schichten mit
ihrem Anteil, beim Pfahl seine Widerstaende auf Druck und Zug. Die
stehen erst nach dem Rechnen fest; darum die Loesung.
Was je Art, sagt [[opencivil.bericht.zusammenfassung#Konstanten|ANGABEN]] – bis 2026-10-25 wurde die Art durch
Probieren gefunden, ein Register nach dem anderen.

### _befund

```python
def _befund(teil, feld: str, loesung: Loesung)
```

Der Befund seines Nachweises in diesem Feld – `None`, wenn der Lauf ihn nicht hat.

### kennzahlen

```python
def kennzahlen(aufbau: 'Aufbau', kennung: str, loesung: Loesung) -> List[Tuple[Kennzahl, Wert]]
```

Die Kennzahlen eines Bauteils mit ihren Werten, wie Zusammenfassung und
Bericht sie zeigen – bei der Platte Bewehrungsmass und Distanzhalter, die
Vergroesserungsfaktoren omega_w und omega_w', die Eckwerte der
Handrechnung und der Querkraftwiderstand bei N_Ed = 0 (Benutzer,
2026-10-16). Welche es gibt und wie sie heissen, sagen ihre Erzeuger
([[opencivil.projekt.aufbau.kern#Bauteil|kennzahlen]]). Was dieser
Lauf nicht gerechnet hat, fehlt: ein Teillauf rechnet nur sein Bauteil.

### kennzahlentabelle

```python
def kennzahlentabelle(zeilen: Sequence[Tuple[Kennzahl, Wert]]) -> TabellenBlock
```

Die Kennzahlen als Tabelle des Berichts: Beschriftung, Zeichen, Wert.

### schubfluss

```python
def schubfluss(aufbau: 'Aufbau', kennung: str, loesung: Loesung) -> Tuple[Optional[TabellenBlock], List[str]]
```

Der Schubfluss einer Querschnittsanalyse, wie Zusammenfassung und Bericht
ihn zeigen (Benutzer, 2026-11-27): je Schnitt und Fall eine Zeile mit
b_i, v und τ – ohne Ergebnis «–» – und darunter die Saetze, warum ein
Schnitt nichts abtrennt oder ein Fall keinen Schubfluss hat
([[opencivil.nachweis.qa_schubfluss#SchubflussQA|SchubflussQA]]). Ohne Schnitt
und Fall nichts, ebenso, was dieser Lauf nicht gerechnet hat.

### produkte

```python
def produkte(aufbau: 'Aufbau', kennung: str, loesung: Loesung) -> Produkte
```

Die Produkte eines Bauteils, wie Zusammenfassung und Bericht sie zeigen
(Plan vom 2026-11-27): eine Stueckliste mit Massen, Menge und Quelle und
darunter, was zu ihr zu sagen ist – rot, was eine Regel des Herstellers
verletzt. Was je Art, sagt [[opencivil.bericht.zusammenfassung#Konstanten|PRODUKTE]]; die meisten Arten haben
keine. Was dieser Lauf nicht gerechnet hat, fehlt.

### plattenangaben

```python
def plattenangaben(qs: Plattenquerschnitt) -> GleichungBlock
```

Beton, Betonstahl, Dicke und betrachtete Breite – eine Zeile ueber der
Tabelle.

Der Betonstahl steht hier einmal, nicht in jeder Zeile der Bewehrung
(Benutzer, 2026-11-25): eine Platte hat einen fuer alle Lagen und die
Buegel ([[opencivil.projekt.platte|PlattenEintrag]]). Haelt der
Rechenkern verschiedene, nennt die Zeile alle. Die Breite in y steht nur
da, wenn sie von der eingegebenen abweicht. Sonst waere es bei jeder
Platte dieselbe Zahl zweimal.

### bewehrungsuebersicht

```python
def bewehrungsuebersicht(qs: Plattenquerschnitt, werte: Dict[str, Wert]) -> TabellenBlock
```

Überdeckungen und Lagen, wie man die Platte im Schnitt sieht.

Von oben nach unten gelesen: obere Überdeckung, 4. bis 1. Lage, untere
Überdeckung. Dieselbe Folge wie in der Eingabemaske – wer beides
nebeneinander hat, soll nicht umdenken müssen.

Grundbewehrung und Zulage stehen in einer Zeile, getrennt durch `+` –
die Lage ist eine Lage, auch wenn sie aus zwei Posten besteht. Daneben
ihr Querschnitt A_s ueber die Breite ihres Streifens, b_x fuer eine Lage
in x, b_y fuer eine in y, Grund und Zulage zusammen, aus dem
Lagenaufbau; den Stahl nennt [[opencivil.bericht.zusammenfassung#plattenangaben|plattenangaben]] einmal darueber
(Benutzer, 2026-11-25 – bis dahin stand er in jeder Zeile). Zuletzt
die Höhe ihrer Stabachse über der Unterkante, `h - z` aus dem
Lagenaufbau (Benutzer, 2026-10-16); liegen Grund und Zulage verschieden
hoch, beide, getrennt durch `/`.


## Konstanten

- `NACHWEISKOPF = [T('Nachweis'), T('Bezeichnung'), T('Widerstand'), T('Einwirkung'), M…` – Eine Spalte *Urteil* gibt es nicht: sie stand neben dem Erfuellungsgrad und sagte dasselbe noch einmal. *Nachweis* und *Bezeichnung* stehen dagegen getrennt – vorher stand dort `M-N: Feld`, und zwei Kombinationen gleichen Namens in x und y ergaben zweimal dieselbe Zeile.
- `GRAD_SPALTE = 4` – Welche Spalte den Erfuellungsgrad traegt. Die Oberflaeche hinterlegt genau sie – zaehlen statt raten, sonst haenge die Einfaerbung an der Reihenfolge der Kopfzeile.
- `STAPEL_SPALTEN = (2, 3)` – Widerstand und Einwirkung: die Oberflaeche setzt sie uebereinander in eine Zelle, der Bericht behaelt beide Spalten.
- `AUSRICHTUNG = 'LLrrr'` – Nachweis und Bezeichnung duerfen umbrechen: mit zwei Formeln daneben liefe die Tabelle im Bericht sonst ueber den Rand.
- `ANGABEN = {'platte': lambda teil, loesung: (plattenangaben(teil.objekt), bewehr…` – Je Bauteilart, nach ihrem Namen, was ueber ihrer Tabelle steht. Ein Balkensystem hat keine Nachweise und keine Tabelle – auch das steht hier (`None`). Dass jede Art hier steht, prueft tests/test_bauteilarten.py; beim Laden ginge es nicht, der Bericht laedt vor den Bauteilarten.
- `PRODUKTE = {'mauerwerk': _mauerwerkprodukte}` – Je Bauteilart, nach ihrem Namen, woher ihre Produkte kommen. Die Leisten des Durchstanzens stehen in dessen Herleitung, als Vorschlag.

## Braucht

- [[opencivil.boeschung.herleitung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.durchstanzen.kennwerte]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.fundament.uebersicht]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.pfahl.uebersicht]]
- [[opencivil.projekt]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.stabwerk.system]]
- [[opencivil.stuetzmauer.uebersicht]]
- [[opencivil.verbindungen.uebersicht]]

## Gebraucht von

- [[opencivil.bericht.gliederung]]
- [[opencivil.bericht.konsole]]
- [[opencivil.ergebnis]]
- [[opencivil.web.loesungsdaten]]
