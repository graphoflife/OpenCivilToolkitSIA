---
erzeugt: 04a403ad4e50
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Teil des Moments, der durch den Steg geht»*

$$
\kappa_M = \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_w$ | – | mm | Zwischenwert |
| $h_w$ | – | mm | Zwischenwert |
| $b$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |
| $z$ | – | mm | [[Hebelarm der Flansche]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  \kappa_M &= \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2} \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12}{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12 + 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2} / 2} \\
  &= 0.16
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.profilstoss#Traegerstoss.form_schreiben|Traegerstoss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Beide Teile machen dieselbe Krümmung mit, darum teilen sie sich das Moment nach
ihren Trägheitsmomenten: der Steg als Rechteck, die Flansche als zwei Flächen im
Abstand z/2 von der Achse. Bei einem IPE trägt der Steg etwa 15 bis 20 %, bei
einem breiten HEB oft weniger als 10 %. Die Ausrundungen sind weggelassen.
