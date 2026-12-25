---
erzeugt: 2b1116d7066d
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

$$
V_{S,1} = \frac{V_{Kn,Ed}}{V_{Rd}} \cdot \frac{\Delta V_{st,Rd}}{n_S}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Kn,Ed}$ | – | kN | [[Schub im Schubfeld eines Rahmenknotens]] |
| $V_{Rd}$ | – | kN | Zwischenwert |
| $\Delta V_{st,Rd}$ | – | kN | Zwischenwert |
| $n_S$ | – | – | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{S,1} = \frac{V_{Kn,Ed}}{V_{Rd}} \cdot \frac{\Delta V_{st,Rd}}{n_S} = \frac{326.1\,\mathrm{kN}}{556.1\,\mathrm{kN}} \cdot \frac{203\,\mathrm{kN}}{1} = 119.1\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#Stegblechnaht.am_knoten|Stegblechnaht.am_knoten]]

## Themen

- [[Naht der Stegbleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steg und Bleche teilen sich den Schub nach ihrem Widerstand. Im Blech ist er
überall gleich gross; darum bekommt jeder Rand dieselbe Kraft je Länge.
