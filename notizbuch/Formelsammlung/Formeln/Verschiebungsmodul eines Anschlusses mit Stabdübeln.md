---
erzeugt: ecaefd63baaa
art: formel
tags: [formel]
normstelle: ["SIA 265:2012, 6.2.1.4, Tabelle 21", "SIA 265:2012, 6.4.2.1.5, Tabelle 25"]
---
> [!info] Normstellen
> SIA 265:2012, 6.2.1.4, Tabelle 21 · SIA 265:2012, 6.4.2.1.5, Tabelle 25

*In der Herleitung: «Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem»*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\eta_{w}$ | – | – | Zwischenwert |
| $n$ | – | – | Zwischenwert |
| $p$ | – | – | Zwischenwert |
| $K_{ser,1}$ | – | N/mm | [[Verschiebungsmodul eines Stabdübels, Stahl–Holz]], [[Verschiebungsmodul eines Stifts, Holz–Holz]], [[Verschiebungsmodul eines Nagels, Stahl–Holz]], [[Verschiebungsmodul eines Nagels, Holz–Holz]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 12 \cdot 2 \cdot 7992\,\mathrm{N}/\mathrm{mm} = 191.8\,\mathrm{MN}/\mathrm{m}
$$

## Im Code

- [[opencivil.verbindungen.arten.holzende#Holzverbindung|Holzverbindung._steifigkeit_schreiben]]

## Themen

- [[Verbindungen]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Jeder Stabdübel federt an jeder Fuge; alle Federn liegen nebeneinander und
zählen zusammen. Feuchtes Holz gibt mehr nach. Mit dieser Zahl lässt sich der
Anschluss im Balkensystem als Feder eingeben. Für die Tragsicherheit nimmt die
SIA 265 (5.8.3.1) zwei Drittel davon; das Werkzeug zeigt den Wert für den
Gebrauch.
