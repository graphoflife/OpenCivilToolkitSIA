---
erzeugt: f3cbb14055c2
art: modul
tags: [modul]
---
> [!abstract] opencivil/material/boden.py
> Boeden: das Lockergestein und eigene.
> Paket [[opencivil.material]] · [Quelltext](../../opencivil/material/boden.py)

## VERANTWORTUNG

Ein Boden ist der Baugrund aus Lockergestein (SIA 267:2013, 1.1). Er traegt
mit seiner Scherfestigkeit und wiegt mit seiner Raumlast; Grundbruch,
Setzung, Pfahl und Boeschung waehlen ihn je Eintrag oder Schicht aus den
Materialien des Projekts. Bis 2026-12-18 stand jede seiner Zahlen an jedem
Eintrag und jeder Schicht, mit je eigener Vorgabe: γ = 21 kN/m³ im
Grundbruch, 20 im Pfahl.

Seine Kennwerte sind alle Eingaben, keiner wird gerechnet – jede Zahl
bleibt so in der Einheit, in der sie die Apps vorher hatten:

```
gamma, gamma_g   die Raumlast feucht, ueber dem Grundwasser, und
                 gesaettigt, darunter -- gamma nicht ueber gamma_g
phi_k, c_k       der Reibungswinkel und die Kohaesion, charakteristisch:
                 womit der Boden drainiert traegt
s_u              die undrainierte Scherfestigkeit, charakteristisch: null
                 heisst, der Boden hat keine -- undrainiert traegt er dann
                 nicht (:func:`~opencivil.geotechnik.verhalten.fehlende_festigkeit`)
M_E, M_E_strich  der Zusammendrueckungsmodul bei Erst- und Wiederbelastung:
                 woraus die Setzung folgt
E_s              der Steifemodul, charakteristisch: woraus die Bettung eines
                 Pfahls folgt
```

Ob ein Boden drainiert oder undrainiert traegt, ist keine Eigenschaft von
ihm, sondern eine Wahl der Rechnung – kurz nach dem Belasten oder lange
danach (SIA 267:2013, 8.5.1.5, 8.5.1.6). Darum bleibt das Verhalten am
Eintrag ([[opencivil.projekt.boden#Bodenwahl|Bodenwahl]]).


## DIE ZEICHEN

Wie SIA 267:2013, 1.2.1: M_E heisst dort Zusammendrueckungsmodul, E_s
Steifemodul, meist aus dem Oedometer – etwas anderes als der
Verformungsmodul E_V. Bis 2026-12-18 hiess E_s,k am Pfahl Verformungsmodul.
s_u,k heisst in der Norm c_u; hier s_u,k, wie im Buch (Lang, Huder, Amann,
Puzrin, Bodenmechanik und Grundbau, 8. Aufl. 2007), nach dem Grundbruch und
Pfahl rechnen.


## DIE SORTEN

Nur das Lockergestein, eine feste Sorte wie das Wasser
([[opencivil.material.fluessigkeit]]): ein mitteldicht gelagerter Boden
ohne Kohaesion – φ'_k = 30°, c'_k = 0, keine undrainierte
Scherfestigkeit –, γ = 20 und γ_g = 21 kN/m³ wie die Vorgabe der
Boeschung. Die Moduln sind nach Vorgabe, nicht nachgeschlagen: weder das
Buch noch SIA 267 nennen eine Tabelle. M_E = 30 MN/m² ist vorsichtig, zu
φ'_k = 30° passend – das einzige Beispiel des Buches nimmt fuer Sand 50
(S. 290); M'_E = 3 · M_E wie die Vorgabe der Setzung bis 2026-12-18, das
Buch nennt grob das 8- bis 10-Fache (Kap. 5.3), was weniger vorsichtig
waere; E_s,k = 30 MN/m² wie die Vorgabe des Pfahls. Einen anderen Boden legt
man als eigenen an: BO1, BO2 ...

## Inhalt

### Bodensorte

```python
@dataclass(frozen=True)
class Bodensorte(Sorte)
```

Ein Boden: seine Raumlasten in kN/m³, seine Festigkeit in Grad und kPa, seine Moduln in MN/m².

- `gamma: float`
- `gamma_g: float`
- `phi_k: float`
- `c_k: float`
- `s_u: float`
- `M_E: float`
- `M_E_strich: float`
- `E_s: float`

#### Bodensorte.werte

```python
def werte(self) -> Dict[str, Groesse]
```

### boden

```python
def boden(sorte: str=ERSTER_BODEN, **angaben: Any) -> Baustoff
```

Ein Boden aus [[opencivil.material.boden#Konstanten|BODENSORTEN]], etwa `'Lockergestein'` – Name,
Namensraum, Abweichungen und Index wie bei
[[opencivil.material.basis#erzeuge|erzeuge]]; abweichen darf bei einem
eigenen Boden jede Zahl.


## Konstanten

- `BODENSORTEN = {'Lockergestein': Bodensorte(gamma=20.0, gamma_g=21.0, phi_k=30.0, c_…` – Die Boeden, die das Werkzeug kennt – siehe Dateikopf.
- `SORTENNAMEN = {'Lockergestein': T('Lockergestein')}` – Wie eine Sorte heisst: in jeder Sprache ihr Wort. In der Datei steht weiter der Schluessel, «Lockergestein».
- `ERSTER_BODEN = next(iter(BODENSORTEN))` – Womit ein neuer Boden anfaengt: die erste Sorte, das Lockergestein.
- `_TABELLE_1 = 'SIA 267:2013, 5.3.2.2, Tabelle 1'` – Die Raumlasten und Festigkeiten: wie die Apps sie bis 2026-12-18 hatten.
- `_MODUL = 'Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8'` – Die Moduln – ihre Zeichen nach der Norm, ihre Zahlen nach dem Buch.
- `BODEN_VORLAGEN = (KennwertVorlage(kurzname='gamma', symbol='\\gamma', einheit=KN_PRO_M…`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.material.basis]]

## Gebraucht von

- [[opencivil.material.arten]]
- [[opencivil.projekt.baukasten]]
