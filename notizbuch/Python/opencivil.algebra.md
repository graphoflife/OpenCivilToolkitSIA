---
erzeugt: cea2f76fb709
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/__init__.py
> genau rechnen, ohne Rundung und ohne fremde Pakete.
> Paket [[opencivil]] · [Quelltext](../../opencivil/algebra/__init__.py)

## VERANTWORTUNG

Das Balkensystem analytisch gibt Formeln statt Zahlen: `qL²/8` statt
`12.5 kNm`. Dafuer rechnet es genau, mit Bruechen, Quadratwurzeln und
Polynomen in den Zeichen, die allgemein bleiben. Fremde Pakete wie sympy
gibt es nicht (Arbeitsweise); was es braucht, steht hier, eins auf dem
anderen:

- [[opencivil.algebra.zahl|zahl]]: Brueche und Quadratwurzeln, `3/2 + √2/4`;
- [[opencivil.algebra.polynom|polynom]]: Polynome in mehreren Veraenderlichen,
  mit genauem Teilen und groesstem gemeinsamem Teiler;
- [[opencivil.algebra.quotient|quotient]]: Brueche zweier Polynome, immer
  gekuerzt, mit Grenzwert und sicherem Vorzeichen;
- [[opencivil.algebra.nullstellen|nullstellen]]: wo ein Polynom in einer
  Veraenderlichen null wird – genau, wo es geht, sonst eingeschlossen;
- [[opencivil.algebra.gauss|gauss]]: lineare Gleichungen mit solchen Bruechen.

Nichts hier weiss von Staeben oder Lasten.

## Module

- [[opencivil.algebra.gauss]] – lineare Gleichungen mit Polynomen, genau.
- [[opencivil.algebra.nullstellen]] – wo ein Polynom in einer Veraenderlichen null wird.
- [[opencivil.algebra.polynom]] – Polynome in mehreren Veraenderlichen, exakt.
- [[opencivil.algebra.quotient]] – Brueche zweier Polynome, immer gekuerzt.
- [[opencivil.algebra.text]] – eine genaue Zahl als Text, und zurueck.
- [[opencivil.algebra.zahl]] – exakte Zahlen: Brueche und Quadratwurzeln.

## Braucht

- [[opencivil.algebra.gauss]]
- [[opencivil.algebra.nullstellen]]
- [[opencivil.algebra.polynom]]
- [[opencivil.algebra.quotient]]
- [[opencivil.algebra.zahl]]

## Gebraucht von

- [[opencivil.analytisch.darstellung]]
- [[opencivil.analytisch.extremwerte]]
- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.analytisch.verlauf]]
- [[opencivil.web.analytischdaten]]
