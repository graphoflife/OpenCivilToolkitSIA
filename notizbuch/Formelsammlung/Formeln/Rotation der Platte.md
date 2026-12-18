---
erzeugt: 7bae0a8c0713
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.4.1, (60)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.4.1, (60)

*In der Herleitung: «Rotation der Platte, mit m\_sd/m\_Rd = 1»*

$$
\psi = 1.5 \cdot \frac{r_s}{d_P} \cdot \frac{f_{yd}}{E_s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $r_s$ | – | m | [[Abstand zum Momentennullpunkt]] |
| $d_P$ | – | mm | [[Statische Höhe der Bodenplatte]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |
| $E_s$ | Elastizitätsmodul des Betonstahls | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\psi = 1.5 \cdot \frac{r_s}{d_P} \cdot \frac{f_{yd}}{E_s} = 1.5 \cdot \frac{0.88\,\mathrm{m}}{238\,\mathrm{mm}} \cdot \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 0.0121
$$

## Gebraucht von

- [[Beiwert k_r]]

## Im Code

- [[opencivil.fundament.durchstanzen#DurchstanzenPlatte.ein_teil|DurchstanzenPlatte.ein_teil]]

## Themen

- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wie stark sich die Bodenplatte um die Vertiefung verdreht, bestimmt, wie
weit sich ihr Schubriss öffnet und wie viel Querkraft der Beton dort noch
überträgt ([[Beiwert k_r]]). Gerechnet wird nach (60) mit
$m_{sd}/m_{Rd} = 1$, als flösse die Bewehrung der Platte
(SIA 262:2025, 4.3.6.4.1). Den Abstand zum Momentennullpunkt schätzt das
Werkzeug aus der Einzugsfläche, $r_s = 0.22 \cdot \sqrt{A_E}$, wie
$0.22 \cdot l$ in den Näherungsstufen 1 und 2 (SIA 262:2025, 4.3.6.4.4):
bei einem quadratischen Raster ist $\sqrt{A_E}$ gerade die Spannweite.
Beides ist nach Vorgabe, nicht nachgeschlagen.

Im Beispiel: $r_s = 0.22 \cdot 4\,\mathrm{m} = 0.88$ m und $d_P = 238$ mm
geben $\psi = 1.5 \cdot 0.88/0.238 \cdot 435/200000 = 0.0121$.
