---
erzeugt: 3c063e2ed9b5
art: modul
tags: [modul]
---
> [!abstract] opencivil/erddruck/herleitung.py
> wie eine Wand ihren Erddruck aufschreibt.
> Paket [[opencivil.erddruck]] · [Quelltext](../../opencivil/erddruck/herleitung.py)

## VERANTWORTUNG

Die Herleitung zu [[opencivil.erddruck.wand#rechne|rechne]], in dieser Folge:
was angenommen ist, die Wand und ihre Schichten, die Meldungen; dann die
Beiwerte je Schicht, beim Erdwiderstand mit dem Vergleich zu Caquot-Kérisel;
die Gleitfläche je Schicht und die Ecken des Keils; der Verlauf über die
Tiefe; die Resultierenden je Ursache; die Bemessungswerte; zuletzt, was die
Rechnung nicht enthält: Verdichtungsdruck, Umlagerung, die Verschiebung
und die lotrechten Kräfte beim Erdwiderstand, die tiefere Sohle.


## EINHEITEN

Wie im Kern: Längen in m, Winkel in Grad, Spannungen in kN/m², Kräfte in
kN/m.

## Inhalt

### annahmen

```python
def annahmen(wand: Wand) -> List[str]
```

Was das Werkzeug für diese Wand annimmt, je als Satz.

### schreiben

```python
def schreiben(p: Protokoll, befund: Befund, basis: str, *, im_bauteil: bool=False) -> None
```

Die ganze Herleitung – nichts davon geht in den Befund ein, also still
gar keine. `basis`: die Kennung der Wand, unter der die Zwischenwerte
der Bemessung stehen. `im_bauteil`: wo der Erddruck ein Schritt in der
Rechnung eines Bauteils ist, einer Stützmauer etwa – ohne die
Gleitfläche, die nur fürs Bild da ist, ohne die Bemessungswerte des
Erddrucks, der dort mit eigenen Beiwerten zählt, und ohne Annahmen und
was zu bedenken bleibt: das sagt das Bauteil selbst, einmal für alle.

### _wandtabelle

```python
def _wandtabelle(wand: Wand) -> Tuple[List[Zelle], List[List[Zelle]]]
```

Höhe, Neigungen, Auflasten und Grundwasser der Wand, in einer Zeile.

### _art_satz

```python
def _art_satz(wand: Wand) -> str
```

Welcher Erddruck gerechnet wird und an welcher Wand – je Stellung ein ganzer Satz.

### _schichttabelle

```python
def _schichttabelle(wand: Wand) -> Tuple[List[Zelle], List[List[Zelle]]]
```

Je Schicht Lage und Boden; was ihr Verhalten nicht liest, bleibt leer.

### _beiwerte

```python
def _beiwerte(p: Protokoll, befund: Befund) -> None
```

Die Formeln der Beiwerte, je Art eine Tabelle über die Schichten, dazu die Auflast und Caquot-Kérisel.

### _beiwerttabelle

```python
def _beiwerttabelle(werte: Sequence[Schichtwerte], beiwert) -> Tuple[List[Zelle], List[List[Zelle]]]
```

Je Schicht δ, K, K_h und K_v eines Beiwerts.

### _caquot_kerisel

```python
def _caquot_kerisel(p: Protokoll, werte: Sequence[Schichtwerte]) -> None
```

K_ph nach Coulomb neben dem aus Tabelle 10.6 nach Caquot-Kérisel, je Schicht.

### _gleitflaeche

```python
def _gleitflaeche(p: Protokoll, befund: Befund) -> None
```

Der Keil nach Kap. 14.5, je Schicht ϑ, und die Ecken des ganzen Keils.

### _punkte

```python
def _punkte(punkte: Sequence[Punkt]) -> str
```

Die Ecken als «(0.00; 0.00), (−0.42; 4.00) und (2.31; 0.00)» – mit echtem Minus.

### _verlauf

```python
def _verlauf(p: Protokoll, befund: Befund) -> None
```

Die Formeln des Verlaufs, die Zugzone und die Tabelle über die Tiefe.

### _zugzone_satz

```python
def _zugzone_satz(wand: Wand) -> str
```

Was in der Zugzone gilt – je Stellung ein ganzer Satz.

### _verlaufstabelle

```python
def _verlaufstabelle(befund: Befund) -> Tuple[List[Zelle], List[List[Zelle]]]
```

Je Strecke eine Zeile an ihrer Ober- und eine an ihrer Unterkante – die
obere nur, wo sich an der Grenze etwas ändert. e_h und e_v mit der
veränderlichen Auflast, charakteristisch.

### _krafttabelle

```python
def _krafttabelle(k: Kraefte, zusammen: bool=True) -> Tuple[List[Zelle], List[List[Zelle]]]
```

Je Ursache die waagrechte und die lotrechte Kraft und die Tiefe, in der
sie angreifen – `zusammen` mit ihrer Summe.

### _resultierende

```python
def _resultierende(p: Protokoll, befund: Befund) -> None
```

Die Resultierenden je Ursache, charakteristisch.

### _bemessung

```python
def _bemessung(p: Protokoll, befund: Befund, werte: Zwischenwerte) -> None
```

Die Bemessungswerte: Erddruck mit γ_G,Q, Wasser mit γ_W, der Erdwiderstand durch γ_M.

### _hinweise

```python
def _hinweise(p: Protokoll, befund: Befund) -> None
```

Was zu bedenken bleibt – je Art.


## Konstanten

- `ANNAHME_SCHNITT = T('Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf…` – Was das Werkzeug annimmt, in eigenen Worten.
- `ANNAHME_VORZEICHEN = T('α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo da…`
- `ANNAHME_EINWIRKUNG = T('Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit d…`
- `ANNAHME_WIDERSTAND = T('Der Erdwiderstand ist ein Widerstand des Baugrunds: gerechnet mit …`
- `_SPALTEN = (('\\gamma\\ [\\mathrm{kN/m^3}]', 1), ('\\gamma_g\\ [\\mathrm{kN/m^3}…` – Die Spalten der Schichten: Kopf und Stellen; drainiert gelten φ'_k und c'_k, undrainiert s_u,k.
- `_LEER = '–'` – Ohne Wert in einer Tabelle.
- `LATEX_AKTIV = "K_a = \\frac{\\cos^2(\\varphi' + \\alpha)}{\\cos^2\\alpha \\cdot \\c…` – K_a nach Coulomb, Kap. 9.3.13.
- `LATEX_PASSIV = "K_p = \\frac{\\cos^2(\\varphi' - \\alpha)}{\\cos^2\\alpha \\cdot \\c…` – K_p nach Coulomb, Kap. 9.3.13.
- `LATEX_RUHE = "K_0 = \\frac{(1 - \\sin\\varphi'_k) \\cdot (1 + \\sin\\beta)}{\\cos\…` – K_0, SIA 261:2020, Gl. (5).

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.erddruck.wand]]
- [[opencivil.geotechnik.erddruck]]

