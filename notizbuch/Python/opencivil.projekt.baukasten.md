---
erzeugt: a67889201267
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/baukasten.py
> Projekte in Python bauen, ohne Oberflaeche.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/baukasten.py)

## VERANTWORTUNG

Die Methoden, mit denen ein Skript anlegt, was die Oberflaeche anlegen
wuerde: Materialien (`beton`, `eigener_stahl` ...) und Bauteile
(`platte`, `grundbruch` ...). Sie geben den Eintrag zurueck; was sie
nicht abdecken, setzt man am Eintrag selbst. Die Beschreibung ist das
Modell, auch in Python: einen zweiten Satz Klassen daneben gibt es nicht –
er muesste mit diesem gleich bleiben, und genau das tut so etwas nie lange.

Jedes Bauteil entsteht auf demselben Weg ([[opencivil.projekt.baukasten#Baukasten._anlegen|Baukasten._anlegen]]): mit
den Vorgaben seiner Klasse, unter einer Kennung, die es im Projekt nie gab,
und je Materialfeld ohne Angabe mit dem ersten passenden Material des
Projekts, wie in der Oberflaeche (Benutzer, 2026-12-10). Bis 2026-12-11
baute jede der vierzehn Methoden ihren Eintrag selbst, setzte das Wasser
und das Mauerwerk von Hand, und Platte und Analyse verlangten ohne Angabe
den einzigen Beton des Projekts.

Das [[opencivil.projekt.projekt#Projekt|Projekt]] erbt den Baukasten: dort
steht, was ein Projekt ist, hier, was ein Skript ruft. Er braucht vom
Projekt `materialien`, `material`, `freie_kennung`, `eigener_name`
und `_app`.

## Inhalt

### Baukasten

```python
class Baukasten
```

Was ein Skript am Projekt ruft, um anzulegen – siehe den Kopf des Moduls.

#### Baukasten.beton

```python
def beton(self, sorte: str='C30/37') -> MaterialEintrag
```

Eine Betonsorte nach Norm – Kennung `b1`, `b2` ...

#### Baukasten.stahl

```python
def stahl(self, sorte: str='B500B') -> MaterialEintrag
```

Eine Betonstahlsorte nach Norm – Kennung `s1`, `s2` ...

#### Baukasten.baustahl

```python
def baustahl(self, sorte: str='S235') -> MaterialEintrag
```

Eine Baustahlsorte nach SIA 263 – Kennung `st1`, `st2` ...

#### Baukasten.spannstahl

```python
def spannstahl(self, sorte: str='Y1860') -> MaterialEintrag
```

Eine Spannstahlsorte nach SIA 262 – Kennung `sp1`, `sp2` ...

#### Baukasten.holz

```python
def holz(self, sorte: str='C24') -> MaterialEintrag
```

Eine Holzsorte nach SIA 265 – Kennung `h1`, `h2` ...

#### Baukasten.profilblech

```python
def profilblech(self, sorte: str='SE 350 G') -> MaterialEintrag
```

Ein Profilblechstahl nach SIA 264 – Kennung `pb1`, `pb2` ...

#### Baukasten.fluessigkeit

```python
def fluessigkeit(self, sorte: str=ERSTE_FLUESSIGKEIT) -> MaterialEintrag
```

Eine Fluessigkeit, das Wasser – Kennung `fl1`, `fl2` ...

#### Baukasten.mauerwerk

```python
def mauerwerk(self, sorte: str=ERSTES_MAUERWERK) -> MaterialEintrag
```

Ein Standardmauerwerk nach SIA 266 – Kennung `mw1`, `mw2` ...

#### Baukasten.boden

```python
def boden(self, sorte: str=ERSTER_BODEN) -> MaterialEintrag
```

Ein Boden, das Lockergestein – Kennung `bo1`, `bo2` ...

#### Baukasten.eigener_beton

```python
def eigener_beton(self, vorlage: str='C30/37') -> MaterialEintrag
```

Ein eigener Beton, `BE1`, `BE2` ... – mit den Kennwerten der Sorte
`vorlage`, abzuaendern ueber `abweichungen` und
`ueberschreibungen`. Eine Normsorte selbst bleibt, wie sie ist.

#### Baukasten.eigener_stahl

```python
def eigener_stahl(self, vorlage: str='B500B') -> MaterialEintrag
```

Ein eigener Betonstahl, `S1`, `S2` ... – siehe [[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]].

#### Baukasten.eigener_baustahl

```python
def eigener_baustahl(self, vorlage: str='S235') -> MaterialEintrag
```

Ein eigener Baustahl, `ST1`, `ST2` ... – siehe [[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]].

#### Baukasten.eigener_spannstahl

```python
def eigener_spannstahl(self, vorlage: str='Y1860') -> MaterialEintrag
```

Ein eigener Spannstahl, `SP1`, `SP2` ... – siehe [[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]].

#### Baukasten.eigenes_holz

```python
def eigenes_holz(self, vorlage: str='C24') -> MaterialEintrag
```

Ein eigenes Holz, `H1`, `H2` ... – siehe [[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]].

#### Baukasten.eigene_fluessigkeit

```python
def eigene_fluessigkeit(self, vorlage: str=ERSTE_FLUESSIGKEIT) -> MaterialEintrag
```

Eine eigene Fluessigkeit, `FL1`, `FL2` ... – eine Bentonitsuspension
etwa, ihre Dichte in `abweichungen["rho_fl"]`; siehe [[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]].

#### Baukasten.eigenes_mauerwerk

```python
def eigenes_mauerwerk(self, vorlage: str=ERSTES_MAUERWERK) -> MaterialEintrag
```

Ein eigenes Mauerwerk, `MW1`, `MW2` ... – ein deklariertes etwa,
die Werte seiner Deklaration in `abweichungen`; siehe [[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]].

#### Baukasten.eigener_boden

```python
def eigener_boden(self, vorlage: str=ERSTER_BODEN, name: str='', **kennwerte: float) -> MaterialEintrag
```

Ein eigener Boden, `BO1`, `BO2` ... – oder `name`, etwa «Kies»
–, seine Zahlen als `kennwerte`: `gamma=19.0, phi_k=34.0`, in den
Einheiten des Bodens ([[opencivil.material.boden]]); die anderen
sind die der Sorte `vorlage`. Siehe [[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]].

#### Baukasten.material_anlegen

```python
def material_anlegen(self, art: str, sorte: str, *, eigen: bool=False) -> MaterialEintrag
```

«+ Material»: eine Normsorte der Art `art` – mit `eigen` ein
eigenes Material, die Sorte als Vorlage ([[opencivil.projekt.baukasten#Baukasten.eigener_beton|eigener_beton]]). Fuer
wer die Art als Text hat, den MCP-Zugang; [[opencivil.projekt.baukasten#Baukasten.beton|beton]] und die
anderen sagen sie im Namen.

#### Baukasten._normsorte

```python
def _normsorte(self, art: str, sorte: str) -> MaterialEintrag
```

Legt eine Normsorte an und prueft sie sofort.

Sofort und nicht erst beim Rechnen: ein Tippfehler in der Sorte soll
an der Zeile auffallen, in der er steht.

#### Baukasten.platte

```python
def platte(self, name: str, *, h: float=300.0, x: Sequence[float]=(12.0, 12.0), y: Sequence[float]=(12.0, 12.0), x_zulage: Sequence[float]=(0.0, 0.0), y_zulage: Sequence[float]=(0.0, 0.0), teilung: float=150.0, x_innen: bool=True, beton: Materialangabe=None, stahl: Materialangabe=None, **felder: Any) -> QuerschnittEintrag
```

Eine Platte – Masse in mm, Bewehrung als Durchmesser je Richtung.

`x` und `y` sind je zwei Durchmesser, *unten* und *oben*;
`x_zulage` und `y_zulage` ebenso, null heisst keine. Alle Posten
liegen in derselben `teilung`. `x_innen` legt die Tragrichtung
auf die 2. und 3. Lage, wie die Vorgabe der Oberflaeche.

Ohne `beton` und `stahl` nimmt die Platte das erste passende
Material des Projekts. Alles Weitere – `b`, `rissanforderung`,
`duktilitaet` ... – geht als Stichwort an den Eintrag; ein
unbekanntes Stichwort wird gemeldet, statt still zu verschwinden.
Gelesen wird es wie aus einer Datei: ein Teil darf als Eintrag kommen
oder als seine Felder, `tragsicherheit_wahl={"kriechzahl": 1.0}`
aendert nur die Kriechzahl.

Gebaut wird ueber [[opencivil.projekt.platte#QuerschnittEintrag.neu|QuerschnittEintrag.neu]], dieselbe Vorlage wie
in der Oberflaeche, nur ohne deren Startlast: wer rechnet, gibt seine
Einwirkungen selbst an.

#### Baukasten.analyse

```python
def analyse(self, name: str, *, beton: Materialangabe=None, stahl: Materialangabe=None, leer: bool=False, **felder: Any) -> QuerschnittsanalyseEintrag
```

Eine Querschnittsanalyse – ein Rechteck 300 × 600 mm mit drei
Staeben unten und zwei oben, ohne Lastfall: wer rechnet, gibt seine
Lastfaelle selbst an. In der Oberflaeche beginnt eine neue Analyse
seit 2026-10-19 leer; hier bleibt das Rechteck, auf dem Skripte und
Tests aufbauen. Mit `leer=True` beginnt sie wie dort, ohne Rechteck
und darum ohne `beton` und `stahl`: ihr Material nennt jedes
Teil, das man zeichnet.

Ohne `beton` und `stahl` nimmt das Rechteck das erste passende
Material des Projekts. Ohne Beton im Projekt bricht sie ab: das
Rechteck ohne Material waere still eine Aussparung.

Gezeichnet wird danach mit dem Baukasten des Eintrags –
`polygon`, `stab`, `stablinie`, `schubwand`, `hilfslinie`,
Masse in mm. Wie bei [[opencivil.projekt.baukasten#Baukasten.platte|platte]] geht alles Weitere als Stichwort
an den Eintrag.

#### Baukasten.balkensystem

```python
def balkensystem(self, name: str, **felder: Any) -> BalkensystemEintrag
```

Ein leeres Balkensystem, ein ebener Rahmen. Gezeichnet wird danach
mit dem Baukasten des Eintrags – `querschnitt`, `linie`,
`lager_an`, `lastfall`, `stablast`, `knotenlast`,
`kombination` –, Koordinaten in m. Leer, ohne die Lastfaelle und
Kombinationen, die die Oberflaeche mitbringt: wer in Python zeichnet,
zeichnet sein eigenes System.

#### Baukasten.balkensystem3d

```python
def balkensystem3d(self, name: str, **felder: Any) -> Balkensystem3dEintrag
```

Ein leeres 3D-Balkensystem, ein Rahmen im Raum – gezeichnet wie das
ebene ([[opencivil.projekt.baukasten#Baukasten.balkensystem|balkensystem]]), mit Punkten `(x, y, z)` in m.

#### Baukasten.balkensystem_analytisch

```python
def balkensystem_analytisch(self, name: str, **felder: Any) -> BalkensystemAnalytischEintrag
```

Ein leeres Balkensystem analytisch, ein ebener Rahmen in Zeichen –
gezeichnet wie das Balkensystem ([[opencivil.projekt.baukasten#Baukasten.balkensystem|balkensystem]]), mit Punkten
in Vielfachen von L und Werten als Vielfache von EI, EA, q, F und M:
`1`, `"1/3"`, `Fraction(1, 3)`.

#### Baukasten.decke

```python
def decke(self, name: str, **felder: Any) -> DeckeEintrag
```

Eine leere Decke. Gezeichnet wird danach mit dem Baukasten des
Eintrags – `platte`, `lager` (ein Linienlager), `stuetze`,
`traeger`, `zone` –, Koordinaten in m.

#### Baukasten.fachwerkmodell

```python
def fachwerkmodell(self, name: str) -> FachwerkmodellEintrag
```

Ein leeres Fachwerkmodell. Gezeichnet wird danach mit dem Baukasten
des Eintrags – `scheibe`, `loch`, `lager_setzen`, `last` –,
Koordinaten in m.

#### Baukasten.wand

```python
def wand(self, name: str, **felder: Any) -> MauerwerkEintrag
```

Eine leere Wand aus Mauerwerk, mit dem ersten Mauerwerk des Projekts
wie in der Oberfläche. Alles Weitere – `t` in mm, `verband`,
`kopf` ... – geht als Stichwort an den Eintrag; gezeichnet wird
danach mit seinem Baukasten – `wand`, `oeffnung` –, Koordinaten in m.

#### Baukasten.durchstanzen

```python
def durchstanzen(self, name: str, beton: Materialangabe=None, stahl: Materialangabe=None, **felder: Any) -> DurchstanzEintrag
```

Ein Durchstanznachweis mit den Vorgaben der Oberflaeche; ohne
`beton` und `stahl` mit dem ersten passenden Material des
Projekts. Alles Weitere – `h`, `lage`, `V_d` ... – geht als
Stichwort an den Eintrag: Masse der Platte und der Stütze in mm,
Spannweiten in m, Kräfte in kN. Aussparungen mit
[[opencivil.projekt.durchstanzen#DurchstanzEintrag.aussparung|aussparung]].

#### Baukasten.grundbruch

```python
def grundbruch(self, name: str, **felder: Any) -> GrundbruchEintrag
```

Ein Grundbruchnachweis mit den Vorgaben der Oberflaeche, aber ohne
ihre Startkombination: wer rechnet, gibt seine Einwirkungen mit
`kombination` selbst an. Das Wasser ist wie dort die erste
Fluessigkeit des Projekts. Alles Weitere – `phi_k`, `b`, `t` ...
– geht als Stichwort an den Eintrag; Winkel in Grad, Masse in m,
Spannungen in kPa.

#### Baukasten.setzung

```python
def setzung(self, name: str, **felder: Any) -> SetzungEintrag
```

Eine Setzungsberechnung mit den Vorgaben der Oberflaeche, aber ohne
ihre Startschicht: wer rechnet, gibt seine Schichten mit `schicht`
selbst an, von der Sohle an nach unten. Alles Weitere – `B`,
`q_E`, `steifigkeit` ... – geht als Stichwort an den Eintrag;
Masse in m, Pressungen in kN/m², die zulaessige Setzung in mm.

#### Baukasten.einzelfundament

```python
def einzelfundament(self, name: str, beton: Materialangabe=None, stahl: Materialangabe=None, **felder: Any) -> EinzelfundamentEintrag
```

Ein Einzelfundament mit den Vorgaben der Oberflaeche, aber ohne ihre
Startschicht und Startkombinationen: wer rechnet, gibt sie mit
`schicht` und `kombination` selbst an, die Schichten vom Terrain
an nach unten. `beton` und `stahl` sind Materialien des Projekts;
ohne sie, und beim Wasser, nimmt es wie die Oberflaeche das erste
passende. Alles Weitere – `form`, `B_x`, `t` ... – geht als
Stichwort an den Eintrag; Masse in m, Durchmesser, Abstaende und
Ueberdeckungen in mm. Die Kennungen seiner gebundenen Eintraege
vergibt das Rechnen ([[opencivil.projekt.baukasten#Baukasten|aufbauen]]).

#### Baukasten.streifenfundament

```python
def streifenfundament(self, name: str, beton: Materialangabe=None, stahl: Materialangabe=None, **felder: Any) -> StreifenfundamentEintrag
```

Ein Streifenfundament, je Meter – sonst wie [[opencivil.projekt.baukasten#Baukasten.einzelfundament|einzelfundament]].

#### Baukasten.pfahl

```python
def pfahl(self, name: str, stahl: Materialangabe=None, beton: Materialangabe=None, **felder: Any) -> PfahlEintrag
```

Ein Pfahl mit den Vorgaben der Oberflaeche, aber ohne ihre Startschicht
und Startkombination: wer rechnet, gibt sie mit `schicht` und
`kombination` selbst an. `stahl` und `beton` sind Materialien
des Projekts, der Beton gilt nur beim Bohrpfahl; ohne sie, und beim
Wasser, nimmt der Pfahl wie die Oberflaeche das erste passende. Alles
Weitere – `art`, `D`, `grundlage` ... – geht als Stichwort an
den Eintrag; Masse des Querschnitts in mm, Tiefen in m, Spannungen in
kPa.

#### Baukasten.boeschung

```python
def boeschung(self, name: str, **felder: Any) -> BoeschungEintrag
```

Eine leere Böschung; das Wasser ist wie in der Oberfläche die erste
Flüssigkeit des Projekts. Gezeichnet wird danach mit dem Baukasten des
Eintrags – `schicht`, `grundwasserspiegel`, `gleitkreis` –,
Koordinaten in m. Alles Weitere – `verfahren`, `gamma_R` ... –
geht als Stichwort an den Eintrag.

#### Baukasten.erddruck

```python
def erddruck(self, name: str, **felder: Any) -> ErddruckEintrag
```

Eine Wand für ihren Erddruck, mit den Vorgaben der Oberflaeche, aber
ohne ihre Startschicht: wer rechnet, gibt die Schichten mit
`schicht` selbst an, vom Kopf der Wand an nach unten, je mit der
Kennung ihres Bodens. Das Wasser ist wie in der Oberflaeche die erste
Fluessigkeit des Projekts. Alles Weitere – `H`, `art`,
`grundwasser`, `t_w` ... – geht als Stichwort an den Eintrag;
Masse in m, Winkel in Grad, Auflasten in kN/m².

#### Baukasten.stuetzmauer

```python
def stuetzmauer(self, name: str, beton: Materialangabe=None, stahl: Materialangabe=None, **felder: Any) -> StuetzmauerEintrag
```

Eine Winkelstützmauer, je Meter, mit den Vorgaben der Oberfläche, aber
ohne ihre Startschicht: wer rechnet, gibt die Schichten mit
`schicht` selbst an, von der Oberkante der Mauer an nach unten, bis
unter die Sohle. Beton, Betonstahl und Wasser sind wie in der
Oberfläche die ersten des Projekts. Alles Weitere – `H`, `l_H`,
`q_Q`, `grundwasser`, `phi_wh` ... – geht als Stichwort an den
Eintrag; Masse in m, die der Bewehrung in mm, Winkel in Grad, Auflasten in kN/m², Lasten am Kopf in kN/m und kNm/m.

#### Baukasten.verbindung

```python
def verbindung(self, name: str, **felder: Any) -> VerbindungEintrag
```

Eine Verbindung, mit den Vorgaben der Oberfläche, aber ohne ihre
Startkombination: wer rechnet, gibt sie mit `kombination` selbst
an. Ohne `art` ein Träger an einem Fahnenblech
(`traeger="IPE 300"`, `tragend="HEA 200"`, `stahl_blech` ...), mit
`art="rahmenknoten"` derselbe biegesteif an eine Stütze geschweisst,
mit `art="stahlknoten"` mehrere solche Anschlüsse an einer Stütze
(`stahlknoten={"anschluesse": [{"verbindung": rahmen.kennung, "seite": "rechts"}]}`),
mit `art="freierknoten"` Stäbe und Bleche, die man selbst hinlegt und mit
Nähten und Schrauben verbindet (`freierknoten={"teile": [...], "fugen": [...]}`),
mit `art="rohranschluss"` ein geschlitztes Rohr an einem Knotenblech,
mit `art="traegerstoss"` zwei Stücke von `traeger`, mit Laschen gestossen,
mit `art="stuetzenstoss"` zwei einer Stütze, auf Wunsch durch Kontakt,
mit `art="schlitzblech"` ein `holz` an Schlitzblechen, mit
`art="aussenbleche"` eines zwischen zwei Blechen mit Bolzen, mit
`art="lochblech"` eines zwischen zwei genagelten Lochblechen, mit
`art="laschenstoss"` ein Stab zwischen zwei Laschen aus `holz_2`, mit
`art="nagelstoss"` derselbe Stoss genagelt, mit
`art="gekreuzt"` einer, der an einem durchlaufenden `holz_2` endet, mit
`art="schwelle"` eine Stütze auf einer Schwelle aus `holz_2`, mit
`art="holzauflager"` ein Träger auf einem Unterzug oder einer Stütze, mit
`art="versatz"` eine Strebe auf einem Gurt aus `holz_2`, mit
`art="vollgewinde"` ein Nebenträger, mit schrägen Schrauben an `holz_2`, mit
`art="balkenschuh"` einer in einem Balkenschuh, mit
`art="winkelverbinder"` ein Holz auf einem anderen mit Winkeln, mit
`art="stuetzenfuss"` eine Stahlstütze auf `beton`, mit
`art="einspannung"` eine mit Ankern aus `betonstahl`, mit
`art="stahlauflager"` ein `traeger` auf einer Lagerplatte auf `beton`, mit
`art="ankerplatte"` ein Blech an einer Platte mit Kopfbolzen in `beton`, mit
`art="holzstuetze"` eine Holzstütze und mit `art="schwellebeton"` eine
Schwelle auf `beton`, mit `art="betonierfuge"` oder `art="bewehrungsanschluss"` ein `beton_2` auf
`beton`, mit Stäben aus `betonstahl`, und mit `art="konsole"` eine Konsole, mit
`art="betonauflager"` ein ausgeklinktes Trägerende oder mit `art="koecher"` eine
Stütze in einem Köcher aus beiden.
Die Masse einer Art gehen unter ihrem Namen an den Eintrag:
`fahnenblech={"t": 10.0, "schrauben": {"reihen": 3}}`,
`schlitzblech={"b": 160.0, "stabduebel": {"spalten": 4}}` oder
`stuetzenfuss={"stuetze": "HEB 200", "t": 25.0}`; in mm.

#### Baukasten.lastgebaeude

```python
def lastgebaeude(self, name: str, **felder: Any) -> SchneeWindEintrag
```

Ein Gebäude für seine Lasten aus Schnee, mit den Vorgaben der
Oberfläche. Alles Weitere – `H_M`, `zuschlag="+200"`,
`dachform="flach"`, `hoehensprung="mit"` ... – geht als
Stichwort an den Eintrag; Höhen und Masse in m, Winkel in Grad.

#### Baukasten.gebaeude

```python
def gebaeude(self, name: str, **felder: Any) -> ErdbebenEintrag
```

Ein Gebaeude fuer das Erdbeben, mit den Vorgaben der Oberflaeche, aber
ohne ihr Startgeschoss: wer rechnet, gibt die Geschosse mit
`geschoss` selbst an, von unten, je mit der Kennung der
Querschnittsanalyse ihres Kerns (`kern=`) und `eta_EI`. Alles
Weitere – `zone`, `baugrund`, `q_x` ... – geht als Stichwort an
den Eintrag; Hoehen in m, Lasten in kN, Schwingzeiten in s.

#### Baukasten.skript

```python
def skript(self, name: str, code: str='') -> SkriptEintrag
```

Ein Python-Skript für die App «Python» – Kennung `p1`, `p2` ...
Ausgeführt wird es in der Konsole der Oberfläche, nicht hier.

#### Baukasten._anlegen

```python
def _anlegen(self, liste: str, name: str, felder: Mapping[str, Any], eintrag: Optional[Any]=None) -> Any
```

Legt in der Liste `liste` einer App einen Eintrag an: `eintrag`
oder einen mit den Vorgaben seiner Klasse – ohne Startschicht oder
Startkombination der Oberflaeche, wer rechnet, gibt sie selbst an.
Er bekommt eine Kennung, die es im Projekt nie gab, jedes leere
Materialfeld das erste passende Material
([[opencivil.projekt.materialfelder#ersten_setzen|ersten_setzen]]), und
`felder` liest er wie aus einer Datei: was dort steht, gilt.

#### Baukasten._kennung

```python
def _kennung(self, material: Materialangabe) -> str
```

Die Kennung eines angegebenen Materials, das es im Projekt geben muss
– leer ohne Angabe: dann nimmt das Feld das erste passende
([[opencivil.projekt.baukasten#Baukasten._anlegen|_anlegen]]), auch in einem Teil wie dem Rechteck der Analyse.

#### Baukasten._gewaehlte

```python
def _gewaehlte(self, **materialien: Materialangabe) -> Dict[str, str]
```

Die angegebenen Materialien als Felder, je mit ihrer Kennung. Wo keines
steht, auch kein leeres, bleibt das Feld weg: dann gilt das erste
passende – bei Platte, Durchstanzen und Pfahl gleich.


## Konstanten

- `Materialangabe = Union[str, MaterialEintrag, None]` – Ein Material, wie ein Skript es nennt: seine Kennung oder sein Eintrag. Ohne Angabe – `None` oder leer – nimmt das Feld das erste passende.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.material.arten]]
- [[opencivil.material.boden]]
- [[opencivil.material.fluessigkeit]]
- [[opencivil.material.mauerwerk]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.skript]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.vorlagen]]

## Gebraucht von

- [[opencivil.projekt.projekt]]
