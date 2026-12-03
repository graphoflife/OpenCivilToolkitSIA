---
erzeugt: 9973817be48f
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.2.4"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.2.4

$$
A_{\varnothing,V} = \frac{\pi \cdot \left(\varnothing_{V}\right)^{2}}{4}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varnothing_{V}$ | Bügeldurchmesser | mm | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
A_{\varnothing,V} = \frac{\pi \cdot \left(\varnothing_{V}\right)^{2}}{4} = \frac{\pi \cdot \left(8\,\mathrm{mm}\right)^{2}}{4} = 50.3\,\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Querkraftbewehrungsgehalt einer Platte]]
- [[Widerstand der Bügel]]

## Im Code

- [[opencivil.querschnitt.platte#Plattenquerschnitt._querkraftbewehrung_aufbauen|Plattenquerschnitt._querkraftbewehrung_aufbauen]]

## Themen

- [[Querschnitt]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Fläche eines Bügelstabs, $\pi \varnothing^2/4$. Ein Bügel mit zwei
Schenkeln trägt mit beiden; wie viele Schenkel je Fläche stehen, sagt die
Teilung in beiden Richtungen (siehe [[Teilung in y aus der Stabzahl]]). Daraus
folgt der [[Widerstand der Bügel]].
