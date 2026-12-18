---
erzeugt: 2c32a509fe63
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 4.2.1.11, (32)"
---
> [!info] Normstelle
> SIA 262:2025, 4.2.1.11, (32)

$$
\sigma_{c,Rd} = k_c \cdot f_{cd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $k_c$ | – | – | [[Beiwert der örtlichen Pressung]] |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\sigma_{c,Rd} = k_c \cdot f_{cd} = 1.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 30\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#OertlichePressung.ein_teil|OertlichePressung.ein_teil]]

## Themen

- [[Örtliche Pressung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Grenze für die [[Pressung unter der Stütze]]: die Druckfestigkeit des
Betons, erhöht um den [[Beiwert der örtlichen Pressung]],
$\sigma_c \le k_c \cdot f_{cd}$ (SIA 262:2025, 4.2.1.11, (32)). Mit
$k_c = 1.5$ und $f_{cd} = 20$ N/mm² sind das 30 N/mm²; die Stütze drückt im
Beispiel mit 5 N/mm², weit darunter.

Weil $k_c$ höchstens 3.0 ist, darf die Pressung unter einer Stütze nie mehr
als $3 \cdot f_{cd}$ sein. Knapp wird es vor allem, wenn das Fundament kaum
breiter als die Stütze oder sehr niedrig ist: dann bleibt $k_c$ nahe bei eins.
