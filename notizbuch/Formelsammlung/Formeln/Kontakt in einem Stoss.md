---
erzeugt: ea3bef4e8028
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.5.2.1"
---
> [!info] Normstelle
> SIA 263:2013, 6.5.2.1

*In der Herleitung: «Die Stücke liegen mit dem ganzen Querschnitt auf»*

$$
N_{K,Rd} = A \cdot f_{yd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A$ | – | mm² | Zwischenwert |
| $f_{yd}$ | Bemessungswert der Streckgrenze | N/mm² | [[Bemessungswert der Streckgrenze]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{K,Rd} = A \cdot f_{yd} = 7808\,\mathrm{mm}^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 2639.9\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Kontakt.fall|Kontakt.fall]]

## Themen

- [[Kontakt in der Fuge]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Stehen zwei Stücke einer Stütze mit ebenen Enden aufeinander, geht der Druck auf
der ganzen Fläche von einem ins andere, so wie im Profil selbst. Das setzt
voraus, dass die Stücke sich nicht verschieben und der Stoss neben einem
seitlich gehaltenen Punkt sitzt: weiter weg bekäme die Fuge ein Moment aus dem
Knicken der Stütze.
