---
erzeugt: 6c22e640da40
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/__init__.py
> je Art einer Verbindung ein Modul.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/arten/__init__.py)

Eine Art sagt, welche Zahlen sie hat (`VORGABEN`), wie aus ihnen ihre Form
wird, welche Bausteine die Nachweise bekommen und was in ihnen wirkt.
[[opencivil.verbindungen.arten#Konstanten|ARTEN]] gibt je [[opencivil.verbindungen.arten#Verbindungsart|Verbindungsart]] ihre Klasse.

## Module

- [[opencivil.verbindungen.arten.fahnenblech]] – ein Träger an einem Fahnenblech.
- [[opencivil.verbindungen.arten.fahnenblech_bild]] – Ansicht und Schnitt eines Fahnenblechs.

## Inhalt

### Verbindungsart

```python
class Verbindungsart(Wahl)
```

Womit verbunden wird.

- `FAHNENBLECH = ('fahnenblech', beschriftung(T('Fahnenblech')), T('Stahl–Stahl, gelen…`


## Konstanten

- `ARTEN = {Verbindungsart.FAHNENBLECH: Fahnenblech}` – Je Art ihre Klasse im Rechenwerk.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.bauteil]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.verbindung]]
