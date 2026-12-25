---
erzeugt: 7e8798f0aa31
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Querkraft je Länge, auf die Nähte in ihrer Richtung»*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $l_V$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V} = \frac{40\,\mathrm{kN}}{268\,\mathrm{mm}} = 149\,\mathrm{N}/\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Einspannnaht|Einspannnaht._stuetze]]
- [[opencivil.verbindungen.nachweise_fuss#Fussnaht._knagge|Fussnaht._knagge]]
- [[opencivil.verbindungen.nachweise_fuss#Fussnaht|Fussnaht._stuetze]]

## Themen

- [[Kehlnähte am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Querkraft geht nur in die Nähte, die in ihrer Richtung liegen: quer dazu
sind Flansch und Steg weich.
