---
erzeugt: 04f9ca883543
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Pressung, gleichmässig über die Einzugsfläche»*

$$
q = \frac{V_d}{A_E}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $V_d$ | – | kN | Zwischenwert |
| $A_E$ | Einzugsfläche der Bodenplatte | m² | Vorgabe |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
q = \frac{V_d}{A_E} = \frac{1000\,\mathrm{kN}}{16\,\mathrm{m}^{2}} = 62.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Gebraucht von

- [[Querkraft durch den Schnitt in der Platte]]

## Im Code

- [[opencivil.fundament.durchstanzen#DurchstanzenPlatte.ein_teil|DurchstanzenPlatte.ein_teil]]

## Themen

- [[Durchstanzen der Bodenplatte]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Liegt das Fundament als Vertiefung in einer Bodenplatte, gibt die Stütze
ihre Last nicht allein über die Sohle der Vertiefung ab: auch die Platte
ringsum drückt auf den Boden. Das Werkzeug nimmt an, dass sich die Last
gleichmässig über die Einzugsfläche $A_E$ verteilt, die Fläche der Platte,
die zu dieser Stütze gehört; man gibt sie vor. Mit $V_d = 1000$ kN auf
16 m² drückt der Boden mit $q = 62.5$ kN/m² gegen die Platte.

Es zählt nur die Last der Stütze. Das Gewicht von Platte und Vertiefung
drückt gleichmässig auf den Boden und hebt sich mit seiner eigenen Pressung
auf. Aus $q$ folgt, was durch den Nachweisschnitt in der Platte muss
([[Querkraft durch den Schnitt in der Platte]]).
