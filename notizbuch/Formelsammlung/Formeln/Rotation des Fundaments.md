---
erzeugt: f6c90d1c919c
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.4.1, (60)"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.4.1, (60)

*In der Herleitung: «Rotation in x, mit m\_sd/m\_Rd = 1»*

$$
\psi_x = 1.5 \cdot \frac{r_{sx}}{d_v} \cdot \frac{f_{yd}}{E_s}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $r_{sx}$ | – | m | [[Abstand bis zum Rand]] |
| $d_v$ | – | mm | [[Mittlere statische Höhe]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |
| $E_s$ | Elastizitätsmodul des Betonstahls | N/mm² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\psi_x = 1.5 \cdot \frac{r_{sx}}{d_v} \cdot \frac{f_{yd}}{E_s} = 1.5 \cdot \frac{1.3\,\mathrm{m}}{534\,\mathrm{mm}} \cdot \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 0.0079
$$

## Gebraucht von

- [[Massgebende Rotation]]

## Im Code

- [[opencivil.fundament.durchstanzen#_psi_schreiben|_psi_schreiben]]

## Themen

- [[Durchstanzen]]
- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Beim Durchstanzen ist das Einzelfundament eine Platte, die von der Stütze
bis zum Rand auskragt, belastet von der Pressung des Bodens. Je stärker es
sich an der Stütze verdreht, desto weiter öffnet sich der Schubriss und
desto weniger trägt der Beton ([[Beiwert k_r]]). Gerechnet wird je Richtung
nach (60), mit $m_{sd}/m_{Rd} = 1$ wie in Näherungsstufe 1
(SIA 262:2025, 4.3.6.4.1) und mit $r_s$ von der Achse bis zum Rand
([[Abstand bis zum Rand]]): am freien Rand ist das Moment null. Beides ist
nach Vorgabe, nicht nachgeschlagen.

Im Beispiel in x: $1.5 \cdot 1.3/0.534 \cdot 435/200000 = 0.0079$, in y
0.0067; die grössere gilt ([[Massgebende Rotation]]). Ein gedrungenes
Fundament, kurz und dick, verdreht sich wenig. Beim
[[Durchstanzen der Bodenplatte]] gilt dieselbe Rotation, nur mit der
[[Statische Höhe der Bodenplatte|statischen Höhe der Platte]].
