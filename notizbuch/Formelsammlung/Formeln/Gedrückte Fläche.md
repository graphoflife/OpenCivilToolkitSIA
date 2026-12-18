---
erzeugt: 7beb6666bfcb
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.5, Figur 12"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.5, Figur 12

$$
A_c = \frac{F_s}{f_{cd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_s$ | – | kN | [[Zugkraft der Bewehrung]] |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_c = \frac{F_s}{f_{cd}} = \frac{1282.1\,\mathrm{kN}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 0.0641\,\mathrm{m}^{2}
$$

## Im Code

- [[opencivil.fundament.gemeinsam#biegewiderstand_schreiben|biegewiderstand_schreiben]]

## Themen

- [[Biegung]]
- [[Sprödes Versagen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ist der Querschnitt am Schnitt kein Rechteck – beim Anzug fällt die Oberseite
zu den Rändern hin, beim Trog ist er oben breiter –, lässt sich die Tiefe des
Spannungsblocks nicht einfach aus der Breite rechnen. Das Werkzeug fragt darum
zuerst, wie viel Beton unter $f_{cd}$ die Zugkraft der Bewehrung aufwiegt:
$A_c = F_s/f_{cd}$, im Beispiel
$1282.1\,\mathrm{kN}/20\,\mathrm{N/mm^2} = 0.0641\,\mathrm{m^2}$. Dann sucht
es die Tiefe $a$, bis zu der der Querschnitt vom gedrückten Rand her genau
diese Fläche hat (SIA 262:2025, 4.2.1.5, Figur 12).

Der Hebelarm misst dann bis zum Schwerpunkt dieser Fläche statt bis $a/2$; für
die obere Bewehrung gilt dasselbe von unten. Nicht zu verwechseln mit der
gedrückten Fläche der Sohle, wenn die Fuge klafft.
