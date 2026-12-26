---
erzeugt: 844574feee85
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Breite, die im Knotenblech am Anfang des Rohrs trägt»*

$$
b_{eff} = 2 \cdot \min\left(\frac{H}{2} + l_S \cdot \tan 30^{\circ};\ c\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H$ | – | mm | Zwischenwert |
| $l_S$ | Länge jeder der vier Nähte am Rohr | mm | Vorgabe |
| $c$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  b_{eff} &= 2 \cdot \min\left(\frac{H}{2} + l_S \cdot \tan 30^{\circ};\ c\right) \\
  &= 2 \cdot \min\left(\frac{100\,\mathrm{mm}}{2} + 160\,\mathrm{mm} \cdot \tan 30^{\circ};\ 80\,\mathrm{mm}\right) \\
  &= 160\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.arten.rohr#Rohranschluss.form_schreiben|Rohranschluss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Kraft kommt über die Nähte allmählich ins Blech und breitet sich dabei aus,
unter etwa 30°. Am Anfang des Rohrs ist der Streifen am breitesten und die Kraft
voll da. Weiter als bis zum Rand des Blechs reicht er nicht.
