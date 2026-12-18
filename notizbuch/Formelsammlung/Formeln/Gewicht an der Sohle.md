---
erzeugt: 63ef98a4be05
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

$$
G = G_F + G_A
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $G_F$ | – | kN | [[Gewicht des Fundaments]] |
| $G_A$ | – | kN | [[Gewicht der Auflast]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
G = G_F + G_A = 85.8\,\mathrm{kN} + 66.7\,\mathrm{kN} = 152.5\,\mathrm{kN}
$$

## Gebraucht von

- [[Normalkraft an der Sohle]]

## Im Code

- [[opencivil.fundament.herleitung#gewicht_schreiben|gewicht_schreiben]]

## Themen

- [[Fundament]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Zur Last der Stütze kommt an der Sohle das Gewicht dessen, was auf ihr steht:
das [[Gewicht des Fundaments]] und das [[Gewicht der Auflast]] darüber, im
Beispiel $85.8 + 66.7 = 152.5$ kN. $G$ steht hier ohne Lastbeiwert; den
bekommt es erst in der [[Normalkraft an der Sohle]], je nach Nachweis
ungünstig oder günstig.

Für den Beton zählt $G$ nicht: Gewicht und Auflast drücken gleichmässig und
heben sich mit ihrer eigenen Pressung auf. Klafft die Fuge, hängt der Teil
über dem abgehobenen Stück am Fundament und braucht oben Bewehrung
([[Obere Bewehrung]]). Liegt ein Streifen als Vertiefung am Rand einer
Bodenplatte, mit der Platte nur auf einer Seite, steht sein Gewicht nicht
mittig und gibt zusätzlich ein Moment um die Mitte der Sohle.
