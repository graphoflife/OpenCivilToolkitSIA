---
erzeugt: 3e1a5921aa4b
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/gemeinsam.py
> was die Nachweise eines Fundaments teilen.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/gemeinsam.py)

## VERANTWORTUNG

Die Teile eines Nachweises (je Kombination, je Richtung, je Lage), seine
Grundlage [[opencivil.fundament.gemeinsam#Fundamentnachweis|Fundamentnachweis]] und die Stücke der Herleitung, die
mehrere Nachweise schreiben: Bewehrung, statische Höhe, Breite,
Biegewiderstand, die Stelle eines Schnitts und die Bodenplatte.


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### Teil

```python
@dataclass(frozen=True)
class Teil
```

Ein Teil eines Nachweises: eine Kombination, eine Richtung oder beides, eine Lage.

- `name: str`
- `kennung: str`
- `fall: Optional[str] = None`
- `richtung: Optional[Richtung] = None`
- `oben: bool = False`

### richtungsname

```python
def richtungsname(f: Betonfundament, r: Richtung) -> str
```

Wie eine Richtung im Urteil heisst – beim Streifen quer und längs.

### je_kombination

```python
def je_kombination(f: Betonfundament, art: Kombinationsart) -> List[Teil]
```

### je_kombination_und_richtung

```python
def je_kombination_und_richtung(f: Betonfundament) -> List[Teil]
```

### je_richtung

```python
def je_richtung(f: Betonfundament) -> List[Teil]
```

### je_lage

```python
def je_lage(f: Betonfundament) -> List[Teil]
```

Die unteren Lagen je Richtung, dazu die obere, wo es eine gibt.

### Fundamentnachweis

```python
class Fundamentnachweis(Teilnachweis)
```

Was die Nachweise des Fundaments gemeinsam haben: Teile, Erfüllungsgrade,
Eingänge – alle Vorgaben, die Kennwerte und der Befund der Prozedur –,
Titel und Abschnitt.

- `FELD: str = ''`
- `MIT_K_G = False` – Ob vor den Teilen k_g steht, der Beiwert des Grösstkorns: für Querkraft und Durchstanzen.

#### Fundamentnachweis.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Fundamentnachweis.vorweg

```python
def vorweg(self, e: Eingaben, p: Protokoll, b: Fundamentbefund) -> Any
```

Was vor den Teilen für alle gilt – etwa k_g.

#### Fundamentnachweis.frage_des_teils

```python
def frage_des_teils(self, teil: Teil) -> str
```

Je Kombination eine Frage: die Zusammenfassung zeigt je Kombination
die Richtung oder Lage, die entscheidet – «Biegung, LK 1 – y» –,
ohne Kombination nur eine Zeile. Gerechnet wird jede.

#### Fundamentnachweis.ein_teil

```python
def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Fundamentbefund, teil: Teil, vorweg: Any) -> Optional[Fallausgang]
```

Ein Teil, mit seiner Herleitung. `None`: in diesem Befund stellt sich
seine Frage nicht – die obere Bewehrung, wo die Fuge nicht klafft –,
und die Zusammenfassung zeigt keine Zeile; die Herleitung sagt warum.

### fall_des_teils

```python
def fall_des_teils(b: Fundamentbefund, teil: Teil) -> Lastfall
```

### ohne_druck

```python
def ohne_druck(fall: Lastfall) -> Optional[Fallausgang]
```

Was ein Nachweis im Beton sagt, wo die Pressung aus den Lasten der
Stütze fehlt: ohne Last keinen Nachweis, unter Zug keinen, den dieser
Kern rechnet, und keinen, wo die Resultierende ausserhalb der Sohle
liegt. `None`, wo es eine Pressung gibt.

### bewehrung_je_meter

```python
def bewehrung_je_meter(p: Protokoll, w: Zwischenwerte, e: Eingaben, phi: str, s: str, name: str, symbol: str) -> Wert
```

`a_s = π·Ø²/(4·s)` je Meter, mit ihrer Zeile.

### a_s_schreiben

```python
def a_s_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, r: Richtung) -> Wert
```

### hoehe_schreiben

```python
def hoehe_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, h_s: float) -> Wert
```

Die Höhe am Schnitt: h, wo sie volle Höhe hat, sonst ihr Wert auf der Schräge.

### d_schreiben

```python
def d_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, r: Richtung, h: Wert) -> Wert
```

Die statische Höhe der unteren Lage `r` bei der Höhe `h`, mit ihrer Zeile.

### sohlbreite

```python
def sohlbreite(e: Eingaben, b: Fundamentbefund, r: Richtung) -> Optional[Wert]
```

Die Breite der Sohle quer zum Schnitt – beim Streifen keine: er rechnet je Meter.

### biegewiderstand_schreiben

```python
def biegewiderstand_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, form: Querschnittsform, wid: Optional[schnitte.Biegewiderstand], a_s: Wert, d: Wert, breite: Optional[Wert], *, oben: bool=False) -> Optional[Wert]
```

Der Biegewiderstand `wid` im Spannungsblock (Figur 12) des
Querschnitts `form` mit seinen Zeilen: F_s, die Tiefe des Blocks, x, z
und M_Rd. `None`, wo der Block den Querschnitt sprengt.

### stelle_schreiben

```python
def stelle_schreiben(p: Protokoll, w: Zwischenwerte, r: Richtung, s: float, seite: int, anschnitt: bool) -> None
```

Wo der Schnitt liegt: Abstand von der Achse und Seite.

### d_mittel_schreiben

```python
def d_mittel_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund) -> Wert
```

d_v bis zur Mitte beider unteren Lagen (4.3.6.2.1).

### d_der_platte

```python
def d_der_platte(h_P: float, c_u: float, phi_P: float) -> float
```

d der Bodenplatte bis zur Mitte ihrer beiden unteren Lagen, in m – auch für die Zeichnung.

### d_platte_schreiben

```python
def d_platte_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben) -> Wert
```

d der Platte bis zur Mitte ihrer beiden unteren Lagen.


## Konstanten

- `FORM_FEHLT = T('Die Form des Fundaments lässt sich nicht rechnen – siehe oben.')` – Wo die Form nicht stimmt, rechnet kein Nachweis.
- `REFERENZ_BIEGUNG = 'SIA 262:2025, 4.2.1.5, Figur 12'`
- `REFERENZ_PLATTE = 'SIA 262:2025, 4.3.6.2.7, Figur 24c'`
- `STUETZE_ZIEHT = T('Die Stütze drückt nicht auf das Fundament: Den Beton rechnet diese…` – Wo die Stütze nicht auf das Fundament drückt.
- `AUSSERHALB = T('Die Resultierende der Stützenlasten liegt nicht innerhalb der Sohl…` – Wo die Lasten der Stütze allein ausserhalb der Sohle angreifen.
- `UEBERBEWEHRT = T('Der Querschnitt ist überbewehrt: Der Beton kann die Zugkraft der B…` – Wo der Spannungsblock den Querschnitt sprengt.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.werkstoffgesetz]]

## Gebraucht von

- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.nachweise]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.web.fundamentdaten]]

## Formeln aus diesem Modul

- [[Bewehrung je Meter]] · `bewehrung_je_meter`
- [[Bewehrung über die Breite]] · `biegewiderstand_schreiben`
- [[Biegewiderstand]] · `biegewiderstand_schreiben`
- [[Druckzonenhöhe aus dem Spannungsblock]] · `biegewiderstand_schreiben`
- [[Gedrückte Fläche]] · `biegewiderstand_schreiben`
- [[Innerer Hebelarm]] · `biegewiderstand_schreiben`
- [[Mittlere statische Höhe]] · `d_mittel_schreiben`
- [[Statische Höhe]] · `d_schreiben`
- [[Statische Höhe der Bodenplatte]] · `d_platte_schreiben`
- [[Tiefe des Spannungsblocks]] · `biegewiderstand_schreiben`
- [[Zugkraft der Bewehrung]] · `biegewiderstand_schreiben`
