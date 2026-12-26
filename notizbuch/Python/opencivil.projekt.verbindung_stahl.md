---
erzeugt: 6864d3dcb090
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung_stahl.py
> biegesteife Stahlverbindungen, wie die Oberfläche sie beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung_stahl.py)

## VERANTWORTUNG

Die Masse des geschweissten Rahmenknotens, des Rohrs an seinem Knotenblech und des Stosses mit
Laschen, je als speicherbare Datenklasse ([[opencivil.projekt.artteil#Artteil|Artteil]]), und die
Anschlüsse eines Knotens. Träger, Stütze und ihre Stähle
stehen am Eintrag ([[opencivil.projekt.verbindung]]).

## Inhalt

### RahmenknotenEintrag

```python
@dataclass
class RahmenknotenEintrag(Artteil)
```

Ein Träger, an den Flansch einer Stütze geschweisst, mit Rippen und Stegblechen, wo es sie braucht.

- `VORGABEN = am_knoten.VORGABEN`
- `stuetzenende: am_knoten.Stuetzenende = am_knoten.Stuetzenende.DURCH`
- `flanschnaht: am_knoten.Nahtart = am_knoten.Nahtart.KEHLNAHT`
- `rippen: am_knoten.Rippenwahl = am_knoten.Rippenwahl.KEINE`
- `verstaerkung: am_knoten.Verstaerkung = am_knoten.Verstaerkung.KEINE`
- `a_f: float = bereich(6.0, heisst=T('Kehlnaht a_f'), einheit=MM, ueber=0.0)` – Nur gebraucht, wo die Flansche Kehlnähte haben.
- `a: float = bereich(4.0, heisst=T('Kehlnaht a_w'), einheit=MM, ueber=0.0)`
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `c_o: float = bereich(20.0, heisst=T('Überstand c_o'), einheit=MM, ab=0.0)` – Nur gebraucht, wo die Stütze endet.
- `eta_S: float = bereich(1.0, heisst=T('Druckspannung η_S'), einheit=EINHEITSLOS, ab=0…`
- `t_R: float = bereich(10.0, heisst=T('Dicke t_R'), einheit=MM, ueber=0.0, bis=40.0)`
- `b_R: float = bereich(90.0, heisst=T('Breite b_R'), einheit=MM, ueber=0.0)`
- `a_R: float = bereich(5.0, heisst=T('Kehlnaht a_R'), einheit=MM, ueber=0.0)`
- `t_S: float = bereich(8.0, heisst=T('Dicke t_S'), einheit=MM, ueber=0.0, bis=40.0)`
- `b_S: float = bereich(130.0, heisst=T('Breite b_S'), einheit=MM, ueber=0.0)`
- `a_S: float = bereich(5.0, heisst=T('Kehlnaht a_S'), einheit=MM, ueber=0.0)`

#### RahmenknotenEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### RahmenknotenEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit Profilen, die es gibt ([[opencivil.projekt.verbindung_stahl#RahmenknotenEintrag.regeln_der_art|regeln_der_art]]).

#### RahmenknotenEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### RahmenknotenEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### RohranschlussEintrag

```python
@dataclass
class RohranschlussEintrag(Artteil)
```

Eine Strebe aus einem Rohr, geschlitzt an ihrem Knotenblech.

- `VORGABEN = am_blech.VORGABEN`
- `rohr: str = 'RRW 100 x 100 x 5'`
- `seite: am_blech.Rohrseite = am_blech.Rohrseite.LANG` – Nur gebraucht, wo das Rohr zwei verschiedene Seiten hat.
- `l_S: float = bereich(160.0, heisst=T('Länge l_S'), einheit=MM, ab=40.0)`
- `s_R: float = bereich(14.0, heisst=T('Schlitz s_R'), einheit=MM, ueber=0.0)`
- `a_R: float = bereich(3.0, heisst=T('Kehlnaht a_R'), einheit=MM, ueber=0.0)`
- `t: float = bereich(12.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=40.0)`
- `b_K: float = bereich(180.0, heisst=T('Breite b_K'), einheit=MM, ueber=0.0)`
- `alpha: float = bereich(45.0, heisst=T('Winkel α'), einheit=GRAD, ab=20.0, bis=160.0)`
- `g: float = bereich(80.0, heisst=T('Abstand g'), einheit=MM, ueber=0.0)`
- `l_K: float = bereich(340.0, heisst=T('Länge l_K'), einheit=MM, ueber=0.0)`
- `e_N: float = bereich(0.0, heisst=T('Versatz e_N'), einheit=MM)`
- `a: float = bereich(5.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`

#### RohranschlussEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### RohranschlussEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

#### RohranschlussEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### RohranschlussEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### TraegerstossEintrag

```python
@dataclass
class TraegerstossEintrag(Artteil)
```

Zwei Stücke desselben Trägers, mit Laschen an Flanschen und Steg verschraubt.

- `VORGABEN = am_stoss.VORGABEN`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8`
- `fuge: Scherfuge = Scherfuge.GEWINDE`
- `n_f: int = bereich(3, heisst=T('Schrauben am Flansch hintereinander'), ab=1, bis…`
- `n_w: int = bereich(3, heisst=T('Schrauben am Steg übereinander'), ab=2, bis=12)`
- `m_w: int = bereich(2, heisst=T('Schrauben am Steg hintereinander'), ab=1, bis=4)`
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `w: float = bereich(90.0, heisst=T('Abstand w'), einheit=MM, ueber=0.0)`
- `p_z: float = bereich(70.0, heisst=T('Abstand p_z'), einheit=MM, ueber=0.0)`
- `p_1: float = bereich(60.0, heisst=T('Abstand p_1'), einheit=MM, ueber=0.0)`
- `e_1: float = bereich(40.0, heisst=T('Randabstand e_1'), einheit=MM, ueber=0.0)`
- `g: float = bereich(10.0, heisst=T('Fuge g'), einheit=MM, ab=0.0, bis=50.0)`
- `laschen: am_stoss.Flanschlaschen = am_stoss.Flanschlaschen.AUSSEN`
- `momentweg: am_stoss.Momentweg = am_stoss.Momentweg.ALLE`
- `t_L: float = bereich(12.0, heisst=T('Dicke t_L'), einheit=MM, ueber=0.0, bis=40.0)`
- `b_L: float = bereich(150.0, heisst=T('Breite b_L'), einheit=MM, ueber=0.0)`
- `t_I: float = bereich(10.0, heisst=T('Dicke t_I'), einheit=MM, ueber=0.0, bis=40.0)` – Nur gebraucht, wo auch innen Laschen liegen, wie b_I.
- `b_I: float = bereich(55.0, heisst=T('Breite b_I'), einheit=MM, ueber=0.0)`
- `t_S: float = bereich(8.0, heisst=T('Dicke t_S'), einheit=MM, ueber=0.0, bis=40.0)`

#### TraegerstossEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### TraegerstossEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit einem Profil, das es gibt ([[opencivil.projekt.verbindung_stahl#TraegerstossEintrag.regeln_der_art|regeln_der_art]]).

#### TraegerstossEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### TraegerstossEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### StuetzenstossEintrag

```python
@dataclass
class StuetzenstossEintrag(TraegerstossEintrag)
```

Zwei Stücke derselben Stütze – mit den Massen eines Trägerstosses, dem Profil und dem Weg des Drucks.

- `VORGABEN = an_der_stuetze.VORGABEN`
- `n_w: int = bereich(2, heisst=T('Schrauben am Steg übereinander'), ab=2, bis=12)`
- `p_z: float = bereich(50.0, heisst=T('Abstand p_z'), einheit=MM, ueber=0.0)`
- `w: float = bereich(110.0, heisst=T('Abstand w'), einheit=MM, ueber=0.0)`
- `b_L: float = bereich(200.0, heisst=T('Breite b_L'), einheit=MM, ueber=0.0)`
- `b_I: float = bereich(75.0, heisst=T('Breite b_I'), einheit=MM, ueber=0.0)`
- `stuetze: str = 'HEB 200'`
- `druckweg: an_der_stuetze.Druckweg = an_der_stuetze.Druckweg.KONTAKT`

#### StuetzenstossEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Mit einem Profil, das es gibt ([[opencivil.projekt.verbindung_stahl#StuetzenstossEintrag.regeln_der_art|regeln_der_art]]).

#### StuetzenstossEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### StuetzenstossEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

### KnotenplatzEintrag

```python
@dataclass
class KnotenplatzEintrag(Beschreibung)
```

Eine Verbindung des Projekts an ihrem Platz an der Stütze.

- `IM_ORT = T('Anschluss')`
- `verbindung: str = ''` – Die Kennung einer Verbindung, die an einer Stütze sitzt; leer: noch keine.
- `seite: Seite = Seite.RECHTS`
- `z: float = bereich(0.0, heisst=T('Höhe z'), einheit=MM)` – Wo ihre Achse sitzt, bei einer Strebe ihre Systemlinie – ab einem Punkt nach Wahl, nach oben positiv.

### StahlknotenEintrag

```python
@dataclass
class StahlknotenEintrag(Artteil)
```

Was an der Stütze hängt – sie selbst steht am Eintrag, unter `tragend`.

- `stuetzenende: am_knoten.Stuetzenende = am_knoten.Stuetzenende.DURCH`
- `anschluesse: List[KnotenplatzEintrag] = field(default_factory=list)`

#### StahlknotenEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### StahlknotenEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Die Glieder kommen erst im Aufbau dazu: sie sind andere Verbindungen.

#### StahlknotenEintrag.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

#### StahlknotenEintrag.bezuege

```python
def bezuege(self) -> List[str]
```

#### StahlknotenEintrag.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.stuetzenknoten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.verbindung]]
