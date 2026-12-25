---
erzeugt: e44fcf4285c1
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Widerstand der Anker im Streifen gegen die Querkraft»*

$$
V_{Rd} = V_{R,d} \cdot \frac{l}{s_A}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{R,d}$ | Widerstand eines Ankers der Schwelle gegen die Querkraft | kN | Vorgabe |
| $l$ | Länge des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $s_A$ | Abstand der Anker längs der Schwelle | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{Rd} = V_{R,d} \cdot \frac{l}{s_A} = 8\,\mathrm{kN} \cdot \frac{1000\,\mathrm{mm}}{600\,\mathrm{mm}} = 13.3\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.arten.schwellebeton#SchwelleAufBeton.form_schreiben|SchwelleAufBeton.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Streifen stehen $l/s_A$ Anker. Das darf eine gebrochene Zahl sein: die Schwelle geht
links und rechts weiter und verteilt die Kraft.
