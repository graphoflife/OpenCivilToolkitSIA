---
erzeugt: c56982d85e09
art: modul
tags: [modul]
---
> [!abstract] opencivil/durchstanzen/nachweis.py
> der Durchstanznachweis nach SIA 262:2025, 4.3.6.
> Paket [[opencivil.durchstanzen]] · [Quelltext](../../opencivil/durchstanzen/nachweis.py)

## VERANTWORTUNG

Der Nachweis [[opencivil.durchstanzen.nachweis#Durchstanzen|Durchstanzen]] an einer Durchstanzstelle: der
Durchstanzwiderstand ohne Durchstanzbewehrung (4.3.6.3) gegen den
Bemessungswert der Querkraft, mit allem, was er braucht – der statischen
Höhe (4.3.6.2.1), dem Nachweisschnitt (4.3.6.2.2 und 4.3.6.2.3,
[[opencivil.durchstanzen.schnitt|.schnitt]]), k_e (4.3.6.2.4 und 4.3.6.2.5), den Lasten im Schnitt
(4.3.6.2.6) und der Plattenrotation (4.3.6.4).


## DIE RECHNUNG


```
V_Rd,c = k_r · τ_cd · d_v · u                              (58)
k_r    = 1 / (0.45 + 0.18 · ψ · d · k_g)  ≤ 2              (59), d in mm
ψ      = 1.5 · r_s / d · f_yd / E_s · (m_sd / m_Rd)^(3/2)   (60)
u      = k_e · u_red
```

`u_red` ist der Nachweisschnitt ohne das, was nach Figur 23 nicht zählt;
`d` die mittlere statische Höhe der beiden Lagen der Zugbewehrung und
`d_v` die wirksame – gleich `d`, solange die gestützte Fläche nicht in die
Platte reicht (Figur 21). ψ rechnet [[opencivil.durchstanzen.rotation|.rotation]], mit den Momenten im
Stützstreifen.


## PLATTENBEREICHE (4.3.6.2.7)

Steht die Stütze in Bereichen mit eigener Dicke, gilt an ihr deren d, ψ
rechnet mit dem kleinsten d um sie, und an jeder Stufe, wo der Bereich
dicker ist als die Platte darum, liegt ein weiterer Schnitt mit eigenem
Urteil ([[opencivil.durchstanzen.stufen|.stufen]]). Liegt ein Bereich neben der Stütze, kommt der
schwächste Schnitt durch verschiedene Dicken dazu, auch mit eigenem Urteil
([[opencivil.durchstanzen.weg|.weg]]); weiter draussen geht ein Bereich nicht ein. Bereiche an
Wänden rechnet das Werkzeug noch nicht; die Herleitung sagt es. Leisten
schlägt es an der Stütze vor, im innersten Bereich um sie und ausserhalb der
übrigen ([[opencivil.durchstanzen.mit_bewehrung#Platz|.mit_bewehrung.Platz]]), und an jeder Stufe zur Stütze hin,
deren Schnitt ohne sie nicht hält ([[opencivil.durchstanzen.stufenleisten|.stufenleisten]]). An den Stufen der
Gegenseite und am Schnitt durch verschiedene Dicken zählen die Leisten an
der Stütze nicht, und dort schlägt es keine eigenen vor.


## EINHEITEN

SI-Basis; wo die Norm in mm rechnet (59), sagt es die Herleitung.

## Inhalt

### hinweis_verformungsvermoegen

```python
def hinweis_verformungsvermoegen(p: Protokoll, psi: Wert) -> None
```

Wo ψ höchstens [[opencivil.durchstanzen.nachweis#Konstanten|ROTATION_MINDEST]] ist, sagt der Hinweis, dass das
Verformungsvermögen ohne Durchstanzbewehrung nicht nachgewiesen ist
(4.3.6.1.2) – für die Platte und das Fundament derselbe.

### Biegelage

```python
@dataclass(frozen=True)
class Biegelage
```

Eine Lage der Zugbewehrung über der Stütze, wie gerechnet – fürs Bild der Leiste.

- `richtung: Richtung`
- `tiefe: float` – Wie weit ihre Mitte unter der Oberfläche der Zugseite liegt: h − d in ihrer Richtung.
- `durchmesser: float`
- `abstand: float`

### Stufenbefund

```python
@dataclass(frozen=True)
class Stufenbefund
```

Eine Stufe mit ihrem Schnitt und seinem Widerstand – der fehlt ohne
Einwirkung und wo die Stufe keinen eigenen Schnitt hat – und die Leisten
an ihr, wo der Schnitt ohne sie nicht hält ([[opencivil.durchstanzen.stufenleisten|.stufenleisten]]).

- `stufe: Stufe`
- `V_Rd_c: Optional[float] = None`
- `leisten: Optional[Leistenpruefung] = None`

### Stufenurteile

```python
@dataclass(frozen=True)
class Stufenurteile
```

Was die Schnitte an den Stufen ergeben: die Urteile in der Reihe der
Stufen, unter ihnen die der Schnitte ohne eigene Leisten, die Grade ohne
Bewehrung, wo Leisten stehen, und die Befunde.

- `urteile: Tuple[NachweisUrteil, ...]`
- `ohne_eigene: Tuple[NachweisUrteil, ...]`
- `werte: Dict[str, Groesse]`
- `befunde: Tuple[Stufenbefund, ...]`

### Wegbefund

```python
@dataclass(frozen=True)
class Wegbefund
```

Der Schnitt durch verschiedene Dicken und sein Widerstand ([[opencivil.durchstanzen.weg|.weg]]).

- `schnitt: weg.Wegschnitt`
- `V_Rd_c: float`

### Durchstanzbefund

```python
@dataclass(frozen=True)
class Durchstanzbefund
```

Was der Nachweis gefunden hat – für die Zusammenfassung und das Bild.
Längen in m, Kräfte in N. Leisten und Stahlpilz stehen nur da, wo es sie
braucht; jedes mit seinen eigenen Zahlen.

- `d: float`
- `innen: Schnittpruefung` – Der Schnitt um die gestützte Fläche.
- `rotationen: Tuple[Rotation, ...]`
- `psi: float`
- `k_r: float`
- `V_Rd_c: float`
- `umriss: Tuple[Punkt, ...]`
- `aussparungen: Tuple[Tuple[Punkt, ...], ...]`
- `raender: Tuple[Tuple[Punkt, float], ...]` – Je Plattenrand ein Punkt auf ihm und die Richtung, in die die Platte liegt (rad).
- `lagen: Tuple[Biegelage, ...] = ()` – Die beiden Lagen der Zugbewehrung, die äussere zuerst.
- `leisten: Optional[Leistenpruefung] = None` – Die vorgeschlagene Durchstanzbewehrung mit ihren Nachweisen (4.3.6.5.1).
- `pilz: Optional[Pilzbefund] = None` – Der gewählte Stahlpilz; mit `leisten` stehen die Leisten um ihn.
- `stufen: Tuple[Stufenbefund, ...] = ()` – Die Schnitte an den Stufen der Bereiche um die Stütze ([[opencivil.durchstanzen.stufen|.stufen]]).
- `weg: Optional[Wegbefund] = None` – Der Schnitt durch verschiedene Dicken – wo ein Bereich neben der Stütze liegt.
- `platz: Optional[mit_bewehrung.Platz] = None` – Wo die Leisten an der Stütze liegen dürfen – mit `leisten` gesetzt.

#### Durchstanzbefund.ohne_einwirkung

```python
@property
def ohne_einwirkung(self) -> bool
```

Ob die Stütze nichts trägt – dann ist nichts durchzustanzen. Die eine
Stelle für Nachweis und Grundriss: dort stand bis 2026-11-27
«V_d = 0 ≤ V_Rd,c – erfüllt, α = ∞».

### Stuetzenschnitt

```python
@dataclass(frozen=True)
class Stuetzenschnitt
```

Der Schnitt um die gestützte Fläche mit allem, was nicht von der
Stützenkraft abhängt – für Nachweis und Kennzahl derselbe. Ohne
Plattenbereiche sind `d` und `d_platte` derselbe Wert, und ψ rechnet
mit ihm und `hoehen`.

- `masse: Dict[str, float]`
- `d: Wert` – Die statische Höhe an der Stütze – k_r und d_v rechnen mit ihr.
- `d_v: Wert`
- `hoehen: Dict[Richtung, Wert]` – Die statischen Höhen der beiden Lagen in der Platte.
- `innen: Schnittpruefung`
- `k_e: Wert`
- `u: Wert`
- `e_u: Tuple[float, float]` – Die Exzentrizität der Resultierenden zum Schwerpunkt des Schnitts, je Richtung.
- `d_platte: Wert` – d der Platte, ausserhalb aller Bereiche.
- `hoehe: Optional[Stuetzenhoehe] = None`
- `bereiche: Optional[Bereichswerte] = None`
- `stufen: Tuple[Stufe, ...] = ()` – Die Stufen um die Stütze, je mit ihrem Schnitt – ohne Plattenbereiche keine.
- `netz: Optional[weg.Netz] = None` – Wo die Schnitte durch verschiedene Dicken gesucht werden – nur mit Bereichen neben ihr.
- `dicken: Optional[Dicken] = None` – Die Platte und ihre Bereiche – ohne Bereiche, und an Wänden, keine.

#### Stuetzenschnitt.rotation

```python
@property
def rotation(self) -> Tuple[Wert, Dict[Richtung, Wert]]
```

d und die beiden Lagen, mit denen ψ rechnet: die kleinsten um die Stütze.

### Widerstand

```python
@dataclass(frozen=True)
class Widerstand
```

Was an der Stütze von der Stützenkraft abhängt: ψ, k_r und V_Rd,c.

- `rotationen: Tuple[Rotation, ...]`
- `psi: Wert`
- `k_g: Wert`
- `k_r: Wert`
- `tau_cd: Wert`
- `V_Rd_c: Wert`

### Stuetzenrechnung

```python
class Stuetzenrechnung
```

Was der Nachweis ([[opencivil.durchstanzen.nachweis#Durchstanzen|Durchstanzen]]) und die Kennzahl
([[opencivil.durchstanzen.kennzahl#Durchstanzkennzahl|Durchstanzkennzahl]]) an der
Stütze gleich rechnen, je mit seiner Herleitung: den Schnitt um sie
([[opencivil.durchstanzen.nachweis#Stuetzenrechnung._schnitt|_schnitt]]) und ihren Widerstand ohne Durchstanzbewehrung bei einer
Stützenkraft ([[opencivil.durchstanzen.nachweis#Stuetzenrechnung._widerstand|_widerstand]]). Beide sind Berechnungen einer
`stelle`; die Kennzahl rechnet den Widerstand still bei vielen Kräften
und schreibt nur den letzten.

- `stelle: Durchstanzstelle`
- `id: str`

#### Stuetzenrechnung._schnitt

```python
def _schnitt(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, V_d: float) -> Stuetzenschnitt
```

Statische Höhe, Nachweisschnitt, k_e und wirksamer Umfang – und die
Schnitte an den Stufen der Plattenbereiche. `V_d` in N.

#### Stuetzenrechnung._bereiche

```python
def _bereiche(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, masse: Masse, d: Wert, hoehen: Dict[Richtung, Wert]) -> Tuple[Optional[Dicken], Optional[Stuetzenhoehe], Optional[Bereichswerte], Tuple[Plattenbereich, ...]]
```

Die Plattenbereiche um die Stütze und die neben ihr, durch die ein
Schnitt laufen kann – nichts ohne Bereiche und an Wänden (Dateikopf).

#### Stuetzenrechnung._widerstand

```python
def _widerstand(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt, V_d: Wert, ergebnis: Optional[WertDef]=None) -> Widerstand
```

ψ, k_r und V_Rd,c bei der Stützenkraft `V_d`: in Näherungsstufe 2
wachsen die Momente im Stützstreifen mit ihr. `ergebnis` ist die
Definition, die V_Rd,c belegt – sonst ein Zwischenwert.

#### Stuetzenrechnung._stufe_schreiben

```python
def _stufe_schreiben(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt, r: Widerstand, st: Stufe, V_d: Optional[Wert]=None) -> Optional[Stufenwerte]
```

Der Schnitt an einer Stufe ([[opencivil.durchstanzen.stufen#stufe_schreiben|.stufen.stufe_schreiben]]) mit ψ und k_g der Stütze.

#### Stuetzenrechnung._weg_schreiben

```python
def _weg_schreiben(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt, r: Widerstand, ws: weg.Wegschnitt, V_d: Optional[Wert]=None) -> Tuple[Wert, Wert]
```

Der Schnitt durch verschiedene Dicken ([[opencivil.durchstanzen.weg#schreiben|.weg.schreiben]]), ψ und k_g der Stütze.

#### Stuetzenrechnung._statische_hoehe

```python
def _statische_hoehe(self, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Tuple[Wert, Dict[Richtung, Wert]]
```

Die statischen Höhen der beiden Lagen in der Platte und ihr Mittel d (4.3.6.2.1).

#### Stuetzenrechnung._nachweisschnitt

```python
def _nachweisschnitt(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, a: Auswertung, d_v: Wert) -> Wert
```

Der Nachweisschnitt und was von ihm nicht zählt: `u_red`, noch ohne
k_e. Wo die gestützte Fläche eine Formel für u_0 kennt, steht sie da,
sonst die Länge in der Platte; die Abzüge schreibt [[opencivil.durchstanzen.herleitung|.herleitung]],
wie an jedem Schnitt.

#### Stuetzenrechnung._resultierende

```python
def _resultierende(self, e: Eingaben, masse: Masse) -> Punkt
```

Wo die Auflagerkraft angreift: in der Stützenachse, verschoben um die
Exzentrizität e_x, e_y, wo k_e nach (57) sie liest. Von hier misst e_u
an jedem Schnitt – um die Stütze, um die äussersten Anker und um den Pilz.

### Durchstanzen

```python
class Durchstanzen(Stuetzenrechnung, Nachweis)
```

Der Durchstanznachweis an einer Durchstanzstelle – siehe Dateikopf.

- `THEMA = T('Durchstanzen')`
- `ART = 'DS'`
- `LANGNAME = T('Durchstanzen')`

#### Durchstanzen.mit_graden

```python
@property
def mit_graden(self) -> Tuple[WertDef, ...]
```

Die vier Grade mit Durchstanzbewehrung: die drei Nachweise nach
4.3.6.5.1, der erste geteilt in den Beitrag der Bewehrung (66), (68)
und das Verformungsvermögen (67).

#### Durchstanzen._stufen_pruefen

```python
def _stufen_pruefen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt, r: Widerstand) -> Stufenurteile
```

Die Schnitte an den Stufen, je mit eigenem Urteil (4.3.6.2.7). Hält
einer zur Stütze hin nicht, kommen Leisten an seine Stufe
([[opencivil.durchstanzen.stufenleisten|.stufenleisten]]): dann urteilen ihre vier Nachweise, und sein
Grad bleibt ein Wert der Herleitung – wie an der Stütze.

#### Durchstanzen._weg_pruefen

```python
def _weg_pruefen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt, r: Widerstand) -> Tuple[List[NachweisUrteil], Optional[Wegbefund]]
```

Der Schnitt durch verschiedene Dicken, mit eigenem Urteil ([[opencivil.durchstanzen.weg|.weg]]).

#### Durchstanzen._platz

```python
def _platz(self, e: Eingaben, g: Stuetzenschnitt) -> mit_bewehrung.Platz
```

Wo die Leisten an der Stütze liegen dürfen: im innersten Bereich um sie,
so hoch, wie er dick ist, und ausserhalb aller Bereiche, die sie nicht
umschliessen. Ohne Bereiche, und an Wänden, in der ganzen Platte.

#### Durchstanzen._ohne_eigene

```python
def _ohne_eigene(self, p: Protokoll, weitere: List[NachweisUrteil], *, an_der_stuetze: bool) -> None
```

Ein Hinweis, wo ein Schnitt ohne eigene Leisten nicht hält – an einer
Stufe auf der Gegenseite oder durch verschiedene Dicken: dort schlägt
das Werkzeug noch keine Bewehrung vor, und die Leisten an der Stütze,
wo es welche gibt, zählen nicht.

#### Durchstanzen.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```


## Konstanten

- `ROTATION_MINDEST = 0.02` – Unter dieser Plattenrotation fehlt Verformungsvermögen, wenn keine Durchstanzbewehrung nach (67) liegt (SIA 262:2025, 4.3.6.1.2).
- `TOTALEINSTURZ = T('Ohne Durchstanzbewehrung, die Bedingung (67) erfüllt, braucht es e…` – Was es ohne Durchstanzbewehrung nach (67) braucht (SIA 262:2025, 4.3.6.1.3).
- `EINZELLASTEN = T('Nicht geprüft: Einzellasten über 0.2·V_d, die näher als 3·d_v am N…` – Was der Nachweis nicht prueft, weil er die Lasten um die Stuetze nicht kennt (SIA 262:2025, 4.3.6.2.3, vierter Fall).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.durchstanzen.bereiche]]
- [[opencivil.durchstanzen.flaeche]]
- [[opencivil.durchstanzen.herleitung]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.pruefung]]
- [[opencivil.durchstanzen.rotation]]
- [[opencivil.durchstanzen.schnitt]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.durchstanzen.stufenleisten]]
- [[opencivil.durchstanzen.weg]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.durchstanzen.kennwerte]]
- [[opencivil.durchstanzen.kennzahl]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.rotation]]
- [[opencivil.durchstanzen.stufenleisten]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.projekt.aufbau.durchstanzen]]
- [[opencivil.web.durchstanzdaten]]

## Formeln aus diesem Modul

- [[Mittlere statische Höhe der beiden Lagen der Zugbewehrung]] · `Stuetzenrechnung._statische_hoehe`
- [[Nachweisschnitt im Abstand d_v∕2]] · `Stuetzenrechnung._nachweisschnitt`
- [[Nachweisschnitt um das Wandende – 1.5·d_v entlang der Wand]] · `Stuetzenrechnung._nachweisschnitt`
- [[Nachweisschnitt um die Wandecke – je 1.5·d_v entlang der Wände]] · `Stuetzenrechnung._nachweisschnitt`
- [[Statische Höhe der äusseren Lage]] · `Stuetzenrechnung._statische_hoehe`
- [[Statische Höhe der inneren Lage]] · `Stuetzenrechnung._statische_hoehe`
- [[Wirksame Höhe ohne Abzug]] · `Stuetzenrechnung._schnitt`
