---
erzeugt: 1966bb806f6b
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Moment am äussersten Loch, höchstens»*

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Ed}$ | – | kNm | Zwischenwert |
| $V_{Ed}$ | – | kN | Zwischenwert |
| $x_a$ | – | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 70\,\mathrm{kNm} + 60\,\mathrm{kN} \cdot 165\,\mathrm{mm} = 79.9\,\mathrm{kNm}
$$

## Gebraucht von

- [[Flanschkraft in einem Stoss]]

## Im Code

- [[opencivil.verbindungen.nachweise_stoss#Flanschzug.fall|Flanschzug.fall]]

## Themen

- [[Zug im Flansch am Stoss]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die Schnittgrössen gelten in der Mitte des Stosses. Bis zum letzten Loch im
Träger kann das Moment noch um V · x_a wachsen. Nach welcher Seite es wächst,
weiss die App nicht; sie nimmt immer die ungünstige.
