---
erzeugt: 3832aa453fc7
art: formel
tags: [formel]
normstelle: "SIA 263:2013, Tabelle 16, (77); 6.2.1.4"
---
> [!info] Normstelle
> SIA 263:2013, Tabelle 16, (77); 6.2.1.4

*In der Herleitung: «Was das Gewinde eines Ankers trägt»*

$$
F_{t,Rd} = 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{ub}$ | – | N/mm² | Zwischenwert |
| $A_s$ | – | mm² | Zwischenwert |
| $\gamma_{M2}$ | Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | – | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
F_{t,Rd} = 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2,\text{S355}}} = 0.75 \cdot 0.9 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 105.8\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.mittel.anker#gewinde_schreiben|gewinde_schreiben]]

## Themen

- [[Anker auf Zug]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Eine Ankerschraube ist eine Zugstange mit Gewinde. SIA 263 vermindert ihren
Widerstand gegenüber dem einer Schraube um einen Viertel. Was der Beton hält, sagt
diese Formel nicht.
