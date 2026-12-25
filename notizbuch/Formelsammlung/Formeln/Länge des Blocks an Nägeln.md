---
erzeugt: 1cc8ea50a92b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Seine Länge bis zum Hirnholz, neben den Nägeln»*

$$
l_n = a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_3$ | Von der vordersten Spalte bis zum Hirnholz | mm | Vorgabe |
| $n_2$ | Hintereinander, längs der Faser | – | Vorgabe |
| $a_1$ | Abstand untereinander, längs der Faser | mm | Vorgabe |
| $d$ | Durchmesser der Stifte | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

## Gebraucht von

- [[Ausreissen genagelter Blöcke aus Brettschichtholz, auf Abscheren]]
- [[Ausreissen genagelter Blöcke aus Vollholz, auf Abscheren]]

## Im Code

- [[opencivil.verbindungen.nachweise_nagel#GenageltesHolz._block|GenageltesHolz._block]]

## Themen

- [[Holz im Anschluss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Entlang der Flanken reicht der Block von der hintersten Nagelreihe bis zum
Hirnholz. Die Nägel, die in dieser Linie stecken, fehlen.
