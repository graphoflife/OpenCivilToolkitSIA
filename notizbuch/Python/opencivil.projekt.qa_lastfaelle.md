---
erzeugt: f97990042ba0
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/qa_lastfaelle.py
> die Lastfaelle einer Querschnittsanalyse und die Spalten ihrer Maske.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/qa_lastfaelle.py)

## VERANTWORTUNG

Ein Lastfall der Tragsicherheit ([[opencivil.projekt.qa_lastfaelle#QALastfallEintrag|QALastfallEintrag]]) und einer
unter Gebrauchslast ([[opencivil.projekt.qa_lastfaelle#QAGebrauchsfallEintrag|QAGebrauchsfallEintrag]]), dazu, welche Zahlen
die Maske je Fall zeigt, mit Zeichen, Schritt und Titel
([[opencivil.projekt.qa_lastfaelle#Konstanten|LASTFALLSPALTEN]], [[opencivil.projekt.qa_lastfaelle#Konstanten|GEBRAUCHSSPALTEN]]). Bis 2026-12-03
standen die Faelle in [[opencivil.projekt.querschnittsanalyse]] und die
Spalten in `querschnittsanalyse.js`.


## VORZEICHEN

N > 0 Zug. Ein positives Moment zieht auf der negativen Seite seiner Achse:
M_y > 0 unten (wie bei der Platte), M_z > 0 links. V_y und V_z wirken in
Achsrichtung, T im Gegenuhrzeigersinn.


## DIE SPALTEN

Einachsig ohne M_z und V_y. Eine Blechverbunddecke traegt nur N, M_y und
V_z (SIA 264:2014, 5.4.1.1): was sie nicht traegt
([[opencivil.projekt.qa_lastfaelle#Konstanten|NICHT_IN_DER_BLECHDECKE]]), steht bei ihr nur, solange ein Fall dort
noch eine Zahl hat (`Feld.nur_mit_zahl`) – der Aufbau warnt dann, und in
der Maske laesst sich die Zahl loeschen. Ein Fall des Gebrauchs hat nur N
und die Momente: begrenzt wird die Stahlspannung.

## Inhalt

### QALastfallEintrag

```python
@dataclass
class QALastfallEintrag(Beschreibung)
```

Ein Lastfall der Querschnittsanalyse – kN und kNm, Vorzeichen siehe oben.

- `IM_ORT = 'Lastfall'`
- `name: str`
- `N_Ed: float = bereich(0.0, heisst='Normalkraft N_Ed', einheit=KN)`
- `M_y_Ed: float = bereich(0.0, heisst='Moment M_y,Ed', einheit=KNM)`
- `M_z_Ed: float = bereich(0.0, heisst='Moment M_z,Ed', einheit=KNM)`
- `V_y_Ed: float = bereich(0.0, heisst='Querkraft V_y,Ed', einheit=KN)`
- `V_z_Ed: float = bereich(0.0, heisst='Querkraft V_z,Ed', einheit=KN)`
- `T_Ed: float = bereich(0.0, heisst='Torsion T_Ed', einheit=KNM)`
- `stossartig: bool = False` – Nur beim Holz: ob die Einwirkung stossartig ist – dann vergroessert η_t = 1.4 seine Bemessungswerte (SIA 265:2012, 2.2.6). Stahlbeton und Stahl kennen das nicht; ihr Lastfall rechnet ohne.
- `duebelzahl: Optional[int] = bereich(None, heisst='Dübel bis zum Momentennullpunkt', ab=0)` – Nur im Verbund mit Kopfbolzenduebeln: wie viele Duebel zwischen diesem Schnitt und dem naechsten Momentennullpunkt sitzen – `N` in (29), SIA 264:2014. Leer: noch keine Zahl.
- `L_e: Optional[float] = bereich(None, heisst='Länge L_e', einheit=M, ueber=0.0)` – Nur im Verbund mit Kopfbolzenduebeln: der Abstand der Momentennullpunkte in m, fuer (29). Leer: noch keiner.
- `aktiv: bool = True`

### QAGebrauchsfallEintrag

```python
@dataclass
class QAGebrauchsfallEintrag(Beschreibung)
```

Ein Lastfall unter Gebrauchslast – wie ein Lastfall der Tragsicherheit,
ohne Querkraft und Torsion: begrenzt wird die Stahlspannung, und dafuer
zaehlen N und die Momente. kN und kNm, Vorzeichen siehe oben.

- `IM_ORT = 'Lastfall'`
- `name: str`
- `N_Ed: float = bereich(0.0, heisst='Normalkraft N_Ed', einheit=KN)`
- `M_y_Ed: float = bereich(0.0, heisst='Moment M_y,Ed', einheit=KNM)`
- `M_z_Ed: float = bereich(0.0, heisst='Moment M_z,Ed', einheit=KNM)`
- `aktiv: bool = True`

### _spalten

```python
def _spalten(fall: type) -> Callable[[bool, bool], Tuple[Feld, ...]]
```

Die Spalten eines Falls der Klasse `fall`, in der Einheit ihres Feldes:
was er hat, einachsig ohne M_z und V_y; bei einer Blechverbunddecke, was
sie nicht traegt, nur mit einer Zahl. Eine Last, die man leert, ist keine
Last.

### _gruppe

```python
def _gruppe(titel: str, fall: type) -> Tuple[Gruppe, ...]
```

Die Spalten als Gruppe – nach Wahlen der Analyse, nicht des Falls: die Maske gibt sie.


## Konstanten

- `NICHT_IN_DER_BLECHDECKE = ('M_z', 'V_y', 'T')` – Was eine Blechverbunddecke nicht traegt – siehe Dateikopf. Der Aufbau warnt, wo ein Fall hier eine Zahl hat.
- `ZWEIACHSIG = ('M_z', 'V_y')` – Was nur bei schiefer Biegung zaehlt: einachsig steht es nicht da.
- `_SCHNITTGROESSEN = (('N', 'Normalkraft', 50, 'Zug positiv'), ('M_y', 'Moment um y', 10, …` – Je Schnittgroesse ihr Zeichen, was sie ist, der Schritt der Pfeile und ihr Vorzeichen (siehe Dateikopf). Das Feld eines Falls heisst wie das Zeichen mit «_Ed».
- `LASTFALLSPALTEN = _gruppe('Lastfall', QALastfallEintrag)` – Die Spalten eines Lastfalls der Tragsicherheit.
- `GEBRAUCHSSPALTEN = _gruppe('Gebrauchsfall', QAGebrauchsfallEintrag)` – Die Spalten eines Falls unter Gebrauchslast: N und die Momente.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.vorgaben]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]

## Gebraucht von

- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.web.api]]
