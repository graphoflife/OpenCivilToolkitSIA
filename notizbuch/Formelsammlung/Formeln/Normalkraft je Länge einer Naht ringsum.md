---
erzeugt: 1bfe97f7b4c6
art: formel
tags: [formel]
normstelle: "nach Vorgabe"
---
> [!info] Normstelle
> nach Vorgabe

*In der Herleitung: «Normalkraft je Länge, auf die Naht ringsum»*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $N_{Ed}$ | – | kN | Zwischenwert |
| $U_w$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w} = \frac{1100\,\mathrm{kN}}{1151\,\mathrm{mm}} = 956\,\mathrm{N}/\mathrm{mm}
$$

## Gebraucht von

- [[Kraft je Länge am Flansch einer eingespannten Stütze]]

## Im Code

- [[opencivil.verbindungen.nachweise_einspannung#Einspannnaht|Einspannnaht._stuetze]]
- [[opencivil.verbindungen.nachweise_fuss#Fussnaht|Fussnaht._stuetze]]

## Themen

- [[Kehlnähte am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Normalkraft verteilt sich gleichmässig auf die Naht rings um das Profil.
