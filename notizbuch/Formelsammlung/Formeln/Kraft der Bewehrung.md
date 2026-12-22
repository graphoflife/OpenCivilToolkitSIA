---
erzeugt: 60c3c4550921
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Was die Bewehrung unter der zulässigen Spannung trägt»*

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $a_{s,W,h}$ | – | mm²/m | [[Bewehrung je Meter]] |
| $\sigma_{s,adm}$ | – | N/mm² | [[Zulässige Stahlspannung (normale Anforderung)]], [[Zulässige Stahlspannung (Rissbreite w_nom)]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.fundament.konstruktiv#gegen_risskraft|gegen_risskraft]]

## Themen

- [[Mindestbewehrung gegen Risse]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Reisst der Beton, etwa unter Zwang aus Schwinden oder Temperatur, gibt die
gezogene Zone ihre Kraft schlagartig an die Bewehrung ab. Damit der Riss fein
bleibt, muss die Bewehrung diese [[Risskraft]] tragen, ohne über die zulässige
Spannung zu kommen, die die Anforderung an die Risse festlegt
(SIA 262:2025, Tabelle 17). Was sie so trägt, ist
$n_s = a_s \cdot \sigma_{s,adm}$, je Meter: im Beispiel, bei normaler
Anforderung ([[Zulässige Stahlspannung (normale Anforderung)]]),
$1340\,\mathrm{mm^2/m} \cdot 500\,\mathrm{N/mm^2} = 670.2\,\mathrm{kN/m}$.

Geprüft wird jede Lage für sich, unten in beiden Richtungen und oben, wo es
eine Bewehrung gibt; ohne obere Bewehrung begrenzt an der Oberseite nichts die
Risse.
