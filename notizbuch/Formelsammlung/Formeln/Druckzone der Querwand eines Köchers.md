---
erzeugt: dd895dc30dc1
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Gedrückte Dicke der Querwand innen»*

$$
x = \frac{A_s \cdot f_{yd}}{\frac{t}{3} \cdot f_{cd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_s$ | – | mm² | [[Stahlquerschnitt eines Zugbands]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |
| $t$ | Wie tief die Stütze im Köcher steckt | mm | Vorgabe |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
x = \frac{A_s \cdot f_{yd}}{\frac{t}{3} \cdot f_{cd}} = \frac{616\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{\frac{950\,\mathrm{mm}}{3} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 42.3\,\mathrm{mm}
$$

## Gebraucht von

- [[Biegewiderstand der Querwand eines Köchers]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Querwand.im_koecher|Querwand.im_koecher]]

## Themen

- [[Biegung der Querwand]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

So dick muss der Beton innen drücken, damit er dem Zug der Ringe das
Gleichgewicht hält. Er tut es auf der Höhe, auf der die Stütze oben anliegt.
