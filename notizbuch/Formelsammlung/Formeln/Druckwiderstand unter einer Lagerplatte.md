---
erzeugt: 4c50ff5b3882
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Was die Fläche trägt, die unter der Platte drückt»*

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_{eff}$ | – | mm | Zwischenwert |
| $b_{eff}$ | – | mm | Zwischenwert |
| $f_{Rd}$ | – | N/mm² | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd} = 100\,\mathrm{mm} \cdot 118.9\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 220.7\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_auflager#Auflagerdruck.fall|Auflagerdruck.fall]]

## Themen

- [[Druck unter der Lagerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Fläche, die drückt, mal was Beton oder Mörtel ertragen. Der Rest der Platte
liegt auf, zählt aber nicht.