## Gebraucht von

- [[opencivil.erddruck.werk]]
- [[opencivil.stuetzmauer.herleitung]]

## Formeln aus diesem Modul

- [[Aktiver Erddruck des Keils]] · `_gleitflaeche`
- [[Aktiver Erddruck über die Tiefe]] · `_verlauf`
- [[Auflast am Keil nach Coulomb]] · `_beiwerte`
- [[Beiwert des aktiven Erddrucks nach Coulomb]] · `_beiwerte`
- [[Beiwert des Erdwiderstands nach Coulomb]] · `_beiwerte`
- [[Bemessungswert des Erddrucks]] · `_bemessung`
- [[Bemessungswert des Erdwiderstands]] · `_bemessung`
- [[Bemessungswert des Grundwasserdrucks]] · `_bemessung`
- [[Erddruckbeiwert waagrecht und lotrecht]] · `_beiwerte`
- [[Erdwiderstand des Keils]] · `_gleitflaeche`
- [[Erdwiderstand über die Tiefe]] · `_verlauf`
- [[Erhöhter aktiver Erddruck über die Tiefe]] · `_verlauf`
- [[Keil mit ebener Gleitfläche]] · `_gleitflaeche`
- [[Resultierende des Erddrucks und ihr Angriffspunkt]] · `_resultierende`
- [[Ruhedruck über die Tiefe]] · `_verlauf`
- [[Ruhedruckbeiwert]] · `_beiwerte`
- [[Spannungen im Boden hinter der Wand]] · `_verlauf`
