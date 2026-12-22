---
erzeugt: d8bff4264de9
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Raumlast des unbewehrten Betons»*

$$
\gamma_c = \rho_c \cdot g
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\rho_c$ | Dichte des Betons, unbewehrt | kg/m³ | Vorgabe |
| $g$ | Erdbeschleunigung | m/s² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\gamma_c = \rho_c \cdot g = 2400\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 24\,\mathrm{kN}/\mathrm{m}^{3}
$$

## Gebraucht von

- [[Gewicht einer Schwergewichtsmauer]]

## Im Code

- [[opencivil.stuetzmauer.herleitung#_gewichte|_gewichte]]

## Themen

- [[Stützmauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ohne Stahl ist Beton etwas leichter: 2400 statt 2500 kg/m³, mit $g$ = 10 m/s²
also 24 kN/m³. Weil hier das Gewicht die Mauer hält, wäre die Zahl des
Stahlbetons auf der unsicheren Seite.
