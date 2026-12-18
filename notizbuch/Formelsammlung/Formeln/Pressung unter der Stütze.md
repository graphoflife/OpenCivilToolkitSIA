---
erzeugt: ed70b9142cfc
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
\sigma_c = \frac{N_d}{A_{c0}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_d$ | – | kN | Zwischenwert |
| $A_{c0}$ | – | m² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_c = \frac{N_d}{A_{c0}} = \frac{800\,\mathrm{kN}}{0.16\,\mathrm{m}^{2}} = 5\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#OertlichePressung.ein_teil|OertlichePressung.ein_teil]]

## Themen

- [[Örtliche Pressung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Stütze drückt mit ihrer ganzen Last auf die Fläche, mit der sie auf dem
Fundament steht: $\sigma_c = N_d/A_{c0}$, im Beispiel
$800\,\mathrm{kN}/0.16\,\mathrm{m^2} = 5\,\mathrm{N/mm^2}$. Diese Pressung
muss der Beton unmittelbar unter der Stütze aufnehmen; sie steht gegen die
[[Erhöhte Druckfestigkeit|erhöhte Druckfestigkeit]]
$\sigma_{c,Rd} = k_c \cdot f_{cd}$.

Das Werkzeug nimmt die Pressung gleichmässig an: die Momente der Stütze zählen
nicht – nach Vorgabe, nicht nachgeschlagen. Am Streifen ist $A_{c0}$ die Dicke
der Wand mal 1 m. Zieht die Stütze, drückt unter ihr nichts, und es gibt
nichts nachzuweisen.
