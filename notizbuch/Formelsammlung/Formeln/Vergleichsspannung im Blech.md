---
erzeugt: 1fa69dc75943
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 4.3.5.4, (6)"
---
> [!info] Normstelle
> SIA 263:2013, 4.3.5.4, (6)

*In der Herleitung: «Vergleichsspannung»*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\sigma_{Ed}$ | – | N/mm² | [[Normalspannung im Rechteck]], [[Normalspannung an der Ausklinkung]] |
| $\tau_{Ed}$ | – | N/mm² | [[Schubspannung im Rechteck]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(75\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(50\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 114.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise#vergleichsspannung|vergleichsspannung]]

## Themen

- [[Spannung im Blech]]
- [[Steg hinter einem Blech]]
- [[Schnitte der Teile]]
- [[Wand hinter einem Blech]]
- [[Träger an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Normalspannung und Schub zusammen, nach von Mises. Hier treffen die grösste
Normalspannung am Rand und der gleichmässige Schub zusammen; das liegt auf der
sicheren Seite.
