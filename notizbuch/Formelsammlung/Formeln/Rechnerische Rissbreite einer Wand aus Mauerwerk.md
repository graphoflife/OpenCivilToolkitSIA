---
erzeugt: 7ade25af5cb2
art: formel
tags: [formel]
normstelle: "SIA 266:2015, 4.4.1.5, Gl. (21); SIA 266:2015, 4.2.2.1"
---
> [!info] Normstelle
> SIA 266:2015, 4.4.1.5, Gl. (21); SIA 266:2015, 4.2.2.1

*In der Herleitung: «Rechnerische Rissbreite»*

$$
r = \left(1 + \varphi\right) \cdot k_r \cdot \frac{N_m \cdot h_0}{E_{xk} \cdot l_w \cdot t_w}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\varphi$ | Endkriechwert | – | Zwischenwert |
| $k_r$ | Beiwert der Rissbreite | – | [[Beiwert der Rissbreite einer Wand aus Mauerwerk]] |
| $N_m$ | Normalkraft in halber Höhe | kN | [[Normalkraft eines Pfeilers in halber Höhe]] |
| $h_0$ | Schichthöhe | mm | Zwischenwert |
| $E_{xk}$ | Elastizitätsmodul der Wand | N/mm² | Zwischenwert |
| $l_w$ | Breite des Pfeilers | mm | Zwischenwert |
| $t_w$ | Dicke der Wand | mm | Zwischenwert |

## Beispiel

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\begin{aligned}
  r &= \left(1 + \varphi\right) \cdot k_r \cdot \frac{N_m \cdot h_0}{E_{xk} \cdot l_w \cdot t_w} \\
  &= \left(1 + 1.5\right) \cdot 3.09 \cdot \frac{73\,\mathrm{kN} \cdot 200\,\mathrm{mm}}{7000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2000\,\mathrm{mm} \cdot 150\,\mathrm{mm}} \\
  &= 0.054\,\mathrm{mm}
\end{aligned}
$$

## Im Code

- [[opencivil.mauerwerk.gebrauch#Rissbreite.stelle|Rissbreite.stelle]]

## Themen

- [[Mauerwerk]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Der Riss ist die Dehnung des offenen Randes, summiert über eine Lage aus
Stein und Lagerfuge, $h_0$: was sich über diese Höhe dehnt, öffnet die eine
Fuge. $k_r \cdot N_m/(E_{xk} \cdot l_w \cdot t_w)$ ist diese Dehnung, siehe
[[Beiwert der Rissbreite einer Wand aus Mauerwerk]].

- Gerechnet wird mit dem kennzeichnenden Modul $E_{xk}$ und den Lasten
  einer Kombination des Gebrauchs, quasi-ständig: $g + \psi_2 \cdot q$
  nach SIA 260:2013, Gl. (22).
- Über die Zeit kriecht das Mauerwerk. Der Faktor $(1 + \varphi)$ macht
  aus der elastischen Dehnung die am Ende (4.2.2.1). Die Verformung der
  Wand, aus der $e_z$ kommt, rechnet das Werkzeug ohne ihn, mit $E_{xk}$ –
  nach Vorgabe, nicht nachgeschlagen.
- $e_z$ ist die grösste Ausmitte der verformten Wand unter $N_m$, nach
  Theorie 2. Ordnung mit Figur 3. Hat die Kombination eine Querlast,
  rechnet die Wand mit ihr (4.4.4).
- $N_m$ gilt über die ganze Höhe, die Normalkraft in halber Höhe wie beim
  Gewölbe der Querlast. Eine Drehung, die eine Decke der Wand aufzwingt
  (4.4.1.2, die unteren Bilder der Figur 12), rechnet das Werkzeug nicht.

Verglichen wird mit dem Richtwert der Tabelle 8: 0.20 mm bei normaler,
0.05 mm bei hoher Anforderung.

Beispiel: Eine Kellerwand, 2 m breit und 150 mm dick, trägt im Gebrauch
66 kN mit 45 mm Ausmitte, in halber Höhe 73 kN. Sie ist gedrungen,
$h_w/h_E = 0.11$, also bleibt $e_z = 45$ mm $= 0.3 \cdot t_w$ und
$k_r = 3.09$. Mit $h_0 = 200$ mm wird

$$
r = 2.5 \cdot 3.09 \cdot \frac{73\,\mathrm{kN} \cdot 200\,\mathrm{mm}}{7000\,\mathrm{N/mm^2} \cdot 2000\,\mathrm{mm} \cdot 150\,\mathrm{mm}} = 0.054\,\mathrm{mm},
$$

knapp über den 0.05 mm der hohen Anforderung.
