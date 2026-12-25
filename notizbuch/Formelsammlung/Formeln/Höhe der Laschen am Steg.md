---
erzeugt: f8ba81c8c758
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $n_w$ | Schrauben übereinander am Steg | – | Vorgabe |
| $p_z$ | Abstand der Schrauben am Steg übereinander | mm | Vorgabe |
| $e_1$ | Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1 = \left(3 - 1\right) \cdot 70\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 220\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.profilstoss#Traegerstoss.form_schreiben|Traegerstoss.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schrauben übereinander und oben und unten ein Randabstand. Die Laschen
müssen zwischen die Ausrundungen des Trägers passen, sonst liegen sie nicht am
Steg an.
