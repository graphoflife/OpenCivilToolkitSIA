---
erzeugt: 1f6ae3b7a90b
art: formel
tags: [formel]
normstelle: "SIA 263:2013, 6.5.2.2"
---
> [!info] Normstelle
> SIA 263:2013, 6.5.2.2

*In der Herleitung: «Was die Naht quer zur Stütze mindestens hält»*

$$
V_{w,Ed} = \max\left[V_{Ed};\ 0.025 \cdot N_{Ed}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $N_{Ed}$ | – | kN | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
V_{w,Ed} = \max\left[V_{Ed};\ 0.025 \cdot N_{Ed}\right] = \max\left[60\,\mathrm{kN};\ 0.025 \cdot 1000\,\mathrm{kN}\right] = 60\,\mathrm{kN}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_fuss#Fussnaht|Fussnaht._stuetze]]

## Themen

- [[Kehlnähte am Fuss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegt das Ende der Stütze eben auf, geht der Druck ohne Naht in die Platte. Die
Naht hält das Profil dann nur noch an seinem Platz, mindestens aber für einen
kleinen Teil des Drucks quer dazu.
