---
erzeugt: e101ee4ef90c
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Wie hoch der gedrückte Streifen ist»*

$$
y = D - \sqrt{\left(D\right)^{2} - \frac{2 \cdot \left(M_{Ed} - N_{Ed} \cdot p / 2\right)}{b_c \cdot f_{cd}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $D$ | – | mm | [[Grösster Hebelarm an einer Ankerplatte]] |
| $M_{Ed}$ | – | kNm | [[Moment an einer Ankerplatte]] |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $p$ | Abstand der zwei Reihen | mm | Vorgabe |
| $b_c$ | – | mm | Zwischenwert |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  y &= D - \sqrt{\left(D\right)^{2} - \frac{2 \cdot \left(M_{Ed} - N_{Ed} \cdot p / 2\right)}{b_c \cdot f_{cd}}} \\
  &= 210\,\mathrm{mm} - \sqrt{\left(210\,\mathrm{mm}\right)^{2} - \frac{2 \cdot \left(4.8\,\mathrm{kNm} - 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} / 2\right)}{107\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 7.2\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Druck unter einer Ankerplatte]]

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#druck_schreiben|druck_schreiben]]

## Themen

- [[Druck unter der Ankerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Um die gezogenen Bolzen gedreht, muss der Druck das Moment aus V aufnehmen,
weniger das, was N mit dem halben Abstand der Reihen selbst zurückdreht. Daraus
folgt die Höhe des Streifens, wie bei der Druckzone eines Querschnitts.
