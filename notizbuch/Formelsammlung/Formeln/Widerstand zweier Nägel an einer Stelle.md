---
erzeugt: 2b308335fc54
art: formel
tags: [formel]
normstelle: "SIA 265:2012, 6.4.1.2, (98)"
---
> [!info] Normstelle
> SIA 265:2012, 6.4.1.2, (98)

*In der Herleitung: «Widerstand einer Stelle: zwei Nägel, von jeder Seite einer»*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d}
$$

*In der Herleitung: «Widerstand einer Stelle: zwei Nägel, von jeder Seite einer»*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot k_s \cdot R_{\alpha,d}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_w$ | Beiwert der Holzfeuchte | – | Vorgabe |
| $k_{red}$ | – | – | [[Beiwert mehrerer Stabdübel hintereinander]] |
| $R_{0,d}$ | – | N | [[Widerstand eines Nagels längs der Faser]], [[Widerstand eines vorgebohrten Nagels längs der Faser]] |
| $k_s$ | – | – | [[Beiwert der Einschlagtiefe]] |
| $R_{\alpha,d}$ | – | N | [[Widerstand eines Nagels schräg zur Faser]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d} = 2 \cdot 1 \cdot 0.871 \cdot 1700\,\mathrm{N} = 2.96\,\mathrm{kN}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot k_s \cdot R_{\alpha,d} = 2 \cdot 0.8 \cdot 0.994 \cdot 0.931 \cdot 1311\,\mathrm{N} = 1.94\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.mittel.nagel#nageltrag_schreiben|nageltrag_schreiben]]

## Themen

- [[Nägel im Holz]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

An jeder Stelle steckt von beiden Seiten ein Nagel, darum die 2. $\eta$ bringt
Feuchte und Dauer der Einwirkung, $k_{red}$ den Abzug für mehrere Nägel
hintereinander: die ersten bekommen mehr als die mittleren.

Die Werte der Tabelle sind schon Bemessungswerte.
