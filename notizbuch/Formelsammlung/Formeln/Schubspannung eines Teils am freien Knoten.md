---
erzeugt: ddd9e5217f4c
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Schubspannung, alles zusammen»*

$$
\tau = 0
$$

*In der Herleitung: «Schubspannung, alles zusammen»*

$$
\tau = \sqrt{\left(\frac{V_{z,Ed}}{A_{v,z}}\right)^{2}} + \frac{T_{Ed}}{W_T}
$$

*In der Herleitung: «Schubspannung, alles zusammen»*

$$
\tau = \sqrt{\left(\frac{V_{z,Ed}}{A_{v,z}}\right)^{2}}
$$

*In der Herleitung: «Schubspannung, alles zusammen»*

$$
\tau = \sqrt{\left(\frac{V_{y,Ed}}{A_{v,y}}\right)^{2} + \left(\frac{V_{z,Ed}}{A_{v,z}}\right)^{2}} + \frac{T_{Ed}}{W_T}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{z,Ed}$ | – | kN | Zwischenwert |
| $A_{v,z}$ | – | mm² | Zwischenwert |
| $T_{Ed}$ | – | kNm | Zwischenwert |
| $W_T$ | – | cm³ | Zwischenwert |
| $V_{y,Ed}$ | – | kN | Zwischenwert |
| $A_{v,y}$ | – | mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\tau = 0 = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\tau = \sqrt{\left(\frac{V_{z,Ed}}{A_{v,z}}\right)^{2}} + \frac{T_{Ed}}{W_T} = \sqrt{\left(\frac{55.6\,\mathrm{kN}}{3300\,\mathrm{mm}^{2}}\right)^{2}} + \frac{0.59\,\mathrm{kNm}}{16.5\,\mathrm{cm}^{3}} = 52.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\tau = \sqrt{\left(\frac{V_{z,Ed}}{A_{v,z}}\right)^{2}} = \sqrt{\left(\frac{15\,\mathrm{kN}}{2000\,\mathrm{mm}^{2}}\right)^{2}} = 7.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  \tau &= \sqrt{\left(\frac{V_{y,Ed}}{A_{v,y}}\right)^{2} + \left(\frac{V_{z,Ed}}{A_{v,z}}\right)^{2}} + \frac{T_{Ed}}{W_T} \\
  &= \sqrt{\left(\frac{1\,\mathrm{kN}}{2000\,\mathrm{mm}^{2}}\right)^{2} + \left(\frac{10\,\mathrm{kN}}{2000\,\mathrm{mm}^{2}}\right)^{2}} + \frac{0.1\,\mathrm{kNm}}{6.67\,\mathrm{cm}^{3}} \\
  &= 20\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_frei#Freierteil|Freierteil._schreiben]]

## Themen

- [[Schnitte der Teile]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die zwei Querkräfte stehen senkrecht aufeinander und geben zusammen die Länge
ihres Vektors. Die Schubspannung aus dem Verdrehen kommt dazu, als liefe sie an
der schlimmsten Stelle in dieselbe Richtung. Ein dünner offener Querschnitt
trägt wenig davon, ein Rohr viel.
