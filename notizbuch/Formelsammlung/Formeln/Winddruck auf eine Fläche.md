---
erzeugt: b1bae98bddb4
art: formel
tags: [formel]
normstelle: "SIA 261:2020, 6.2.2.1, Gl. (13)"
---
> [!info] Normstelle
> SIA 261:2020, 6.2.2.1, Gl. (13)

*In der Herleitung: «Zum Beispiel: Wand links, Wind 0°, von links»*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $c_{pe,\mathrm{A}}$ | – | – | Zwischenwert |
| $q_p$ | Staudruck am höchsten Punkt | kN/m² | [[Staudruck des Winds]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p = 0.6 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.54\,\mathrm{kN}/\mathrm{m}^{2}
$$

## Im Code

- [[opencivil.einwirkungen.windherleitung#_druecke|_druecke]]

## Themen

- [[Schnee und Wind]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Wo der Wind auf eine Wand trifft, drückt er. An den Seiten, hinten und auf dem
flachen Dach reisst die Strömung ab, dort saugt er (SIA 261:2020, 6.2.2,
Gl. (13)). Der Beiwert $c_{pe}$ aus dem Anhang C sagt es je Fläche und
Windrichtung: positiv ist Druck, negativ Sog.

Innen herrscht ein eigener Druck $c_{pi} \cdot q_p$ (Gl. (14)). Er hängt
davon ab, wo das Gebäude undicht ist: ein offenes Tor auf der Windseite bläst
es auf, eines hinten saugt es leer. Für die Bemessung einer Wand oder eines
Sparrens zählt aussen weniger innen:

$$ q = q_{ek} - q_{ik} $$

Ein Beispiel: Sog aussen auf das Dach −0.54 kN/m², dazu Überdruck innen
+0.54 kN/m² bei offenem Tor auf der Windseite. Das Dach muss dann gegen
1.08 kN/m² nach oben halten, doppelt so viel wie aussen allein.

An den Kanten ist der Sog örtlich höher; dafür gibt der Anhang C die Streifen
$m$, $n$ und $o$. Sie gelten für die Teile, die dort befestigt sind, und
zählen nicht zur Gesamtkraft.
