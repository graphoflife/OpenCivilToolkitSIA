---
erzeugt: 5cb390c79021
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/boeschungsdaten.py
> was die Oberflaeche von einer Boeschung zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/boeschungsdaten.py)

## VERANTWORTUNG

Aus dem Befund einer Boeschung die Daten ihrer Zeichnung ([[opencivil.web.boeschungsdaten#uebersicht|uebersicht]]):
ihre Meldungen, ob sie rechnet, und die Flaechen ihrer Schichten – wie weit
eine Schicht hinunter reicht, weiss der Kern
([[opencivil.boeschung.modell#Boeschung.flaechen|flaechen]]); die Seite fuellt
sie nur. Dazu der Teil des Katalogs, den nur die Boeschung braucht
([[opencivil.web.boeschungsdaten#katalog|katalog]]). Die Linien zeichnet die Oberflaeche nach dem Projekt.


## EINHEITEN

In m, wie im Zeichenfenster.

## Inhalt

### zeichnung

```python
def zeichnung(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung einer Böschung unter ihre Linien legt – auch wenn sie nicht rechnet.

### uebersicht

```python
def uebersicht(befund: Optional[Boeschungsbefund]) -> Dict[str, Any]
```

`bereit`: ob die Böschung rechnet; `meldungen` je ``{text, elemente,
fehler, unfertig}`; `flaechen` je `{schicht, ecken}`` mit den Ecken
in m, gefüllt bis `unten` – leer, solange sich die Linien nicht lesen
lassen. Ohne Befund ist alles leer.

### _unten

```python
def _unten(b: Boeschung) -> float
```

Bis wohin das Bild die unterste Schicht füllt, in m – siehe [[opencivil.web.boeschungsdaten#Konstanten|UNTEN_ANTEIL]].

### katalog

```python
def katalog() -> Dict[str, Any]
```

Womit die Kennungen der Teile beginnen, je Liste, und welche Werte ein
Boden je Verhalten liest – die Felder einer Schicht in der Seitenleiste.


## Konstanten

- `UNTEN_ANTEIL = 0.25` – Wie weit das Bild die unterste Schicht unter den tiefsten Punkt der Zeichnung füllt: ein Viertel ihrer Höhe, mindestens 2 m – nur fürs Auge.
- `UNTEN_MINDESTENS = 2.0`

## Braucht

- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt]]
- [[opencivil.projekt.boeschung]]

## Gebraucht von

- [[opencivil.web.api]]
- [[opencivil.web.dienst]]
- [[opencivil.web.zeichendaten]]
