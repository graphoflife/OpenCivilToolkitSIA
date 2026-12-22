---
erzeugt: 5b57050a5435
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/verbindung.py
> eine Verbindung wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/verbindung.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.verbindung#VerbindungEintrag|VerbindungEintrag]] die
Verbindung des Kerns, je nach ihrer Art
([[opencivil.verbindungen.arten#Konstanten|ARTEN]]), mit ihren Nachweisen je
Kombination ([[opencivil.projekt.aufbau.verbindung#bauen|bauen]]). Passen die Masse nicht zusammen – ein Blech
höher als der Steg, ein Abstand unter dem kleinsten –, rechnet sie nicht,
rot, mit den Sätzen des Kerns.

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: VerbindungEintrag, aufbau: Aufbau) -> Bauteil
```

Die Verbindung des Kerns und ihre Nachweise – siehe Dateikopf.


## Konstanten

- `FELDER = tuple((f'verbindung_{k.FELD}' for k in NACHWEISE))` – Die Felder ihrer Nachweise, in der Folge der Herleitung.
- `STAEHLE = {'traeger': T('Stahl des Trägers'), 'tragend': T('Stahl des tragenden…` – Je Rolle eines Stahls, wie ihn die Maske nennt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
