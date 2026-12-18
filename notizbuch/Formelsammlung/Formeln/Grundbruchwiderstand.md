---
erzeugt: 669b51844486
art: formel
tags: [formel]
normstelle: "Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5"
---
> [!info] Normstelle
> Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5

*In der Herleitung: «Grundbruchwiderstand»*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R}
$$

*In der Herleitung: «Grundbruchwiderstand»*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $\sigma_f$ | Bruchspannung in der Sohle | kPa | [[Bruchspannung in der Sohle]] |
| $b$ | Breite des Fundaments | m | Vorgabe |
| $L$ | Länge des Fundaments | m | Vorgabe |
| $\gamma_R$ | Widerstandsbeiwert des Grundbruchs und des Gleitens | – | Vorgabe |
| $b'$ | Wirksame Breite | m | [[Wirksame Breite der Sohle]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R} = \frac{\max\left[0;\ 568.8\,\mathrm{kPa}\right] \cdot 2\,\mathrm{m} \cdot 2.5\,\mathrm{m}}{1.2} = 2369.8\,\mathrm{kN}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 42.7\,\mathrm{kPa}\right] \cdot 0.68\,\mathrm{m}}{1.2} = 24.2\,\mathrm{kN}/\mathrm{m}
$$

## Im Code

- [[opencivil.geotechnik.fundament#Fundamentnachweis.geteilt|Fundamentnachweis.geteilt]]

## Themen

- [[Grundbruch]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Die [[Bruchspannung in der Sohle]] mal Sohlfläche, wie das Buch die Bruchlast
des Rechteckfundaments schreibt (Kap. 9.2.11). Weil $\varphi_{eff}$ und
$c_{eff}$ schon Bemessungswerte sind, ist $N_{Rd}$ ein Bemessungswiderstand
und steht direkt gegen $N_{Ed}$ (SIA 267:2013, 8.5.3.5) – ohne einen
globalen Sicherheitsfaktor, wie ihn das Buch für die zulässige Last
verwendet. Den Widerstandsbeiwert $\gamma_R$ der Norm (8.5.2.1) setzt das
Werkzeug 1.0. Ergibt die Formel eine negative Bruchspannung, gilt null.

Steht die Last ausmittig, ist die Sohlfläche die wirksame, $b' \cdot L'$
([[Wirksame Breite der Sohle]], [[Wirksame Länge der Sohle]]); am Streifen
gilt alles je Meter, ohne $L$.
