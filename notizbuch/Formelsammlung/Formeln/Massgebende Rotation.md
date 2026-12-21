---
erzeugt: 78a4fd0691f4
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.6.4.1"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.6.4.1

*In der Herleitung: «Massgebende Rotation: die grössere»*

$$
\psi = \max\left[\psi_x;\ \psi_y\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\psi_x$ | – | – | [[Rotation des Fundaments]] |
| $\psi_y$ | – | – | [[Rotation des Fundaments]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\psi = \max\left[\psi_x;\ \psi_y\right] = \max\left[0.0079;\ 0.0067\right] = 0.0079
$$

## Gebraucht von

- [[Beiwert k_r]]

## Im Code

- [[opencivil.fundament.durchstanzen#_psi_schreiben|_psi_schreiben]]

## Themen

- [[Durchstanzen]]
- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Fundament dreht sich über der Stütze in jeder Richtung anders, je nach der
Länge der Kragarme bis zum Rand ([[Rotation des Fundaments]]). Der Schubriss
öffnet sich dort am weitesten, wo die Rotation am grössten ist, und dort
entscheidet sich der Durchstanzwiderstand: darum gilt die grössere der beiden
(SIA 262:2025, 4.3.6.4.1). Im Beispiel ist $\psi_x = 0.0079$ aus dem längeren
Kragarm massgebend, $\psi_y = 0.0067$.

Beide rechnet das Werkzeug mit $r_s$ bis zum Rand und $m_{sd}/m_{Rd} = 1$,
nach Vorgabe, nicht nachgeschlagen ([[Abstand bis zum Rand]]). Mit $\psi$
rechnet der [[Beiwert k_r]]: je grösser die Rotation, desto breiter der Riss
und desto weniger trägt der Beton.
