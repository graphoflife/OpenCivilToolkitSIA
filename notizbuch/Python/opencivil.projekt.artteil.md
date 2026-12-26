---
erzeugt: 019fa2c77c48
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/artteil.py
> was die Masse jeder Art einer Verbindung gemeinsam haben.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/artteil.py)

## VERANTWORTUNG

[[opencivil.projekt.artteil#Artteil|Artteil]]: ein Teil des Eintrags einer Verbindung
([[opencivil.projekt.verbindung]]) unter dem Namen ihrer Art. Er sagt, wo
ihre Vorgaben stehen, welche Wahlen der Kern bekommt und was nur für sie gilt. Dazu die Regel,
die mehrere Arten teilen: ein Profil braucht einen Steg ([[opencivil.projekt.artteil#nur_i_profile|nur_i_profile]]).

## Inhalt

### nur_i_profile

```python
def nur_i_profile(namen: Iterable[str], wo: str) -> Iterator[ProjektFehler]
```

Jedes Profil gibt es, und es hat einen Steg zwischen zwei Flanschen.

### nur_rohre

```python
def nur_rohre(name: str, wo: str) -> Iterator[ProjektFehler]
```

Das Profil gibt es, und es ist ein Rohr.

### Artteil

```python
class Artteil(Beschreibung)
```

Die Masse einer Art, mit ihren Schrauben oder Stabdübeln in einem Teil davon.

- `vom_knoten = None` – Der Stahlknoten, dessen Kräfte sie nimmt – nur an einem Stützenfuss ein Teil.

#### Artteil.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

Die Teile, deren Felder die Vorgaben der Art sind.

#### Artteil.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Die Wahlen der Art, wie der Kern sie nimmt.

#### Artteil.regeln_der_art

```python
def regeln_der_art(self, eintrag: 'VerbindungEintrag', wo: str) -> Iterator[ProjektFehler]
```

Was am ganzen Eintrag nur für diese Art gilt – ohne eigene Regel nichts.

#### Artteil.fehlt

```python
def fehlt(self, eintrag: 'VerbindungEintrag') -> str
```

Was an ihr noch nicht gewählt ist, ein Satzteil – leer, wo nichts fehlt.

#### Artteil.bezuege

```python
def bezuege(self) -> List[str]
```

Die anderen Verbindungen, auf die ihre Masse zeigen – ein Knoten oder ein Fuss unter ihm.

#### Artteil.laengs_des_stegs

```python
def laengs_des_stegs(self) -> bool
```

Ob ihr V längs des Stegs wirkt – sonst längs der Flansche.

#### Artteil.profil_des_stabs

```python
def profil_des_stabs(self, eintrag: 'VerbindungEintrag') -> str
```

Das Stahlprofil des angeschlossenen Bauteils – leer, wo es keines ist.


## Konstanten

- `ROHRE = (Bauart.KASTEN, Bauart.RUNDROHR)` – Woran man ein Rohr erkennt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.tabelle]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.projekt.verbindung_holz_beton]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.web.verbindungsdaten]]
