---
erzeugt: 5af7b333da53
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung_holz_beton.py
> ein Holz auf Beton, wie die Oberfläche es beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung_holz_beton.py)

## VERANTWORTUNG

Die Masse einer Holzstütze und einer Schwelle auf Beton als speicherbare
Datenklassen ([[opencivil.projekt.artteil#Artteil|Artteil]]): was beide haben
([[opencivil.projekt.verbindung_holz_beton#Holzfussteil|Holzfussteil]]), und je was nur eine hat. Die Vorgaben nennt
[[opencivil.projekt.verbindung]].

## Inhalt

### Holzfussteil

```python
@dataclass
class Holzfussteil(Artteil)
```

Was jedes Holz auf Beton hat: das Mörtelbett, und was es hält.

- `b: float = bereich(140.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `h: float = bereich(140.0, heisst=T('Höhe h'), einheit=MM, ueber=0.0)`
- `t_m: float = bereich(20.0, heisst=T('Mörtelfuge t_m'), einheit=MM, ueber=0.0)`
- `f_ckm: float = bereich(50.0, heisst=T('Mörtelfestigkeit f_ck,m'), einheit=N_PRO_MM2,…`
- `halt: Halt = Halt.REIBUNG`
- `mu: float = bereich(0.2, heisst=T('Reibbeiwert μ'), einheit=EINHEITSLOS, ab=0.0, …` – Nur gebraucht, wo die Reibung hält – die nächsten drei nur mit einem Produkt.
- `V_R: float = bereich(10.0, heisst=T('Widerstand V_R'), einheit=KN, ueber=0.0)`
- `Z_R: float = bereich(10.0, heisst=T('Widerstand Z_R'), einheit=KN, ab=0.0)`
- `datenblatt: str = ''` – Woher die Widerstände kommen, etwa Produkt und Datenblatt.
- `feuchteklasse: Feuchteklasse = Feuchteklasse.EINS`

#### Holzfussteil.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### Holzfussteil.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### HolzstuetzeEintrag

```python
@dataclass
class HolzstuetzeEintrag(Holzfussteil)
```

Eine Stütze aus Holz auf einer Stahlplatte auf Beton.

- `VORGABEN = auf_platte.VORGABEN`
- `h: float = bereich(140.0, heisst=T('Tiefe h'), einheit=MM, ueber=0.0)`
- `b_p: float = bereich(180.0, heisst=T('Breite b_p'), einheit=MM, ueber=0.0)`
- `h_p: float = bereich(180.0, heisst=T('Länge h_p'), einheit=MM, ueber=0.0)`
- `t: float = bereich(15.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=100.0)`
- `B: float = bereich(500.0, heisst=T('Breite B'), einheit=MM, ueber=0.0)`
- `L: float = bereich(500.0, heisst=T('Länge L'), einheit=MM, ueber=0.0)`
- `H: float = bereich(500.0, heisst=T('Höhe H'), einheit=MM, ueber=0.0)`

### SchwelleBetonEintrag

```python
@dataclass
class SchwelleBetonEintrag(Holzfussteil)
```

Ein Streifen einer Schwelle auf Beton.

- `VORGABEN = auf_moertel.VORGABEN`
- `h: float = bereich(100.0, heisst=T('Höhe h'), einheit=MM, ueber=0.0)`
- `l: float = bereich(1000.0, heisst=T('Streifen l'), einheit=MM, ueber=0.0)`
- `s_A: float = bereich(600.0, heisst=T('Abstand s_A'), einheit=MM, ueber=0.0)` – Von Anker zu Anker – nur mit einem Produkt gebraucht.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.material.holz]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.holzfuss]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
