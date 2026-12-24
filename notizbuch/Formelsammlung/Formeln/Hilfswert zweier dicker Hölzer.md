---
erzeugt: 8947b71ebb24
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, Tabelle 41, (120)", "SIA 265:2012, Tabelle 41, (124)"]
---
> [!info] Normstellen
> SIA 265:2012, Tabelle 41, (120) · SIA 265:2012, Tabelle 41, (124)

*In der Herleitung: «Hilfswert, wenn beide Hölzer dick genug sind»*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\beta_f$ | – | – | [[Verhältnis der Lochleibungsfestigkeiten zweier Hölzer]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}} = \sqrt{\frac{4 \cdot 1}{1 + 1}} = 1.414
$$

## Gebraucht von

- [[Hilfswert eines Mittelholzes an Holz]]
- [[Hilfswert eines Seitenholzes an Holz]]

## Im Code

- [[opencivil.verbindungen.mittel.holz_an_holz#Holztrag.hilfswerte_schreiben|Holztrag.hilfswerte_schreiben]]

## Themen

- [[Bolzen im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Sind beide Hölzer dick, biegt sich der Bolzen auf jeder Seite der Fuge einmal:
zwei Fliessgelenke. Dann kommt es auf die Dicken nicht mehr an, nur noch auf das
Verhältnis der beiden Hölzer. Bei gleichem Holz ist der Hilfswert $\sqrt{2}$;
mit einem Blech, das den Bolzen einspannt, wären es 2.
