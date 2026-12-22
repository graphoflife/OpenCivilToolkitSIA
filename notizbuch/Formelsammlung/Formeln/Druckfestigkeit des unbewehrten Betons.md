---
erzeugt: 293f12cd8e45
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.1.2"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.1.2

$$
f_{cd,red} = 0.8 \cdot f_{cd}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $f_{cd}$ | Bemessungswert der Betondruckfestigkeit | N/mm² | [[Bemessungswert der Betondruckfestigkeit]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
f_{cd,red} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Gebraucht von

- [[Grösste Ausmitte in unbewehrtem Beton]]

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#Druck.in_der_fuge|Druck.in_der_fuge]]

## Themen

- [[Exzentrischer Druck in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Bewehrter Beton kann nachgeben, bevor er bricht; unbewehrter bricht spröde.
Seine Druckfestigkeit zählt darum um 20 % weniger. Aus 20 N/mm² bei C30/37
werden 16 N/mm². In einer Stützmauer ist das selten entscheidend: der Druck
in der Fuge liegt meist unter 1 N/mm².
