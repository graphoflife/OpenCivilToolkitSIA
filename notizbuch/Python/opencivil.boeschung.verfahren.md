---
erzeugt: 014f1fe229b1
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/verfahren.py
> wie sicher ein Gleitkörper ist: nach Fellenius und nach Bishop.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/verfahren.py)

## VERANTWORTUNG

Der Faktor F, durch den sich die Festigkeit des Bodens noch teilen liesse,
bis der Gleitkörper rutscht ([[opencivil.boeschung.verfahren#sicherheit|sicherheit]]) – nach der schwedischen
Methode von Fellenius (Kap. 9.1.3 des Buches) oder nach dem vereinfachten
Verfahren von Bishop (Kap. 9.1.5); dazu die Festigkeit, mit der beide
rechnen ([[opencivil.boeschung.verfahren#festigkeit|festigkeit]]), und die Zahlen des Nachweises
([[opencivil.boeschung.verfahren#Konstanten|VORGABEN]]), in der Maske die Kachel «Nachweis».


## FELLENIUS

F = Σ [c · Δl + ((G + V) · cos α − u · Δl) · tan φ] / E mit Δl = Δx / cos α:
die Kräfte zwischen den Lamellen zählen nicht.


## BISHOP

F = Σ [c · Δx + (G + V − u · Δx) · tan φ] / m_α / E mit
m_α = cos α · (1 + tan φ · tan α / F): die lotrechten Kräfte zwischen den
Lamellen heben sich auf. F steht auf beiden Seiten; die Rechnung beginnt
mit dem F nach Fellenius und setzt das neue ein, bis es sich um weniger als
0.0001 ändert (nach Vorgabe, nicht nachgeschlagen).

In beiden ist E = Σ (G + V) · sin α + Σ H · a / R die Summe der Kräfte, die
den Körper längs der Gleitfläche treiben, mit dem Wasser, das an seinen
Enden drückt ([[opencivil.boeschung.lamellen#Wasserdruck|Wasserdruck]]).


## WO DIE FORMELN AN GRENZEN STOSSEN

nach Vorgabe, nicht nachgeschlagen

- Drückt das Porenwasser stärker, als die Lamelle auf die Gleitfläche
  drückt, zählt dort keine Reibung: die wirksame Normalkraft ist nie
  kleiner als null.
- Wo die Gleitfläche am Fuss ansteigt, kann m_α gegen null gehen, und eine
  einzelne Lamelle trüge rechnerisch beliebig viel – das Buch warnt davor
  (Kap. 9.1.7). Dort zählt m_α mindestens 0.2 ([[opencivil.boeschung.verfahren#Konstanten|M_ALPHA_MIN]]), auf der
  sicheren Seite.


## DIE FESTIGKEIT

Drainiert c = c'_k / γ_c und tan φ = tan φ'_k / γ_φ, undrainiert c = s_u,k / γ_cu
und φ = 0 – mit den Partialfaktoren der Tabelle 1 (SIA 267:2013, 5.3.2.2)
die Bemessungswerte, mit 1.0 die charakteristischen ([[opencivil.boeschung.verfahren#Konstanten|CHARAKTERISTISCH]]).
Undrainiert gelten totale Spannungen: das Porenwasser wirkt dort nicht.


## EINHEITEN

Kräfte in kN je m Böschung, Drücke in kPa.

## Inhalt

### Kreisverfahren

```python
class Kreisverfahren(Wahl)
```

Wie die Sicherheit eines Gleitkreises gerechnet wird – siehe Dateikopf.

- `BISHOP = 'bishop'`
- `FELLENIUS = 'fellenius'`

#### Kreisverfahren.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Kreisverfahren.erklaerung

```python
@property
def erklaerung(self) -> str
```

#### Kreisverfahren.anderes

```python
@property
def anderes(self) -> 'Kreisverfahren'
```

Das andere Verfahren – zum Vergleich.

### Teilfaktoren

```python
@dataclass(frozen=True)
class Teilfaktoren
```

Womit die Festigkeit des Bodens geteilt wird – 1.0: charakteristisch.

- `gamma_phi: float = 1.0`
- `gamma_c: float = 1.0`
- `gamma_cu: float = 1.0`

### festigkeit

```python
def festigkeit(boden: Boden, f: Teilfaktoren) -> Tuple[float, float]
```

c in kPa und tan φ, mit denen eine Lamelle trägt – siehe Dateikopf.

### Anteil

```python
@dataclass(frozen=True)
class Anteil
```

Was eine Lamelle zum Widerstand beiträgt.

- `c: float` – Die Kohäsion an ihrer Sohle, in kPa – undrainiert s_u.
- `tan_phi: float`
- `m_alpha: Optional[float]` – Bei Bishop m_α, wie es zählt – sonst None.
- `R: float` – Ihr Widerstand längs der Gleitfläche, in kN/m.
- `begrenzt: bool = False` – Ob m_α auf [[opencivil.boeschung.verfahren#Konstanten|M_ALPHA_MIN]] gehoben ist.
- `ohne_reibung: bool = False` – Ob das Porenwasser die Normalkraft aufhebt: es zählt keine Reibung.

### Sicherheit

```python
@dataclass(frozen=True)
class Sicherheit
```

Wie sicher ein Gleitkörper ist, nach einem Verfahren und mit einer Festigkeit.

- `verfahren: Kreisverfahren`
- `F: float` – Durch wie viel sich die Festigkeit noch teilen liesse – ∞, wo nichts treibt.
- `E: float` – Was den Körper treibt, Σ (G + V) · sin α + Σ H · a / R, in kN/m.
- `R: float` – Was ihn hält, Σ der Widerstände der Lamellen, in kN/m – bei Bishop mit dem gefundenen F.
- `anteile: Tuple[Anteil, ...]`
- `schritte: Tuple[float, ...] = ()` – Bei Bishop F nach jedem Einsetzen, mit dem F nach Fellenius zuerst.
- `gefunden: bool = True` – Ob Bishop sein F gefunden hat, ehe [[opencivil.boeschung.verfahren#Konstanten|HOECHSTENS]] erreicht war.

#### Sicherheit.treibt

```python
@property
def treibt(self) -> bool
```

### treibend

```python
def treibend(k: Gleitkoerper) -> float
```

Was den Körper längs der Gleitfläche treibt, in kN/m – siehe Dateikopf.

### sicherheit

```python
def sicherheit(k: Gleitkoerper, verfahren: Kreisverfahren, f: Teilfaktoren) -> Sicherheit
```

Wie sicher der Gleitkörper `k` ist, nach `verfahren` mit der Festigkeit nach `f`.

### zahl

```python
def zahl(k: Gleitkoerper, verfahren: Kreisverfahren, f: Teilfaktoren) -> float
```

Nur F des Gleitkörpers `k`, wie [[opencivil.boeschung.verfahren#sicherheit|sicherheit]] es findet – ohne
die Anteile der Lamellen: so rechnet die Suche Tausende von Kreisen.

### _gesucht

```python
def _gesucht(k: Gleitkoerper, werte: List[Tuple[float, float]], verfahren: Kreisverfahren, E: float) -> Tuple[float, float, Tuple[float, ...], bool]
```

F, wie das Verfahren es findet: nach Fellenius auf einmal, nach Bishop
ab dem F nach Fellenius Schritt um Schritt – dazu das F, mit dem zuletzt
eingesetzt wurde, die Folge der Schritte und ob Bishop fertig wurde.

### _anteile

```python
def _anteile(k: Gleitkoerper, werte: List[Tuple[float, float]], verfahren: Kreisverfahren, F: float) -> Tuple[Anteil, ...]
```

Was jede Lamelle beiträgt, nach Bishop mit `F` in m_α.

### _fellenius

```python
def _fellenius(l: Lamelle, c: float, tan_phi: float) -> Tuple[float, bool]
```

Der Widerstand einer Lamelle nach Fellenius und ob das Porenwasser die Reibung aufhebt.

### _bishop

```python
def _bishop(l: Lamelle, c: float, tan_phi: float, F: float) -> Tuple[float, float, bool, bool]
```

Der Widerstand einer Lamelle nach Bishop, m_α, ob es gehoben ist und ob die Reibung fehlt.

### begrenzte

```python
def begrenzte(s: Sicherheit) -> List[int]
```

Die Nummern der Lamellen, ab 1, deren m_α auf [[opencivil.boeschung.verfahren#Konstanten|M_ALPHA_MIN]] gehoben ist.

### ohne_reibung

```python
def ohne_reibung(s: Sicherheit) -> List[int]
```

Die Nummern der Lamellen, ab 1, an denen das Porenwasser die Reibung aufhebt.


## Konstanten

- `TABELLE_1 = 'SIA 267:2013, 5.3.2.2, Tabelle 1'` – Wo die Partialfaktoren des Bodens stehen.
- `REFERENZ_GL_19 = 'SIA 267:2013, 5.2.1, 5.4.4.1, Gl. (19)'` – Der Nachweis des Geländebruchs, im Grenzzustand Typ 3.
- `REFERENZ_GAMMA_R = 'SIA 267:2013, 5.4.4.2, Gl. (20); 5.3.5.4'` – Der Widerstandsbeiwert des Geländebruchs, und wie man ihn wählt.
- `M_ALPHA_MIN = 0.2` – Unter diesem m_α zählt eine Lamelle bei Bishop nicht mehr – siehe Dateikopf.
- `GENAUIGKEIT = 0.0001` – Wie genau Bishop F sucht, und wie oft er höchstens neu einsetzt.
- `HOECHSTENS = 100`
- `NULL = 1e-09` – Unter diesem Betrag in kN/m treibt nichts.
- `VORGABEN = (Gruppe('Nachweis', lambda: (Feld('gamma_phi', '\\gamma_{\\varphi}', …` – Die Zahlen des Nachweises, in der Maske die Kachel «Nachweis», in der Herleitung ein Kasten.
- `CHARAKTERISTISCH = Teilfaktoren()` – Die charakteristische Festigkeit: ungeteilt.

## Braucht

- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.geotechnik.verhalten]]

## Gebraucht von

- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.web.api]]
- [[opencivil.web.boeschungsdaten]]
