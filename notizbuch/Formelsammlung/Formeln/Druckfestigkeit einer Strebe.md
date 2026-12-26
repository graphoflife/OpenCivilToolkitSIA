---
erzeugt: 94fc4ece3dfb
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.7"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.7

*In der Herleitung: «Festigkeit der Strebe: Bewehrung quert sie schief»*

$$
f_{c,S} = 0.55 \cdot f_{cd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
f_{c,S} = 0.55 \cdot f_{cd} = 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 11\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Breite des unteren Knotens einer Konsole]]
- [[Druckwiderstand der Strebe eines Köchers]]
- [[Druckwiderstand der Strebe eines Stabwerks]]
- [[Höhe des Druckknotens eines Stabwerks]]

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Laengswand.im_koecher|Laengswand.im_koecher]]
- [[opencivil.verbindungen.nachweise_stabwerk#gleichgewicht_schreiben|gleichgewicht_schreiben]]

## Themen

- [[Schräge Strebe]]
- [[Zugband]]
- [[Strebe in den Längswänden]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

In einer Strebe, die ein Zugband oder Bügel schief queren, reissen quer zum
Druck feine Risse auf. Der Beton trägt dort nur gut die Hälfte seiner
Druckfestigkeit, k_c = 0.55. Dieselbe Festigkeit gilt hier auch am unteren
Knoten: in der Stütze kreuzen sich dort Längsstäbe und Bügel.
