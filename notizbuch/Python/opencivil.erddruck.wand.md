---
erzeugt: d56893a94886
art: modul
tags: [modul]
---
> [!abstract] opencivil/erddruck/wand.py
> der Erddruck auf eine Wand, als Zahlen.
> Paket [[opencivil.erddruck]] · [Quelltext](../../opencivil/erddruck/wand.py)

## VERANTWORTUNG

Eine Wand mit dem Boden dahinter ([[opencivil.erddruck.wand#Wand|Wand]], [[opencivil.erddruck.wand#Schicht|Schicht]]) und was
auf sie drückt ([[opencivil.erddruck.wand#rechne|rechne]]): je Schicht die Beiwerte und die Neigung
der Gleitfläche ([[opencivil.erddruck.wand#Schichtwerte|Schichtwerte]]), über die Tiefe der Erddruck
waagrecht und lotrecht und der Wasserdruck, stückweise linear
([[opencivil.erddruck.wand#Strecke|Strecke]]), die Resultierenden je Ursache mit ihrem Angriffspunkt,
charakteristisch und als Bemessungswert ([[opencivil.erddruck.wand#Kraefte|Kraefte]]), und die Ecken
des Gleitkeils für ein Bild ([[opencivil.erddruck.wand#Gleitkeil|Gleitkeil]]). Was nicht stimmt oder
fehlt, sagt [[opencivil.erddruck.wand#pruefen|pruefen]]. Die Regeln stehen in
[[opencivil.geotechnik.erddruck]], die Herleitung in
[[opencivil.erddruck.herleitung]].


## DIE WAND IM SCHNITT

Je Meter Wand. z zählt ab dem Kopf der Wand lotrecht nach unten bis zu
ihrem Fuss in der Tiefe H. Die Schichten liegen vom Kopf an untereinander,
ihre Grenzen waagrecht – nach Vorgabe, nicht nachgeschlagen, wo das
Gelände geneigt ist; das Gelände beginnt am Kopf und steigt unter β. Eine
Auflast q liegt unbegrenzt und gleichmässig auf ihm, je Fläche im
Grundriss, ständig und veränderlich je für sich. Ein Grundwasserspiegel
hinter der Wand in der Tiefe t_w, darunter steht das Wasser hydrostatisch.


## DIE ARTEN

aktiv und passiv nach Coulomb (Kap. 9.3.13), je Schicht mit ihrem φ'_k und
der Last der Schichten darüber (Kap. 9.3.16): an einer Grenze springt der
Erddruck mit dem Beiwert. Der Ruhedruck mit K_0 (SIA 261:2020, Gl. (5)),
ohne Kohäsion; an einer geneigten Wand wirkt er wie an einer lotrechten
unter δ = β zur Normalen der Wand – nach Vorgabe, nicht nachgeschlagen.
Erhöht aktiv: e = e_a + μ · (e_0 − e_a), je Komponente; μ = 0.5 nach
Vorgabe, nicht nachgeschlagen.


## DIE ZUGZONE (SIA 261:2020, 4.3.2.2)

Wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückte, gilt
nach Wahl ([[opencivil.erddruck.wand#Zugzone|Zugzone]]) mindestens 5 kN/m² – so weit der Rechenwert
darunter liegt, also ohne Sprung –, oder der Erddruck ohne Kohäsion bis
zur Tiefe, in der der Rechenwert null wird; dort springt er auf null.
Undrainiert gilt dasselbe mit s_u – nach Vorgabe, nicht nachgeschlagen.


## DIE URSACHEN

«Boden» ist der Erddruck aus dem Boden und der ständigen Auflast;
«Auflast», was die veränderliche dazugibt: der Erddruck mit beiden weniger
dem mit der ständigen allein – eine Zugzone zählt so, wie sie mit beiden
liegt. «Wasser» ist der Wasserdruck der drainierten Schichten; in einer
undrainierten steckt das Wasser in der totalen Spannung.


## DIE BEMESSUNG

Erddruck aus Boden und Auflast mit γ_G,Q, Wasserdruck mit γ_W (SIA
260:2013, Tabelle 1, Typ 2), jede Kraft mit allen Komponenten
(SIA 267:2013, 5.4.1.2). Der Erdwiderstand ist ein Widerstand: R_d = R_k /
γ_M (SIA 267:2013, Gl. (13), (14)) – ohne die veränderliche Auflast, die
günstig wirkt und nicht immer liegt.


## VORZEICHEN

e_h drückt gegen die Wand; e_v ist positiv, wo der Boden die Wand nach
unten zieht. Der Wasserdruck wirkt normal zur Wand: w waagrecht, −w · tan α
lotrecht. Der Gleitkeil hat x waagrecht ab dem Kopf der Wand in den Boden
hinein und z ab dem Kopf nach unten.


## EINHEITEN

Längen in m, Winkel in Grad, Raumlasten in kN/m³, Spannungen in kN/m²,
Kräfte in kN/m – blanke Zahlen, wie in der Maske.

## Inhalt

### Erddruckart

```python
class Erddruckart(Wahl)
```

Wie weit die Wand nachgibt – und damit, welcher Erddruck auf sie wirkt (SIA 261:2020, Tabelle 1).

- `AKTIV = ('aktiv', T('aktiv'), T('Die Wand gibt nach, bis der Boden hinter ihr…`
- `ERHOEHT = ('erhoeht', T('erhöht aktiv'), T('Die Wand gibt nur beschränkt nach: …`
- `RUHE = ('ruhe', T('in Ruhe'), T('Die Wand gibt nicht nach, der Boden bleibt …`
- `PASSIV = ('passiv', T('passiv'), T('Die Wand drückt in den Boden, bis er vor i…`

#### Erddruckart.mit_aktivem

```python
@property
def mit_aktivem(self) -> bool
```

Ob der aktive Erddruck eingeht – aktiv und erhöht aktiv.

#### Erddruckart.mit_ruhedruck

```python
@property
def mit_ruhedruck(self) -> bool
```

Ob der Ruhedruck eingeht – Ruhedruck und erhöht aktiv.

### Wandreibung

```python
class Wandreibung(Wahl)
```

Ob die Wand Reibung aufnimmt (SIA 267:2013, 12.4.2.2).

- `RAU = ('rau', T('rau'), T("δ = 2/3 · φ'_k aktiv, δ = β beim Ruhedruck, δ = …`
- `GLATT = ('glatt', T('glatt'), T('δ = 0: eine glatte Wand, etwa beschichtet, o…`

### Zugzone

```python
class Zugzone(Wahl)
```

Was gilt, wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt (SIA 261:2020, 4.3.2.2).

- `MINDESTDRUCK = ('mindestdruck', T('mindestens 5 kN/m²'), T('Wo der Erddruck mit Kohä…`
- `OHNE_KOHAESION = ('ohne_kohaesion', T("c' = 0 bis zur Tiefe, wo der Rechenwert null wi…`

### Schicht

```python
@dataclass(frozen=True)
class Schicht
```

Eine Schicht hinter der Wand – welche Festigkeit gilt, sagt ihr
[[opencivil.erddruck.wand#Schicht|verhalten]]. Ihre Zahlen sind die ihres Bodens, eines Materials
([[opencivil.erddruck.wand#Schicht|boden]]); was ihm fehlt, nennt ihn.

- `name: str`
- `dicke: float` – In m.
- `gamma: float` – Raumlast über dem Grundwasser, feucht, in kN/m³.
- `gamma_g: float` – Raumlast unter dem Grundwasser, gesättigt, in kN/m³ (Kap. 1.4).
- `verhalten: Verhalten = Verhalten.DRAINIERT`
- `phi_k: float = 0.0` – Reibungswinkel, charakteristisch, in Grad – drainiert.
- `c_k: float = 0.0` – Kohäsion, charakteristisch, in kN/m² – drainiert.
- `s_u: float = 0.0` – Undrainierte Scherfestigkeit, charakteristisch, in kN/m² – undrainiert.
- `boden: str = ''` – Wie ihr Boden heisst – ohne Namen heisst er wie die Schicht.

#### Schicht.undrainiert

```python
@property
def undrainiert(self) -> bool
```

#### Schicht.phi

```python
@property
def phi(self) -> float
```

Der Reibungswinkel, mit dem sie rechnet, in rad: undrainiert null.

#### Schicht.c

```python
@property
def c(self) -> float
```

Die Kohäsion, mit der sie rechnet: c'_k drainiert, s_u,k undrainiert.

### Wand

```python
@dataclass(frozen=True)
class Wand
```

Eine Wand mit dem Boden dahinter, wie sie gerechnet wird – die Felder siehe Dateikopf.

- `hoehe: float` – H, vom Kopf bis zum Fuss, lotrecht, in m.
- `schichten: Tuple[Schicht, ...]` – Von oben nach unten; die unterste reicht mindestens bis zum Fuss der Wand.
- `art: Erddruckart = Erddruckart.AKTIV`
- `alpha: float = 0.0` – Neigung der Wand gegen die Lotrechte, in Grad, positiv, wo ihr Kopf über den Boden hängt.
- `beta: float = 0.0` – Neigung des Geländes, in Grad, positiv, wo es von der Wand weg steigt.
- `wandreibung: Wandreibung = Wandreibung.RAU`
- `zugzone: Zugzone = Zugzone.MINDESTDRUCK`
- `mu: float = MU` – Erhöht aktiv: der Anteil des Wegs vom aktiven Erddruck zum Ruhedruck.
- `q_staendig: float = 0.0` – Ständige Auflast auf dem Gelände, in kN/m².
- `q_veraenderlich: float = 0.0` – Veränderliche Auflast auf dem Gelände, in kN/m².
- `grundwasser: Optional[float] = None` – t_w, die Tiefe des Grundwasserspiegels ab dem Kopf der Wand, in m – None ohne Grundwasser.
- `gamma_w: float = GAMMA_W`
- `gamma_erddruck: float = GAMMA_ERDDRUCK` – γ_G,Q: der Lastbeiwert des Erddrucks aus Boden und Auflast.
- `gamma_wasser: float = GAMMA_WASSER` – γ_W: der Lastbeiwert des Wasserdrucks.
- `gamma_m: float = regeln.GAMMA_M` – γ_M: der Widerstandsbeiwert des Erdwiderstands.
- `im_boden: bool = False` – Ob die «Wand» eine gedachte Ebene im Boden ist, wie hinter der Fussplatte einer Stützmauer ([[opencivil.stuetzmauer]]): dort reibt Boden auf Boden, und der aktive Erddruck wirkt parallel zum Gelände, δ = β – bei lotrechter Ebene ist das der Erddruck nach Rankine.

#### Wand.grenzen

```python
@property
def grenzen(self) -> List[Tuple[float, float]]
```

Ober- und Unterkante jeder Schicht, ab dem Kopf der Wand.

### pruefen

```python
def pruefen(wand: Wand) -> List[Meldung]
```

Was an der Wand nicht stimmt – rot, die Rechnung hält an – oder fehlt
– grau, sie hält auch an –, dazu Hinweise. Die Grenzen nach Coulomb
erst, wenn alle Zahlen in ihrem Bereich liegen.

### _schicht_pruefen

```python
def _schicht_pruefen(schicht: Schicht) -> List[Meldung]
```

Was an den Zahlen einer Schicht nicht stimmt. Trägt ihr Boden mit ihrem
Verhalten nicht ([[opencivil.geotechnik.verhalten#fehlende_festigkeit|fehlende_festigkeit]]),
ist das rot, wie bei Grundbruch und Pfahl: zu ändern ist, was dasteht,
der Boden oder das Verhalten – bis 2026-12-18 stand es grau, als die
Schicht ihre Zahlen noch selbst trug.

### _wasser_pruefen

```python
def _wasser_pruefen(wand: Wand) -> List[Meldung]
```

Eine Schicht im Grundwasser, die gesättigt nicht schwerer ist als das Wasser: sie trüge nichts.

### _grenzen_pruefen

```python
def _grenzen_pruefen(wand: Wand, schicht: Schicht) -> List[Meldung]
```

Ob die Beiwerte der Schicht gelten, je nach Art (Coulomb, Ruhedruck) – rot, wo nicht.

### _hinweise

```python
def _hinweise(wand: Wand) -> List[Meldung]
```

Was die Rechnung nicht hält, aber zu bedenken ist: steiles Gelände hinter einer Wand mit aktivem Erddruck.

### delta_aktiv

```python
def delta_aktiv(wand: Wand, schicht: Schicht) -> float
```

Der Wandreibungswinkel des aktiven Erddrucks in rad – an einer glatten
Wand null, in einer Ebene im Boden β.

### delta_ruhe

```python
def delta_ruhe(wand: Wand) -> float
```

Der Wandreibungswinkel des Ruhedrucks in rad – an einer glatten Wand null.

### delta_passiv

```python
def delta_passiv(wand: Wand, schicht: Schicht) -> float
```

Der Wandreibungswinkel des Erdwiderstands in rad – an einer glatten Wand null.

### Schichtwerte

```python
@dataclass(frozen=True)
class Schichtwerte
```

Was eine Schicht zum Erddruck beiträgt, so weit sie an der Wand liegt.

- `schicht: Schicht`
- `oben: float`
- `unten: float` – Ober- und Unterkante an der Wand, in m ab ihrem Kopf – unten höchstens der Fuss.
- `aktiv: Optional[regeln.Beiwert] = None` – K_a mit Richtung – aktiv und erhöht aktiv.
- `ruhe: Optional[regeln.Beiwert] = None` – K_0 mit Richtung – Ruhedruck und erhöht aktiv.
- `passiv: Optional[regeln.Beiwert] = None` – K_p mit Richtung – passiv.
- `auflastfaktor: float = 1.0` – 1 / (1 − tan α · tan β): was eine Auflast am Keil nach Coulomb mehr drückt.
- `gleitwinkel: Optional[float] = None` – ϑ in Grad – None beim Ruhedruck und wo der Keil keine Ecke hat.

#### Schichtwerte.keil

```python
@property
def keil(self) -> Optional[regeln.Beiwert]
```

Der Beiwert, dessen Keil gezeichnet wird: der aktive, sonst der passive.

### schichtwerte

```python
def schichtwerte(wand: Wand) -> Tuple[Schichtwerte, ...]
```

Je Schicht an der Wand ihre Beiwerte und ihr Gleitwinkel – erst [[opencivil.erddruck.wand#pruefen|pruefen]] fragen.

### profil

```python
def profil(wand: Wand) -> Profil
```

Der Boden hinter der Wand als Profil des Baugrunds, wie Pfahl und
Böschung es rechnen ([[opencivil.geotechnik.profil#Profil|Profil]]): z ab
dem Kopf der Wand, über dem Grundwasserspiegel γ, darunter γ_g, das
Wasser hydrostatisch ab t_w. Ohne Grundwasser liegt sein Spiegel
unendlich tief. Bis 2026-12-18 rechnete das hier eine eigene Funktion.

### spannungen

```python
def spannungen(wand: Wand, z: float) -> Tuple[float, float, float]
```

σ_v, u und σ'_v = σ_v − u in der Tiefe z ab dem Kopf der Wand, in kN/m²,
ohne Auflast ([[opencivil.erddruck.wand#profil|profil]]).

### Strecke

```python
@dataclass(frozen=True)
class Strecke
```

Ein Stück der Wand, auf dem sich alles linear ändert: je Wert an Ober- und Unterkante.

- `schicht: int` – Welche Schicht der Wand, als Stelle in [[opencivil.erddruck.wand#Wand|Wand.schichten]].
- `oben: float`
- `unten: float`
- `sigma_v: Paar` – Die totale lotrechte Spannung ohne Auflast, in kN/m².
- `u: Paar` – Der Porenwasserdruck, in kN/m².
- `e_h: Paar` – Erddruck waagrecht aus Boden und ständiger Auflast, in kN/m².
- `e_v: Paar` – Erddruck lotrecht aus Boden und ständiger Auflast, in kN/m², positiv nach unten.
- `e_h_q: Paar` – Was die veränderliche Auflast waagrecht dazugibt, in kN/m².
- `e_v_q: Paar` – Was die veränderliche Auflast lotrecht dazugibt, in kN/m².
- `w: Paar` – Wasserdruck waagrecht, in kN/m² – null in einer undrainierten Schicht.

#### Strecke.laenge

```python
@property
def laenge(self) -> float
```

### _gerade

```python
def _gerade(z1: float, z2: float, a: float, b: float) -> Callable[[float], float]
```

Die Gerade durch (z1, a) und (z2, b).

### _stuecke

```python
def _stuecke(wand: Wand, werte: Sequence[Schichtwerte]) -> Iterator[Tuple[int, float, float]]
```

Je Stück, auf dem sich die Spannungen linear ändern: Schicht, Ober- und Unterkante.

### _Erddruck

```python
class _Erddruck
```

Der Erddruck einer Schicht in der Tiefe z, mit der Auflast q auf dem
Gelände: aktiv (nach der Zugzone), in Ruhe und passiv, waagrecht.

#### _Erddruck.aktiv_rechnerisch

```python
def aktiv_rechnerisch(self, z: float, q: float) -> float
```

#### _Erddruck.aktiv

```python
def aktiv(self, z: float, q: float, zweig: str) -> float
```

Der aktive Erddruck auf dem Zweig, den die Zugzone an dieser Stelle wählt ([[opencivil.erddruck.wand#_Erddruck.zweig|zweig]]).

#### _Erddruck.schwelle

```python
def schwelle(self) -> Optional[float]
```

Wo die Zugzone den Zweig wechselt – None ohne Kohäsion oder ohne aktiven Erddruck.

#### _Erddruck.zweig

```python
def zweig(self, z: float, q: float) -> str
```

Welcher Zweig in der Tiefe z gilt: der Rechenwert oder, darunter, was die Zugzone setzt.

#### _Erddruck.ruhe

```python
def ruhe(self, z: float, q: float) -> float
```

#### _Erddruck.passiv

```python
def passiv(self, z: float, q: float) -> float
```

#### _Erddruck.komponenten

```python
def komponenten(self, z: float, q: float, zweig: str) -> Tuple[float, float]
```

e_h und e_v in der Tiefe z, für die Art der Wand.

### verlauf

```python
def verlauf(wand: Wand, werte: Sequence[Schichtwerte]) -> Tuple[Strecke, ...]
```

Erddruck und Wasserdruck über die Tiefe, stückweise linear: geteilt an
den Schichtgrenzen, am Grundwasserspiegel und wo die Zugzone beginnt
oder endet – mit und ohne veränderliche Auflast je für sich.

### Resultierende

```python
@dataclass(frozen=True)
class Resultierende
```

Eine Kraft auf die Wand, je Meter: waagrecht und lotrecht, mit der Tiefe ihrer Angriffspunkte.

- `h: float` – Waagrecht, in kN/m, positiv gegen die Wand.
- `v: float` – Lotrecht, in kN/m, positiv nach unten.
- `z_h: Optional[float]` – Wo die waagrechte Kraft angreift, in m ab dem Kopf der Wand – None ohne Kraft.
- `z_v: Optional[float]` – Wo die lotrechte Kraft angreift, in m ab dem Kopf der Wand – None ohne Kraft.

#### Resultierende.mal

```python
def mal(self, faktor: float) -> 'Resultierende'
```

Mit einem Beiwert, alle Komponenten gleich (SIA 267:2013, 5.4.1.2).

### _integral

```python
def _integral(strecken: Sequence[Strecke], werte: Callable[[Strecke], Paar]) -> Tuple[float, float]
```

∫ e dz und ∫ e · z dz, genau für jede lineare Strecke.

### resultierende

```python
def resultierende(strecken: Sequence[Strecke], waagrecht: Callable[[Strecke], Paar], lotrecht: Callable[[Strecke], Paar]) -> Resultierende
```

Die Resultierende zweier Verläufe, mit der Tiefe ihrer Angriffspunkte: z = ∫ e · z dz / ∫ e dz.

### summe

```python
def summe(kraefte: Sequence[Resultierende]) -> Resultierende
```

Mehrere Kräfte zusammen, mit dem gemeinsamen Angriffspunkt.

### Kraefte

```python
@dataclass(frozen=True)
class Kraefte
```

Die Resultierenden je Ursache – charakteristisch oder bemessen.

- `boden: Resultierende` – Erddruck aus dem Boden und der ständigen Auflast – passiv: der Erdwiderstand.
- `auflast: Optional[Resultierende]` – Was die veränderliche Auflast dazugibt – None, wo sie nicht zählt: im bemessenen Erdwiderstand.
- `wasser: Resultierende` – Der Wasserdruck.

#### Kraefte.erddruck

```python
@property
def erddruck(self) -> Resultierende
```

Boden und Auflast zusammen.

#### Kraefte.gesamt

```python
@property
def gesamt(self) -> Resultierende
```

Alles zusammen: Erddruck und Wasser.

### je_ursache

```python
def je_ursache(strecken: Sequence[Strecke], alpha: float) -> Kraefte
```

Die Resultierenden je Ursache, mit charakteristischen Werten; `alpha` in Grad.

### bemessen

```python
def bemessen(k: Kraefte, wand: Wand) -> Kraefte
```

Die Bemessungswerte: Erddruck mit γ_G,Q, Wasser mit γ_W; der
Erdwiderstand durch γ_M, ohne veränderliche Auflast. Siehe Dateikopf.

### Gleitkeil

```python
@dataclass(frozen=True)
class Gleitkeil
```

Der Keil hinter der Wand, für ein Bild: Kopf und Fuss der Wand, je Schicht eine Ecke, zuletzt das Gelände.

- `ecken: Tuple[Punkt, ...]`
- `gestrichelt: bool` – Ob er nur zeigt, wo der aktive Erddruck gleiten liesse – erhöht aktiv.

### gleitkeil

```python
def gleitkeil(wand: Wand, werte: Sequence[Schichtwerte]) -> Optional[Gleitkeil]
```

Der Keil mit ebener Gleitfläche je Schicht, vom Fuss der Wand nach oben:
in jeder Schicht unter ihrem Gleitwinkel, bis zu ihrer Oberkante oder
vorher zum Gelände – die oberste bis zum Gelände. None beim Ruhedruck
und wo eine Schicht keinen Gleitwinkel hat.

### Befund

```python
@dataclass(frozen=True)
class Befund
```

Was die Rechnung fand – ohne Resultierende, wo eine Meldung sie anhält.

- `wand: Wand`
- `meldungen: Tuple[Meldung, ...]`
- `schichten: Tuple[Schichtwerte, ...] = ()`
- `strecken: Tuple[Strecke, ...] = ()`
- `charakteristisch: Optional[Kraefte] = None`
- `bemessung: Optional[Kraefte] = None`
- `gleitkeil: Optional[Gleitkeil] = None`

#### Befund.gerechnet

```python
@property
def gerechnet(self) -> bool
```

### rechne

```python
def rechne(wand: Wand) -> Befund
```

Die Wand gerechnet – siehe Dateikopf. Was sie anhält, steht in den Meldungen des Befunds.


## Konstanten

- `GAMMA_W = 10.0` – Die Raumlast des Wassers in kN/m³ – mit g = 10 m/s², wie das Eigengewicht im Projekt.
- `GAMMA_ERDDRUCK = 1.35` – Der Lastbeiwert des ungünstig wirkenden Erddrucks, auch aus veränderlicher Auflast, γ_G,Q,sup für den Grenzzustand Typ 2 (SIA 260:2013, Tabelle 1).
- `GAMMA_WASSER = 1.2` – Der Lastbeiwert des ungünstig wirkenden Wasserdrucks, Typ 2 (SIA 260:2013, Tabelle 1).
- `MU = 0.5` – Wo der erhöhte aktive Erddruck zwischen aktivem Erddruck und Ruhedruck liegt – nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Zahl.
- `SIA_LASTBEIWERTE = normstelle('SIA 260:2013, Tabelle 1')`
- `SIA_KOMPONENTEN = normstelle('SIA 267:2013, 5.4.1.2')`
- `SIA_ARTEN = normstelle('SIA 261:2020, 4.3.1, Tabelle 1')`
- `KEINE_SCHICHT = T('Noch keine Schicht – die Schichten hinter der Wand von oben nach u…` – Was gilt, solange es keine Schicht gibt.
- `_TOLERANZ = 1e-09` – Wie nah zwei Tiefen beieinander liegen dürfen, um als dieselbe zu gelten, in m.
- `Paar = Tuple[float, float]` – Ein Wert an Ober- und Unterkante einer Strecke.
- `NULL = Resultierende(0.0, 0.0, None, None)` – Keine Kraft.
- `Punkt = Tuple[float, float]` – Ein Punkt des Schnitts: x waagrecht ab dem Kopf der Wand in den Boden, z ab dem Kopf nach unten, in m.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.geotechnik.erddruck]]
- [[opencivil.geotechnik.profil]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.erddruck.herleitung]]
- [[opencivil.erddruck.hilfe]]
- [[opencivil.erddruck.werk]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.stuetzmauerdaten]]
