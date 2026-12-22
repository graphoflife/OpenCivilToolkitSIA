---
erzeugt: d0b7ee414aa2
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Normalkraft an der Sohle»*

$$
N_S = N_d + \gamma_{G,sup} \cdot G
$$

*In der Herleitung: «Normalkraft an der Sohle»*

$$
N_S = N_d + G
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_d$ | – | kN | Zwischenwert |
| $\gamma_{G,sup}$ | Lastbeiwert des Gewichts, ungünstig | – | Vorgabe |
| $G$ | – | kN | [[Gewicht an der Sohle]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_S = N_d + \gamma_{G,sup} \cdot G = 800\,\mathrm{kN} + 1.35 \cdot 152.5\,\mathrm{kN} = 1005.9\,\mathrm{kN}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_S = N_d + G = 900\,\mathrm{kN} + 152.5\,\mathrm{kN} = 1052.5\,\mathrm{kN}
$$

## Gebraucht von

- [[Ausmitte an der Sohle]]
- [[Grösste Pressung im Kern]]
- [[Kleinste Pressung im Kern]]
- [[Mittlere Pressung]]

## Im Code

- [[opencivil.fundament.herleitung|_fall_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

An der Sohle wirkt die Last der Stütze samt dem [[Gewicht an der Sohle]]. Die
Last der Stütze kommt, wie die Kombination sie gibt; das Gewicht bekommt
seinen Beiwert hier, und zwar je nach Frage einen anderen: in der
Tragsicherheit ungünstig mit $\gamma_{G,sup} = 1.35$, günstig für Grundbruch
und Gleiten mit $\gamma_{G,inf} = 1.0$ (SIA 267:2013, 8.5.2.4, (35)) und fürs
Kippen, einen Grenzzustand Typ 1, mit 0.90 (SIA 260:2013, Tabelle 1); im
Gebrauch mit 1.0. Im Beispiel $800 + 1.35 \cdot 152.5 = 1005.9$ kN, im
Gebrauch $900 + 152.5 = 1052.5$ kN.

Mit $N_S$ rechnen die Ausmitte und die Pressung unter der Sohle, Grundbruch,
Gleiten und Kippen, im Gebrauch der Kern und die Setzung. Die Beiwerte sind
Vorgaben des Fundaments; man kann sie ändern.
