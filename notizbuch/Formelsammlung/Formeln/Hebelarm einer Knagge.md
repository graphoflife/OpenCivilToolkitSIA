---
erzeugt: 5b440ac49255
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Hebelarm bis zur Mitte des Drucks vor der Knagge»*

$$
z_K = t_m + \frac{h_n}{2}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t_m$ | Dicke der Mörtelfuge | mm | Vorgabe |
| $h_n$ | – | mm | [[Tiefe einer Knagge im Beton]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
z_K = t_m + \frac{h_n}{2} = 30\,\mathrm{mm} + \frac{100\,\mathrm{mm}}{2} = 80\,\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._knagge_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Druck vor der Knagge ist gleichmässig verteilt, seine Mitte liegt in halber
Tiefe. Gemessen wird ab der Unterkante der Fussplatte, wo $V$ ankommt.
