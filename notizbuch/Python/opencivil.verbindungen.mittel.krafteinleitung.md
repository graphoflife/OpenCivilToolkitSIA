---
erzeugt: b5bfba0f89f8
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/krafteinleitung.py
> eine Kraft, die durch einen Flansch in den Steg geht.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/krafteinleitung.py)

## VERANTWORTUNG

Was Steg und Anschlussteil ohne Rippe tragen (SIA 263:2013, 4.6.2 und 4.6.3):
die Breite, auf die sich die Kraft im Flansch verteilt, (14), und wann der
Steg unter Druck ausweicht, mit der Herleitung davon: von einer Seite (15), von
beiden (16). Dazu ein Rippenpaar mit dem Stück Steg, das mit ihm knickt (4.6.5).


## AM ENDE DES PROFILS

Die Breite endet dort, wo das Profil endet, und (15) gilt am Ende halb, ab der
halben Profilhöhe ganz, dazwischen linear (4.6.3.2).


## NACH VORGABE, NICHT NACHGESCHLAGEN

Das Rippenpaar knickt nach der Kurve c, wie ein Vollquerschnitt.


## EINHEITEN

SI-Basis.

## Inhalt

### breite

```python
def breite(s_s: float, t_f: float, frei: float=math.inf) -> float
```

Auf welche Breite sich eine Kraft unter dem Flansch verteilt, 1:5 nach
beiden Seiten – `frei` ist, wie weit das Profil auf einer Seite noch geht.

### Ausweichen

```python
class Ausweichen(NamedTuple)
```

Wann der Steg unter einer einseitigen Druckkraft ausweicht, (15), mit seinen Beiwerten.

- `beta_1: float`
- `beta_2: float`
- `beta_3: float`
- `beta_4: float`
- `ende: float` – Eins, am Ende des Profils ein halb.
- `F: float` – Der Bemessungswert, N.

### ausweichen

```python
def ausweichen(*, s_s: float, t_w: float, t_f: float, h: float, b: float, f_y: float, E: float, gamma_M1: float, eta: float, vom_ende: float=math.inf) -> Ausweichen
```

(15) am Profil `h`, `b`, `t_w`, `t_f` – `eta` ist seine
Längsdruckspannung am Flansch als Teil von f_y/γ_M1, `vom_ende`, wie weit
die Kraft vor seinem Ende steht.

### beidseitig

```python
def beidseitig(frei: Ausweichen, *, t_w: float, t_f: float, h: float, f_y: float, E: float, gamma_M1: float) -> float
```

(16): wann derselbe Steg ausweicht, wenn von beiden Seiten gleich viel drückt, N.

### ausweichen_schreiben

```python
def ausweichen_schreiben(p: Protokoll, w: Zwischenwerte, frei: Ausweichen, *, F: Wert, ende: Tuple[str, str], s_s: Wert, t_w: Wert, t_f: Wert, h: Wert, b: Wert, f_y: Wert, E: Wert, gamma_M1: Wert, titel: str, titel_ende: str, eta: Optional[Wert]=None, titel_eta: str='', kurz: str='') -> Dict[str, Wert]
```

Die Herleitung von [[opencivil.verbindungen.mittel.krafteinleitung#ausweichen|ausweichen]]: `F` ist ihr Ergebnis, `ende`
Name und Zeichen des Teils, der am Ende des Profils gilt. Ohne `eta` hat
das Profil keine Längsspannung, und β₄ entfällt. `kurz` hält die Beiwerte
mehrerer Stellen auseinander. Zurück kommt, woraus sie rechnet.

### beidseitig_schreiben

```python
def beidseitig_schreiben(p: Protokoll, werte: Dict[str, Wert], *, F: Wert, h: Wert, titel: str) -> None
```

Die Herleitung von [[opencivil.verbindungen.mittel.krafteinleitung#beidseitig|beidseitig]] nach der von (15), deren `werte` sie braucht.

### Rippenknicken

```python
class Rippenknicken(NamedTuple)
```

Ein Rippenpaar mit seinem Stück Steg, als Stab quer zum Steg.

- `streifen: float`
- `A: float`
- `I: float`
- `L_K: float`
- `lam: float`
- `chi: float`
- `N: float` – Der Bemessungswert, N.

### rippenknicken

```python
def rippenknicken(*, b_R: float, t_R: float, t_w: float, streifen: float, hoehe: float, f_y: float, E: float, gamma_M1: float) -> Rippenknicken
```

Zwei Rippen `b_R` × `t_R` beidseits eines Stegs, über `hoehe` = h − t_f.


## Konstanten

- `REFERENZ_BREITE = 'SIA 263:2013, 4.6.2.1, Figur 10'`
- `REFERENZ_FESTIGKEIT = 'SIA 263:2013, 4.6.2.1, (14)'`
- `REFERENZ_STABILITAET = 'SIA 263:2013, 4.6.3.1, (15)'`
- `REFERENZ_BEIDSEITIG = 'SIA 263:2013, 4.6.3.1, (16)'`
- `REFERENZ_BEIWERTE = 'SIA 263:2013, 4.6.3.1'`
- `REFERENZ_ENDE = 'SIA 263:2013, 4.6.3.2'`
- `REFERENZ_RIPPE = 'SIA 263:2013, 4.6.5.2'`
- `KNICKLAENGE = 0.75` – Die kleinste Knicklänge einer Rippe, bezogen auf h − t_f (4.6.5.2).

## Braucht

- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.stahlbau.stabilitaet]]

## Gebraucht von

- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.auflager]]
- [[opencivil.verbindungen.knoten]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_frei]]

## Formeln aus diesem Modul

- [[Beiwert β₁ einer Krafteinleitung]] · `ausweichen_schreiben`
- [[Beiwert β₂ einer Krafteinleitung]] · `ausweichen_schreiben`
- [[Beiwert β₃ einer Krafteinleitung]] · `ausweichen_schreiben`
- [[Beiwert β₄ einer Krafteinleitung]] · `ausweichen_schreiben`
- [[Krafteinleitung am Ende eines Profils]] · `ausweichen_schreiben`
- [[Krafteinleitung von beiden Seiten]] · `beidseitig_schreiben`
- [[Krafteinleitung, bis der Steg ausweicht]] · `ausweichen_schreiben`
