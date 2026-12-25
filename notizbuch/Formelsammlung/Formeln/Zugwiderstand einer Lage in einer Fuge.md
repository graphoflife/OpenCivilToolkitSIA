---
erzeugt: e84e14d2c00c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Was eine Lage zieht»*

$$
Z_{Rd} = A_{s,1} \cdot f_{s,F}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{s,1}$ | – | mm² | [[Stahlquerschnitt einer Lage]] |
| $f_{s,F}$ | – | N/mm² | [[Zugfestigkeit der Stäbe in einer Fuge]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
Z_{Rd} = A_{s,1} \cdot f_{s,F} = 1340\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2} = 466.2\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuge#Fugenmoment|Fugenmoment._zug]]

## Themen

- [[Normalkraft und Moment in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ohne Druck in der Fuge begrenzt nur der Stahl, was eine Lage zieht.
