---
erzeugt: 794374ff413d
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Flansch ohne die Löcher»*

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $b$ | – | mm | Zwischenwert |
| $n_L$ | – | – | Zwischenwert |
| $d_0$ | – | mm | Zwischenwert |
| $t_f$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(150\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 10.7\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Flanschzug.fall|Flanschzug.fall]]

## Themen

- [[Zug im Flansch am Stoss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Quer durch den Flansch liegen zwei Löcher nebeneinander, je eines auf jeder
Seite des Stegs. Bei einem schmalen IPE fehlt dort ein Viertel bis ein Drittel
der Fläche.
