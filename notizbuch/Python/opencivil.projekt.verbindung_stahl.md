---
erzeugt: ca0ac97ee44d
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung_stahl.py
> biegesteife Stahlverbindungen, wie die Oberfläche sie beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung_stahl.py)

## VERANTWORTUNG

Die Masse des geschweissten Rahmenknotens als speicherbare Datenklasse
([[opencivil.projekt.artteil#Artteil|Artteil]]). Träger, Stütze und ihre Stähle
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


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.rahmenknoten]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
