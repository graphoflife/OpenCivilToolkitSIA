---
erzeugt: 9186e79712fd
art: formel
tags: [formel]
normstelle: "SIA 267:2013, 5.3.2.1, (5)"
---
> [!info] Normstelle
> SIA 267:2013, 5.3.2.1, (5)

*In der Herleitung: «Reibungswinkel des Gleitkörpers, ohne den Teil des örtlichen Abscherens»*

$$
\varphi_{Gl} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varphi'_k$ | Reibungswinkel, charakteristisch | ° | Zwischenwert |
| $\gamma_{\varphi}$ | Partialfaktor des Reibungswinkels | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\varphi_{Gl} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

## Im Code

- [[opencivil.geotechnik.grundbruch#Grundbruch._winkel_des_gleitkoerpers|Grundbruch._winkel_des_gleitkoerpers]]

## Themen

- [[Grundbruch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Beim örtlichen Abscheren rechnet die Tragfähigkeitsformel mit zwei
Dritteln des Reibungswinkels ([[Reibungswinkel für örtliches Abscheren]]).
Wie gross der Gleitkörper ist und wie weit das Grundwasser in ihn reicht,
misst hier der ganze Bemessungswert: der Körper ist damit grösser, und das
Grundwasser zählt eher – auf der sicheren Seite. Das Buch sagt dazu nichts
(nach Vorgabe, nicht nachgeschlagen). Ohne örtliches Abscheren ist
$\varphi_{Gl}$ der [[Bemessungswert des Reibungswinkels]].
