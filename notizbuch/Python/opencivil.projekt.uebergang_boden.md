---
erzeugt: 95b0e2e31de0
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/uebergang_boden.py
> der Uebergang 3 → 4: der Boden wird ein Material.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/uebergang_boden.py)

## VERANTWORTUNG

Bis 2026-12-18 hatte jede App ihre Zahlen des Bodens selbst: der Grundbruch
γ, φ'_k, c'_k und s_u,k, je Schicht die Setzung M_E und M'_E, der Pfahl γ,
φ'_k, c'_k, s_u,k und E_s,k, die Boeschung γ, γ_g, φ'_k, c'_k und s_u,k,
dazu ihr Hang. Seither waehlen sie einen Boden, ein Material des Projekts
([[opencivil.material.boden]]); das Verhalten bleibt, wo es war.
[[opencivil.projekt.uebergang_boden#boden_als_material|boden_als_material]] bringt eine Datei der Datenfassung 3 so in die
Form 4 und deutet keine Zahl um.


## DAS PAKET

Je Eintrag oder Schicht die acht Zahlen eines Bodens ([[opencivil.projekt.uebergang_boden#Konstanten|KENNWERTE]]).
Was die alte Datei dort hat, gilt; fehlt ein Feld, gilt die Vorgabe der App
von damals ([[opencivil.projekt.uebergang_boden#Konstanten|VORGABEN]]), wie beim Lesen bis heute. Was die App nie
kannte – der Grundbruch die Moduln, die Setzung die Raumlasten –, kommt
vom Lockergestein, dem Boden, den ein neuer Eintrag bekommt. Grundbruch
und Pfahl rechneten unter dem Wasser mit ihrer einen Raumlast: sie
bekommen γ_g = γ und rechnen damit wie bisher.


## DER BODEN DES PAKETS

Hat es genau die Zahlen des Lockergesteins ([[opencivil.projekt.uebergang_boden#Konstanten|LOCKERGESTEIN]]), waehlt
es dessen feste Sorte; sonst einen eigenen Boden «BO1», «BO2» … mit allen
acht Zahlen als Abweichungen – auch denen, die gleich sind wie beim
Lockergestein: aendert sich dessen Vorgabe einmal, bleibt der Boden, wie er
war. Gleiche Pakete teilen sich einen Boden. Einen Boden bekommt nur ein
Projekt, das einen braucht; seine Kennung liegt ueber jeder, die das
Projekt je vergeben hat, und die Zaehlung steigt mit. Die Sandboxen gehen
mit wie jeder Eintrag. Je Eintrag sagt ein Satz, was gewaehlt ist.


## NICHTS VOM MODELL VON HEUTE

Die Zahlen des Lockergesteins und die Vorgaben der Apps stehen hier, wie
sie am 2026-12-18 galten: aendert sich eine spaeter, braucht es einen
neuen Uebergang, und dieser schreibt weiter, was er schrieb.

## Inhalt

### boden_als_material

```python
def boden_als_material(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang 3 → 4 (2026-12-18), siehe Dateikopf: je Projekt die
Boeden, die seine Eintraege brauchen, und je Eintrag ein Satz.

### _Boeden

```python
class _Boeden
```

Die Boeden, die ein Projekt im Uebergang bekommt – je Paket einer, gleiche teilen ihn.

#### _Boeden.fuer

```python
def fuer(self, paket: Dict[str, float]) -> Tuple[str, str]
```

Kennung und Name des Bodens mit den Zahlen `paket` – neu, wo es noch keinen gibt.

#### _Boeden._anlegen

```python
def _anlegen(self, paket: Dict[str, float]) -> Tuple[str, str]
```

Ein neuer Boden: Kennung und Name im Satz – das Lockergestein in der Sprache des Lesers.

### _zahl

```python
def _zahl(wert: Any) -> int
```

Eine Zaehlung, wie sie in der Datei steht – 0, wo keine ist.

### _freier_name

```python
def _freier_name(namen: Iterable[Optional[str]]) -> str
```

«BO1», «BO2» …: der erste, den kein Material des Projekts traegt.

### _projekt

```python
def _projekt(projekt: Mapping[str, Any], saetze: List[str]) -> Dict[str, Any]
```

Ein Projekt in der neuen Form: seine Eintraege mit Boden, die Boeden dazu.

### _eintrag

```python
def _eintrag(liste: str, eintrag: Mapping[str, Any], boeden: _Boeden, saetze: List[str]) -> Dict[str, Any]
```

Ein Eintrag der App `liste` mit Boden – beim Grundbruch er selbst, sonst seine Schichten.

### _paket

```python
def _paket(liste: str, roh: Mapping[str, Any]) -> Dict[str, float]
```

Die acht Zahlen eines Eintrags oder einer Schicht der App `liste` –
siehe Dateikopf. Eine Zahl, die keine ist, scheitert hier, und
[[opencivil.projekt.datenfassung#hochbringen|hochbringen]] sagt es.

### _mit_boden

```python
def _mit_boden(liste: str, roh: Mapping[str, Any], boeden: _Boeden) -> Tuple[Dict[str, Any], str, Dict[str, float]]
```

`roh` ohne die alten Felder, mit `boden` an der Stelle des ersten –
dazu der Name des Bodens und sein Paket.

### _schichtname

```python
def _schichtname(liste: str, schicht: Mapping[str, Any], i: int) -> str
```

Wie eine Schicht im Satz heisst: in der Böschung ihre Kennung, sonst «Schicht 1» mit ihrem Namen.

### _schichtsatz

```python
def _schichtsatz(liste: str, wo: str, teile: List[Tuple[str, str]], hang: Optional[str]) -> str
```

Der Satz eines Eintrags mit Schichten: welche Schichten welche Böden wählen.


## Konstanten

- `KENNWERTE = ('gamma', 'gamma_g', 'phi_k', 'c_k', 's_u', 'M_E', 'M_E_strich', 'E_s…` – Die Zahlen eines Bodens, in der Folge seiner Kennwerte.
- `_FESTE_SORTE = {'Lockergestein': {'gamma': 20.0, 'gamma_g': 21.0, 'phi_k': 30.0, 'c_…` – Das Lockergestein am 2026-12-18, unter dem Schluessel seiner festen Sorte, wie er in der Datei steht.
- `_SORTE = next(iter(_FESTE_SORTE))`
- `LOCKERGESTEIN = _FESTE_SORTE[_SORTE]` – Die Zahlen des Lockergesteins am 2026-12-18: wer genau diese hat, waehlt seine feste Sorte.
- `VORGABEN = {'grundbrueche': {'gamma': 21.0, 'phi_k': 30.0, 'c_k': 0.0, 's_u': 50…` – Je App, welche Zahlen des Bodens ihre Eintraege oder Schichten bis 2026-12-18 hatten, mit ihrer Vorgabe von damals – wo die Datei ein Feld nicht hat, gilt sie.
- `_ZEICHEN = {'gamma': ('γ', ' kN/m³'), 'phi_k': ("φ'_k", '°'), 'c_k': ("c'_k", ' …` – Wie eine Zahl der alten Felder im Satz steht: ihr Zeichen und ihre Einheit.
- `VERBLEIB = (('\\.grundbrueche\\[\\d+\\]\\.(gamma|phi_k|c_k|s_u)$', None), ('\\.s…` – Wohin die alten Felder gehen: in den Boden, den das Feld `boden` nennt – je Wert `None`, denn gleiche Pakete teilen sich einen; die Saetze sagen es.
- `_ARTEN = {'grundbrueche': T('Grundbruch'), 'setzungen': T('Setzung'), 'pfaehle…` – Die Woerter der Apps im Satz: «Grundbruch 'G1'».

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.projekt.datenfassung]]
