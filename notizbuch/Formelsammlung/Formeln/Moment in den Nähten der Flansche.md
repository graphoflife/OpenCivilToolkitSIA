---
erzeugt: c79880847c13
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Knagge: Kraft je Länge an einem Flansch, aus dem Moment»*

$$
q_{f,Ed} = \frac{M_{K,Ed}}{\left(h_{K} - t_{f,K}\right) \cdot l_f}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{K,Ed}$ | – | kNm | Zwischenwert |
| $h_{K}$ | – | mm | Zwischenwert |
| $t_{f,K}$ | – | mm | Zwischenwert |
| $l_f$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
q_{f,Ed} = \frac{M_{K,Ed}}{\left(h_{K} - t_{f,K}\right) \cdot l_f} = \frac{4.4\,\mathrm{kNm}}{\left(100\,\mathrm{mm} - 10\,\mathrm{mm}\right) \cdot 170\,\mathrm{mm}} = 288\,\mathrm{N}/\mathrm{mm}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussnaht._knagge|Fussnaht._knagge]]

## Themen

- [[Kehlnähte am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Das Moment geht als Kräftepaar durch die Nähte an den beiden Flanschen. Jede
liegt aussen und innen am Flansch; am Steg und an den Ausrundungen fehlt sie.
