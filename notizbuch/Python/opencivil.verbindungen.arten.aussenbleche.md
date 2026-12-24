---
erzeugt: 512391cfb01a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/aussenbleche.py
> ein Holz zwischen zwei Blechen, mit Bolzen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/aussenbleche.py)

## VERANTWORTUNG

Das Ende eines Holzes mit je einem gleichen Blech aussen und Bolzen, die
durch alles gehen. Jedes Blech bekommt die Hälfte. Was es mit dem
Schlitzblech teilt, auch wo die Kräfte gelten, steht in [[opencivil.verbindungen.arten.holzende|.holzende]].


## DIE BOLZEN

Rechtwinklig zu ihrer Achse tragen sie wie Stabdübel (SIA 265:2012, 6.3.1.2).
Ihr Loch ist auch im Holz 1 mm grösser. Die Unterlagsscheiben braucht nur
eine Mutter, die auf Holz drückt: hier drückt sie auf das Blech. Dass ein
Bolzen selbst abschert, ist nie massgebend: vorher biegt er sich im Holz.


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(Holzende)
```

Die Masse des Anschlusses in m.

- `lagen: Aussenlagen`
- `BLECH = T('Blech')`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.aussenbleche#Aussenbleche|Aussenbleche.WAHLEN]]) und je Feld seiner Zahl in SI.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Schnitt.

### Aussenbleche

```python
class Aussenbleche(Holzverbindung)
```

Ein Holz zwischen zwei Blechen.

- `WAS = T('Bleche aussen')`
- `VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `WAHLEN = (*Holzverbindung.WAHLEN, 'klasse')`
- `NACHWEISE = (*am_holz.MIT_BOLZEN, am_blech.Lochleibung, am_blech.Lochriss, am_ble…`
- `klasse: Festigkeitsklasse`

#### Aussenbleche.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### Aussenbleche.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Aussenbleche.annahme

```python
def annahme(self) -> str
```


## Konstanten

- `REFERENZ_LOCHSPIEL = 'SIA 265:2012, 6.3.1.1'`
- `REFERENZ_SCHLUPF = 'SIA 265:2012, 6.3.1.4'`
- `VORGABEN_BOLZEN = (Gruppe(T('Bolzen'), anzahlfelder), Gruppe(T('Abstände der Bolzen'), …` – Die Zahlen der Bolzen, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `VORGABEN_ANSCHLUSS = (Gruppe(T('Holz'), holzfelder, nach=('lage', 'verstaerkung')), Gruppe…` – Die Zahlen des Holzes und der Bleche.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.schlitzblech_bild]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.schlitzblech_bild]]
- [[opencivil.web.verbindungsdaten]]
