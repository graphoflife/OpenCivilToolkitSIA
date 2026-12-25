---
erzeugt: 77ab3422f96f
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 4.2.5.1, (23)"
---
> [!info] Normstelle
> SIA 265:2012, 4.2.5.1, (23)

*In der Herleitung: «Schubwiderstand des Restquerschnitts»*

$$
V_{Rd} = \frac{\eta_w \cdot f_{v,d} \cdot A_{net}}{1.5}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $f_{v,d}$ | Bemessungswert der Schubfestigkeit | N/mm² | Vorgabe |
| $A_{net}$ | – | mm² | [[Restquerschnitt eines Holzes mit Schlitzblechen]], [[Querschnitt eines genagelten Holzes]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Rd} = \frac{\eta_w \cdot f_{v,d,\text{GL24h}} \cdot A_{net}}{1.5} = \frac{1 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 27560\,\mathrm{mm}^{2}}{1.5} = 33.1\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_holz#HolzImAnschluss._schub|HolzImAnschluss._schub]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Rechteck ist der Schub in der Mitte anderthalbmal so gross wie im Mittel;
daher die 1.5. Zwischen den Stabdübeln kann die Querkraft grösser sein als
$V_{Ed}$: aus dem Moment ziehen die einen nach oben, die anderen nach unten.
Verglichen wird die grösste.
