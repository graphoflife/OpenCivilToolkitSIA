---
erzeugt: 5d795aa6e0b3
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Länge der Laschen am Flansch»*

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g
$$

*In der Herleitung: «Länge der Laschen am Flansch»*

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_f$ | Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite | – | Vorgabe |
| $p_1$ | Abstand der Schrauben hintereinander, am Flansch und am Steg | mm | Vorgabe |
| $e_1$ | Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten | mm | Vorgabe |
| $g$ | Fuge zwischen den beiden Trägern | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  L_f &= 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g \\
  &= 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} + 10\,\mathrm{mm} \\
  &= 410\,\mathrm{mm}
\end{aligned}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 = 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} = 400\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.profilstoss#Traegerstoss.form_schreiben|Traegerstoss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Auf jeder Seite die Schrauben und zwei Randabstände, einer zum Ende des Trägers,
einer zum Ende der Lasche; dazwischen die Fuge.
