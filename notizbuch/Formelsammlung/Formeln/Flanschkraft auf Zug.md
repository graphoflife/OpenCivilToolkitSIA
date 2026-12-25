---
erzeugt: a9c4ce8e68d8
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.6.2.4"
---
> [!info] Normstelle
> SIA 263:2013, 6.6.2.4

*In der Herleitung: «Auf Zug überträgt der Flansch»*

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{w,Rd}$ | – | kN | [[Krafteinleitung ohne Rippen]], [[Krafteinleitung mit Rippen]] |
| $F_{f,Rd}$ | – | kN | [[Krafteinleitung im Flansch eines Trägers]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN}\right] = 243.3\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten._stelle_schreiben|Rahmenknoten._stelle_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Am gezogenen Flansch weicht nichts aus. Es bleibt das Fliessen im Steg der
Stütze und im Flansch des Trägers, siehe [[Krafteinleitung ohne Rippen]] und
[[Krafteinleitung im Flansch eines Trägers]].
