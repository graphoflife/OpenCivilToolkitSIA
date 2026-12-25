---
erzeugt: 1b27f065a400
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Kraft je Länge in den Nähten»*

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $H_{Ed}$ | – | kN | [[Flanschkraft in einem Rahmenknoten]] |
| $n$ | – | – | Zwischenwert |
| $l_f$ | – | mm | [[Länge der Nähte an einem Flansch]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f} = \frac{131.3\,\mathrm{kN}}{1 \cdot 176\,\mathrm{mm}} = 747\,\mathrm{N}/\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_knoten#naht_schreiben|naht_schreiben]]

## Themen

- [[Kehlnaht am Flansch]]
- [[Nähte der Rippen]]
- [[Naht der Stegbleche]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wo eine Kraft längs oder quer auf mehrere gleiche Nähte geht, bekommt jede
gleich viel. Verglichen wird sie je Länge, siehe [[Kehlnaht im Wurzelschnitt]]
und [[Kehlnaht im Schenkelschnitt]].
