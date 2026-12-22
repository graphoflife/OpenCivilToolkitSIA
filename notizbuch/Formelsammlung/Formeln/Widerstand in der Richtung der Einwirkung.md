---
erzeugt: b8bf0294cf83
art: formel
tags: [formel]
normstelle: ["SIA 263:2013, 5.1.1.2; 5.1.8", "SIA 264:2014, 5.1.2.1; 4.1.3"]
---
> [!info] Normstellen
> SIA 263:2013, 5.1.1.2; 5.1.8 · SIA 264:2014, 5.1.2.1; 4.1.3

*In der Herleitung: «Widerstand in der Richtung der Einwirkung»*

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}}
$$

*In der Herleitung: «Widerstand in der Richtung der Einwirkung»*

$$
M_{Rd} = \lambda \cdot M_{Ed}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{y,Rd}$ | – | kNm | Zwischenwert, [[Probe – Moment um y]] |
| $M_{z,Rd}$ | – | kNm | Zwischenwert, [[Probe – Moment um z]] |
| $\lambda$ | – | – | Zwischenwert |
| $M_{Ed}$ | – | kNm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(200.3\,\mathrm{kNm}\right)^{2} + \left(-17.3\,\mathrm{kNm}\right)^{2}} = 201.1\,\mathrm{kNm}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
M_{Rd} = \lambda \cdot M_{Ed} = 4.478 \cdot 100\,\mathrm{kNm} = 447.8\,\mathrm{kNm}
$$

## Gebraucht von

- [[Erfüllungsgrad]]

## Im Code

- [[opencivil.nachweis.lastfallnachweis#richtungswiderstand|richtungswiderstand]]
- [[opencivil.nachweis.qa_stahl#probe|probe]]
- [[opencivil.nachweis.schiefe_biegung#SchiefeBiegung|SchiefeBiegung._ein_fall]]

## Themen

- [[Schiefe Biegung]]
- [[Stahlquerschnitt]]
- [[Knicken und Kippen]]
- [[Holzquerschnitt]]
- [[Knicken und Kippen eines Holzstabs]]
- [[Verbundquerschnitt]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Betrag des Momentenvektors der gefundenen Ebene. Weil die Ebene so
gesucht ist, dass ihr Moment in dieselbe Richtung zeigt wie die Einwirkung,
ist das der Widerstand in genau dieser Richtung – und der Erfüllungsgrad das
Verhältnis der Beträge.

Wo linear gerechnet wird – beim Holz, beim Stahl der Klassen 3 und 4 und
beim Knicken und Kippen –, wachsen die Spannungen mit dem Moment. Dann ist
der Widerstand das $\lambda$-fache der Einwirkung, mit dem $\lambda$, bei
dem die Gleichung des Nachweises aufgeht.
