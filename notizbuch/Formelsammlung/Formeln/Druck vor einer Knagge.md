---
erzeugt: bab21ff67283
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Beton vor der Knagge»*

$$
F_{c,Rd} = b_{eff} \cdot h_n \cdot f_{K,Rd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{eff}$ | – | mm | Zwischenwert |
| $h_n$ | – | mm | Zwischenwert |
| $f_{K,Rd}$ | – | N/mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{c,Rd} = b_{eff} \cdot h_n \cdot f_{K,Rd} = 55.3\,\mathrm{mm} \cdot 100\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 102.6\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussschub._knagge|Fussschub._knagge]]

## Themen

- [[Querkraft am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Beton drückt gleichmässig auf den Flansch der Knagge, über die Tiefe, in der
sie im Beton steckt. Die Mörtelfuge zählt nicht, weil sie kaum gehalten ist.
