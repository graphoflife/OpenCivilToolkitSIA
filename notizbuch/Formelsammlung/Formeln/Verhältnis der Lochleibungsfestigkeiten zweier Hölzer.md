---
erzeugt: a6ab957db866
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, Tabelle 41, (120)", "SIA 265:2012, Tabelle 41, (124)"]
---
> [!info] Normstellen
> SIA 265:2012, Tabelle 41, (120) · SIA 265:2012, Tabelle 41, (124)

*In der Herleitung: «Mittelholz zu Seitenholz»*

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{h,2,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |
| $f_{h,1,0,k}$ | – | N/mm² | [[Lochleibungsfestigkeit längs der Faser]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}} = \frac{26.17\,\mathrm{N}/\mathrm{mm}^{2}}{26.17\,\mathrm{N}/\mathrm{mm}^{2}} = 1
$$

## Gebraucht von

- [[Hilfswert zweier dicker Hölzer]]
- [[Mittelholz an Holz, volle Dicke]]
- [[Seitenholz an Holz, ab dem der Stift sich biegt]]
- [[Seitenholz an Holz, volle Dicke]]
- [[Zweites Holz an Holz, volle Dicke]]

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Holztrag.hilfswerte_schreiben|Holztrag.hilfswerte_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Bolzen, der von einem Holz ins andere geht, drückt auf beide. Ist das eine
fester, trägt es auf einer kürzeren Länge. $\beta_f$ sagt, um wie viel, und
steuert, wo sich der Bolzen biegt. Bei gleichem Holz ist es eins.
