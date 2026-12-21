---
erzeugt: e3955d8666f3
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/qakatalog.py
> was die Masken der Querschnittsanalyse brauchen.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/qakatalog.py)

## VERANTWORTUNG

Der Teil des Katalogs ([[opencivil.web.katalogdaten]]), der nur die
Querschnittsanalyse angeht: die Stellungen ihrer Schalter und ihre Vorlagen.
Er haengt an keinem Projekt.

## Inhalt

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Wahlmoeglichkeiten der Querschnittsanalyse, mit Beschriftung.


## Konstanten

- `WERKSTOFFSAETZE = stellungen(Werkstoffsatz, kurz=lambda s: s.kurz)` – Die Wertesaetze und Betongesetze mit Beschriftung – dieselben in der Querschnittsanalyse und in jeder Spannung-Dehnung-Analyse. `kurz` fuer die Karte einer Analyse, in der die lange nicht Platz hat. Die Woerter stehen beim Wertesatz selbst.
- `_VERSCHMIERUNGEN = {'flaeche': (T('Stahlfläche'), T('Die Stahlfläche der ganzen Linie, v…` – Wie die Angaben einer verschmierten Stablinie heissen: kurz im Schalter, lang in seinem Titel – je Angabe, die die Beschreibung kennt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.material.holz]]
- [[opencivil.material.spannstahl]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.querschnitt.bauweise]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.profilblech]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.querschnitt.zugseite]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.verbund.blechdecke]]
- [[opencivil.verbund.duebel]]
- [[opencivil.web.anzeige]]
- [[opencivil.web.diagrammdaten]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
