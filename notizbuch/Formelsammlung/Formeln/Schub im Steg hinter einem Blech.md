---
erzeugt: e026b21c683d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Längs zum Flansch»*

$$
\tau = \frac{V_{Ed}}{b_1 \cdot t_w}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $b_1$ | – | mm | [[Länge des Stegs hinter einem Blech]] |
| $t_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\tau = \frac{V_{Ed}}{b_1 \cdot t_w} = \frac{100\,\mathrm{kN}}{300\,\mathrm{mm} \cdot 6.5\,\mathrm{mm}} = 51.3\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einleitung#Blecheinleitung|Blecheinleitung._fliessen]]

## Themen

- [[Steg hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was das Blech längs zieht, muss aus dem Flansch in den Steg. Gerechnet ist es
ganz im Steg, obwohl ein Teil im Flansch bleibt.
