---
erzeugt: 6e03e4969c3e
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Widerstand der Anker im Streifen gegen Zug»*

$$
Z_{Rd} = Z_{R,d} \cdot \frac{l}{s_A}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $Z_{R,d}$ | Widerstand eines Ankers der Schwelle gegen Zug | kN | Vorgabe |
| $l$ | Länge des Streifens, für den die Kräfte gelten | mm | Vorgabe |
| $s_A$ | Abstand der Anker längs der Schwelle | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
Z_{Rd} = Z_{R,d} \cdot \frac{l}{s_A} = 12\,\mathrm{kN} \cdot \frac{1000\,\mathrm{mm}}{600\,\mathrm{mm}} = 20\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.arten.schwellebeton#SchwelleAufBeton.form_schreiben|SchwelleAufBeton.form_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Im Streifen stehen $l/s_A$ Anker. Das darf eine gebrochene Zahl sein: die Schwelle geht
links und rechts weiter und verteilt die Kraft.
