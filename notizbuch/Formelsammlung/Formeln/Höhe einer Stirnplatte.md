---
erzeugt: 021b61ae06d7
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Höhe der Platte»*

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_1$ | Schrauben übereinander, je Seite des Stegs | – | Vorgabe |
| $p_1$ | Abstand der Schrauben übereinander | mm | Vorgabe |
| $e_1$ | Randabstand in der Platte oben und unten | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.stirnplatte#Stirnplatte.form_schreiben|Stirnplatte.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Platte ist so hoch, wie die Schrauben übereinander mit ihren Randabständen
es brauchen. Sie bleibt zwischen den Flanschen des Trägers und berührt sie
nicht: nur so kann sich der Träger verdrehen, und der Anschluss trägt kein
nennenswertes Moment.
