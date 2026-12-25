---
erzeugt: afa5729f5a9c
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stuetzenstoss.py
> eine Stütze, mit geschraubten Laschen gestossen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stuetzenstoss.py)

## VERANTWORTUNG

Der Stoss von [[opencivil.verbindungen.arten.profilstoss]], aufrecht: zwei gleiche
Stücke einer Stütze, mit Laschen an beiden Flanschen und am Steg. Der Druck geht
durch die Laschen, oder die Stücke stehen aufeinander und er geht durch die Fuge
(SIA 263:2013, 6.5.2). Was die Laschen dann noch tragen, sagt
[[opencivil.verbindungen.stoss]].


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Druckweg

```python
class Druckweg(Wahl)
```

Wie der Druck von einem Stück ins andere geht.

- `LASCHEN = ('laschen', beschriftung(T('Durch die Laschen')), T('Zwischen den Stü…`
- `KONTAKT = ('kontakt', beschriftung(T('Durch Kontakt')), T('Die Stücke sind eben…`

### Form

```python
@dataclass(frozen=True)
class Form(Stossform)
```

Dieselben Masse, von einer Stütze.

- `ROLLE: ClassVar[str] = 'stuetze'`
- `FLANSCH: ClassVar[str] = T('Flansch der Stütze')`
- `STEG: ClassVar[str] = T('Steg der Stütze')`

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

### Stuetzenstoss

```python
class Stuetzenstoss(Traegerstoss)
```

Eine Stütze, mit Laschen gestossen – `stoffe` je Rolle: `stuetze` und `blech`.

- `WAS = T('Stützenstoss')`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('stuetze', *Traegerstoss.WAHLEN[1:], 'druckweg')`
- `NACHWEISE = (*pruefungen.NACHWEISE, pruefungen.Kontakt)`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.N - w.kont…`
- `stuetze: Profil`
- `druckweg: Druckweg`

#### Stuetzenstoss.nachweise

```python
def nachweise(self) -> List[pruefungen.Verbindungsnachweis]
```

Den Kontakt nur, wo es einen gibt.

#### Stuetzenstoss.zum_druck

```python
@staticmethod
def zum_druck(f: Form) -> Sequence[str]
```


## Konstanten

- `VORGABEN = (SCHRAUBEN, Gruppe(T('Abstände der Schrauben'), _abstaende, nach=('gr…` – Die Zahlen eines Stützenstosses: ohne Fuge, wo die Stücke aufeinander stehen.

## Braucht

- [[opencivil.core.latex]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.profilstoss_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise_stoss]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.web.verbindungsdaten]]
