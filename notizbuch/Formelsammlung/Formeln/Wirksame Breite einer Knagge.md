---
erzeugt: dfdaa790e029
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Wirksame Breite der Knagge»*

$$
b_{eff} = \min\left[b_{K};\ t_{w,K} + 2 \cdot c_K\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b_{K}$ | – | mm | Zwischenwert |
| $t_{w,K}$ | – | mm | Zwischenwert |
| $c_K$ | – | mm | [[Wirksamer Überstand eines Blechs]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
b_{eff} = \min\left[b_{K};\ t_{w,K} + 2 \cdot c_K\right] = \min\left[100\,\mathrm{mm};\ 6\,\mathrm{mm} + 2 \cdot 24.6\,\mathrm{mm}\right] = 55.3\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._knagge_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Flansch der Knagge biegt sich neben dem Steg weg wie die Fussplatte neben der
Stütze: es zählt nur, was er elastisch hält
([[Wirksamer Überstand eines Blechs]]).
