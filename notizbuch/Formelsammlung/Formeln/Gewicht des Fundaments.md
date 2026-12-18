---
erzeugt: 3f6c2ed16722
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
G_F = \rho_{sb} \cdot g \cdot V_F
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\rho_{sb}$ | Dichte des Stahlbetons | kg/m³ | Vorgabe |
| $g$ | Erdbeschleunigung | m/s² | Vorgabe |
| $V_F$ | – | m³ | [[Volumen]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
G_F = \rho_{sb} \cdot g \cdot V_F = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 3.432\,\mathrm{m}^{3} = 85.8\,\mathrm{kN}
$$

## Gebraucht von

- [[Gewicht an der Sohle]]

## Im Code

- [[opencivil.fundament.herleitung#gewicht_schreiben|gewicht_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Eigengewicht des Betons: Volumen mal Rohdichte mal Erdbeschleunigung. Das
Werkzeug rechnet mit $g = 10\,\mathrm{m/s^2}$ (nach Vorgabe des Benutzers);
Stahlbeton mit 2500 kg/m³ wiegt damit 25 kN/m³. Im Beispiel hat der Quader
3.432 m³ und wiegt 85.8 kN; beim Streifen ist $V_F$ der Querschnitt, und das
Gewicht gilt je Meter.

Das [[Volumen]] folgt der Form: Quader, Trog mit geneigten Seiten, Anzug mit
fallender Oberseite oder Vertiefung einer Bodenplatte samt der Platte darüber.
Mit der Auflast zusammen gibt $G_F$ das [[Gewicht an der Sohle]].
