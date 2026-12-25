---
erzeugt: b23937f3e1a8
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/auflage.py
> woran ein Träger geschraubt ist, und ob dort Platz ist.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/auflage.py)

## VERANTWORTUNG

Der Flansch oder der Steg des tragenden Bauteils, an den ein Kopf des
Trägers geschraubt ist, mit zwei Spalten Schrauben beidseits des Trägerstegs:
seine Dicke, wie er in den Nachweisen heisst und ob die Schrauben in ihm
Platz haben. Stirnplatte und Winkelanschluss teilen sich, was hier steht.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Auflage

```python
class Auflage(Wahl)
```

Woran der Kopf des Trägers geschraubt ist.

- `STUETZENFLANSCH = ('stuetzenflansch', beschriftung(T('Flansch der Stütze')), T('Die Sch…`
- `STUETZENSTEG = ('stuetzensteg', beschriftung(T('Steg der Stütze')), T('Der Träger li…`
- `TRAEGERSTEG = ('traegersteg', beschriftung(T('Steg eines Hauptträgers')), T('Der Tr…`

#### Auflage.am_steg

```python
@property
def am_steg(self) -> bool
```

#### Auflage.blech

```python
@property
def blech(self) -> str
```

Das Blech, an dem geschraubt wird, wie es in den Nachweisen heisst.

#### Auflage.dicke

```python
def dicke(self, tragend: Profil) -> float
```

Die Dicke des Flanschs oder Stegs, m.

#### Auflage.neben_dem_steg

```python
def neben_dem_steg(self, tragend: Profil, d: float) -> float
```

Wie weit eine Schraube von der Achse einer Stütze weg muss, damit ihre Mutter flach liegt.

#### Auflage.rand

```python
def rand(self, tragend: Profil, w: float, schraube: Schraube) -> List[str]
```

Ob im Flansch einer Stütze neben den Spalten, um `w` auseinander, genug Rand bleibt.

#### Auflage.nicht_geprueft

```python
def nicht_geprueft(self) -> List[str]
```

Was am tragenden Bauteil offen bleibt, je ein Satz.

### gebraucht

```python
def gebraucht(alle: List[pruefungen.Verbindungsnachweis], verbindung: Any) -> List[pruefungen.Verbindungsnachweis]
```

Von den Nachweisen eines Trägers an einer Auflage die, die etwas zu sagen
haben: die Normalkraft nur, wo eine Kombination sie so hat, dass sie etwas
biegt, den Rest des Trägers nur, wo er ausgeklinkt ist.


## Konstanten

- `HALBE_MUTTER = 0.9` – Von der Achse einer Schraube bis zum Rand ihrer Mutter über die Ecken, als Teil des Schraubendurchmessers.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stirnplatte_bild]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelanschluss_bild]]
- [[opencivil.web.verbindungsdaten]]
