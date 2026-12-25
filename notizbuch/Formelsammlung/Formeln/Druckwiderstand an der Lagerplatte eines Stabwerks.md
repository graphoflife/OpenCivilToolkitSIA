---
erzeugt: fb216e6f59c5
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Was der Beton an der Lagerplatte trägt»*

$$
F_{Rd} = l_P \cdot b_P \cdot f_{c,L}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $l_P$ | Länge der Lagerplatte, in der Richtung der Konsole | mm | Vorgabe |
| $b_P$ | Breite der Lagerplatte, quer zur Konsole | mm | Vorgabe |
| $f_{c,L}$ | – | N/mm² | [[Druckfestigkeit an der Lagerplatte eines Stabwerks]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
F_{Rd} = l_P \cdot b_P \cdot f_{c,L} = 150\,\mathrm{mm} \cdot 200\,\mathrm{mm} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} = 480\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stabwerk#Lagerdruck.fall|Lagerdruck.fall]]

## Themen

- [[Druck an der Lagerplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Fläche der Lagerplatte mal die Festigkeit des Betons darunter.
