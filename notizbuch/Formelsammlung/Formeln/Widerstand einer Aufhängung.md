---
erzeugt: 86f2359b4db1
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.3.3.4.5"
---
> [!info] Normstelle
> SIA 262:2025, 4.3.3.4.5

*In der Herleitung: «Was die Bügel aufhängen»*

$$
F_{h,Rd} = A_{s,h} \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_{s,h}$ | – | mm² | [[Stahlquerschnitt einer Aufhängung]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{h,Rd} = A_{s,h} \cdot f_{yd} = 628\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 273.2\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung#Aufhaengungszug.vergleich|Aufhaengungszug.vergleich]]

## Themen

- [[Aufhängebewehrung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Bügel ziehen bis zur Fliessgrenze. Der Beton hilft nicht mit: an der
Ausklinkung läuft der erste Riss schräg nach oben, und über ihn trägt nur der
Stahl.
