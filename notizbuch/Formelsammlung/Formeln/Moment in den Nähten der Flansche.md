---
erzeugt: d0f19e4f58ec
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Kraft je Länge an einem Flansch, aus dem Moment»*

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $h$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |
| $l_f$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f} = \frac{40\,\mathrm{kNm}}{\left(200\,\mathrm{mm} - 15\,\mathrm{mm}\right) \cdot 355\,\mathrm{mm}} = 609\,\mathrm{N}/\mathrm{mm}
$$

## Gebraucht von

- [[Kraft je Länge am Flansch einer eingespannten Stütze]]

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Einspannnaht|Einspannnaht._stuetze]]
- [[opencivil.verbindungen.nachweise_fuss#Fussnaht._knagge|Fussnaht._knagge]]

## Themen

- [[Kehlnähte am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Moment geht als Kräftepaar durch die Nähte an den beiden Flanschen. Jede
liegt aussen und innen am Flansch; am Steg und an den Ausrundungen fehlt sie.
