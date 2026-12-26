---
erzeugt: 9a3cfac5cb25
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Längs zum Flansch»*

$$
\tau = \frac{V_{Ed}}{b_w \cdot t_w}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $b_w$ | – | mm | [[Länge des Stegs hinter einem Blech am freien Knoten]] |
| $t_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\tau = \frac{V_{Ed}}{b_w \cdot t_w} = \frac{103.2\,\mathrm{kN}}{550\,\mathrm{mm} \cdot 9\,\mathrm{mm}} = 20.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freieeinleitung|Freieeinleitung._fliessen]]

## Themen

- [[Wand hinter einem Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Was das Blech längs zum Flansch gibt, geht als Schub in den Steg. Auf der kurzen
Länge hinter dem Blech wird er gleichmässig angenommen.
