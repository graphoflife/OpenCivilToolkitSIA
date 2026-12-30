---
erzeugt: e2103115f303
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stahlauflager.py
> ein Stahlträger liegt mit seinem Ende auf Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stahlauflager.py)

## VERANTWORTUNG

Ein I-Profil auf einer Lagerplatte, sie auf einem Mörtelbett auf einer Wand,
einem Pfeiler oder einem Unterzug. Welche Fläche drückt, sagt
[[opencivil.verbindungen.auflager]], was sie trägt,
[[opencivil.verbindungen.mittel.unterlage|unterlage]], und was der Steg ohne Rippen
einleitet, [[opencivil.verbindungen.mittel.krafteinleitung|krafteinleitung]].


## DIE KRÄFTE

V ist die Auflagerkraft, nach unten positiv. N wirkt längs des Trägers.


## AM RAND DES BETONS

k_c gilt für ein Stück Beton, in dem die Platte in der Mitte liegt: längs des
Trägers zählt auf beiden Seiten nur so viel, wie auf der schmaleren da ist.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Der Reibbeiwert μ = 0.20, und dass sich die Kraft auf den vorderen zwei
Dritteln der Platte in den Flansch einleitet. Der Träger endet hier: sein
Flansch hat keine Längsspannung, β₄ = 1.


## EINHEITEN

SI-Basis; die Masse des Profils kommen in mm.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse in m – das Profil in mm, wie die Tabelle es gibt.

- `traeger: Profil`
- `l_p: float`
- `b_p: float`
- `t: float`
- `ue: float`
- `t_m: float`
- `a_R: float` – Vom vorderen Rand des Betons bis zur Lagerplatte.
- `d: float`
- `B: float`
- `H: float`
- `b_eff: Optional[float] = None` – Wie breit die Platte drückt – erst die Rechnung kennt es; dann zeigt es das Bild.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.mm

```python
def mm(self, mass: str) -> float
```

Ein Mass des Trägers in m.

#### Form.l_eff

```python
@property
def l_eff(self) -> float
```

Wie lang die Platte drückt, von vorn.

#### Form.dahinter

```python
@property
def dahinter(self) -> float
```

Wie viel Träger hinter der Pressung noch kommt.

#### Form.d_c

```python
@property
def d_c(self) -> float
```

Die Tiefe des Betons, in dessen Mitte die Platte liegt.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Grundriss.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Stahlauflager

```python
class Stahlauflager(Verbindung)
```

Ein Träger auf Beton – `stoffe` je Rolle: `traeger`, `blech` und `beton`.

- `WAS = T('Träger auf Beton')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('traeger',)`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('l_p', 'b_p', 't', 't_m', 'a_R', 'mu')`
- `KRAEFTE = (Kraftspalte(Mathe('A_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.A), Krafts…`
- `traeger: Profil`

#### Stahlauflager.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu der Elastizitätsmodul des Trägers: sein Steg kann ausweichen.

#### Stahlauflager.pressung

```python
@staticmethod
def pressung(f: Form) -> oertliche_pressung.Teilflaeche
```

#### Stahlauflager._ueberstaende

```python
@staticmethod
def _ueberstaende(f: Form, e: Eingaben, unten: float) -> Sequence[float]
```

Wie weit neben dem Steg Flansch und Platte drücken, und neben dem Flansch die Platte allein.

#### Stahlauflager.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Stahlauflager.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Stahlauflager.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Lagerplatte', zusammenhang='stahl'), _platte), Gruppe(T('M…`
- `HILFE = {'bauteile': {'zeilen': [[T('Träger'), T('ein I-Profil, ohne Rippen ü…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.stahlauflager_bild]]
- [[opencivil.verbindungen.auflager]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuss]]
- [[opencivil.verbindungen.mittel.krafteinleitung]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise_auflager]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.stahlauflager_bild]]

## Formeln aus diesem Modul

- [[Krafteinleitung ohne Rippen]] · `Stahlauflager._steg_schreiben`
- [[Mittragende Breite des Stegs an einem Auflager]] · `Stahlauflager._steg_schreiben`
- [[Tiefe des Betons um eine Lagerplatte]] · `Stahlauflager.form_schreiben`
- [[Wirksame Breite einer Lagerplatte]] · `Stahlauflager._flaeche_schreiben`
- [[Wirksame Länge einer Lagerplatte]] · `Stahlauflager._flaeche_schreiben`
- [[Wirksamer Überstand eines Blechs]] · `Stahlauflager._flaeche_schreiben`
- [[Wirksamer Überstand von Flansch und Lagerplatte]] · `Stahlauflager._flaeche_schreiben`
