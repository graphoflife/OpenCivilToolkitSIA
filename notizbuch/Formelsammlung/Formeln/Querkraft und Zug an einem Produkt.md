---
erzeugt: d32d705129ad
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Wie viel vom Widerstand des Produkts Querkraft und Zug zusammen brauchen»*

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $V_{Rd}$ | – | kN | Zwischenwert |
| $Z_{Ed}$ | – | kN | Zwischenwert |
| $Z_{Rd}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}} = \frac{6\,\mathrm{kN}}{12\,\mathrm{kN}} + \frac{8\,\mathrm{kN}}{20\,\mathrm{kN}} = 0.9
$$

## Im Code

- [[opencivil.verbindungen.nachweise_formteil#Formteiltrag.am_formteil|Formteiltrag.am_formteil]]
- [[opencivil.verbindungen.nachweise_holzfuss#Verankerung|Verankerung._produkt]]

## Themen

- [[Querkraft und Abheben am Holz]]
- [[Formteil nach Datenblatt]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Ein Winkel oder ein Stützenschuh wird unter Querkraft und Zug zugleich beansprucht. Wer
beide Anteile zusammenzählt, liegt nie zu günstig. Versuche zeigen oft, dass mehr geht;
dann steht im Datenblatt eine andere Formel, etwa mit Quadraten.
