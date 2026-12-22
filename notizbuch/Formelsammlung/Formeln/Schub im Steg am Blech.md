---
erzeugt: ab56e47b94ee
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.4.1"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.4.1

*In der Herleitung: «Schub im Steg beidseits des Blechs»*

$$
V_{Rd} = 2 \cdot h_p \cdot t_s \cdot \frac{\tau_{y}}{\gamma_{M1}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $h_p$ | – | mm | Zwischenwert |
| $t_s$ | – | mm | Zwischenwert |
| $\tau_{y}$ | Fliessschubspannung | N/mm² | Vorgabe |
| $\gamma_{M1}$ | Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Rd} = 2 \cdot h_p \cdot t_s \cdot \frac{\tau_{y,\text{S355}}}{\gamma_{M1,\text{S355}}} = 2 \cdot 265\,\mathrm{mm} \cdot 10.2\,\mathrm{mm} \cdot \frac{205\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 1055.5\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise#Stegschub.fall|Stegschub.fall]]

## Themen

- [[Steg am Blech]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Steht das Blech auf einem Steg, verteilt er die Querkraft nach beiden Seiten:
es gibt zwei Schnitte, einen auf jeder Seite des Blechs und so hoch wie es.
