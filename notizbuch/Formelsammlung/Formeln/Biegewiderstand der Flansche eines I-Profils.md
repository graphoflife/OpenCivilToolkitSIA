---
erzeugt: ff129c15400b
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 5.1.1.2; 5.1.3.1"
---
> [!info] Normstelle
> SIA 263:2013, 5.1.1.2; 5.1.3.1

*In der Herleitung: «Moment, das ihre Flansche tragen»*

$$
M_{K,Rd} = b_{K} \cdot t_{f,K} \cdot \left(h_{K} - t_{f,K}\right) \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{K}$ | – | mm | Zwischenwert |
| $t_{f,K}$ | – | mm | Zwischenwert |
| $h_{K}$ | – | mm | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  M_{K,Rd} &= b_{K} \cdot t_{f,K} \cdot \left(h_{K} - t_{f,K}\right) \cdot f_{yd,\text{S355}} \\
  &= 100\,\mathrm{mm} \cdot 10\,\mathrm{mm} \cdot \left(100\,\mathrm{mm} - 10\,\mathrm{mm}\right) \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 30.43\,\mathrm{kNm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussschub._knagge|Fussschub._knagge]]

## Themen

- [[Querkraft am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die beiden Flansche tragen das Moment als Kräftepaar, jeder mit seiner vollen
Fläche. Der Steg bleibt frei für die Querkraft; so zählt nichts doppelt.
