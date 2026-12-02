---
erzeugt: 078eaeffb6f8
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/erdbeben.py
> eine Böschung im Erdbeben: die Ersatzkraft nach SIA 267.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/erdbeben.py)

## VERANTWORTUNG

Ob eine Böschung auch im Erdbeben nachgewiesen wird ([[opencivil.boeschung.erdbeben#Erdbeben|Erdbeben]]),
was man dafür wählt ([[opencivil.boeschung.erdbeben#Erdbebenwahl|Erdbebenwahl]]): die Zone, den Baugrund und die
Bauwerksklasse wie bei einem Gebäude ([[opencivil.erdbeben.ersatzkraft]])
und den Verhaltensbeiwert q_a ([[opencivil.boeschung.erdbeben#Verhaltensbeiwert|Verhaltensbeiwert]]); dazu die Zahlen
der Kachel «Erdbeben» ([[opencivil.boeschung.erdbeben#Konstanten|VORGABEN]]), q_h und ψ_2. Daraus die
Ersatzkraft ([[opencivil.boeschung.erdbeben#Ersatzkraft|Ersatzkraft]]), ihr Beiwert k_h und seine Herleitung
([[opencivil.boeschung.erdbeben#schreiben|schreiben]]), dazu, was das Werkzeug im Erdbeben nicht rechnet, als
Hinweis an der Wand ([[opencivil.boeschung.erdbeben#hinweise|hinweise]]). In welchem Lastfall sie zählt, sagt
[[opencivil.boeschung.rechner|rechner]]; wie sie am Gleitkörper zählt,
[[opencivil.boeschung.verfahren|verfahren]].


## DIE ERSATZKRAFT

A_h,d = γ_f · a_gd / (g · q_a · q_h) · S · G_k (SIA 267:2013, 7.5.2.1,
Gl. (23)), also k_h · G_k: waagrecht, in der Richtung, in die der
Gleitkörper rutscht. γ_f, a_gd und S nach SIA 261:2020 wie bei einem
Gebäude, q_a nach Tabelle 2, q_h nach Tabelle 3 (7.5.2.2), g = 10 m/s² wie
beim Eigengewicht. Den lotrechten Anteil, Gl. (24), darf man in
Stabilitätsberechnungen in der Regel weglassen (7.5.2.1); das Werkzeug
lässt ihn weg.


## WORAUF SIE WIRKT

nach Vorgabe, nicht nachgeschlagen
G_k ist hier, was mit dem Gleitkörper schwingt: der Boden jeder Lamelle,
unter dem Grundwasser gesättigt – sein Porenwasser schwingt mit, wie in
Böden mit k \< 5·10⁻⁴ m/s (7.5.2.8) –, angreifend in seinem Schwerpunkt,
und die Lasten auf ihr, am Gelände: die ständigen ganz, die veränderlichen
ψ_2-fach wie in der Bemessungssituation Erdbeben (SIA 260:2013, 4.4.3.5,
Gl. (17); Anhang A, Tabelle 2). Das Wasser über dem Gelände schwingt nicht
mit; seinen dynamischen Druck rechnet das Werkzeug nicht.


## DER WIDERSTAND

Wie ohne Erdbeben nach 5.3.5 (7.5.3.1): dieselben Partialfaktoren nach
Tabelle 1, dasselbe γ_R. Den Erdwiderstand vor einer Wand rechnet das
Werkzeug wie ohne Erdbeben, obwohl das Erdbeben ihn mindert (7.5.3.4) –
nach Vorgabe, nicht nachgeschlagen. Für wassergesättigte feinkörnige Böden
verlangt 7.5.3.2 die undrainierte Scherfestigkeit; das wählt man an der
Schicht.

## Inhalt

### Erdbeben

```python
class Erdbeben(Wahl)
```

Ob die Böschung auch im Erdbeben nachgewiesen wird.

- `OHNE = 'ohne'`
- `MIT = 'mit'`

#### Erdbeben.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Erdbeben.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Verhaltensbeiwert

```python
class Verhaltensbeiwert(Wahl)
```

Der Verhaltensbeiwert q_a nach Tabelle 2: je nachdem, wie weit sich Böschung oder Wand verschieben dürfen.

- `Q_10 = '1.0'`
- `Q_15 = '1.5'`
- `Q_20 = '2.0'`

#### Verhaltensbeiwert.q_a

```python
@property
def q_a(self) -> float
```

#### Verhaltensbeiwert.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Verhaltensbeiwert.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Erdbebenwahl

```python
@dataclass(frozen=True)
class Erdbebenwahl
```

Was für das Erdbeben einer Böschung gewählt ist – die Zahlen q_h und ψ_2 stehen in [[opencivil.boeschung.erdbeben#Konstanten|VORGABEN]].

- `zone: Erdbebenzone`
- `baugrund: Baugrundklasse`
- `bauwerksklasse: Bauwerksklasse`
- `q_a: Verhaltensbeiwert`

### Ersatzkraft

```python
@dataclass(frozen=True)
class Ersatzkraft
```

Die Ersatzkraft des Erdbebens an einer Böschung: was gewählt ist, q_h und ψ_2 – siehe Dateikopf.

- `wahl: Erdbebenwahl`
- `q_h: float`
- `psi_2: float` – Womit die veränderlichen Lasten im Erdbeben zählen.

#### Ersatzkraft.k_h

```python
@property
def k_h(self) -> float
```

k_h = γ_f · a_gd · S / (g · q_a · q_h): A = k_h · G_k, Gl. (23).

### hinweise

```python
def hinweise(b: Boeschung) -> List[Meldung]
```

Was das Werkzeug im Erdbeben nicht rechnet, grau an der Wand: dass das
Erdbeben den Erdwiderstand vor ihr mindert (7.5.3.4) – nur, wo es
ihren Widerstand rechnet.

### schreiben

```python
def schreiben(p: Protokoll, zw: Zwischenwerte, e: Ersatzkraft, annahme: str) -> None
```

Was im Erdbeben gilt – `annahme`, [[opencivil.boeschung.erdbeben#Konstanten|ANNAHME]] oder die des
Hangs –, woher k_h kommt: Standort, Bauwerk, q_a und q_h, dann
Gl. (23) mit den Zahlen.


## Konstanten

- `REFERENZ_GL_23 = 'SIA 267:2013, 7.5.2.1, Gl. (23); 7.5.2.2'` – Die Ersatzkraft des Erdbebens aus dem Baugrund.
- `REFERENZ_Q_A = 'SIA 267:2013, 7.5.2.2, Tabelle 2'` – Woher q_a und q_h kommen.
- `REFERENZ_Q_H = 'SIA 267:2013, 7.5.2.2, Tabelle 3'`
- `REFERENZ_PSI_2 = 'SIA 260:2013, 4.4.3.5, Gl. (17); Anhang A, Tabelle 2'` – Wie die veränderlichen Lasten im Erdbeben zählen.
- `WIDERSTAND = 'Den lotrechten Anteil lässt das Werkzeug weg, wie es SIA 267:2013, 7…` – Was im Erdbeben für jede Böschung gilt, gezeichnet oder unendlich lang, in eigenen Worten.
- `ANNAHME = 'Im Erdbeben trägt jede Lamelle waagrecht die Ersatzkraft A = k_h · G…` – Worauf die Ersatzkraft in der gezeichneten Böschung wirkt und was im Erdbeben sonst gilt – siehe Dateikopf.
- `VORGABEN = (Gruppe('Erdbeben', lambda erdbeben, art: (Feld('q_h', 'q_h', EINHEIT…` – Die Zahlen des Erdbebens, in der Maske in der Kachel «Erdbeben» – nur mit Erdbeben, ψ_2 nur in der gezeichneten Böschung: die unendlich lange hat keine Lasten.

## Braucht

- [[opencivil.boeschung.modell]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.material.basis]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.web.boeschungsdaten]]

## Formeln aus diesem Modul

- [[Erdbebenbeiwert einer Böschung]] · `schreiben`
