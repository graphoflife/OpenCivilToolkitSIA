---
erzeugt: 968daf20bb66
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/risskraftnachweis.py
> der ganze gezeichnete Querschnitt reisst unter Zug.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/risskraftnachweis.py)

## VERANTWORTUNG

Die Schablone ([[opencivil.nachweis.risskraftnachweis#Risskraftnachweis|Risskraftnachweis]]) der beiden Nachweise, in denen
der ganze gezeichnete Querschnitt unter Zug reisst und alle Staebe zusammen
seine Risskraft uebernehmen: die Zwaengung auf Normalkraft
([[opencivil.nachweis.qa_gebrauch#ZwaengungNormalkraftQA|ZwaengungNormalkraftQA]]) und das
sproede Versagen unter Zug
([[opencivil.nachweis.sproedes_versagen_zug#SproedesVersagenZugQA|SproedesVersagenZugQA]]).

Hier steht einmal, was sie teilen: die Risskraft
([[opencivil.nachweis.rissgroessen#protokoll_risskraft_querschnitt|protokoll_risskraft_querschnitt]]),
der Querschnitt ohne Betonstahl, die Summe der Glieder gegen die Risskraft
und das Urteil. Was je Nachweis anders ist, geben seine Glieder
([[opencivil.nachweis.risskraftnachweis#Risskraftnachweis.glieder|Risskraftnachweis.glieder]]) – Flaeche und `f_yd` je Stahl, oder
Flaeche und zulaessige Spannung je Gruppe von Staeben – und seine Woerter.

Bis 2026-12-10 schrieb das sproede Versagen die Zwaengung Zeile fuer Zeile
ab, und die Risskraft holte es aus deren Modul. Bei der Platte teilten die
beiden den Ablauf schon ([[opencivil.nachweis.lagennachweis#Lagennachweis|Lagennachweis]]).


## EINHEITEN

Alles in SI-Basis.

## Inhalt

### Risskraftnachweis

```python
class Risskraftnachweis(Nachweis)
```

Der ganze gezeichnete Querschnitt reisst unter Zug – siehe Dateikopf.

- `KUERZEL: str = ''` – Im Zeichen des Grads: α_eff,SZ – «SZ».
- `BENENNUNG: str = ''` – Im Text des Grads: «Erfüllungsgrad Rissnormalkraft – ganzer Querschnitt».
- `REFERENZ: str = ''` – Die Stelle des Nachweises – auch an der Risskraft.
- `AM_QUERSCHNITT: str = ''` – Wie die Staebe die Risskraft uebernehmen – im Bericht vor der rissaktiven Dicke.
- `SPANNGLIEDER: str = ''` – Was mit den Spanngliedern ist – im Hinweis hinter ihren Namen.
- `WIDERSTAND: Tuple[str, str, str] = ('', '', '')` – Der Widerstand: seine Kennung, sein Zeichen in LaTeX und im Text der Begruendung.
- `TITEL_WIDERSTAND: str = ''` – Titel und Name der Formel des Widerstands.
- `REFERENZ_WIDERSTAND: str = ''`

#### Risskraftnachweis.glieder

```python
@abstractmethod
def glieder(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte, staebe: Sequence[Stabangabe]) -> List[Tuple[Wert, Wert]]
```

Die Glieder des Widerstands, je eine Flaeche und ihre Spannung – hergeleitet.

#### Risskraftnachweis.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```


## Konstanten

- `RISSAKTIVE_DICKE = T('Die rissaktive Dicke t ist die kleinere Abmessung des umschreibend…` – Wie dick der gezeichnete Querschnitt unter Zug reisst – im Bericht.
- `OHNE_BETONSTAHL = T('Ohne Betonstahl → kein Nachweis.')` – Ohne Stab kein Widerstand – im Bericht und als Begruendung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.querschnitt.analyse]]

## Gebraucht von

- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.nachweis.sproedes_versagen_zug]]

## Formeln aus diesem Modul

- [[Aufnehmbare Risskraft]] · `Risskraftnachweis.pruefe`
- [[Zugwiderstand der Bewehrung]] · `Risskraftnachweis.pruefe`
