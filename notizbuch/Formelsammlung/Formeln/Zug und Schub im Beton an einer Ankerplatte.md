---
erzeugt: 7f973b843b2d
art: formel
tags: [formel]
normstelle: "SN EN 1992-4, 7.2.3, aus zweiter Hand"
---
> [!info] Normstelle
> SN EN 1992-4, 7.2.3, aus zweiter Hand

*In der Herleitung: «Beide zusammen, als Teil der Last, die der Beton trägt»*

$$
\eta_{c} = \left(\left(\beta_N\right)^{1.5} + \left(\beta_V\right)^{1.5}\right)^{2/3}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\beta_N$ | – | – | [[Ausnützung des Betons an einer Ankerplatte]] |
| $\beta_V$ | – | – | [[Ausnützung des Betons an einer Ankerplatte]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\eta_{c} = \left(\left(\beta_N\right)^{1.5} + \left(\beta_V\right)^{1.5}\right)^{2/3} = \left(\left(0.513\right)^{1.5} + \left(0.418\right)^{1.5}\right)^{2/3} = 0.741
$$

## Im Code

- [[opencivil.verbindungen.nachweise_ankerplatte#BetonBeides.an_der_platte|BetonBeides.an_der_platte]]

## Themen

- [[Beton auf Zug und Schub]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Beton trägt beides zusammen besser, als wenn man die Anteile einfach
addierte: sie zählen mit der Hochzahl 1.5. Die Wurzel am Schluss macht daraus
wieder einen Anteil an der Last, damit der Erfüllungsgrad sagt, um wie viel sie
noch wachsen darf.
