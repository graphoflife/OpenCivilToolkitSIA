---
erzeugt: 0b810a6c96e0
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung.py
> Verbindungen, wie die Oberflaeche sie beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung.py)

## VERANTWORTUNG

Der [[opencivil.projekt.verbindung#VerbindungEintrag|VerbindungEintrag]] als speicherbare Datenklasse: was verbunden
wird – die Profile und ihre Stähle –, die Art der Verbindung und die
Kombinationen. Die Masse je Art stehen in einem eigenen Teil unter dem Namen
der Art, die Schrauben darin in einem [[opencivil.projekt.verbindung#SchraubenbildEintrag|SchraubenbildEintrag]]: ein
Wechsel der Art deutet so keine Zahl um, und eine Art kann mehrere
Schraubenbilder haben (Plan vom 2026-12-22). Gerechnet wird in
[[opencivil.verbindungen]].


## DIE VORGABEN (nach Vorgabe, nicht vom Benutzer)

Ein IPE 300 an einer HEA 200, ein Fahnenblech von 10 mm mit drei Schrauben
M20 8.8 in Regelabständen und Kehlnähten von 6 mm, das Gelenk «beides»
(Benutzer, 2026-12-22), V = 100 kN.

## Inhalt

### VerbindungskombinationEintrag

```python
@dataclass
class VerbindungskombinationEintrag(Beschreibung)
```

Was die Verbindung überträgt, als Bemessungswerte der Tragsicherheit.

- `IM_ORT = T('Kombination')`
- `name: str`
- `V: float = bereich(100.0, heisst=T('Querkraft V'), einheit=KN)`
- `N: float = bereich(0.0, heisst=T('Normalkraft N'), einheit=KN)` – Zug ist positiv.
- `aktiv: bool = True` – Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen.

#### VerbindungskombinationEintrag.fuer_den_kern

```python
def fuer_den_kern(self) -> Verbindungskombination
```

### SchraubenbildEintrag

```python
@dataclass
class SchraubenbildEintrag(Beschreibung)
```

Die Schrauben eines Anschlusses: welche, wie viele und wie sie stehen.

- `VORGABEN = VORGABEN_SCHRAUBEN`
- `groesse: Schraubengroesse = Schraubengroesse.M20`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K8_8`
- `fuge: Scherfuge = Scherfuge.GEWINDE`
- `reihen: int = bereich(3, heisst=T('Schrauben übereinander'), ab=2, bis=12)`
- `spalten: Spalten = Spalten.EINE`
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `p_1: float = bereich(60.0, heisst=T('Abstand p_1'), einheit=MM, ueber=0.0)`
- `p_2: float = bereich(60.0, heisst=T('Abstand p_2'), einheit=MM, ueber=0.0)`
- `e_1: float = bereich(40.0, heisst=T('Randabstand e_1'), einheit=MM, ueber=0.0)`
- `e_2: float = bereich(40.0, heisst=T('Randabstand e_2'), einheit=MM, ueber=0.0)`
- `e_T: float = bereich(40.0, heisst=T('Randabstand e_T'), einheit=MM, ueber=0.0)`

### FahnenblechEintrag

```python
@dataclass
class FahnenblechEintrag(Beschreibung)
```

Die Masse eines Fahnenblechs, mit seinen Schrauben.

- `VORGABEN = VORGABEN_BLECH`
- `anschluss: Anschluss = Anschluss.STUETZENFLANSCH`
- `gelenk: Gelenk = Gelenk.BEIDES`
- `lage: Blechlage = Blechlage.MITTE`
- `t: float = bereich(10.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=30.0)` – Bis 30 mm: so bleibt die Klemmdicke auch mit einer M12 unter 5 · d (SIA 263:2013, 6.2.6.3).
- `g: float = bereich(10.0, heisst=T('Spalt g'), einheit=MM, ab=0.0)`
- `a: float = bereich(6.0, heisst=T('Kehlnaht a'), einheit=MM, ueber=0.0)`
- `a_o: float = bereich(50.0, heisst=T('Abstand a_o'), einheit=MM, ab=0.0)` – Von der Oberkante des Trägers zum Blech – nur mit eigener Lage gebraucht.
- `f_uE: float = bereich(510.0, heisst=T('Schweissgut f_uE'), einheit=N_PRO_MM2, ueber…`
- `schrauben: SchraubenbildEintrag = teil(SchraubenbildEintrag, heisst=T('Schrauben'))`

### VerbindungEintrag

```python
@dataclass
class VerbindungEintrag(BauteilEintrag)
```

Eine Verbindung – siehe Dateikopf.

- `BEZEICHNUNG = T('Verbindung', zusammenhang='stahlbau')`
- `STAMM = T('Verbindung', zusammenhang='stahlbau')`
- `kennung: str`
- `name: str`
- `art: Verbindungsart = Verbindungsart.FAHNENBLECH`
- `traeger: str = 'IPE 300'` – Das Profil des Trägers, der angeschlossen wird.
- `stahl_traeger: str = materialfeld('baustahl')`
- `tragend: str = 'HEA 200'` – Das Profil, das ihn trägt: die Stütze oder der Hauptträger.
- `stahl_tragend: str = materialfeld('baustahl')`
- `stahl_blech: str = materialfeld('baustahl')`
- `fahnenblech: FahnenblechEintrag = teil(FahnenblechEintrag, heisst=T('Fahnenblech'))`
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.
- `kombinationen: List[VerbindungskombinationEintrag] = field(default_factory=list)`

#### VerbindungEintrag.regeln

```python
def regeln(self, wo: str) -> Iterator[ProjektFehler]
```

Beide Profile gibt es, und sie haben einen Steg zwischen zwei Flanschen.

#### VerbindungEintrag.wahlen

```python
def wahlen(self) -> Dict[str, Any]
```

Die Wahlen des Fahnenblechs, wie der Kern sie nimmt – mit Profilen,
die es gibt ([[opencivil.projekt.verbindung#VerbindungEintrag.regeln|regeln]]).

#### VerbindungEintrag.kernvorgaben

```python
def kernvorgaben(self) -> Dict[str, Groesse]
```

Je Feld der Vorgaben, das gilt, seine Zahl – eine feste kommt aus der Tabelle.

#### VerbindungEintrag.form

```python
def form(self) -> Form
```

Die Form aus den eingegebenen Zahlen – für das Bild, auch wo nichts rechnet.

#### VerbindungEintrag.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> 'VerbindungEintrag'
```

Eine frische Verbindung, wie die Oberfläche sie anlegt: mit einer Kombination.

#### VerbindungEintrag.kombination_anlegen

```python
def kombination_anlegen(self, sprache: str='de') -> VerbindungskombinationEintrag
```

«+ Kombination»: «Kombination 3» in `sprache`, mit der Vorgabe ihrer Klasse.

#### VerbindungEintrag.fallnamen

```python
def fallnamen(self) -> List[Fallnamen]
```

Die Namen der Kombinationen: jeder einmal, sonst träfen sich ihre Nachweise.

#### VerbindungEintrag.kombination

```python
def kombination(self, name: str, **felder: Any) -> VerbindungskombinationEintrag
```

Eine Kombination: `V` und `N` in kN, Zug positiv.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.namen]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.verbindungsdaten]]
