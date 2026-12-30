---
erzeugt: 368850b4a721
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/aussenbleche.py
> ein Holz zwischen zwei Blechen, mit Bolzen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/aussenbleche.py)

## VERANTWORTUNG

Das Ende eines Holzes mit je einem gleichen Blech aussen und Bolzen, die
durch alles gehen. Jedes Blech bekommt die Hälfte. Was es mit dem
Schlitzblech teilt, auch wo die Kräfte gelten, steht in
[[opencivil.verbindungen.arten.holz_an_blech|.holz_an_blech]] und [[opencivil.verbindungen.arten.holzende|.holzende]].
Unterlagsscheiben braucht nur eine Mutter, die auf Holz drückt: hier drückt
sie auf das Blech.


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(Blechende)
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

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Aussenbleche

```python
class Aussenbleche(MitBolzen, HolzAnBlech)
```

Ein Holz zwischen zwei Blechen.

- `WAS = T('Bleche aussen')`
- `HILFE = HILFE`
- `VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `NACHWEISE = (*am_holz.MIT_BOLZEN, am_blech.Lochleibung, am_blech.Lochriss, am_ble…`

#### Aussenbleche.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Aussenbleche.annahme

```python
def annahme(self) -> str
```


## Konstanten

- `VORGABEN_ANSCHLUSS = (Gruppe(T('Holz'), holzfelder, nach=('lage', 'verstaerkung')), Gruppe…` – Die Zahlen des Holzes und der Bleche.
- `HILFE = {'holz': hilfe.HOLZENDE, 'bolzen': hilfe.BOLZEN, 'abstaende': hilfe.S…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.holz_bild]]
