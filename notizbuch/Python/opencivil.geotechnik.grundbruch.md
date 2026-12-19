---
erzeugt: 1b2fd84a43c1
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/grundbruch.py
> der Grundbruch eines Flachfundaments.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/grundbruch.py)

## VERANTWORTUNG

Der Nachweis [[opencivil.geotechnik.grundbruch#Grundbruch|Grundbruch]]: je Einwirkungskombination der
Grundbruchwiderstand nach der erweiterten Tragfähigkeitsformel (Kap.
9.2.10):

```
sigma_f = c N_c s_c d_c i_c g_c b_c
        + (gamma t + q) N_q s_q d_q i_q g_q b_q
        + 1/2 gamma b N_gamma s_gamma d_gamma i_gamma g_gamma b_gamma
N_Rd    = sigma_f · b · L / gamma_R
```

und undrainiert, mit s_u (Kap. 9.2.17):

```
sigma_f = 5.1 s_u (1 + s_c + d_c - i_c - b_c - g_c) + (gamma t + q)
```

gamma_R ist der Widerstandsbeiwert nach SIA 267:2013, 8.5.2.1, (29), in
der Regel 1.0 bis 1.2 – ein Feld, Vorgabe 1.2 (Benutzer, 2026-12-03).


## DER STREIFEN ([[opencivil.geotechnik.fundamentform#Fundamentform|Fundamentform]])

L geht gegen unendlich, b/L gegen null – die Formfaktoren sind 1, wie in
der letzten Spalte der Tabelle 9.2.13, undrainiert ist s_c null. Gerechnet
wird je Meter: N_Rd = sigma_f · b / gamma_R (Kap. 9.2.11), in den
Lastneigungsfaktoren b · c · cot phi statt b · L · c · cot phi, N und T in
kN/m. Wo die Formeln die Fläche brauchen, nehmen sie sie aus der
[[opencivil.geotechnik.fundament#Sohle|Sohle]].


## AUSMITTE (Kap. 9.2.11; [[opencivil.geotechnik.fundament#Fundamentnachweis.wirksame_sohle|wirksame_sohle]])

Steht die Last einer Kombination ausmittig, rechnet sie auf der wirksamen
Fläche b' · L': die Formfaktoren aus b'/L', das Gleitkörpergewicht mit b',
die Lastneigung und der Widerstand mit b' · L'. Im Tiefenfaktor und für den
Gleitkörper gilt weiter das ganze b: das Buch sagt nicht, welches – mit b
ist der Tiefenfaktor kleiner und der Gleitkörper grösser, beides auf der
sicheren Seite (nach Vorgabe, nicht nachgeschlagen). Die Formfaktoren der
ganzen Sohle stehen nur da, wo eine Kombination mittig steht.


## ÖRTLICHES ABSCHEREN (Kap. 9.2.7)

Die Formel rechnet mit phi_eff und c_eff aus 2/3 von phi'_k und c'_k
([[opencivil.geotechnik.fundament|fundament]]). Den Gleitkörper misst weiter der
ganze Reibungswinkel: er ist so grösser, und das Grundwasser reicht eher in
ihn hinein – auf der sicheren Seite, nach Vorgabe, nicht nachgeschlagen.

Dazu der Umriss des Gleitkörpers für das Bild ([[opencivil.geotechnik.grundbruch#gleitkoerper|gleitkoerper]]) und
die Tabelle der Faktoren für die Zusammenfassung ([[opencivil.geotechnik.grundbruch#faktortabelle|faktortabelle]]).
Das Fundament und seine Bemessungswerte stehen in
[[opencivil.geotechnik.fundament|fundament]], N_q und N_c in
[[opencivil.geotechnik.tragfaehigkeit|tragfaehigkeit]].


## QUELLE

Die Formeln stammen aus Lang, Huder, Amann, Puzrin: Bodenmechanik und
Grundbau, 8. Aufl. 2007, Kap. 9.2 «Tragfähigkeit»; der Abschnitt steht an
jeder Formel, «Kap.» meint dieses Buch. Wo der Text und seine Tabellen
auseinandergehen, steht es beim Faktor: b_gamma rechnet nach Tabelle
9.2.18 mit tan phi, im Text steht tan alpha.


## WINKEL (Bild 9.2.15)

delta_R ist die Neigung der Last gegen die Sohlnormale; was alpha und beta
sind, sagt [[opencivil.geotechnik.fundament|fundament]]. Alle drei Winkel gehen in
Grad in die Faktoren ein, wie das Kapitel sie schreibt («0.007 arctan t/b»).
Die Herleitung setzt sie darum als blanke Zahl ein, «(ϑ_t in °)» dahinter –
bis 2026-12-10 stand «0.007 · 26.6°», und 26.6° ist als Zahl 0.46.


## GRUNDWASSER (Bild 9.2.10)

t_1 ist die Tiefe des höchsten Grundwasserspiegels unter Terrain. Liegt er
über der Sohle oder auf ihr (Lage 1, 2), zählt unter ihm gamma'; liegt er um
mindestens die Tiefe H des Gleitkörpers tiefer (Lage 3), zählt gamma.
Dazwischen verlangt das Kapitel eine Stabilitätsberechnung; gerechnet wird
dann mit gamma' wie in Lage 2, auf der sicheren Seite – eine Annahme, nicht
aus dem Kapitel (notizbuch/Notizen/TODO.md). Undrainiert zählen totale
Spannungen, das Wasser spielt dort keine Rolle.


## EINHEITEN

Alles in SI-Basis; die Winkel als Groessen in Grad.

## Inhalt

### grad

```python
def grad(winkel: Groesse) -> float
```

Ein Winkel in Grad – so gehen alpha, beta und arctan(t/b) in die Faktoren ein.

### Spalte

```python
@dataclass
class Spalte
```

Eine Spalte der Tragfähigkeitsformel – Kohäsion, seitliche Auflast oder
Gewicht des Gleitkörpers: der Tragfähigkeitsfaktor N und die Faktoren s,
d, g und b', die nicht an der Last hängen; die Lastneigung i bringt der
Fall. Aus ihr kommen die Zahl ([[opencivil.geotechnik.grundbruch#Spalte.produkt|produkt]]) und die Formel der
Herleitung ([[opencivil.geotechnik.grundbruch#Spalte.vorlage|vorlage]]): ein Faktor, mit dem gerechnet wird, steht
darum auch da, und keiner steht da, mit dem nicht gerechnet wird. Bis
2026-11-19 stand die Formel in vier Formen – d_γ = 1 als «1», als 1.0
und in der Rechnung gar nicht.

- `kurz: str` – «c», «q» oder «g» – davor heissen die Platzhalter der Formel: `c_N`.
- `N: Wert`
- `s: Optional[Wert]` – Der Formfaktor der ganzen Sohle – `None`, wo jede Kombination ausmittig steht und ihren eigenen aus b'/L' hat (Dateikopf, «Ausmitte»).
- `d: Wert`
- `g: Wert`
- `b: Wert`

#### Spalte._reihe

```python
def _reihe(self, i: Wert) -> Dict[str, Wert]
```

Die Faktoren in der Folge der Formel, N s d i g b, unter ihren Platzhaltern.

#### Spalte.produkt

```python
def produkt(self, i: Wert) -> float
```

N · s · d · i · g · b' – was die Spalte in einem Fall beiträgt, ohne Vorfaktor.

#### Spalte.vorlage

```python
def vorlage(self, i: Wert) -> Tuple[str, Dict[str, Wert]]
```

Dasselbe Produkt als Vorlage der Herleitung, mit ihren Platzhaltern.

### Fallergebnis

```python
@dataclass
class Fallergebnis(Fallausgang)
```

Was der Grundbruch bei einer Kombination ergibt.

- `kombination: Kombination`
- `delta_R: float` – Die Neigung der Last gegen die Sohlnormale, in rad.
- `i: Dict[str, Optional[float]] = field(default_factory=dict)` – Die Lastneigungsfaktoren je Spalte – `None`, wo es keinen gibt.
- `sigma_f: float = 0.0`
- `N_Rd: float = 0.0`
- `sohle: Optional[Sohle] = None` – Die Fläche, auf der die Last stand – ausmittig b' · L'.
- `s: Optional[Dict[str, float]] = None` – Die eigenen Formfaktoren je Spalte, aus b'/L' – `None`, wo die der Sohle gelten.

### Grundbruchbefund

```python
@dataclass
class Grundbruchbefund
```

Was ausser den Erfüllungsgraden bleibt – für die Zusammenfassung und das Bild.

- `undrainiert: bool`
- `spalten: Dict[str, Spalte]` – Je Spalte der Formel (`c`, `q`, `g`) ihre Faktoren; undrainiert nur `c`.
- `L_gl: Optional[float] = None` – Wie weit der Gleitkörper neben das Fundament reicht, in m – drainiert.
- `H_gl: Optional[float] = None` – Wie tief er unter die Sohle reicht, in m – drainiert.
- `phi_gl: Optional[float] = None` – Der Reibungswinkel, mit dem L_gl und H_gl gemessen sind, in rad – drainiert.
- `grundwasser: str = ''`
- `ergebnisse: List[Fallergebnis] = field(default_factory=list)`

### Grundbruch

```python
class Grundbruch(Fundamentnachweis)
```

Der Grundbruchwiderstand N_Rd je Kombination, gegen N_Ed gehalten. Die
Faktoren, die nicht an der Last hängen, werden einmal gerechnet; die
Lastneigung je Kombination.

- `THEMA = T('Grundbruch')`
- `ART = 'GB'`
- `FELD = 'grundbruch'`
- `BODEN = {Verhalten.DRAINIERT: ('phi_k', 'gamma_phi', 'phi_eff', 'c_eff', 'gam…`
- `MASSE = ('q_Ed', 'b', 'L', 't1', 't', 'alpha', 'beta', 'gamma_R')`

#### Grundbruch._masse_im_ansatz

```python
@property
def _masse_im_ansatz(self) -> Tuple[str, str]
```

Breite und Länge im Ansatz: steht eine Kombination ausmittig, die
wirksamen b' und L' – ohne Moment sind sie b und L.

#### Grundbruch._widerstand_ansatz

```python
@property
def _widerstand_ansatz(self) -> str
```

N_Rd im Ansatz: am Streifen je Meter, ohne L.

#### Grundbruch.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Grundbruch._naechste_schicht

```python
def _naechste_schicht(self, p: Protokoll, H_gl: float) -> None
```

Reicht der Gleitkörper bis in einen anderen Boden unter der Sohle
([[opencivil.geotechnik.fundament#Fundament|naechste_schicht]]),
sagt es ein Hinweis: gerechnet ist allein mit dem Boden unter der
Sohle (nach Vorgabe, nicht nachgeschlagen).

#### Grundbruch._winkel_des_gleitkoerpers

```python
def _winkel_des_gleitkoerpers(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte) -> Wert
```

Der Reibungswinkel, mit dem der Gleitkörper gemessen wird: φ_eff –
beim örtlichen Abscheren der Bemessungswert des ganzen φ'_k
(Dateikopf).

#### Grundbruch._ausmittig

```python
@property
def _ausmittig(self) -> bool
```

Ob eine Kombination ausmittig steht.

#### Grundbruch._mittig

```python
@property
def _mittig(self) -> bool
```

Ob die Formfaktoren der ganzen Sohle gebraucht werden: am Streifen
immer – dort sind sie 1, auch ausmittig –, am Rechteck, wo eine
Kombination mittig steht.

#### Grundbruch._formfaktoren

```python
def _formfaktoren(self, p: Protokoll, werte: Zwischenwerte, N_q: Wert, N_c: Wert, phi: Wert, b: Wert, L: Optional[Wert]) -> Tuple[Wert, Wert, Wert]
```

s_c, s_q und s_γ: am Rechteck aus b/L – ausmittig aus b'/L' –, am
Streifen 1 (Tabelle 9.2.13, b/L = 0).

#### Grundbruch._grundwasser

```python
def _grundwasser(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte, H_gl: Wert) -> Tuple[Wert, Wert, str]
```

Überlagerung auf Höhe der Sohle und Raumlast im Gleitkörper, je nach Wasser.

#### Grundbruch._einbindewinkel

```python
@staticmethod
def _einbindewinkel(p: Protokoll, werte: Zwischenwerte, t: Wert, b: Wert) -> Wert
```

arctan(t/b) in Grad – so steht er in den Tiefenfaktoren.

#### Grundbruch._formfaktor_undrainiert

```python
def _formfaktor_undrainiert(self, p: Protokoll, werte: Zwischenwerte, b: Wert, L: Optional[Wert]) -> Wert
```

s_c undrainiert: 0.2 · b/L – ausmittig b'/L' –, am Streifen null.

### _ohne_flaeche

```python
def _ohne_flaeche(p: Protokoll, erg: Fallergebnis) -> Fallergebnis
```

Die Resultierende liegt ausserhalb der Sohle: keine Fläche, kein Widerstand – rot.

### gleitkoerper

```python
def gleitkoerper(b: float, phi: float, schritte: int=24) -> List[Tuple[float, float]]
```

Der Umriss des Gleitkörpers nach Prandtl, für Sohle und Gelände waagrecht
– so, wie die Formeln für L_Gl und H_Gl ihn messen. In m, gemessen von
der Sohlkante auf der Seite, zu der T zeigt: x von dort weg vom
Fundament, z nach unten; das Fundament liegt bei -b \< x \< 0.

Der Zug läuft von der anderen Sohlkante über die Spitze des Keils unter
dem Fundament (Neigung 45° + φ/2), die logarithmische Spirale um die
Kante (r = r_0 · e^{ψ tan φ}, um 90° gedreht) und den Keil daneben
(45° - φ/2) bis ins Gelände bei x = L_Gl. Seine tiefste Stelle liegt
bei H_Gl. `phi` in rad, grösser als null.

### _hoch5

```python
def _hoch5(klammer: float) -> float
```

Eine Klammer hoch fünf – unter null gilt null (siehe Herleitung).

### faktortabelle

```python
def faktortabelle(befund: Grundbruchbefund) -> TabellenBlock
```

Die Faktoren der Tragfähigkeitsformel in drei Spalten – Kohäsion,
seitliche Auflast, Gewicht des Gleitkörpers –, wie der Benutzer sie
tabelliert. Die Lastneigung je Kombination eine Zeile, die Form ebenso,
wo eine Kombination ausmittig steht; undrainiert nur die Spalte der
Kohäsion. Die Sohlneigungsfaktoren heissen b_c, b_q und b_γ, wie in der
Herleitung; bis 2026-12-19 hiessen sie hier b'_c, b'_q und b'_γ, wie in
der Tabelle des Benutzers – aber b' ist die wirksame Breite.


## Konstanten

- `N_C_UNDRAINIERT = 5.1` – Der Beiwert der undrainierten Tragfähigkeitsformel, Kap. 9.2.17 – 5.1, wie das Kapitel ihn schreibt (pi + 2 = 5.14 gerundet).
- `KAP_GRUNDWASSER = 'Kap. 9.2.8'` – Die Abschnitte des Buches, an den Formeln als Referenz.
- `KAP_FORMEL = 'Kap. 9.2.10'`
- `KAP_FORM = 'Kap. 9.2.12'`
- `KAP_FORM_STREIFEN = 'Kap. 9.2.12, Tabelle 9.2.13'`
- `KAP_WIDERSTAND = 'Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5'`
- `KAP_TIEFE = 'Kap. 9.2.13'`
- `KAP_LAST = 'Kap. 9.2.14'`
- `KAP_GELAENDE = 'Kap. 9.2.15'`
- `KAP_SOHLE = 'Kap. 9.2.16'`
- `KAP_UNDRAINIERT = 'Kap. 9.2.17'`
- `HINWEIS_ABSCHEREN = T('Allgemeines Abscheren. Unter Einzel- und Streifenfundamenten, schl…` – Was das Buch für Einzel- und Streifenfundamente rät, wo allgemeines Abscheren gewählt ist – in eigenen Worten (Kap. 9.2.7); in der Herleitung und in der Maske.
- `SPALTEN = (('c', T('Kohäsion')), ('q', T('Seitliche Auflast')), ('g', T('Gewich…` – Die Spalten der Tragfähigkeitsformel, wie die Zusammenfassung sie zeigt.
- `IN_GRAD = {'theta': GRAD, 'alpha': GRAD}` – Die Winkel, die als Zahl in Grad in einen Faktor eingehen (Dateikopf, «Winkel»).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.tragfaehigkeit]]
- [[opencivil.geotechnik.verhalten]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.katalogdaten]]

## Formeln aus diesem Modul

- [[Abstand des Grundwassers unter der Sohle]] · `Grundbruch._grundwasser`
- [[Bruchspannung in der Sohle]] · `Grundbruch._drainierter_fall`
- [[Bruchspannung in der Sohle]] · `Grundbruch._undrainierter_fall`
- [[Erweiterte Tragfähigkeitsformel]] · `Grundbruch._drainiert`
- [[Formfaktor s_c]] · `Grundbruch._formfaktor_undrainiert`
- [[Formfaktor s_c]] · `Grundbruch._formfaktoren`
- [[Formfaktor s_q]] · `Grundbruch._formfaktoren`
- [[Formfaktor s_γ]] · `Grundbruch._formfaktoren`
- [[Geländeneigungsfaktor g_c]] · `Grundbruch._drainiert`
- [[Geländeneigungsfaktor g_c]] · `Grundbruch._undrainiert`
- [[Geländeneigungsfaktor g_q]] · `Grundbruch._drainiert`
- [[Lastneigungsfaktor i_c]] · `Grundbruch._drainierter_fall`
- [[Lastneigungsfaktor i_c]] · `Grundbruch._undrainierter_fall`
- [[Lastneigungsfaktor i_q]] · `Grundbruch._drainierter_fall`
- [[Lastneigungsfaktor i_γ]] · `Grundbruch._drainierter_fall`
- [[Neigung der Last]] · `Grundbruch._drainierter_fall`
- [[Raumlast im Gleitkörper]] · `Grundbruch._grundwasser`
- [[Reibungswinkel des Gleitkörpers]] · `Grundbruch._winkel_des_gleitkoerpers`
- [[Reichweite des Gleitkörpers]] · `Grundbruch._drainiert`
- [[Sohlneigungsfaktor b_c]] · `Grundbruch._drainiert`
- [[Sohlneigungsfaktor b_c]] · `Grundbruch._undrainiert`
- [[Sohlneigungsfaktor b_q]] · `Grundbruch._drainiert`
- [[Sohlneigungsfaktor b_γ]] · `Grundbruch._drainiert`
- [[Tiefe des Gleitkörpers]] · `Grundbruch._drainiert`
- [[Tiefenfaktor d_c]] · `Grundbruch._drainiert`
- [[Tiefenfaktor d_c]] · `Grundbruch._undrainiert`
- [[Tiefenfaktor d_q]] · `Grundbruch._drainiert`
- [[Tragfähigkeitsfaktor N_γ]] · `Grundbruch._drainiert`
- [[Tragfähigkeitsformel undrainiert]] · `Grundbruch._undrainiert`
- [[Überlagerung auf Höhe der Sohle]] · `Grundbruch._grundwasser`
- [[Überlagerung auf Höhe der Sohle]] · `Grundbruch._undrainiert`
- [[Winkel der Einbindetiefe]] · `Grundbruch._einbindewinkel`
