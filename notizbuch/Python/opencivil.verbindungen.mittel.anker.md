---
erzeugt: 358e9fce2fee
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/anker.py
> Anker im Beton, die eine Fussplatte auf Zug halten.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/anker.py)

## VERANTWORTUNG

Wie ein Anker seinen Zug an den Beton abgibt ([[opencivil.verbindungen.mittel.anker#Verankerung|Verankerung]]), eine Reihe
von ihnen ([[opencivil.verbindungen.mittel.anker#Ankerreihe|Ankerreihe]]), was ihr Gewinde trägt
([[opencivil.verbindungen.mittel.anker#gewinde_schreiben|gewinde_schreiben]]) und wie lang ein gerippter Stab im Beton sein muss
([[opencivil.verbindungen.mittel.anker#stoss_schreiben|stoss_schreiben]]).


## DER STAHL

(SIA 263:2013, Tabelle 16, (77))
Der Zugwiderstand einer Schraube, um 25 % kleiner wie bei einer Zugstange
(6.2.1.4). Das Gewinde eines Betonstahls gehört zu keiner genormten
Festigkeitsklasse: dazu 0.85 (6.2.2.7). Seine Zugfestigkeit ist mindestens
1.05 · f_yk (SIA 262:2025, Tabelle 5, der kleinste Wert aller Sorten).


## DER BETON

Was eine Ankerschraube aus dem Beton reisst, steht weder in SIA 262 noch in
SIA 263 (6.8.2.3 verweist auf SIA 179). Nachweisbar ist ein gerippter Stab, der
mit der Bewehrung des Fundaments übergreift: l_sd = 1.2 · l_bd ≥ 15 · Ø
(SIA 262:2025, 5.2.6.6), um den Achsabstand länger, wo die Stäbe weit
auseinander liegen (5.2.6.3). Verankert wird f_yd, nicht nur die Kraft: der
Schaft muss fliessen, bevor er aus dem Beton reisst (SIA 263:2013, 6.8.2.1).
Das ist auch mehr als das 1.2-fache dessen, was sein Gewinde trägt, wie 5.2.6.6
es bei plastischen Verformungen will. Ein Haken zählt nicht: l_sd gilt für
gerade Stäbe.


## EINHEITEN

SI-Basis.

## Inhalt

### Verankerung

```python
class Verankerung(Wahl)
```

Wie ein Anker seinen Zug an den Beton abgibt.

- `STOSS = ('stoss', beschriftung(T('Gerippter Stab')), T('Ein Betonstahl mit Ge…`
- `PRODUKT = ('produkt', beschriftung(T('Nach Datenblatt')), T('Ein Produkt mit se…`
- `KOPF = ('kopf', beschriftung(T('Ankerschraube')), T('Mit Kopf oder Ankerplat…`

### Ankerreihe

```python
@dataclass(frozen=True)
class Ankerreihe
```

Die Anker auf einer Seite der Stütze – auf der anderen stehen gleich viele.

- `groesse: Schraubengroesse`
- `verankerung: Verankerung`
- `n: int`
- `klasse: Optional[Festigkeitsklasse] = None` – Nur bei einer Ankerschraube.
- `e: float = 0.0` – Vom Rand der Platte in der Richtung des Moments.
- `p: float = 0.0` – Der Abstand untereinander, quer dazu.
- `D: float = 0.0` – Der Durchmesser eines gerippten Stabs unter seinem Gewinde.
- `l_v: float = 0.0` – Wie tief er im Beton steckt.
- `s: float = 0.0` – Lichter Abstand zum Stab im Fundament, an den er seinen Zug abgibt.

#### Ankerreihe.d

```python
@property
def d(self) -> float
```

#### Ankerreihe.breite

```python
@property
def breite(self) -> float
```

Von der ersten zur letzten Achse.

#### Ankerreihe.liegt_auseinander

```python
@property
def liegt_auseinander(self) -> bool
```

Ob die gestossenen Stäbe weiter auseinander liegen als 50 mm oder 4 · Ø.

### gewinde_schreiben

```python
def gewinde_schreiben(p: Protokoll, w: Zwischenwerte, a: Ankerreihe, e: Eingaben) -> Wert
```

Was das Gewinde eines Ankers auf Zug trägt.

### lichter_abstand_schreiben

```python
def lichter_abstand_schreiben(p: Protokoll, w: Zwischenwerte, teilung: Wert, D: Wert) -> Wert
```

Der lichte Abstand zweier Stösse nebeneinander, die gestossenen Stäbe gleich dick.

### stosslaenge_schreiben

```python
def stosslaenge_schreiben(p: Protokoll, w: Zwischenwerte, l_bd: Wert, D: Wert, titel: str) -> Wert
```

Wie lang ein gerader Stab übergreift, der allein die Länge `l_bd` braucht.

### stoss_schreiben

```python
def stoss_schreiben(p: Protokoll, w: Zwischenwerte, a: Ankerreihe, e: Eingaben, *, c_x: float, c_y: float) -> Wert
```

Wie lang ein gerippter Stab mit der Bewehrung übergreifen muss, damit er vorher fliesst.


## Konstanten

- `REFERENZ_ZUG = 'SIA 263:2013, Tabelle 16, (77); 6.2.1.4'`
- `REFERENZ_ZUG_STAB = 'SIA 263:2013, Tabelle 16, (77); 6.2.1.4; 6.2.2.7'`
- `REFERENZ_STAB = 'SIA 262:2025, 3.2.2.3, Tabelle 5'`
- `REFERENZ_FLIESSEN = 'SIA 263:2013, 6.8.2.1'`
- `REFERENZ_STOSS = 'SIA 262:2025, 5.2.6.6'`
- `REFERENZ_AUSEINANDER = 'SIA 262:2025, 5.2.6.3'`
- `REFERENZ_QUER = 'SIA 262:2025, 5.2.6.2'`
- `ZUGSTANGE = 0.75` – Was vom Zugwiderstand einer Schraube bei einer Zugstange bleibt (6.2.1.4).
- `GESCHNITTEN = 0.85` – Was dazu bei einem geschnittenen Gewinde ausserhalb der genormten Klassen bleibt (6.2.2.7).
- `F_T_ZU_F_Y = 1.05` – Zugfestigkeit zu Fliessgrenze eines Betonstahls, mindestens (SIA 262:2025, Tabelle 5).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.einspannung]]
- [[opencivil.verbindungen.nachweise_einspannung]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Lichter Abstand zweier Stösse]] · `lichter_abstand_schreiben`
- [[Stosslänge nach Näherungsstufe 2]] · `stosslaenge_schreiben`
- [[Stosslänge weit auseinander liegender Stäbe]] · `stoss_schreiben`
- [[Zugfestigkeit eines Betonstahls]] · `gewinde_schreiben`
- [[Zugwiderstand einer Ankerschraube]] · `gewinde_schreiben`
- [[Zugwiderstand eines Ankers aus Betonstahl]] · `gewinde_schreiben`
