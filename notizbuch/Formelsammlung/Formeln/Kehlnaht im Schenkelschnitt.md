---
erzeugt: 0265a01c26ae
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.3.2.2, (88)"
---
> [!info] Normstelle
> SIA 263:2013, 6.3.2.2, (88)

*In der Herleitung: «Widerstand einer Kehlnaht je Länge, Schenkelschnitt»*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a$ | Dicke der Kehlnaht, auf jeder Seite des Blechs | mm | Vorgabe, Zwischenwert |
| $f_y$ | Streckgrenze | N/mm² | Vorgabe |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 2249\,\mathrm{N}/\mathrm{mm}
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

Der Schnitt entlang des Schenkels, zwischen Naht und Blech: dort begrenzt der
Stahl, nicht das Schweissgut. Der Schenkel ist bei einer gleichschenkligen Naht
$\sqrt{2}$-mal so lang wie $a$. In S235 ist dieser Schnitt der schwächere, in
S355 der [[Kehlnaht im Wurzelschnitt|Wurzelschnitt]].
