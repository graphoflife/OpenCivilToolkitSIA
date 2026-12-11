---
erzeugt: 5f9ae9076604
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/feldkatalog.py
> die Felder, wie Masken, Zugang und Datenfassung sie sehen.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/feldkatalog.py)

## VERANTWORTUNG

Aus den Merkmalen der Felder ([[opencivil.projekt.felder|felder]]) die Angaben
nach aussen: je Feld Einheit, Grenzen und ihre Saetze fuer die Masken
([[opencivil.projekt.feldkatalog#feldangaben|feldangaben]]); was jedes Feld haelt, fuer wer ohne Maske schreibt
([[opencivil.projekt.feldkatalog#feldtypen|feldtypen]]); was in einer Datei stehen darf, Pfad fuer Pfad, fuer
die Datenfassungen ([[opencivil.projekt.feldkatalog#dateiform|dateiform]]); welche Klassen unter einer
vorkommen, unter ihrem Namen im Katalog ([[opencivil.projekt.feldkatalog#eintragsklassen|eintragsklassen]],
[[opencivil.projekt.feldkatalog#katalogname|katalogname]]). Bis 2026-12-11 stand das in
[[opencivil.projekt.lesen|lesen]], und Katalog und Leser aenderten sich in
derselben Datei.

## Inhalt

### feldangaben

```python
def feldangaben(cls: type) -> Dict[str, Dict[str, Any]]
```

Was die Oberflaeche je Feld eines Eintrags vom Kern wissen muss, fuer den
Katalog: die Einheit, in der eine Zahl gemeint ist, wo sie liegen muss
(`ueber`, `ab`, `bis`, `unter` wie [[opencivil.core.bereich#Bereich|Bereich]]) und ob sie
ganz sein muss. Hat das Feld Grenzen, dazu, was es sagt, wenn eine Zahl
sie verletzt (`heisst`, `verlangt`: «Dicke h» «muss grösser als null
sein») – das Feld weist sie mit dem Satz ab, der sonst beim Rechnen
kaeme. Was eine Wahl annehmen kann, steht nicht hier: das sagen die
Wahllisten des Katalogs, mit Beschriftung.

Begrenzt ein Feld ein anderes
([[opencivil.core.bereich#Bereich|bis_feld]]), steht das an beiden,
mit dem Namen des anderen Feldes und dem Satz, den das Feld sagt:
`bis_feld` bei α_min, in `ab_felder` bei α_max – mit `faktor`, wo
die Grenze ein Vielfaches des anderen ist
([[opencivil.core.bereich#Bereich|bis_faktor]], beim anderen Feld
sein Kehrwert), mit `offen`, wo sie ausgeschlossen ist
([[opencivil.core.bereich#Bereich|bis_offen]]). Ein Feld kann
mehrere begrenzen: der Rippenabstand beide Breiten der Rippe. Ebenso
`quer_zu` an beiden Feldern, mit dem kleinsten Abstand als Linien in
Grad ([[opencivil.core.bereich#Bereich|quer_zu]], `mindestens`).
Die Zahl des anderen Feldes kennt erst die Maske.

Nimmt ein Feld ein Material
([[opencivil.projekt.materialfelder#materialfeld|materialfeld]]), steht dort,
welche Arten: `stoffe` – und wirkt es nur manchmal, wann: `wirkt`.
Hat es ein Zeichen fuer eine enge Maske
([[opencivil.projekt.felder#bereich|bereich]]), steht es dort mit seinem
Namen: `zeichen`, `heisst`. Fragt es den Kern, bevor es eine Zahl
nimmt, steht dort `fragt`.

Haelt ein Feld je Material eine Wahl
([[opencivil.projekt.felder#je_material|je_material]]), steht dort, was ein
Material ohne eigene waehlt: `vorgabe` – und ist die Wahl begrenzt,
was sie annehmen kann, in ihrer Folge: `wahl`. Danach stellt die Maske
die Rechenart je Beton, mit ihren Stellungen.

Steht es am Feld, steht es einmal. Bis 2026-10-18 standen die Einheiten
des Grundbruchs dreimal da – am Feld, beim Bauen und in grundbruch.js –,
und wichen zwei davon ab, galt eine Zahl still um 10³ anders.

### feldtypen

```python
def feldtypen(cls: type) -> Dict[str, Dict[str, Any]]
```

Was jedes Feld einer Klasse von Eintraegen haelt – fuer wer ohne Maske
schreibt, den MCP-Zugang ([[opencivil.mcp]]). `art` ist `zahl`,
`ganz`, `text`, `ja/nein`, `wahl` (mit `wahl`: was sie annehmen
kann, [[opencivil.projekt.felder#wahl_von|wahl_von]]), `eintrag` (mit
`klasse`: ihr Name im Katalog, [[opencivil.projekt.feldkatalog#katalogname|katalogname]]), `liste` oder
`zuordnung` (mit `von`: was darin steht). `leer`, wo statt eines
Wertes auch keiner stehen darf;
`stoffe` bei der Kennung eines Materials, welche Arten das Feld nimmt
([[opencivil.projekt.materialfelder#materialfeld|materialfeld]]). Einheit und
Grenzen sagt [[opencivil.projekt.feldkatalog#feldangaben|feldangaben]].

### dateiform

```python
def dateiform(cls: type, vor: str='') -> Dict[str, Dict[str, Any]]
```

Was in einer Datei unter einem Eintrag der Klasse `cls` stehen darf,
Pfad fuer Pfad, vor jedem `vor`: `querschnitte[].h` ist
`{"art": "zahl", "einheit": "mm"}`. Je Feld die Art wie bei
[[opencivil.projekt.feldkatalog#feldtypen|feldtypen]], die Stellungen einer Wahl, die Einheit einer Zahl
und, wo ein Feld je Material waehlt, was ein Material ohne eigene waehlt
– es steht nicht fuer jedes Material in der Datei. Nennt eine Klasse,
was ihre Felder je Art annehmen (`wortschatz`, etwa
[[opencivil.projekt.eintraege#MaterialEintrag.wortschatz|wortschatz]]), steht
es dort unter `je_art`.

Fuer die Datenfassungen ([[opencivil.projekt.datenfassung|datenfassung]]): nicht
dazu gehoeren Beschriftungen, Grenzen und die Vorgaben der Felder – sie
aendern nicht, was in einer Datei steht, die jedes Feld ausschreibt.

### _ohne_katalog

```python
def _ohne_katalog(angabe: Dict[str, Any]) -> Dict[str, Any]
```

Eine Angabe von `_feldtyp` ohne [[opencivil.projekt.feldkatalog#Konstanten|_NUR_IM_KATALOG]], auch in dem, was darin steht.

### katalogname

```python
def katalogname(cls: type) -> str
```

Wie eine Klasse von Eintraegen im Katalog der Oberflaeche heisst: ohne
«Eintrag», klein – `grundbruch`, `raumlinie`. Unter diesem Namen
stehen ihre Feldangaben und ihre Vorlage.

### eintragsklassen

```python
def eintragsklassen(cls: type) -> Dict[str, type]
```

Jede Klasse von Eintraegen, die unter `cls` vorkommt, `cls` zuerst,
unter ihrem Namen im Katalog ([[opencivil.projekt.feldkatalog#katalogname|katalogname]]): `grundbruch`,
`schicht`, `kombination` – so heissen dort ihre Feldangaben, ihre
Vorlage und ihre Vorgaben. Gefunden auf dem Weg, auf dem
[[opencivil.projekt.lesen#lesen|lesen]] eine Datei ablaeuft: durch
Felder, Listen, Zuordnungen und Optionale. Bis 2026-12-11 gab es dazu in
`web/api.py` ein `klassen()`, das dieselbe Liste nach Namen ordnete.


## Konstanten

- `_BLAETTER = {bool: 'ja/nein', int: 'ganz', float: 'zahl', str: 'text'}` – Wie ein Blatt in [[opencivil.projekt.feldkatalog#feldtypen|feldtypen]] heisst, nach seinem Typ.
- `_WEG = {'optional': '', 'liste': '[]', 'zuordnung': '{}'}` – Wie ein Pfad in [[opencivil.projekt.feldkatalog#dateiform|dateiform]] durch eine Liste und eine Zuordnung geht.
- `_NUR_IM_KATALOG = ('klasse', 'stoffe')` – Was [[opencivil.projekt.feldkatalog#feldtypen|feldtypen]] mehr sagt als [[opencivil.projekt.feldkatalog#dateiform|dateiform]]: wie eine Klasse im Katalog heisst und welche Arten von Material ein Feld nimmt. Beides aendert nicht, was in einer Datei steht.

## Braucht

- [[opencivil.projekt.felder]]

## Gebraucht von

- [[opencivil.mcp.ausgabe]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.projekt.mappe]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.systemkatalog]]
