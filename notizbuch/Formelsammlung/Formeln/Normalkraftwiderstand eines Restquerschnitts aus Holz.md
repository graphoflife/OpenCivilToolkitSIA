---
erzeugt: 685a430690f2
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, 4.2.1.1, (6)", "SIA 265:2012, 4.2.4.1, (21)", "SIA 265:2012, 4.2.4.2, (22)"]
---
> [!info] Normstellen
> SIA 265:2012, 4.2.1.1, (6) · SIA 265:2012, 4.2.4.1, (21) · SIA 265:2012, 4.2.4.2, (22)

*In der Herleitung: «Zugwiderstand des Restquerschnitts»*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{t,0,d}$ | Bemessungswert der Zugfestigkeit in Faserrichtung | N/mm² | Vorgabe |
| $A_{net}$ | – | mm² | [[Restquerschnitt eines Holzes mit Schlitzblechen]], [[Querschnitt eines genagelten Holzes]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 30600\,\mathrm{mm}^{2} = 367.2\,\mathrm{kN}
$$

## Gebraucht von

- [[Ausnützung, linear zusammengezählt]]
- [[Druck und Biegung im Restquerschnitt aus Holz]]

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._normalspannung|HolzImAnschluss._normalspannung]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Schlitze und Löcher fallen weg, dazwischen zieht oder drückt das Holz
gleichmässig. Auf Zug gilt die kleinere Festigkeit, auf Druck die grössere; das
Knicken gehört zur Bemessung des Stabs, nicht des Anschlusses.
