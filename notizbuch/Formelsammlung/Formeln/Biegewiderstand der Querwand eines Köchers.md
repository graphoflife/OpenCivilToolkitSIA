---
erzeugt: d9d3e718101b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Was die Querwand hält»*

$$
M_{w,Rd} = A_s \cdot f_{yd} \cdot \left(d - \frac{x}{2}\right)
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $A_s$ | – | mm² | [[Stahlquerschnitt eines Zugbands]] |
| $f_{yd}$ | Bemessungswert der Fliessgrenze | N/mm² | [[Bemessungswert der Fliessgrenze]] |
| $d$ | – | mm | [[Statische Höhe der Querwand eines Köchers]] |
| $x$ | – | mm | [[Druckzone der Querwand eines Köchers]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  M_{w,Rd} &= A_s \cdot f_{yd} \cdot \left(d - \frac{x}{2}\right) \\
  &= 616\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(208\,\mathrm{mm} - \frac{42.3\,\mathrm{mm}}{2}\right) \\
  &= 50\,\mathrm{kNm}
\end{aligned}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_koecher#Querwand.im_koecher|Querwand.im_koecher]]

## Themen

- [[Biegung der Querwand]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Schenkel der Ringe aussen zieht, der Beton innen drückt. Der Hebelarm reicht
vom Ring bis in die Mitte der gedrückten Dicke.
