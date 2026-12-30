---
erzeugt: 03acdd8e5556
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/halt.py
> was Wände und Anker einem Gleitkörper entgegenhalten.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/halt.py)

## VERANTWORTUNG

Je Gleitkörper, was jede Wand ([[opencivil.boeschung.halt#Wandhalt|Wandhalt]]) und jeder Anker
([[opencivil.boeschung.halt#Ankerhalt|Ankerhalt]]) gegen seine Bewegung hält, und die Summe ΔR_d: im
Nachweis neben R_d, Gl. (19) von SIA 267:2013, 5.4.4.1. [[opencivil.boeschung.halt#Halt|Halt]]
rechnet das für jeden Gleitkörper einer Böschung und merkt sich den Dübel
einer Wand je Stelle, an der eine Gleitfläche sie kreuzt – die Suche fragt
Tausende Male.


## WIE EINE KRAFT ZÄHLT

Was eine Kraft am Gleitkörper treibt, sagt er selbst
([[opencivil.boeschung.lamellen#Gleitkoerper.treibt|treibt]]): beim Kreis ihr
Moment um den Mittelpunkt, nach Janbu ihre waagrechte Kraft und ihre
lotrechte mal tan α. Was ein Anker hält, ist, was seine Kraft vom Treiben
abzieht: ΔR = −E_K. Die Reibung, die sie quer zur Gleitfläche weckt, zählt
nicht – nach Vorgabe, nicht nachgeschlagen: das Buch führt die lotrechte
Komponente als Last der Lamelle (Kap. 14.4, Tabelle 14.26), mit ihrer
Reibung; ohne sie liegt ΔR auf der sicheren Seite.


## DER ANKER (SIA 267:2013, 10.5)

Vorgespannt mit der Festsetzkraft P_0. Hält das Tragwerk, bis es versagt,
ohne den Anker voll zu dehnen, zählt die Kraft, die dann in ihm steckt:
R_d = γ_A · P_0 (Gl. (58)), höchstens R_k / γ_M (Gl. (60)) – je Meter
durch den Abstand s der Anker geteilt. Er hält einen Gleitkörper, wenn sein
Kopf an ihm liegt und er die Gleitfläche kreuzt: ganz, wo sie ihn vor dem
Verankerungskörper kreuzt, in diesem linear weniger, bis null an seinem
Ende (10.5.4.2). Kreuzt sie ihn nicht, liegt er ganz im Gleitkörper und
hält nichts.


## DIE WAND

Kreuzt die Gleitfläche eine Wand, wirkt deren Teil darunter wie ein Dübel
(Huder, im Buch Kap. 14.4): Er hält S_d längs der Gleitfläche, gerechnet wie
der Pfahl quer zu seiner Achse ([[opencivil.pfahl.erdwiderstand#brueche|brueche]]),
mit frei drehbarem Kopf an der Gleitfläche, dem Biegewiderstand M_Rd und
dem Erdwiderstand je Meter Wand:

```
p_d = η · (e_p − max(0; e_a)) / γ_M      γ_M = 1.4, η = 1.0  (Gl. (13), (14))
```

Mit langem Fuss und gleichförmigem p ist der kleinste Bruch ein Gelenk, und
S = √(2 · p · M) – die Formel des Buchs. Wie beim Pfahldübel gilt der
kleinere der Widerstände von Boden und Bauteil (5.3.5.8): ΔR_d = min(S_d;
V_Rd). Von Hand ist ΔR_d eingegeben. Beim Kreis zählt S längs der
Gleitfläche, also ganz; nach Janbu waagrecht, wie im Buch.


## NACH VORGABE, NICHT NACHGESCHLAGEN (notizbuch/Notizen/Annahmen.md)

- Der Erdwiderstand vor der Wand nach Rankine, ohne Wandreibung, aus der
  Säule auf der Seite, auf die der Körper zu rutscht – dort liegt das
  Gelände an einer Baugrube tiefer, p also kleiner. Über diesem Gelände
  hält nichts.
- Die Wand gilt dabei als lotrecht: die Tiefen zählen lotrecht ab dem
  Gelände an der Stelle, an der die Gleitfläche sie kreuzt.
- Freies Wasser über dem Gelände ändert σ'_v nicht; drainiert zählt σ'_v,
  undrainiert σ_v des Bodens allein.


## EINHEITEN

Kräfte in kN je m Böschung, ein Anker in kN, Momente in kNm/m, Orte in m.
Die Rechnung des Pfahls rechnet in denselben Zahlen: sie kennt keine Einheit.

## Inhalt

### bruchart

```python
def bruchart(i: int, lage: str) -> str
```

Wie der Bruch `i` einer Wand heisst, in der Folge, in der [[opencivil.pfahl.erdwiderstand#brueche|brueche]]
sie gibt – ein Satzteil hinter «sie», `lage` die Lage des Bruchs unter
der Gleitfläche, in m.

### Ankerhalt

```python
@dataclass(frozen=True)
class Ankerhalt
```

Was ein Anker einem Gleitkörper entgegenhält – oder, warum nichts ([[opencivil.boeschung.halt#Ankerhalt|grund]]).

- `anker: Anker`
- `grund: str = ''` – Warum er nichts hält, als Satzteil hinter seinem Namen – leer, wo er hält.
- `c: Optional[float] = None` – Wo die Gleitfläche ihn kreuzt, ab seinem Kopf, in m.
- `anteil: float = 0.0` – Welcher Teil seiner Kraft zählt (10.5.4.2).
- `T: float = 0.0` – Die Kraft, die zählt, in kN/m: R_d / s · Anteil.
- `delta_R: float = 0.0` – Was er vom Treiben abzieht, in kN/m.

#### Ankerhalt.name

```python
@property
def name(self) -> str
```

#### Ankerhalt.kreuzung

```python
@property
def kreuzung(self) -> Optional[Punkt]
```

Wo die Gleitfläche ihn kreuzt, in m – None, wo nicht.

### Wandhalt

```python
@dataclass(frozen=True)
class Wandhalt
```

Was eine Wand einem Gleitkörper entgegenhält – oder, warum nichts ([[opencivil.boeschung.halt#Wandhalt|grund]]).

- `wand: Wand`
- `grund: str = ''`
- `kreuzung: Optional[Punkt] = None` – Wo die Gleitfläche sie kreuzt, in m.
- `einbindung: float = 0.0` – Wie weit sie darunter reicht, bis zu ihrem Fuss, in m.
- `duebel: Optional['Duebel'] = None` – Gerechnet: der Dübel unter der Gleitfläche – von Hand None.
- `delta_R: float = 0.0` – Was sie hält, in kN/m.

#### Wandhalt.name

```python
@property
def name(self) -> str
```

### Duebel

```python
@dataclass(frozen=True)
class Duebel
```

Der Teil einer Wand unter der Gleitfläche als Dübel: sein Erdwiderstand und sein Bruch.

- `gelaende: float` – Wo das Gelände auf der Seite liegt, auf die der Körper rutscht, in m – ab ihm zählen die Tiefen.
- `tiefe: float` – Wie tief die Gleitfläche die Wand unter ihm kreuzt, in m – negativ darüber.
- `linien: Tuple[Linie, ...]` – p_d über die Tiefe, je Stück linear, in kN/m je m Wand.
- `bruch: Bruch` – Der kleinste Bruch: S_d = [[opencivil.pfahl.erdwiderstand#Bruch|Bruch.H]].
- `art: str` – Wie er bricht, als Satzteil hinter «sie», die Wand ([[opencivil.boeschung.halt#bruchart|bruchart]]).

### Halt

```python
class Halt
```

Die Wände und Anker einer Böschung, bereit für jeden Gleitkörper – der
Dübel einer Wand je Stelle gemerkt, an der eine Gleitfläche sie kreuzt.

#### Halt.leer

```python
@property
def leer(self) -> bool
```

Ob die Böschung weder Wand noch Anker hat: dann hält nichts.

#### Halt.kraefte

```python
def kraefte(self, k: Gleitkoerper) -> Tuple[Haltekraft, ...]
```

Je Wand und je Anker, was sie dem Gleitkörper `k` entgegenhalten.

#### Halt.summe

```python
def summe(self, k: Gleitkoerper) -> float
```

ΔR_d: was Wände und Anker zusammen halten, in kN/m.

#### Halt.wand

```python
def wand(self, k: Gleitkoerper, w: Wand) -> Wandhalt
```

Was die Wand `w` dem Gleitkörper `k` entgegenhält – siehe Dateikopf.

### anker

```python
def anker(k: Gleitkoerper, a: Anker) -> Ankerhalt
```

Was der Anker `a` dem Gleitkörper `k` entgegenhält – siehe Dateikopf.

### duebel

```python
def duebel(b: Boeschung, w: Wand, kreuzung: Punkt, richtung: int, gamma_w: float) -> Duebel
```

Der Teil der Wand `w` unter der Gleitfläche, die sie bei `kreuzung`
kreuzt, als Dübel – mit dem Boden auf der Seite `richtung`, auf die
der Körper rutscht. Siehe Dateikopf.

### _profil

```python
def _profil(b: Boeschung, x: float, rechts: bool, unten: float, gamma_w: float) -> Tuple[Profil, List[Festigkeit]]
```

Die Säule bei `x` bis `unten` als Profil des Pfahls – jede Schicht
am Grundwasserspiegel geteilt: darüber wiegt sie γ, darunter γ_g –, je
Stück mit seiner Festigkeit, charakteristisch.


## Konstanten

- `GAMMA_M = 1.4` – Der Widerstandsbeiwert und der Umrechnungsfaktor des Erdwiderstands vor einer Wand.
- `ETA = 1.0`
- `REFERENZ_ERDWIDERSTAND = 'SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)'`
- `REFERENZ_DUEBEL = 'SIA 267:2013, 5.3.5.8; Buch, Kap. 14.4'` – Der kleinere Widerstand von Boden und Bauteil zählt.
- `REFERENZ_ANKER = 'SIA 267:2013, 10.5.2.2.3, Gl. (58) bis (60)'` – Was ein Anker im Grenzzustand Typ 3 hält.
- `REFERENZ_VERANKERUNG = 'SIA 267:2013, 10.5.4.2'`
- `SCHRITT = 0.05` – Wie fein die Lage eines Bruchs der Wand gesucht wird, in m – gröber als beim Pfahl: die Suche fragt nach jeder Kreuzung neu, und S ändert sich nahe seinem kleinsten Wert kaum.
- `OHNE_BODEN = T('hat unter der Gleitfläche keinen Boden vor sich')` – Wie es heisst, wo vor ihr unter der Gleitfläche kein Boden liegt: dort hält sie nichts.
- `Haltekraft = Union[Wandhalt, Ankerhalt]` – Was ein Gleitkörper von einer Wand oder einem Anker hält.

## Braucht

- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.profil]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.pfahl.erdwiderstand]]

## Gebraucht von

- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.werk]]
- [[opencivil.web.boeschungsdaten]]
