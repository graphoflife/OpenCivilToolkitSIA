---
erzeugt: b45d93eb7de2
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «So weit neben Flansch und Steg drückt die Platte, elastisch»*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $t$ | Dicke der Fussplatte | mm | Vorgabe |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |
| $f_{Rd}$ | – | N/mm² | [[Druckfestigkeit unter einer Fussplatte]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 25\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 61.6\,\mathrm{mm}
$$

## Gebraucht von

- [[Breite des gedrückten Streifens an einer Ankerplatte]]
- [[Breite des Streifens unter dem Steg]]
- [[Ende des Drucks an einer Ankerplatte]]
- [[Hebelarm des Drucks unter einem Flansch]]
- [[Länge des Streifens unter dem Steg]]
- [[Länge des Streifens unter einem Flansch]]
- [[Tiefe des Streifens unter einem Flansch]]
- [[Wirksame Breite einer Knagge]]
- [[Wirksame Breite einer Lagerplatte]]
- [[Wirksame Fläche unter einer Holzstütze]]

## Im Code

- [[opencivil.verbindungen.arten.ankerplatte#Ankerplatte.form_schreiben|Ankerplatte.form_schreiben]]
- [[opencivil.verbindungen.arten.stahlauflager#Stahlauflager|Stahlauflager._flaeche_schreiben]]
- [[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss._knagge_schreiben]]
- [[opencivil.verbindungen.mittel.unterlage#ueberstand_schreiben|ueberstand_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Neben Flansch und Steg ist die Platte ein Kragarm, von unten mit der Pressung
$f$ belastet. Am Rand des Stahls wirkt je Länge das Moment $f \cdot c^2 / 2$. Es
darf den elastischen Widerstand $t^2 / 6 \cdot f_{yd}$ gerade erreichen; daraus
folgt $c$. Weiter draussen biegt sich die Platte weg, und dort zählt keine
Pressung.
