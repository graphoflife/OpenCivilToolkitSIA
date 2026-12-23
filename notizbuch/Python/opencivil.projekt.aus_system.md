---
erzeugt: 947b2b1523dd
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aus_system.py
> was ein Bauteil aus einem Balkensystem nimmt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/aus_system.py)

## VERANTWORTUNG

Das ebene oder raeumliche Balkensystem einer Querschnittsanalyse und seine
Staebe ([[opencivil.projekt.aus_system#AusSystemEintrag|AusSystemEintrag]]): alle, deren Querschnitt diese Analyse
ist, oder gewaehlte ([[opencivil.projekt.aus_system#Stabwahl|Stabwahl]]). Je Kombination werden ihre
massgebenden Stellen Lastfaelle der Nachweise, fuer die sie gilt (Plan vom 2026-11-27, Schritt
12) – gebaut in [[opencivil.projekt.aufbau.aus_system]], gewaehlt in
[[opencivil.stabwerk.stellen]].

Ebenso eine Verbindung ([[opencivil.projekt.aus_system#VonStabendenEintrag|VonStabendenEintrag]]): je Kombination der
Tragsicherheit die Kraefte an den gewaehlten Stabenden – gebaut in
[[opencivil.projekt.aufbau.von_stabenden]].

## Inhalt

### Stabwahl

```python
class Stabwahl(Wahl)
```

Welche Staebe des Systems zaehlen.

- `MIT_QUERSCHNITT = ('mit_querschnitt', T('alle mit diesem Querschnitt'), T('Jeder Stab d…`
- `GEWAEHLT = ('gewaehlt', T('gewählte'), T('Nur die Stäbe, die hier gewählt sind –…`

### AusSystemEintrag

```python
@dataclass
class AusSystemEintrag(Beschreibung)
```

Das Balkensystem einer Analyse und seine Staebe – ohne System keines:
dann hat die Analyse nur ihre eigenen Lastfaelle.

- `system: str = ''` – Die Kennung eines ebenen (`r1`) oder raeumlichen (`u1`) Balkensystems; leer: keines.
- `stabwahl: Stabwahl = Stabwahl.MIT_QUERSCHNITT`
- `staebe: List[str] = field(default_factory=list)` – Mit [[opencivil.projekt.aus_system#Stabwahl|Stabwahl.GEWAEHLT]] die Kennungen der Linien (`L3`); sonst ohne Belang.

#### AusSystemEintrag.bezuege

```python
def bezuege(self) -> List[str]
```

Das System, dessen Schnittgroessen die Analyse liest – oder keines.

### VonStabendenEintrag

```python
@dataclass
class VonStabendenEintrag(Beschreibung)
```

Das Balkensystem einer Verbindung und die Stabenden, die sie anschliesst
– ohne System keines: dann hat sie nur ihre eigenen Kombinationen.
Mehrere, wo derselbe Anschluss mehrmals vorkommt.

- `system: str = ''` – Die Kennung eines ebenen (`r1`) oder raeumlichen (`u1`) Balkensystems; leer: keines.
- `anfaenge: List[str] = field(default_factory=list)` – Die Kennungen der Linien (`L3`), an deren Anfang die Verbindung sitzt.
- `enden: List[str] = field(default_factory=list)` – Die Kennungen der Linien, an deren Ende sie sitzt.

#### VonStabendenEintrag.bezuege

```python
def bezuege(self) -> List[str]
```

Das System, dessen Kraefte die Verbindung liest – oder keines.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.projekt.eintraege]]

## Gebraucht von

- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.web.qakatalog]]
