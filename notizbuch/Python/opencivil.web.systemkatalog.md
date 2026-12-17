---
erzeugt: e6d57c7e0e76
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/systemkatalog.py
> was die Oberflaeche an einem Balkensystem waehlen laesst.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/systemkatalog.py)

## VERANTWORTUNG

Der Katalog eines Balkensystems, eben und im Raum aus derselben Funktion
([[opencivil.web.systemkatalog#katalog|katalog]]): Querschnitte – Vorlagen, Stahlprofile, Arten –,
Materialien, Lasten und ihre Richtungen, Lager und Linienlager, die
Diagramme und wie die Ergebnisse heissen. Beide haben dieselben Schluessel;
was eine Art anders hat, sagen ihre Beschreibung – Achsen, Lagerfelder,
Linienlager, die Wahl jedes Feldes, die Einheiten der Federn –, ihre
Rechnung – die Kennwerte von Querschnitt und Material – und die
Darstellung ihrer Ergebnisse ([[opencivil.web.balkendaten]]). Bis
2026-11-15 stand der Katalog des 2D-Balkensystems in `web/api.py`.


## DAS NETZ FUER SICH

Was jedes System aus Knoten, Linien, Lagern und Lasten hat – Teile,
Lasten, Richtungen, Lager, Diagramme –, gibt [[opencivil.web.systemkatalog#netzkatalog|netzkatalog]], auch dem
Balkensystem analytisch ([[opencivil.web.analytischdaten]]). Wie seine
Lasten heissen, sagen ihm [[opencivil.web.systemkatalog#Lastnamen|Lastnamen]]: mit Einheit wie hier
([[opencivil.web.systemkatalog#Konstanten|IN_ZAHLEN]]), oder als Vielfaches eines Zeichens.

## Inhalt

### _zeichen

```python
def _zeichen(feld: str) -> str
```

Wie eine Richtung eines Lagers heisst: `x`, `φ`, `φ_y`.

### Lastnamen

```python
@dataclass(frozen=True)
class Lastnamen
```

Wie eine Art von System ihre Lasten nennt: je Art einer Last auf einem
Stab und an einem Knoten ihre Einheit – mit Zahlen kN/m, kN, mm
([[opencivil.web.systemkatalog#Konstanten|IN_ZAHLEN]]), analytisch das Zeichen, dessen Vielfaches sie ist,
q, F, L ([[opencivil.web.analytischdaten]]) –, und womit ein Lager
beginnt, das sich bewegt.

- `stablast: Callable[[Lastart], str]`
- `knotenlast: Callable[[Knotenlastart], str]`
- `vorgabe: Callable[[Knotenlastart], Any]`

### _lastangaben

```python
def _lastangaben(namen: Lastnamen, um_mehrere: bool) -> Dict[str, Callable[[Any], Any]]
```

Was eine Art einer Last auf einem Stab mehr sagt als ihr Wort, je für
[[opencivil.core.wahl#stellungen|stellungen]]: ob sie verteilt liegt, ob sie eine Kraft ist, ihre
Einheit ([[opencivil.web.systemkatalog#Lastnamen|Lastnamen]]) und ob sie eine Richtung wählt: eine Kraft
immer, ein Moment nur, wo das System um mehr als eine Achse dreht
([[opencivil.stabwerk.art#Art|drehungen]]) – in der Ebene dreht
jedes um dieselbe. Bis 2026-12-11 schrieb die Seite diese Regel dreimal
selbst, «Kraft oder im Raum».

### _knotenlastangaben

```python
def _knotenlastangaben(namen: Lastnamen, um_mehrere: bool) -> Dict[str, Callable[[Any], Any]]
```

Was eine Art einer Last an einem Knoten mehr sagt als ihr Wort – wie
[[opencivil.web.systemkatalog#_lastangaben|_lastangaben]]: `kraft` heisst, sie wirkt entlang einer Richtung
und nicht um eine Achse, auch wenn ein Lager sich so verschiebt.

### _bezug

```python
def _bezug(art: Querschnittsart) -> Optional[Dict[str, str]]
```

Worauf ein Querschnitt der Art `art` zeigt, je fuer [[opencivil.core.wahl#stellungen|stellungen]]:
sein Feld mit der Kennung, die Liste des Projekts, aus der man waehlt,
wie eines heisst und wie das Moment fuer sein E_eq zieht – nichts bei
einer Form. Ob er ein Material mitbringt, sagt dasselbe: nur einer aus
einem Bauteil tut es.

### netzkatalog

```python
def netzkatalog(eintrag: type, namen: Lastnamen, um_mehrere: bool, ergebnisse: Dict[str, Any], diagramme: Mapping[str, Tuple[Any, Any, Optional[str], Optional[str]]]=DIAGRAMME) -> Dict[str, Any]
```

Was jedes gezeichnete Stabwerk im Katalog hat – mit Zahlen wie
analytisch ([[opencivil.projekt.staebe#MitStabnetz|MitStabnetz]]): Achsen,
Teile, Lasten, Lager, Diagramme. `namen` sagt, wie seine Lasten
heissen, `um_mehrere`, ob es um mehr als eine Achse dreht,
`ergebnisse`, wie seine Ergebnisse heissen, und `diagramme` je
Diagramm seine Namen, sein Feld und seine Achse ([[opencivil.web.systemkatalog#Konstanten|DIAGRAMME]]).

### katalog

```python
def katalog(eintrag: type, rechnung: type, darstellung: Darstellung) -> Dict[str, Any]
```

Der Katalog einer Art von Balkensystem mit Zahlen: `eintrag` ihre
Beschreibung (eine [[opencivil.projekt.staebe#MitStaeben|MitStaeben]]),
`rechnung` die Klasse, die sie rechnet, `darstellung` wie ihre
Ergebnisse gezeigt werden. Zum [[opencivil.web.systemkatalog#netzkatalog|netzkatalog]] kommen Querschnitte
und Materialien.


## Konstanten

- `DIAGRAMME = {'M': ('M', T('Moment M'), 'M', 'z'), 'V': ('V', T('Querkraft V'), 'V…` – Wie ein Diagramm heisst – kurz im Schalter, lang ueber dem Diagramm –, welches Feld der Proben es zeigt und zu welcher Achse des Stabs ein positiver Wert aufgetragen wird: zur Faser, an der ein positives Moment zieht, die Querkraft wie ihr Moment. Ohne Achse die, die im Bild laenger ist – bei N und T gibt es keine Seite.
- `_LINIENLAGER = {'quer': (T('Lager quer'), T('quer'), '⊥', T('Quer zur Linie, auf der…` – Wie ein Linienlager heisst – im Fenster, kurz in der Liste, als Zeichen seiner Bettung –, was sein Schalter erklaert und in welcher Achse des Stabs es haelt: quer in der Ebene zur gestrichelten Faser, in z.
- `IN_ZAHLEN = Lastnamen(stablast=lambda a: EINHEIT_DER_LAST[a].beschriftung, knoten…` – Die Lasten eines Balkensystems mit Zahlen, eben und im Raum.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.staebe]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.querschnitte]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.web.balkendaten]]

## Gebraucht von

- [[opencivil.web.analytischdaten]]
- [[opencivil.web.katalogdaten]]
