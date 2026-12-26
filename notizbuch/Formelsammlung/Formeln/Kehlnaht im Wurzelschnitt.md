---
erzeugt: 8d0a830c1c53
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.3.2.2, (87)"
---
> [!info] Normstelle
> SIA 263:2013, 6.3.2.2, (87)

*In der Herleitung: «Widerstand einer Kehlnaht je Länge, Wurzelschnitt»*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a$ | Dicke der Kehlnaht, auf jeder Seite des Blechs | mm | Vorgabe, Zwischenwert |
| $f_{uE}$ | Zugfestigkeit des Schweissguts | N/mm² | Vorgabe |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1714\,\mathrm{N}/\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.mittel.kehlnaht#widerstand_schreiben|widerstand_schreiben]]

## Themen

- [[Kehlnaht]]
- [[Kehlnähte am Fuss]]
- [[Kehlnaht am Flansch]]
- [[Kehlnaht am Steg]]
- [[Nähte am Rohr]]
- [[Kehlnähte]]
- [[Nähte der Rippen]]
- [[Naht der Stegbleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der kürzeste Weg durch die Naht hat die Dicke $a$, und dort begrenzt das
Schweissgut. Die Norm unterscheidet nicht, ob die Kraft längs oder quer wirkt;
das ist einfach und auf der sicheren Seite.
