---
erzeugt: 035c7d79a64e
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/formteil.py
> ein Blechformteil, dessen Widerstände im Datenblatt stehen.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/formteil.py)

## VERANTWORTUNG

Was ein Balkenschuh oder ein Winkelverbinder je Richtung trägt. Die
SIA 265:2012 rechnet solche Teile nicht: sie sagt nur, dass gilt, was ihr
Anbieter vorgibt (8.6). Aus einem kennzeichnenden Wert wird der Bemessungswert
nach (1), mit 1.7 für Verbindungen (Tabelle 1), der Holzfeuchte und der Dauer.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Wirken zwei Richtungen zugleich, zählen ihre Anteile linear zusammen. Manche
Zulassungen erlauben mehr.


## EINHEITEN

SI-Basis.

## Inhalt

### Datenblattwert

```python
class Datenblattwert(Wahl)
```

Was das Datenblatt nennt.

- `KENNZEICHNEND = ('kennzeichnend', beschriftung(T('Kennzeichnend')), T('R_k, wie in ei…`
- `BEMESSUNG = ('bemessung', beschriftung(T('Bemessungswert')), T('R_d, mit allen Be…`

### widerstandsfeld

```python
def widerstandsfeld(kurz: str, index: str, beschreibung: str, text: str, wert: Datenblattwert, hinweis: str='') -> Feld
```

Ein Widerstand aus dem Datenblatt, kennzeichnend oder als Bemessungswert.

### Richtung

```python
@dataclass(frozen=True)
class Richtung
```

Eine Richtung, in der das Teil trägt.

- `feld: str` – Das Feld seines Widerstands.
- `kraft: Tuple[str, str]` – Kennung und Zeichen der Kraft.
- `titel: str`
- `fehlt: str` – Was zu sagen ist, wenn das Datenblatt keinen Widerstand nennt.

### Formteilkraefte

```python
class Formteilkraefte(NamedTuple)
```

Was eine Kombination am Formteil bewirkt, N.

- `je_richtung: Tuple[Tuple[Richtung, float], ...]` – Alles, was nicht null ist, positiv.
- `druck: float` – Was die Hölzer aneinander drückt.
- `hebt: float` – Womit das Teil das erste Holz hebt; das zweite zieht es gleich stark hinunter.

### Queranschluss

```python
class Queranschluss(NamedTuple)
```

Ein Holz, in dem Nägel quer zur Faser ziehen.

- `rolle: str`
- `ort: str`
- `hoehe: str` – Das Feld seiner Höhe.
- `hebt: Optional[float]` – Zieht das Teil das Holz hinauf: vom oberen Rand bis zum untersten Nagel, m – `None`: es drückt nur.
- `senkt: Optional[float]` – Zieht es das Holz hinunter: vom unteren Rand bis zum obersten Nagel.

### Formteilanschluss

```python
@dataclass(frozen=True)
class Formteilanschluss
```

Zwei Hölzer, die ein Formteil verbindet.

- `kennzeichnend: bool`
- `quelle: str`
- `kontakt: Tuple[float, float]` – Die Fläche, auf der die Hölzer aneinander drücken: b und h, m.
- `hoelzer: Tuple[Queranschluss, Queranschluss]`
- `verstaerkt: bool`
- `gedrueckt: Tuple[str, ...]` – Die Rollen der Hölzer, die auf dieser Fläche quer zur Faser gedrückt sind.
- `anzahl: int = 1` – Wie viele gleiche Teile; die Widerstände gelten für eines.


## Konstanten

- `GAMMA = 1.7` – γ_M/η_M einer Verbindung im Holz.
- `REFERENZ = 'SIA 265:2012, 2.2.1, (1); Tabelle 1'`
- `REFERENZ_ANBIETER = 'SIA 265:2012, 8.6'`
- `NUR_ANGEDEUTET = T('Das Blechteil ist nur angedeutet: wie dick es ist und wo genau sei…` – Was unter dem Bild jedes Formteils steht.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.web.verbindungsdaten]]
