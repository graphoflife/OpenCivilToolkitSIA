---
erzeugt: 3498acd78781
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele_einfach.py
> was nur die Sandbox lädt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele_einfach.py)

## VERANTWORTUNG

Die Beispiele der Sandbox ([[opencivil.projekt.beispielsammlung|beispielsammlung]]), die
weder das Startbeispiel noch das Prüfprojekt hat ([[opencivil.projekt.beispiele|.beispiele]]): ein
Durchlaufträger und ein Rahmen im Raum zum Einstieg, ein Stützenkopf beim
Durchstanzen, ein Turm, dessen Geschosse alle denselben Kern nehmen – die
Sandbox hat je App nur einen Eintrag –, Fälle aus dem Lehrbuch für das
Balkensystem analytisch und die Skripte der App «Python».
Gebaut über die Fassade, wie ein Benutzer es in Python täte.

## Inhalt

### einfache

```python
def einfache() -> Projekt
```

Die Beispiele dieser Datei in einem Projekt, aus C30/37 und B500B.

### _durchlauftraeger

```python
def _durchlauftraeger(p: Projekt) -> None
```

Ein Balken 300 × 600 mm über drei Felder, 5, 6 und 5 m, links gelenkig,
sonst verschieblich gelagert: das Eigengewicht von selbst, eine Auflast
auf allen Feldern und eine Nutzlast nur im mittleren, kombiniert in GZT
und GZG.

### _rahmen_im_raum

```python
def _rahmen_im_raum(p: Projekt) -> None
```

Vier Stützen 300 × 300 mm, 3.5 m hoch, am Fuss eingespannt, oben ein
Kranz aus Riegeln 300 × 500 mm über 6 × 4 m, alles aus Beton: das
Eigengewicht von selbst, eine Nutzlast auf den Riegeln und Wind in y an
den beiden vorderen Ecken, kombiniert in GZT.

### _stuetzenkopf

```python
def _stuetzenkopf(p: Projekt) -> None
```

Eine Innenstütze 400 × 400 mm unter einer Platte von 240 mm, darüber ein
Stützenkopf 1200 × 1200 mm, 320 mm dick: gerechnet wird an der Stütze
mit der Dicke des Kopfs und an seiner Kante mit der der Platte. Ohne den
Kopf bräuchte die Stütze Durchstanzbewehrung.

### _turm

```python
def _turm(p: Projekt) -> None
```

Ein schlanker Turm, acht Geschosse auf einem Kern aus einer Winkelwand,
deren y und z keine Hauptachsen sind, in Zone Z2 auf Baugrund D, duktil
bemessen mit q = 3.0.

### _lehrbuch

```python
def _lehrbuch(p: Projekt) -> None
```

Vier Balkensysteme analytisch, wie sie im Lehrbuch stehen: ein Balken auf
zwei Lagern unter q, ein Zweifeldträger, ein Balken unter einer
Dreieckslast und ein Rahmen, dessen Riegel sich weder biegt noch dehnt.
Was ihre Beschreibung in der Sammlung verspricht, prüft
`test_beispielsammlung.py` an der Rechnung. Ein System heisst wie sein
Titel in der Sammlung, über dieselbe Vorlage, und ein Lastfall nach dem
Zeichen seiner Last: ein deutscher Name hoebe die Sperrklinke der
Sprachen.


## Konstanten

- `PLATTE_RECHNEN = '# Eine Platte ganz in Python: anlegen, rechnen, die Nachweise lesen.…` – Ein Skript, das eine Platte anlegt, rechnet und ihre Nachweise liest.
- `WIE_DICK = '# Wie dick muss die Decke sein? Je Dicke rechnen und den kleinsten\n…` – Ein Skript, das dieselbe Platte für mehrere Dicken rechnet und zeichnet.
- `MOMENTENLINIE = '# Ein Träger auf zwei Lagern, 6 m, 20 kN/m: rechnen, die Momentenlin…` – Ein Skript, das einen Träger rechnet und seine Momentenlinie zeichnet.
- `SKRIPTE = (('Erstes Diagramm', VORLAGE), ('Eine Platte rechnen', PLATTE_RECHNEN…` – Die Skripte der App «Python», je mit ihrem Namen in der Quelle.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.skript]]

## Gebraucht von

- [[opencivil.projekt.beispielsammlung]]
