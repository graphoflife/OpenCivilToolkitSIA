---
erzeugt: dab682f37624
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, 4.2.3.1, (14)", "SIA 265:2012, 4.2.4.1, (21)", "SIA 265:2012, 4.2.4.2, (22)"]
---
> [!info] Normstellen
> SIA 265:2012, 4.2.3.1, (14) · SIA 265:2012, 4.2.4.1, (21) · SIA 265:2012, 4.2.4.2, (22)

*In der Herleitung: «Biegewiderstand des Restquerschnitts»*

$$
M_{Rd} = \eta_w \cdot f_{m,d} \cdot W_{net}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{m,d}$ | Bemessungswert der Biegefestigkeit | N/mm² | Vorgabe |
| $W_{net}$ | – | cm³ | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{Rd} = \eta_w \cdot f_{m,d,\text{GL24h}} \cdot W_{net} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1314.1\,\mathrm{cm}^{3} = 21.03\,\mathrm{kNm}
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

Elastisch, mit dem Widerstandsmoment ohne Schlitze und Löcher. Sitzen die
Stabdübel nicht in der Mitte, liegt der Schwerpunkt des Restquerschnitts neben
der Achse; das Moment wird dann auf ihn umgerechnet.
