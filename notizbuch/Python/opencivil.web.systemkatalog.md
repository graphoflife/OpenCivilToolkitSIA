---
erzeugt: b6484a112105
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

## Inhalt

### _zeichen

```python
def _zeichen(feld: str) -> str
```

Wie eine Richtung eines Lagers heisst: `x`, `φ`, `φ_y`.

### _lastangaben

```python
def _lastangaben(lastart: Callable[[Any], Lastart], rechnung: type) -> Dict[str, Callable[[Any], Any]]
```

Was eine Art einer Last mehr sagt als ihr Wort, je für [[opencivil.core.wahl#stellungen|stellungen]]:
ob sie verteilt liegt, ob sie eine Kraft ist, ihre Einheit – die der Last
auf einem Stab, die `lastart` zu ihr nennt –, und ob sie eine Richtung
wählt: eine Kraft immer, ein Moment nur, wo `rechnung` um mehr als eine
Achse dreht ([[opencivil.stabwerk.art#Art|drehungen]]) – in der
Ebene dreht jedes um dieselbe. Bis 2026-12-11 schrieb die Seite diese
Regel dreimal selbst, «Kraft oder im Raum».

### _knotenlastangaben

```python
def _knotenlastangaben(rechnung: type) -> Dict[str, Callable[[Any], Any]]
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

### katalog

```python
def katalog(eintrag: type, rechnung: type, darstellung: Darstellung) -> Dict[str, Any]
```

Der Katalog einer Art von Balkensystem: `eintrag` ihre Beschreibung
(eine [[opencivil.projekt.staebe#MitStaeben|MitStaeben]]), `rechnung` die
Klasse, die sie rechnet, `darstellung` wie ihre Ergebnisse gezeigt werden.


## Konstanten

- `_DIAGRAMME = {'M': ('M', T('Moment M'), 'M', 'z'), 'V': ('V', T('Querkraft V'), 'V…` – Wie ein Diagramm heisst – kurz im Schalter, lang ueber dem Diagramm –, welches Feld der Proben es zeigt und zu welcher Achse des Stabs ein positiver Wert aufgetragen wird: zur Faser, an der ein positives Moment zieht, die Querkraft wie ihr Moment. Ohne Achse die, die im Bild laenger ist – bei N und T gibt es keine Seite.
- `_LINIENLAGER = {'quer': (T('Lager quer'), T('quer'), '⊥', T('Quer zur Linie, auf der…` – Wie ein Linienlager heisst – im Fenster, kurz in der Liste, als Zeichen seiner Bettung –, was sein Schalter erklaert und in welcher Achse des Stabs es haelt: quer in der Ebene zur gestrichelten Faser, in z.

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

- [[opencivil.web.katalogdaten]]
