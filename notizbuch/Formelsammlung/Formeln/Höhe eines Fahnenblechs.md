---
erzeugt: e52a96e5d0aa
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Höhe des Blechs»*

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_1$ | Schrauben übereinander | – | Vorgabe |
| $p_1$ | Abstand der Schrauben übereinander | mm | Vorgabe |
| $e_1$ | Randabstand im Blech oben und unten | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.fahnenblech#Fahnenblech.form_schreiben|Fahnenblech.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Blech ist so hoch, wie die Schrauben mit ihren Abständen es brauchen. Es
muss im geraden Teil des Stegs Platz haben, zwischen den Ausrundungen.
