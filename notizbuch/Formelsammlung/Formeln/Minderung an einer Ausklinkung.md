---
erzeugt: 305d739c1510
art: formel
tags: [formel]
normstelle: "SIA 265:2012, Tabelle 12, (58)"
---
> [!info] Normstelle
> SIA 265:2012, Tabelle 12, (58)

*In der Herleitung: «Minderung, weil die Ecke das Holz quer zur Faser aufreisst»*

$$
k_{red} = \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right]
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\Delta h_0$ | – | mm | Zwischenwert |
| $h$ | Höhe des Trägers | mm | Vorgabe |
| $h_{ef}$ | – | mm | [[Resthöhe an einer Ausklinkung]] |
| $c$ | – | mm | [[Abstand der Auflagerkraft zur Ausklinkung]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\begin{aligned}
  k_{red} &= \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right] \\
  &= \min\left[1;\ \frac{\sqrt{\frac{45\,\mathrm{mm}}{240\,\mathrm{mm}}}}{\sqrt{\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}} + 0.8 \cdot \frac{80\,\mathrm{mm}}{240\,\mathrm{mm}} \cdot \sqrt{\frac{240\,\mathrm{mm}}{200\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}}}\right] \\
  &= 0.77
\end{aligned}
$$

## Gebraucht von

- [[Schubwiderstand an einer Ausklinkung]]

## Im Code

- [[opencivil.verbindungen.nachweise_druck#Kerbschub|Kerbschub._k_red]]

## Themen

- [[Querkraft an der Ausklinkung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

An der einspringenden Ecke springt die Kraft um: unten hört das Holz auf, und
alles muss nach oben. Dabei zieht sie quer zur Faser, wo Holz am schwächsten ist,
und ein Riss läuft vom Eck längs in den Träger. Kleine und tiefe Ausklinkungen
sind beide empfindlich; ein hoher Träger ist es mehr als ein niedriger, weil der
Festwert der Holzart nicht mitwächst.
