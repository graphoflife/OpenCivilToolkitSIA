---
erzeugt: e773f7a084bc
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.1.2"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.1.2

*In der Herleitung: «Rissmoment, je Meter»*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6}
$$

*In der Herleitung: «Rissmoment»*

$$
M_{r} = f_{ct,eff} \cdot \frac{B_y \cdot h^{2}}{6}
$$

*In der Herleitung: «Rissmoment»*

$$
M_{r} = f_{ct,eff} \cdot \frac{I}{z_u}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{ct,eff}$ | – | N/mm² | [[Wirksame Zugfestigkeit]] |
| $d_u$ | Dicke der Wand unten, an der Fussplatte | m | Vorgabe |
| $B_y$ | Länge der Sohle in y | m | Vorgabe |
| $h$ | Höhe des Fundaments an der Stütze oder Wand | m | Vorgabe |
| $I$ | – | m²·m² | Zwischenwert |
| $z_u$ | – | m | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6} = 2.76\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.3\,\mathrm{m}\right)^{2}}{6} = 41.4\,\mathrm{kNm}/\mathrm{m}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{r} = f_{ct,eff} \cdot \frac{B_y \cdot h^{2}}{6} = 2.64\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{2.2\,\mathrm{m} \cdot \left(0.6\,\mathrm{m}\right)^{2}}{6} = 348\,\mathrm{kNm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{r} = f_{ct,eff} \cdot \frac{I}{z_u} = 2.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{0.0707\,\mathrm{m}^{2}\,\mathrm{m}^{2}}{0.361\,\mathrm{m}} = 508.2\,\mathrm{kNm}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#rissmoment_schreiben|rissmoment_schreiben]]

## Themen

- [[Sprödes Versagen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Moment, bei dem der ungerissene Querschnitt am Anschnitt unten zu
reissen beginnt: die wirksame Zugfestigkeit mal das Widerstandsmoment der
gezogenen Unterseite. Es gehört zum [[Sprödes Versagen|spröden Versagen]]
(SIA 262:2025, 4.3.1.2): reisst der Beton, muss die Bewehrung mindestens
dieses Moment übernehmen, sonst bricht das Fundament ohne Vorwarnung.

Je Form eine Fassung: das Rechteck über die ganze Breite mit
$B_y \cdot h^2/6$; ein Querschnitt anderer Form – Trog, Anzug, Vertiefung
mit geneigten Seiten – mit $I/z_u$, wobei $z_u$ den Schwerpunkt über der
Unterkante misst; der Streifen je Meter mit $h^2/6$. Unter Biegung mindert
der [[Beiwert für die Dicke]] mit einem Drittel der Höhe. Im Beispiel:
$2.64\,\mathrm{N/mm^2} \cdot 2.2\,\mathrm{m} \cdot (0.6\,\mathrm{m})^2/6 = 348$ kNm.
