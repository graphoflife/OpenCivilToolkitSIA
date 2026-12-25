---
erzeugt: 5a94cd1b6806
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.1.1.8"
---
> [!info] Normstelle
> SIA 265:2012, 6.1.1.8

*In der Herleitung: «Biegewiderstand des Restquerschnitts quer»*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{m,d}$ | Bemessungswert der Biegefestigkeit | N/mm² | Vorgabe |
| $b$ | – | mm | Zwischenwert |
| $A_{net}$ | – | mm² | [[Restquerschnitt eines Holzes mit Schlitzblechen]], [[Querschnitt eines genagelten Holzes]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{80\,\mathrm{mm} \cdot 13280\,\mathrm{mm}^{2}}{6} = 2.83\,\mathrm{kNm}
$$

## Gebraucht von

- [[Ausnützung, linear zusammengezählt]]

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._ausmitte|HolzImAnschluss._ausmitte]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Um die schwache Achse ist die Höhe des Rechtecks die Dicke der Lasche. Eine
doppelt so dicke Lasche trägt darum viermal so viel Quermoment, bei nur
doppeltem Hebelarm: dicker hilft.
