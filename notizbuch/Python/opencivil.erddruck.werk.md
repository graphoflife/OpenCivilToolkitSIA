---
erzeugt: aac4b7e6ab98
art: modul
tags: [modul]
---
> [!abstract] opencivil/erddruck/werk.py
> eine Wand und ihr Erddruck im Rechenwerk.
> Paket [[opencivil.erddruck]] · [Quelltext](../../opencivil/erddruck/werk.py)

## VERANTWORTUNG

Was eine Wand im Rechenwerk anmeldet: ihre Zahlen ([[opencivil.erddruck.werk#Konstanten|VORGABEN]]) – in
der Maske die Kacheln «Wand», «Gelände und Auflast», «Grundwasser»,
«Erddruck» und «Bemessung», in der Herleitung je ein Kasten –, je Schicht
ihre Dicke ([[opencivil.erddruck.werk#Konstanten|JE_SCHICHT]]) und was sie von ihrem Boden liest
([[opencivil.erddruck.werk#aus_dem_boden|aus_dem_boden]]), mit Grundwasser die Raumlast seiner Flüssigkeit;
dazu die Prozedur, die daraus die Wand des Kerns baut
([[opencivil.erddruck.wand#Wand|Wand]]), sie rechnet
([[opencivil.erddruck.wand#rechne|rechne]]) und die Herleitung schreibt
([[opencivil.erddruck.herleitung|herleitung]]).


## DAS ERGEBNIS

Der Befund ([[opencivil.erddruck.wand#Befund|Befund]]) kommt in die Lösung;
die Zeichnung liest ihn dort. Unter der Wand stehen ihre Bemessungswerte je
Meter als Kennzahlen ([[opencivil.erddruck.werk#Erddruckrechnung|Erddruckrechnung]]) – einen Nachweis führt die
App nicht: der Erddruck ist eine Einwirkung auf ein anderes Bauteil, der
Erdwiderstand ein Widerstand für dessen Nachweis.


## ERST PRÜFEN, DANN RECHNEN

Ob die Wand rechnet, steht schon beim Bauen fest: [[opencivil.erddruck.werk#Erddruckwand.vorab|Erddruckwand.vorab]]
rechnet sie mit den Zahlen des Rechenwerks, ohne Herleitung. Hält sie eine
Meldung an, bleibt sie ein unfertiges Bauteil, grau oder rot wie die
Meldung; sonst steht fest, welche Kennzahlen es gibt – den Wasserdruck nur,
wo Wasser an der Wand drückt. Eine Kennzahl muss jede Rechnung belegen; ohne
diese Prüfung hätte eine Wand, die nicht rechnet, keine Zahl für sie.

## Inhalt

### Grundwasser

```python
class Grundwasser(Wahl)
```

Ob hinter der Wand Grundwasser steht – dann mit seinem Spiegel in der Tiefe t_w.

- `OHNE = ('ohne', T('ohne', zusammenhang='wasser'), T('Hinter der Wand steht k…`
- `MIT = ('mit', T('mit', zusammenhang='wasser'), T('Ein Grundwasserspiegel hi…`

### _grundwasser

```python
def _grundwasser(grundwasser: Grundwasser) -> Tuple[Feld, ...]
```

Mit Grundwasser die Tiefe seines Spiegels.

### _erddruck

```python
def _erddruck(art: Erddruckart) -> Tuple[Feld, ...]
```

Erhöht aktiv der Anteil μ des Wegs vom aktiven Erddruck zum Ruhedruck.

### _bemessung

```python
def _bemessung(art: Erddruckart, grundwasser: Grundwasser) -> Tuple[Feld, ...]
```

Der Lastbeiwert des Erddrucks oder, beim Erdwiderstand, sein
Widerstandsbeiwert; mit Grundwasser der Lastbeiwert des Wasserdrucks.

### aus_dem_boden

```python
def aus_dem_boden(verhalten: Verhalten) -> Tuple[Feld, ...]
```

Was eine Schicht hinter der Wand von ihrem Boden liest, seine Kennwerte
unter ihrem Namen ([[opencivil.geotechnik.boden#Bodenwert|Bodenwert]]): die
Raumlasten über und unter dem Wasser und die Festigkeit nach ihrem
Verhalten – drainiert φ'_k und c'_k, undrainiert s_u,k.

### Bodenschicht

```python
@dataclass(frozen=True)
class Bodenschicht
```

Eine Schicht hinter der Wand, wie das Projekt sie beschreibt: ihr Boden ist ein Material.

- `name: str`
- `d: Groesse`
- `boden: Baustoff`
- `verhalten: Verhalten = Verhalten.DRAINIERT`

### Erddruckrechnung

```python
class Erddruckrechnung(Kennzahlprozedur)
```

Die Wand gerechnet und aufgeschrieben. Ihre Kennzahlen sind die
Bemessungswerte, die die Herleitung zuletzt schreibt – unter derselben
Kennung, so führt die Zusammenfassung zu ihrer Zeile. Den Wasserdruck
nur `mit_wasserdruck`: wo Wasser an der Wand drückt – sonst schreibt
ihn auch die Herleitung nicht ([[opencivil.erddruck.werk#Erddruckwand.vorab|Erddruckwand.vorab]]).

#### Erddruckrechnung.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Erddruckwand

```python
class Erddruckwand(Rechenobjekt)
```

Eine Wand mit dem Boden dahinter, fertig für das Rechenwerk.

- `WAS = T('Erddruck')`

#### Erddruckwand.baustoffe

```python
@property
def baustoffe(self) -> Sequence[Baustoff]
```

#### Erddruckwand.abschnitt

```python
def abschnitt(self) -> Abschnitt
```

#### Erddruckwand.vorab

```python
def vorab(self, werk: Rechenwerk) -> Befund
```

Die Wand gerechnet, wie das Rechenwerk sie rechnen wird – mit seinen
Zahlen, samt Überschreibungen der Materialien, aber ohne Herleitung:
ob sie rechnet, und ob Wasser an ihr drückt. Rechnet sie, steht
danach ihre Rechnung fest ([[opencivil.erddruck.werk#Erddruckwand|rechnung]]). Erst wenn die Wand im
Werk steht ([[opencivil.erddruck.werk#Erddruckwand|ins_rechenwerk]]).

#### Erddruckwand.wand_aus

```python
def wand_aus(self, g: Callable[[str], Groesse]) -> Wand
```

Die Wand des Kerns, aus den Zahlen `g(kurzname)`, wie das
Rechenwerk sie liefert – mit Überschreibungen.

### befund_von

```python
def befund_von(loesung: Any, wand: Erddruckwand) -> Optional[Befund]
```

Der Befund einer Wand in einer Lösung – None, solange sie nicht gerechnet ist.


## Konstanten

- `THEMA = T('Erddruck')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `VORGABEN = (Gruppe(T('Wand'), lambda: (Feld('H', 'H', M, T('Höhe der Wand'), 2, …` – Die Zahlen einer Wand, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung ([[opencivil.core.vorgaben]]) – je nur, was nach den Wahlen gilt.
- `JE_SCHICHT = (Gruppe(SCHICHT, lambda: (Feld('d', 'd', M, T('Dicke der #'), 2, besc…` – Die Zahl jeder Schicht, mit ihrer Nummer – in der Herleitung ein Kasten je Schicht, in der Maske eine Zeile; nach der Dicke, was sie von ihrem Boden liest ([[opencivil.erddruck.werk#aus_dem_boden|aus_dem_boden]]).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.erddruck.wand]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.erddruck]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]

## Gebraucht von

- [[opencivil.projekt.aufbau.erddruck]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.stuetzmauerdaten]]
