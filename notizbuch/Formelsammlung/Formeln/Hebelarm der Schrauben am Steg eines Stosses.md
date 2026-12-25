---
erzeugt: af3423828e9a
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg»*

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

*In der Herleitung: «Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg»*

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $g$ | Fuge zwischen den beiden Trägern | mm | Vorgabe |
| $e_1$ | Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten | mm | Vorgabe |
| $m_w$ | Schrauben hintereinander am Steg, auf einer Seite des Stosses | – | Vorgabe |
| $p_1$ | Abstand der Schrauben hintereinander, am Flansch und am Steg | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = \frac{10\,\mathrm{mm}}{2} + 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 75\,\mathrm{mm}
$$

Mit den Zahlen aus dem Beispielprojekt:

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 70\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.profilstoss#Traegerstoss.form_schreiben|Traegerstoss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Querkraft wirkt in der Mitte des Stosses, die Schrauben sitzen daneben. Auf
diesem Weg macht sie ein Moment V · e_S, das die Schrauben am Steg zusätzlich
tragen. Je mehr Schrauben hintereinander, desto grösser wird er, aber auch der
Widerstand gegen das Moment.
