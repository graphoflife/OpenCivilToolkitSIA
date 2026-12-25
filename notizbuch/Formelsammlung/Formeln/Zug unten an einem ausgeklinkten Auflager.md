---
erzeugt: c054330edcae
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Zug in den Stäben unten, die Strebe im Träger unter 45°»*

$$
T_{u,Ed} = F_{Ed} \cdot \cot 45^{\circ}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $F_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
T_{u,Ed} = F_{Ed} \cdot \cot 45^{\circ} = 200\,\mathrm{kN} \cdot \cot 45^{\circ} = 200\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ausklinkung|_StaebeUnten.zug_schreiben]]

## Themen

- [[Stäbe unten im Träger]]
- [[Verankerung der Stäbe unten]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Unten an den Bügeln kommt im Träger die nächste Strebe an. Steht sie unter 45°,
drückt sie waagrecht so stark wie senkrecht, und die Stäbe unten halten genau
die Auflagerkraft fest.
