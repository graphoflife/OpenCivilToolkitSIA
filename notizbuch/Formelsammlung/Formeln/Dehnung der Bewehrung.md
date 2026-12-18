---
erzeugt: 3324d1140f17
art: formel
tags: [formel]
normstelle: ["SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6", "SIA 262:2025, 4.3.3.2.2, (38)"]
---
> [!info] Normstellen
> SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6 · SIA 262:2025, 4.3.3.2.2, (38)

*In der Herleitung: «Dehnung der Bewehrung»*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}}
$$

*In der Herleitung: «Dehnung der Bewehrung, Näherungsstufe 1»*

$$
\varepsilon_v = \frac{f_{yd}}{E_s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |
| $E_s$ | Elastizitätsmodul des Betonstahls | N/mm² | Vorgabe |
| $m_{Ed}$ | – | kNm/m | Zwischenwert |
| $m_{Rd}$ | – | kNm/m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{99.7\,\mathrm{kNm}/\mathrm{m}}{307.4\,\mathrm{kNm}/\mathrm{m}} = 0.71\,\text{‰}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\varepsilon_v = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.17\,\text{‰}
$$

## Im Code

- [[opencivil.fundament.querkraft#Querkraft._dehnung|Querkraft._dehnung]]
- [[opencivil.fundament.querkraft#QuerkraftPlatte.ein_teil|QuerkraftPlatte.ein_teil]]

## Themen

- [[Querkraft]]
- [[Querkraft der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie viel Querkraft ein Bauteil ohne Bügel trägt, hängt von der Breite des
Schubrisses ab, und die wächst mit der Dehnung der Biegebewehrung. Die Norm
schätzt sie aus dem Moment am Schnitt: bis zur Fliessdehnung $f_{yd}/E_s$, im
Verhältnis $m_{Ed}/m_{Rd}$ (SIA 262:2025, 4.3.3.2.2, (39)). Im Beispiel 2.17 ‰
mal 99.7/307.4, also 0.71 ‰. Das Fundament hat keine Normalkraft, das
Dekompressionsmoment ist null. Übersteigt das Moment den Widerstand, gilt fest
das 1.5-fache der Fliessdehnung (4.3.3.2.3, (41)).

Für die Querkraft der Bodenplatte neben einem Streifen rechnet das Werkzeug
ohne Moment, mit der vollen Fliessdehnung $f_{yd}/E_s$ wie in Näherungsstufe 1
(4.3.3.2.2, (38)) – nach Vorgabe, nicht nachgeschlagen.
