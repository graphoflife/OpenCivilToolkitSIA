---
erzeugt: 34fd95c13a75
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.4.1"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.4.1

*In der Herleitung: «Schub in der Wand auf beiden Seiten der Naht»*

$$
V_{Rd} = 2 \cdot \ell \cdot t \cdot \frac{\tau_{y}}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\ell$ | – | mm | Zwischenwert |
| $t$ | – | mm | Zwischenwert |
| $\tau_{y}$ | Fliessschubspannung | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Rd} = 2 \cdot \ell \cdot t \cdot \frac{\tau_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} = 2 \cdot 200\,\mathrm{mm} \cdot 9\,\mathrm{mm} \cdot \frac{205\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 702.9\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieeinleitung|Freieeinleitung._schub]]

## Themen

- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zieht ein Blech längs an einer Wand, muss die Kraft auf beiden Seiten der Naht
aus ihr hinaus. Dort wird die Wand geschert, auf der Länge des Blechs und
zweimal in ihrer Dicke. Ist die Wand dünner als das Blech, zählt das vor der
Naht.
