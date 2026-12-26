---
erzeugt: c3f03c3807ef
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/blechknicken.py
> bei welcher Spannung ein gedrücktes Blech knickt.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/blechknicken.py)

## VERANTWORTUNG

Ein Streifen Blech zwischen zwei Halten als Druckstab, SIA 263:2013, 4.5.1:
die bezogene Schlankheit aus Knicklänge und Dicke, die Abminderung nach der
Kurve c des Vollquerschnitts und die Druckspannung, die bleibt. Wie lang der
Streifen ist und wie seine Enden gehalten sind, weiss, wer fragt.


## EINHEITEN

SI-Basis.

## Inhalt

### knickspannung

```python
def knickspannung(*, L_K: float, t: float, f_y: float, E: float, f_yd: float) -> float
```

Die Spannung, bei der ein Streifen der Dicke `t` knickt.

### knickspannung_schreiben

```python
def knickspannung_schreiben(p: Protokoll, w: Zwischenwerte, *, L_K: Wert, t: Wert, f_y: Wert, E: Wert, f_yd: Wert, kurz: str) -> Wert
```

`σ_Rd = χ · f_yd` eines Streifens der Dicke `t`; `kurz` steht im Index seiner Zeichen.


## Braucht

- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.stahlbau.stabilitaet]]

## Gebraucht von

- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_knotenblech]]
- [[opencivil.verbindungen.nachweise_stoss]]

## Formeln aus diesem Modul

- [[Bezogene Schlankheit eines Blechs]] · `knickspannung_schreiben`
- [[Knickspannung eines Blechs]] · `knickspannung_schreiben`
