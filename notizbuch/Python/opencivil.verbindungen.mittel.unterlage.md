---
erzeugt: 09acbc3572ff
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/unterlage.py
> worauf ein Fuss steht: Mörtel, der Beton darunter und die Platte darüber.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/unterlage.py)

## VERANTWORTUNG

Was unter einer gedrückten Fläche drücken darf ([[opencivil.verbindungen.mittel.unterlage#tragfaehig|tragfaehig]]), und wie
weit eine Platte neben ihrer Stütze noch drückt, je mit ihrer Herleitung: für
Stützen und Träger aus Stahl und für Hölzer auf Beton.


## WAS SIE TRÄGT

Das Kleinere von k_c · f_cd des Betons (SIA 262:2025, 4.2.1.11) und
0.6 · f_cd des Mörtels (4.3.4.3.2; Benutzer, 2026-12-22). Der Mörtel hat
dieselben Beiwerte wie der Beton.


## EINHEITEN

SI-Basis.

## Inhalt

### moertelfelder

```python
def moertelfelder(hinweis: str) -> List[Feld]
```

Die Vorgaben einer Mörtelfuge – `hinweis`, wie dick sie höchstens sein soll.

### moertelfestigkeit

```python
def moertelfestigkeit(e: Eingaben) -> float
```

f_cd des Mörtels in N/m², wie beim Beton (SIA 262:2025, 2.4.2.3, 4.2.1.2).

### tragfaehig

```python
def tragfaehig(e: Eingaben, k_c: float=1.0) -> float
```

Was unter der Fläche drücken darf, N/m².

### fugenhinweis

```python
def fugenhinweis(t_m: float, breite: float) -> List[str]
```

Eine Fuge, die dicker ist, als die Norm empfiehlt.

### tragfaehig_schreiben

```python
def tragfaehig_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, f: float, fl: Optional[Teilflaeche]=None, L: float=0.0, belastet: str='', laenge: Optional[Wert]=None, querzug: str=T('Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es verlangt.')) -> None
```

Die Herleitung von [[opencivil.verbindungen.mittel.unterlage#tragfaehig|tragfaehig]], `f` – mit k_c, wo eine
Teilfläche `fl` drückt, `L` die Seite des Betons längs ihrer ersten,
`laenge` ihr Wert, wo er nicht die Vorgabe L ist.

### moertel_schreiben

```python
def moertel_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben) -> Wert
```

### ueberstand_schreiben

```python
def ueberstand_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, c: float, f: float, titel: str) -> Wert
```

Wie weit die Platte neben ihrer Stütze drückt ([[opencivil.verbindungen.fuss#ueberstand|ueberstand]]).


## Konstanten

- `REFERENZ_MOERTEL = 'SIA 262:2025, 4.3.4.3.2'`
- `REFERENZ_FUGE = 'SIA 262:2025, 5.5.5.5'`
- `K_MOERTEL = 0.6` – Wie viel seiner Druckfestigkeit der Mörtel in einer Fuge trägt (4.3.4.3.2).
- `FUGE_BIS = 0.15` – Wie dick eine Mörtelfuge höchstens sein soll, bezogen auf ihre Breite (5.5.5.5).
- `TOLERANZ = 1e-09` – Unter diesem Abstand gelten zwei Masse als gleich, m.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.oertliche_pressung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.holz_beton]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.nachweise_koecher]]

## Formeln aus diesem Modul

- [[Druckfestigkeit eines Fugenmörtels]] · `moertel_schreiben`
- [[Druckfestigkeit unter einer Fussplatte]] · `tragfaehig_schreiben`
- [[Druckfestigkeit unter einer Schwelle]] · `tragfaehig_schreiben`
- [[Wirksamer Überstand eines Blechs]] · `ueberstand_schreiben`
