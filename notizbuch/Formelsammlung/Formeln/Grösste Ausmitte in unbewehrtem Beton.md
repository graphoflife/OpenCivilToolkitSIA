---
erzeugt: 6d85dc671cea
art: formel
tags: [formel]
normstelle: "SIA 262:2025, 5.5.1.3"
---
> [!info] Normstelle
> SIA 262:2025, 5.5.1.3

*In der Herleitung: «Grösste Ausmitte, die der Beton trägt»*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $d$ | – | m | [[Dicke einer Schwergewichtsmauer in der Fuge]] |
| $N_{Ed}$ | – | kN/m | Zwischenwert |
| $f_{cd,red}$ | – | N/mm² | [[Druckfestigkeit des unbewehrten Betons]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right) = \frac{2\,\mathrm{m}}{2} \cdot \left(1 - \frac{111.1\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 0.997\,\mathrm{m}
$$

## Im Code

- [[opencivil.stuetzmauer.unbewehrt#Druck.in_der_fuge|Druck.in_der_fuge]]

## Themen

- [[Exzentrischer Druck in der Mauer]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Je weiter aussen die Resultierende steht, desto schmaler ist der gedrückte
Teil, $d - 2\,|e|$. Mit voller Festigkeit $f_{cd,red}$ trägt er
$N = f_{cd,red} \cdot (d - 2\,e)$. Nach $e$ aufgelöst gibt das die grösste
Ausmitte. Bei kleinem Druck liegt sie fast am Rand, $d/2$; wächst $N$, rückt
sie zur Mitte, und bei $N = d \cdot f_{cd,red}$ ist sie null.
