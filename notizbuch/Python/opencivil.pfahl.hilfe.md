---
erzeugt: d45aa44a063b
art: modul
tags: [modul]
---
> [!abstract] opencivil/pfahl/hilfe.py
> was hinter dem Fragezeichen eines Pfahls steht.
> Paket [[opencivil.pfahl]] · [Quelltext](../../opencivil/pfahl/hilfe.py)

## VERANTWORTUNG

Die Hilfe je Kapitel der Maske eines Pfahls – Pfahl, Querschnitt,
Grundwasser, äusserer Widerstand, Fuss, Querlast, Schichten,
Einwirkungen –, je mit ihren Zeilen und, wo es eine gibt, der Formel. Die
Seite zeigt sie nur (web/js/pfahl.js, `katalog.pfahl.hilfe`).


## EINE STELLE

Jede Zahl darin ist die Konstante, mit der der Kern rechnet, jeder Verweis
auf das Buch der aus [[opencivil.pfahl.buch]]. Bis 2026-12-11 stand die
Hilfe in der Seite und schrieb sie ab (TODO vom 2026-11-15, Punkt 5).

## Inhalt

### _wasser

```python
def _wasser() -> str
```

Was das Wasser wiegt, ρ·g – so, wie die Flüssigkeit es rechnet.


## Konstanten

- `_ABSCHEREN = Fraction(buch.ABSCHEREN).limit_denominator(12)` – Der Teil von φ'_k und c'_k beim örtlichen Abscheren, als Bruch: «2/3».
- `HILFE = {'pfahl': {'zeilen': [[T('Tiefen'), T('ab Oberkante Terrain nach unte…` – Was ein Kapitel zeigt: `zeilen` je Zeichen und Satz, dazu `formel`.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.material.basis]]
- [[opencivil.material.fluessigkeit]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.buch]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.quer]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.querschnitt.fachwerk]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
