---
erzeugt: 75dab614db40
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So steil steht die Strebe in den Längswänden»*

$$
\tan\alpha = \frac{\frac{2}{3} \cdot t}{0.85 \cdot a_0 - \frac{d_w}{2}}
$$

*In der Herleitung: «So steil steht die Strebe in den Längswänden»*

$$
\tan\alpha = \frac{\frac{5}{6} \cdot t}{0.85 \cdot a_0 - \frac{d_w}{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t$ | Wie tief die Stütze im Köcher steckt | mm | Vorgabe |
| $a_0$ | – | mm | [[Äussere Länge eines Köchers]] |
| $d_w$ | Dicke der Wände des Köchers | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\tan\alpha = \frac{\frac{2}{3} \cdot t}{0.85 \cdot a_0 - \frac{d_w}{2}} = \frac{\frac{2}{3} \cdot 950\,\mathrm{mm}}{0.85 \cdot 1050\,\mathrm{mm} - \frac{250\,\mathrm{mm}}{2}} = 0.825
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\tan\alpha = \frac{\frac{5}{6} \cdot t}{0.85 \cdot a_0 - \frac{d_w}{2}} = \frac{\frac{5}{6} \cdot 750\,\mathrm{mm}}{0.85 \cdot 1050\,\mathrm{mm} - \frac{250\,\mathrm{mm}}{2}} = 0.814
$$

## Gebraucht von

- [[Senkrechter Zug in einem Köcher]]
- [[Winkel der Strebe in einem Köcher]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#neigung_schreiben|neigung_schreiben]]

## Themen

- [[Strebe in den Längswänden]]
- [[Senkrechte Stäbe des Köchers]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Strebe geht von der Mitte des oberen Drucks zur gedrückten Seite des Köchers
unten. Hoch ist sie so viel wie der Abstand der zwei Kräfte der Stütze; breit so
viel, wie die senkrechten Stäbe von der gedrückten Seite entfernt sind.
