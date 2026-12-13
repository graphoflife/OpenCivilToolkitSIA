---
erzeugt: 02b94f83b9b7
art: modul
tags: [modul]
---
> [!abstract] opencivil/material/beton.py
> Beton nach SIA 262:2025.
> Paket [[opencivil.material]] · [Quelltext](../../opencivil/material/beton.py)

## VERANTWORTUNG

Sortentabelle und Kennwertherleitung fuer Beton. Jeder abgeleitete Kennwert ist
eine eigene Berechnung im Rechenwerk und damit einzeln nachvollziehbar und
einzeln ueberschreibbar.


## ZU DEN EMPIRISCHEN FORMELN

`tau_cd` und `E_cm` sind dimensionell inhomogen – die Norm setzt dort
stillschweigend voraus, dass in N/mm^2 gerechnet wird. Sie laufen deshalb ueber
[[opencivil.core.einheiten#empirisch|opencivil.core.einheiten.empirisch]], das diese Voraussetzung erzwingt und
die Einheitenkonvention erzwingt. Alle uebrigen Formeln sind einheitenrein und
werden ganz normal gerechnet.


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.material.beton import beton

werk = Rechenwerk()
c30 = beton("C30/37").ins_rechenwerk(werk)
loesung = werk.loese(c30.id_von("f_cd"))
print(loesung.wert(c30.id_von("f_cd")))
```

## Inhalt

### Betonsorte

```python
@dataclass(frozen=True)
class Betonsorte(Sorte)
```

Eine Zeile von Tabelle 3, in N/mm².

- `f_ck: float`
- `f_ctm: float`

#### Betonsorte.werte

```python
def werte(self) -> Dict[str, Groesse]
```

### betonsorten_zum_anlegen

```python
def betonsorten_zum_anlegen() -> Tuple[str, ...]
```

Die Betonsorten in der Reihenfolge, in der neue angelegt werden – siehe [[opencivil.material.beton#Konstanten|ERSTER_BETON]].

### _tau_cd

```python
def _tau_cd(f_ck: Groesse, gamma_c: Groesse)
```

SIA 262:2025, 2.4.2.4, (3) – empirisch, f_ck in N/mm^2.

### _e_cm

```python
def _e_cm(k_e: Groesse, f_cm: Groesse)
```

SIA 262:2025, 3.1.2.3.3, (10) – empirisch, f_cm in N/mm^2.

### _eta_fc

```python
def _eta_fc(f_ck: Groesse) -> Groesse
```

SIA 262:2025, 4.2.1.2, (26) – einheitenrein, da nur ein Verhaeltnis eingeht.

### beton

```python
def beton(sorte: str='C30/37', **angaben: Any) -> Baustoff
```

Ein Beton aus [[opencivil.material.beton#Konstanten|BETONSORTEN]], etwa `'C30/37'` – Name, Namensraum,
Abweichungen und Index wie bei [[opencivil.material.basis#erzeuge|erzeuge]].

### sortenwerte

```python
def sortenwerte(sorte: str, kurznamen: Sequence[str]) -> Dict[str, float]
```

Kennwerte einer Sorte als Zahlen, aus ihrer Vorlage gerechnet: in der
Einheit der Vorlage und so gerundet, wie der Bericht sie zeigt
(`stellen`) – `{"E_cm": 32075.0}` bei C25/30. Fuer Vorgaben, die mit
den Werten einer Sorte anfangen: das eigene Material eines
Balkensystems.


## Konstanten

- `BETONSORTEN = {'C12/15': Betonsorte(12.0, 1.6), 'C16/20': Betonsorte(16.0, 1.9), 'C…` – Betonsorten nach SIA 262:2025, Tabelle 3. Am 2026-11-14 gegen die gedruckte Tabelle geprueft: alle neun stimmen.
- `ERSTER_BETON = 'C25/30'` – Womit ein neuer Beton anfängt, wenn man in der Oberfläche einen anlegt: C25/30; gibt es den schon, der nächstfestere, und so weiter (Benutzer, 2026-10-15). Nach dem festesten kommen die schwächeren, von unten.
- `BETON_VORLAGEN = (KennwertVorlage(kurzname='f_ck', symbol='f_{ck}', einheit=N_PRO_MM2,…` – Alle Betonkennwerte in der Reihenfolge, in der sie im Bericht erscheinen.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.material.basis]]

## Gebraucht von

- [[opencivil.material.arten]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.web.katalogdaten]]

## Formeln aus diesem Modul

- [[Beiwert zur Berücksichtigung der Festigkeitsminderung]] · `_eta_fc`
- [[Bemessungswert der Betondruckfestigkeit]]
- [[Bemessungswert der Schubspannungsgrenze]] · `_tau_cd`
- [[Bemessungswert des Elastizitätsmoduls]]
- [[Krümmungsbeiwert der Spannungs-Dehnungs-Beziehung]]
- [[Mittelwert der Zylinderdruckfestigkeit]]
- [[Mittelwert des Elastizitätsmoduls]] · `_e_cm`
- [[Mittelwert des Schubmoduls]]
