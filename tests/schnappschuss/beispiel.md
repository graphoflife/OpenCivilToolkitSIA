# Beispiel

945 Berechnungen ausgeführt, 1114 Werte bestimmt.

## Herleitung

### Beton: C30/37

**Charakteristische Zylinderdruckfestigkeit** *(SIA 262:2025, 3.1.2.2.1, Tabelle 3)*

$$
f_{ck} = 30\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Beiwert zur Berücksichtigung der Festigkeitsminderung** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right] = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{30\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] = 1
$$

**Beiwert für die Dauer der Einwirkung** *(SIA 262:2025, 4.2.1.3)*

$$
\eta_t = 1
$$

**Teilsicherheitsbeiwert für Beton** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_c = 1.5
$$

**Bemessungswert der Betondruckfestigkeit** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c} = \frac{1 \cdot 1 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Dehnung am Ende des ansteigenden Astes** *(SIA 262:2025, 4.2.1.4, Tabelle 8)*

$$
\varepsilon_{c1d} = 2\,\text{‰}
$$

**Bruchdehnung des Betons** *(SIA 262:2025, 4.2.1.4, Tabelle 8)*

$$
\varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Beiwert des Elastizitätsmoduls je nach Gestein** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
k_E = 10000
$$

**Mittelwert der Zylinderdruckfestigkeit** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 30\,\mathrm{N}/\mathrm{mm}^{2} + 8\,\mathrm{N}/\mathrm{mm}^{2} = 38\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Mittelwert des Elastizitätsmoduls** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} = 10000 \cdot \sqrt[3]{38} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{cm}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Bemessungswert der Schubspannungsgrenze** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} = \frac{0.3 \cdot \sqrt{30}}{1.5} = 1.1\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Mittelwert der Zugfestigkeit** *(SIA 262:2025, 3.1.2.2.4, Tabelle 3)*

$$
f_{ctm} = 2.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Teilsicherheitsbeiwert für den Elastizitätsmodul, Druckglieder mit Einflüssen 2. Ordnung** *(SIA 262:2025, 4.2.1.17)*

$$
\gamma_{cE} = 1.2
$$

**Bemessungswert des Elastizitätsmoduls** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}} = \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{1.2} = 28016\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Dichte des Stahlbetons**

$$
\rho_{sb} = 2500\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Dichte des Betons, unbewehrt**

$$
\rho_c = 2400\,\mathrm{kg}/\mathrm{m}^{3}
$$

### Betonstahl: B500B

**Elastizitätsmodul des Betonstahls** *(SIA 262:2025, 3.2.2.4)*

$$
E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Charakteristische Fliessgrenze** *(SIA 262:2025, 3.2.2.2, Tabelle 5)*

$$
f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Teilsicherheitsbeiwert für Betonstahl** *(SIA 262:2025, 2.4.2.6)*

$$
\gamma_s = 1.15
$$

**Bemessungswert der Fliessgrenze** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Charakteristische Fliessgrenze auf Druck** *(SIA 262:2025, 4.2.2.2, Figur 16)*

$$
f_{yk}^{-} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bemessungswert der Fliessgrenze auf Druck** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s} = \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{1.15} = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bemessungswert der Dehnung bei Höchstlast** *(SIA 262:2025, 4.2.2.1, Tabelle 9)*

$$
\varepsilon_{ud} = 4.5\,\%
$$

### Baustahl: S355

**Elastizitätsmodul des Baustahls** *(SIA 263:2013, 3.2.2.1)*

$$
E_a = 210000\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Dichte des Baustahls** *(SIA 263:2013, 3.2.2.1)*

$$
\rho_a = 7850\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Streckgrenze** *(SIA 263:2013, 3.2.2.3, Tabelle 1)*

$$
f_y = 355\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Fliessschubspannung** *(SIA 263:2013, 3.2.2.3, Tabelle 1)*

$$
\tau_y = 205\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Zugfestigkeit** *(SIA 263:2013, 3.2.2.3, Tabelle 1)*

$$
f_u = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise** *(SIA 263:2013, 4.1.3)*

$$
\gamma_{M1} = 1.05
$$

**Bemessungswert der Streckgrenze** *(SIA 263:2013, 4.1.1, (1); 4.1.3)*

$$
f_{yd} = \frac{f_y}{\gamma_{M1}} = \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt** *(SIA 263:2013, 4.1.3)*

$$
\gamma_{M2} = 1.25
$$

### Holz: GL24h

**Rohdichte, 5%-Fraktil** *(SIA 265:2012, 3.3.2, Tabelle 6; 3.4.2.2, Tabelle 7)*

$$
\rho_k = 380\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Bemessungswert der Zugfestigkeit in Faserrichtung** *(SIA 265:2012, 3.3.2, Tabelle 6; 3.4.2.2, Tabelle 7)*

$$
f_{t,0,d} = 12\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bemessungswert der Druckfestigkeit in Faserrichtung** *(SIA 265:2012, 3.3.2, Tabelle 6; 3.4.2.2, Tabelle 7)*

$$
f_{c,0,d} = 14.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bemessungswert der Biegefestigkeit** *(SIA 265:2012, 3.3.2, Tabelle 6; 3.4.2.2, Tabelle 7)*

$$
f_{m,d} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bemessungswert der Schubfestigkeit** *(SIA 265:2012, 3.3.2, Tabelle 6; 3.4.2.2, Tabelle 7)*

$$
f_{v,d} = 1.8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bemessungswert der Druckfestigkeit quer zur Faser** *(SIA 265:2012, 3.3.2, Tabelle 6; 3.4.2.2, Tabelle 7)*

$$
f_{c,90,d} = 1.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

### Flüssigkeit: Wasser

**Dichte der Flüssigkeit**

$$
\rho_{fl} = 1000\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Erdbeschleunigung**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Raumlast der Flüssigkeit**

$$
\gamma_{fl} = \rho_{fl} \cdot g = 1000\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### Boden: Auffüllung

**Raumlast über dem Grundwasser, feucht** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{\text{Auffüllung}} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast unter dem Grundwasser, gesättigt** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{g,\text{Auffüllung}} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Auffüllung}} = 30{}^{\circ}
$$

**Kohäsion, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Auffüllung}} = 0\,\mathrm{kPa}
$$

**Steifemodul, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Auffüllung}} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Boden: Kies, sandig

**Reibungswinkel, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Kies, sandig}} = 32{}^{\circ}
$$

**Kohäsion, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Kies, sandig}} = 0\,\mathrm{kPa}
$$

**Raumlast über dem Grundwasser, feucht** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{\text{Kies, sandig}} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast unter dem Grundwasser, gesättigt** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{g,\text{Kies, sandig}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Zusammendrückungsmodul, Erstbelastung** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Zusammendrückungsmodul, Wiederbelastung** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Kies, sandig}} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Steifemodul, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Kies, sandig}} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Boden: Silt, tonig

**Zusammendrückungsmodul, Erstbelastung** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Silt, tonig}} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Zusammendrückungsmodul, Wiederbelastung** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Silt, tonig}} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Boden: Moräne

**Zusammendrückungsmodul, Erstbelastung** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,\text{Moräne}} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Zusammendrückungsmodul, Wiederbelastung** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,\text{Moräne}} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Raumlast über dem Grundwasser, feucht** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{\text{Moräne}} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast unter dem Grundwasser, gesättigt** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{g,\text{Moräne}} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
\varphi'_{k,\text{Moräne}} = 36{}^{\circ}
$$

**Kohäsion, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
c'_{k,\text{Moräne}} = 5\,\mathrm{kPa}
$$

**Steifemodul, charakteristisch** *(SIA 267:2013, 1.2.1)*

$$
E_{s,k,\text{Moräne}} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Plattenanalyse: Decke über EG

**Plattendicke**

$$
h = 300\,\mathrm{mm}
$$

**Betrachtete Breite (x)**

$$
b = 1000\,\mathrm{mm}
$$

**Betrachtete Breite (y)**

$$
b_y = 1000\,\mathrm{mm}
$$

**Überdeckung unten** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, Tabelle 18)*

$$
c_{nom,u} = 35\,\mathrm{mm}
$$

**Überdeckung oben** *(SIA 262:2025, 5.2.2.1; 5.2.2.4, Tabelle 18)*

$$
c_{nom,o} = 35\,\mathrm{mm}
$$

**Bewehrungsquerschnitt über die Breite b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Bewehrungsmass je Kubikmeter Beton**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h} = \frac{4712\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{1000\,\mathrm{mm} \cdot 300\,\mathrm{mm}} = 123\,\mathrm{kg}/\mathrm{m}^{3}
$$

**Höhe der Distanzhalter**

$$
\begin{aligned}
  h_{Dist} &= \text{OK innere untere Lage} - \text{UK innere obere Lage} \\
  &= 235\,\mathrm{mm} - 59\,\mathrm{mm} \\
  &= 176\,\mathrm{mm}
\end{aligned}
$$

**Randabstände, Tiefen ab Oberkante und Bewehrungsquerschnitte**

| Bewehrung | Richtung | Stahl | $\varnothing\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ | Randabstand [mm] | $z\ [\mathrm{mm}]$ | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 1. Lage Grundbewehrung | y | B500B | $12$ | $150$ | $41$ | $259$ | $754$ |
| 2. Lage Grundbewehrung | x | B500B | $18$ | $150$ | $56$ | $244$ | $1696$ |
| 2. Lage Zulage | x | B500B | $12$ | $150$ | $59$ | $241$ | $754$ |
| 3. Lage Grundbewehrung | x | B500B | $12$ | $150$ | $53$ | $53$ | $754$ |
| 4. Lage Grundbewehrung | y | B500B | $12$ | $150$ | $41$ | $41$ | $754$ |

### Resistenzlinie aus Handrechnung – x-Richtung

**Rechenwahl**

$$
\text{Bemessungswerte}\ f_{cd},\ f_{yd} \qquad \text{Handrechnung}
$$

**Schwerpunkt der zusammengefassten Lage – 2. Lage Grundbewehrung + 2. Lage Zulage**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Bewehrungsquerschnitt der zusammengefassten Lage**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Zusammengefasste Bewehrung**

| Seite | $A_s\ [\mathrm{mm}^2]$ | $z\ [\mathrm{mm}]$ | $f_{yd}\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: |
| 2. Lage Grundbewehrung + 2. Lage Zulage | $2450$ | $243.1$ | $435$ |
| 3. Lage Grundbewehrung | $754$ | $53.0$ | $435$ |

#### Grösste Druckkraft

**Gleichmässiger Druck, ohne Bewehrung** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd} = -1000\,\mathrm{mm} \cdot 300\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = -6000\,\mathrm{kN}
$$

**Zugehöriges Moment**

$$
M_{Rd}(N_{Rd}^{-}) = 0\,\mathrm{kNm}
$$

#### Grösste Zugkraft

**Beide Lagen fliessen auf Zug** *(SIA 262:2025, 4.2.2.2, Figur 16)*

$$
\begin{aligned}
  N_{Rd}^{+} &= A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd} \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 1393.2\,\mathrm{kN}
\end{aligned}
$$

**Kräfte mal Hebelarm um die halbe Höhe**

$$
\begin{aligned}
  M_{Rd}(N_{Rd}^{+}) &= A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(53\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right) \\
  &= 67.4\,\mathrm{kNm}
\end{aligned}
$$

#### Positives Moment (Zug unten)

**Statische Höhe der Lage unten, ab dem gedrückten Rand oben**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Druckzonenhöhe aus dem Kräftegleichgewicht** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 62.7\,\mathrm{mm}
$$

**Momentenwiderstand bei reiner Biegung**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{+} &= A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right) \\
  &= 2450\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \frac{0.85 \cdot 62.7\,\mathrm{mm}}{2}\right) \\
  &= 230.6\,\mathrm{kNm}
\end{aligned}
$$

**Nulllinie auf halber Höhe**

$$
x^{+} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Dehnung der Zugbewehrung** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, Tabelle 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}} = \left(243.1\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.17\,\text{‰}
$$

**Stahlspannung, höchstens die Fliessgrenze** *(SIA 262:2025, 4.2.2.2, Figur 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.17\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 434\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Kräftegleichgewicht**

$$
\begin{aligned}
  N_{Rd}^{+} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -1485.6\,\mathrm{kN}
\end{aligned}
$$

**Momentengleichgewicht um die halbe Höhe**

$$
\begin{aligned}
  M_{Rd}^{+} &= \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right] \\
  &= \left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 2450\,\mathrm{mm}^{2} \cdot 434\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(243.1\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= 319\,\mathrm{kNm}
\end{aligned}
$$

#### Negatives Moment (Zug oben)

**Statische Höhe der Lage oben, ab dem gedrückten Rand unten**

$$
d_{3,x} = h - z_{3,x} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Druckzonenhöhe aus dem Kräftegleichgewicht** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x^{-} = \frac{A_{s,3,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}} = \frac{754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2}}{0.85 \cdot 1000\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}} = 19.3\,\mathrm{mm}
$$

**Momentenwiderstand bei reiner Biegung**

$$
\begin{aligned}
  M_{Rd}(N_{Ed}=0)^{-} &= -A_{s,3,x} \cdot f_{yd} \cdot \left(d_{3,x} - \frac{0.85 \cdot x^{-}}{2}\right) \\
  &= -754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \frac{0.85 \cdot 19.3\,\mathrm{mm}}{2}\right) \\
  &= -78.3\,\mathrm{kNm}
\end{aligned}
$$

**Nulllinie auf halber Höhe**

$$
x^{-} = \frac{h}{2} = \frac{300\,\mathrm{mm}}{2} = 150\,\mathrm{mm}
$$

**Dehnung der Zugbewehrung** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, Tabelle 8)*

$$
\varepsilon_s^{-} = \left(d_{3,x} - x^{-}\right) \cdot \frac{\varepsilon_{c2d}}{x^{-}} = \left(247\,\mathrm{mm} - 150\,\mathrm{mm}\right) \cdot \frac{3.5\,\text{‰}}{150\,\mathrm{mm}} = 2.26\,\text{‰}
$$

**Stahlspannung, höchstens die Fliessgrenze** *(SIA 262:2025, 4.2.2.2, Figur 16)*

$$
\begin{aligned}
  \sigma_{sd} &= \min\left[E_s \cdot \varepsilon_s^{-};\ f_{yd}\right] \\
  &= \min\left[200000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2.26\,\text{‰};\ 435\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 435\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Kräftegleichgewicht**

$$
\begin{aligned}
  N_{Rd}^{-} &= -f_{cd} \cdot b \cdot 0.85 \cdot x^{-} + A_{s,3,x} \cdot \sigma_{sd} \\
  &= -20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= -2222.2\,\mathrm{kN}
\end{aligned}
$$

**Momentengleichgewicht um die halbe Höhe**

$$
\begin{aligned}
  M_{Rd}^{-} &= -\left[f_{cd} \cdot b \cdot 0.85 \cdot x^{-} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{-}}{2}\right) + A_{s,3,x} \cdot \sigma_{sd} \cdot \left(d_{3,x} - \tfrac{h}{2}\right)\right] \\
  &= -\left[20\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 0.85 \cdot 150\,\mathrm{mm} \cdot \left(\tfrac{300\,\mathrm{mm}}{2} - \tfrac{0.85 \cdot 150\,\mathrm{mm}}{2}\right) + 754\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left(247\,\mathrm{mm} - \tfrac{300\,\mathrm{mm}}{2}\right)\right] \\
  &= -251.7\,\mathrm{kNm}
\end{aligned}
$$

**Eckpunkte der Resistenzlinie aus Handrechnung**

| Eckpunkt | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{-}$ | $-6000.0$ | $0.0$ |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |
| $N_{Rd}^{+}$ | $1393.2$ | $67.4$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $0.0$ | $-78.3$ |
| $M_{Rd}(x=\tfrac{h}{2})^{-}$ | $-2222.2$ | $-251.7$ |

#### Nachweis – Feld

**Einwirkung**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Widerstand bei N\_Ed = 0.0 kN – ein Eckpunkt liegt genau dort**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,x,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{230.6\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.31 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Nachweis – Feld mit Druck

**Einwirkung**

$$
M_{Ed} = 100\,\mathrm{kNm} \qquad N_{Ed} = -300\,\mathrm{kN}
$$

**Widerstand bei festgehaltenem N\_Ed = -300.0 kN**

$$
\begin{aligned}
  M_{Rd} &= M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right) \\
  &= 319\,\mathrm{kNm} + \frac{-300\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)}{0\,\mathrm{kN} - \left(-1485.6\,\mathrm{kN}\right)} \cdot \left(230.6\,\mathrm{kNm} - 319\,\mathrm{kNm}\right) \\
  &= 248.5\,\mathrm{kNm}
\end{aligned}
$$

**Stützpunkte der Interpolation**

| Punkt | $N\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| $M_{Rd}(x=\tfrac{h}{2})^{+}$ | $-1485.6$ | $319.0$ |
| $M_{Rd}(N_{Ed}=0)^{+}$ | $0.0$ | $230.6$ |

**Erfüllungsgrad**

$$
\alpha_{eff,x,\text{Feld mit Druck}} = \frac{M_{Rd}}{M_{Ed}} = \frac{248.5\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.48 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Nachweis – Stütze

**Einwirkung**

$$
M_{Ed} = -50\,\mathrm{kNm} \qquad N_{Ed} = 0\,\mathrm{kN}
$$

**Widerstand bei N\_Ed = 0.0 kN – ein Eckpunkt liegt genau dort**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,x,\text{Stütze}} = \frac{M_{Rd}}{M_{Ed}} = \frac{-78.3\,\mathrm{kNm}}{-50\,\mathrm{kNm}} = 1.57 \quad \Rightarrow \quad \text{erfüllt}
$$

### Vergrösserungsfaktor der Durchbiegung

**Vergrösserungsfaktor, gerissen – allgemein** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Kriechzahl** *(SIA 262:2025, 3.1.2.6)*

$$
\varphi = 2
$$

**Vergrösserungsfaktor, ungerissen** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi = 1 + 2 = 3
$$

**Bewehrung der Lage**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z} = 1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2} = 2450\,\mathrm{mm}^{2}
$$

**Gemeinsamer Schwerpunkt der Lage**

$$
\begin{aligned}
  z_{2,x} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Statische Höhe der Lage unten, ab dem gedrückten Rand oben**

$$
d_{2,x} = z_{2,x} = 243.1\,\mathrm{mm}
$$

**Bewehrungsgehalt unten** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.01008
$$

**Statische Höhe der Lage oben, ab dem gedrückten Rand unten**

$$
d_{3,x,g} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Bewehrungsgehalt oben** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{o} = \frac{A_{s,3,x,g}}{b \cdot d_{3,x,g}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00305
$$

**Bewehrungsgehalt der Gegenseite, Zug unten** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}} = \frac{754\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 243.1\,\mathrm{mm}} = 0.0031
$$

**Vergrösserungsfaktor, gerissen, Zug unten** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II} &= \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.0031}{10 \cdot 0.01008^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{243.1\,\mathrm{mm}}\right)^{3} \\
  &= 4.18
\end{aligned}
$$

**Vergrösserungsfaktor, Zug unten** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right) = \max\left(3;\ 4.18\right) = 4.18
$$

**Bewehrungsgehalt der Gegenseite, Zug oben** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{o} = \frac{A_{s,2,x}}{b \cdot d_{3,x,g}} = \frac{2450\,\mathrm{mm}^{2}}{1000\,\mathrm{mm} \cdot 247\,\mathrm{mm}} = 0.00992
$$

**Vergrösserungsfaktor, gerissen, Zug oben** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\begin{aligned}
  \omega_{II}' &= \frac{1 - 20 \cdot \rho'_{o}}{10 \cdot \rho_{o}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{3,x,g}}\right)^{3} \\
  &= \frac{1 - 20 \cdot 0.00992}{10 \cdot 0.00305^{0.7}} \cdot \left(0.75 + 0.1 \cdot 2\right) \cdot \left(\frac{300\,\mathrm{mm}}{247\,\mathrm{mm}}\right)^{3} \\
  &= 7.86
\end{aligned}
$$

**Vergrösserungsfaktor, Zug oben** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w' = \max\left(\omega_{I};\ \omega_{II}'\right) = \max\left(3;\ 7.86\right) = 7.86
$$

### Verformung

> **Annahme:** w ist mit der Steifigkeit E\_cm ermittelt, also mit γ\_cE = 1.0 (SIA 262:2025, 4.2.1.16). Grenzwert w\_max = L/350 nach SIA 260:2013, Anhang A, Tabelle 3: unter häufiger Last, für Funktionstüchtigkeit und Komfort. Die Tabelle meint dort nur einen Teil der Durchbiegung, was nach dem Einbau dazukommt oder was die veränderlichen Lasten bewirken; gehalten wird die ganze samt Kriechen, das liegt sicher. Welches Kriterium gilt, legt das Projekt fest (SIA 262:2025, 4.4.3.2.1).

#### Verformung – Feld

**Wirksame Durchbiegung, Zug unten** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w = 4.18 \cdot 3.5\,\mathrm{mm} = 14.6\,\mathrm{mm}
$$

**Grenzwert der Durchbiegung** *(SIA 260:2013, Anhang A, Tabelle 3)*

$$
w_{max} = \frac{L}{350} = \frac{6\,\mathrm{m}}{350} = 17.1\,\mathrm{mm}
$$

**Durchbiegung gegen Grenzwert**

$$
w_{eff} = 14.6\,\mathrm{mm} \quad \le \quad w_{max} = 17.1\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,w,\text{Feld}} = \frac{w_{max}}{w_{eff}} = \frac{17.1\,\mathrm{mm}}{14.6\,\mathrm{mm}} = 1.17 \quad \Rightarrow \quad \text{erfüllt}
$$

### Konstruktive Regeln

> **Annahme:** Grundbewehrung und Zulage liegen abwechselnd: jeder Stab der weiter geteilten Reihe mitten zwischen zwei Stäben der enger geteilten – nach Vorgabe, nicht nachgeschlagen.

#### Teilung der Hauptbewehrung

**Grösste Teilung der Hauptbewehrung** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right) = \min\left(1.2 \cdot 300\,\mathrm{mm};\ 300\ \mathrm{mm}\right) = 300\,\mathrm{mm}
$$

**Grösster Achsabstand – 2. Lage**

$$
s_{2,x} = \frac{s_{2,x,g}}{2} = \frac{150\,\mathrm{mm}}{2} = 75\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KR,s,2} = \frac{s_{max}}{s_{2,x}} = \frac{300\,\mathrm{mm}}{75\,\mathrm{mm}} = 4.00 \quad \Rightarrow \quad \text{erfüllt}
$$

**Teilung – 3. Lage**

$$
s_{3,x,g} = 150\,\mathrm{mm} \quad \le \quad s_{max} = 300\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KR,s,3} = \frac{s_{max}}{s_{3,x,g}} = \frac{300\,\mathrm{mm}}{150\,\mathrm{mm}} = 2.00 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Lichter Abstand

**Lichter Abstand – 1. Lage**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Kleinster lichter Abstand – 1. Lage** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,1,y} &= \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{1,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KR,a,1} = \frac{a_{1,y}}{a_{min,1,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{erfüllt}
$$

**Lichter Abstand – 2. Lage**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2} = \frac{150\,\mathrm{mm}}{2} - \frac{18\,\mathrm{mm} + 12\,\mathrm{mm}}{2} = 60\,\mathrm{mm}
$$

**Kleinster lichter Abstand – 2. Lage** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,2,x} &= \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 18\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{2,x} = 60\,\mathrm{mm}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KR,a,2} = \frac{a_{2,x}}{a_{min,2,x}} = \frac{60\,\mathrm{mm}}{32\,\mathrm{mm}} = 1.88 \quad \Rightarrow \quad \text{erfüllt}
$$

**Lichter Abstand – 3. Lage**

$$
a_{3,x} = s_{3,x,g} - \varnothing_{3,x,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Kleinster lichter Abstand – 3. Lage** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,3,x} &= \max\left(D_{max};\ \varnothing_{3,x,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{3,x} = 138\,\mathrm{mm}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KR,a,3} = \frac{a_{3,x}}{a_{min,3,x}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{erfüllt}
$$

**Lichter Abstand – 4. Lage**

$$
a_{4,y} = s_{4,y,g} - \varnothing_{4,y,g} = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Kleinster lichter Abstand – 4. Lage** *(SIA 262:2025, 5.2.3.2)*

$$
\begin{aligned}
  a_{min,4,y} &= \max\left(D_{max};\ \varnothing_{4,y,g};\ 20\ \mathrm{mm}\right) \\
  &= \max\left(32\,\mathrm{mm};\ 12\,\mathrm{mm};\ 20\ \mathrm{mm}\right) \\
  &= 32\,\mathrm{mm} \quad \le \quad a_{4,y} = 138\,\mathrm{mm}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KR,a,4} = \frac{a_{4,y}}{a_{min,4,y}} = \frac{138\,\mathrm{mm}}{32\,\mathrm{mm}} = 4.31 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Lichter Abstand 2. Lage (kleinster Erfüllungsgrad).

### Kennzahlen

Die Eckpunkte stehen schon oben, in der Handrechnung der Resistenzlinie mit Bemessungswerten.

#### Biegung und Normalkraft

**Momentenwiderstand bei N\_Ed = 0, Zug unten**

$$
M_{Rd}^{+}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{+} = 230.6\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}} = \frac{62.7\,\mathrm{mm}}{243.1\,\mathrm{mm}} = 0.258
$$

**Momentenwiderstand bei N\_Ed = 0, Zug oben**

$$
M_{Rd}^{-}(N_{Ed} = 0) = M_{Rd}(N_{Ed}=0)^{-} = -78.3\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug oben**

$$
\left(x/d\right)^{-} = \frac{x^{-}}{d_{3,x}} = \frac{19.3\,\mathrm{mm}}{247\,\mathrm{mm}} = 0.078
$$

**Zugwiderstand bei M\_Ed = 0**

$$
\begin{aligned}
  N_{Rd}^{+}(M_{Ed} = 0) &= N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right) \\
  &= 1393.2\,\mathrm{kN} + \frac{0\,\mathrm{kNm} - 67.4\,\mathrm{kNm}}{-78.3\,\mathrm{kNm} - 67.4\,\mathrm{kNm}} \cdot \left(0\,\mathrm{kN} - 1393.2\,\mathrm{kN}\right) \\
  &= 748.8\,\mathrm{kN}
\end{aligned}
$$

**Stützpunkte der Interpolation**

| Punkt | $M\ [\mathrm{kNm}]$ | $N\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| $N_{Rd}^{+}$ | $67.4$ | $1393.2$ |
| $M_{Rd}(N_{Ed}=0)^{-}$ | $-78.3$ | $0.0$ |

**Druckwiderstand bei M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-} = -6000\,\mathrm{kN}
$$

#### Querkraftwiderstand ohne Bügel bei N\_Ed = 0

**Beiwert der Gesteinskörnung** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

**Schwerpunkt der gezogenen Bewehrung, Zug unten**

$$
\begin{aligned}
  z_s^{+} &= \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}} \\
  &= \frac{1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm} + 754\,\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}}{1696\,\mathrm{mm}^{2} + 754\,\mathrm{mm}^{2}} \\
  &= 243.1\,\mathrm{mm}
\end{aligned}
$$

**Statische Höhe der Lage unten, ab dem gedrückten Rand oben**

$$
d^{+} = z_s^{+} = 243.1\,\mathrm{mm}
$$

**Wirksame Höhe (Einlage nicht massgebend)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+} = 243.1\,\mathrm{mm}
$$

**Zug unten, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} = 266.3\,\mathrm{kN}/\mathrm{m}
$$

**Zug unten, M\_Ed = M\_Rd: Dehnung beim Fliessbeginn** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Beiwert für den Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 243.1 \cdot 1.2} = 0.612 \quad \left(d^{+}\ \text{in}\ \mathrm{mm}\right)
$$

**Zug unten, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) &= k_d^{+} \cdot \tau_{cd} \cdot d_v^{+} \\
  &= 0.612 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 243.1\,\mathrm{mm} \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Statische Höhe der Lage oben, ab dem gedrückten Rand unten**

$$
d^{-} = h - z_{3,x,g} = 300\,\mathrm{mm} - 53\,\mathrm{mm} = 247\,\mathrm{mm}
$$

**Wirksame Höhe (Einlage nicht massgebend)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{-} = d^{-} = 247\,\mathrm{mm}
$$

**Zug oben, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{-}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{-} = 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} = 270.6\,\mathrm{kN}/\mathrm{m}
$$

**Zug oben, M\_Ed = M\_Rd: Dehnung beim Fliessbeginn** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{-} = \frac{f_{yd}}{E_s} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} = 2.174\,\text{‰}
$$

**Beiwert für den Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{-} = \frac{1}{1 + \varepsilon_v^{-} \cdot d^{-} \cdot k_g} = \frac{1}{1 + 2.174\,\text{‰} \cdot 247 \cdot 1.2} = 0.6081 \quad \left(d^{-}\ \text{in}\ \mathrm{mm}\right)
$$

**Zug oben, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
\begin{aligned}
  V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-}) &= k_d^{-} \cdot \tau_{cd} \cdot d_v^{-} \\
  &= 0.6081 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 247\,\mathrm{mm} \\
  &= 164.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Querkraftwiderstand ohne Bügel bei M\_Ed = 0, das Kleinere beider Seiten** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
\begin{aligned}
  V_{Rd,max} &= \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right] \\
  &= \min\left[266.3\,\mathrm{kN}/\mathrm{m};\ 270.6\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 266.3\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Querkraftwiderstand ohne Bügel bei M\_Ed = M\_Rd, das Kleinere beider Seiten** *(SIA 262:2025, 4.3.3.2.1, (35), (36); 4.3.3.2.2, (38))*

$$
\begin{aligned}
  V_{Rd,min} &= \min\left[V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+});\ V_{Rd}^{-}(M_{Ed} = M_{Rd}^{-})\right] \\
  &= \min\left[162.9\,\mathrm{kN}/\mathrm{m};\ 164.5\,\mathrm{kN}/\mathrm{m}\right] \\
  &= 162.9\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

### Querschnittsanalyse: Unterzug

**Fläche und Schwerpunkt eines Polygons (Satz von Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Trägheitsmomente eines Polygons, bezogen auf den Schwerpunkt**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Polygone des Querschnitts**

| Polygon | Material | liegt in | Ecken | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Polygon 1 | C30/37 | – | $4$ | $180000$ | $150.0$ | $300.0$ |

**Fläche des Bruttoquerschnitts**

$$
A = 180000\,\mathrm{mm}^{2}
$$

**Schwerpunkt, y**

$$
y_S = 150\,\mathrm{mm}
$$

**Schwerpunkt, z**

$$
z_S = 300\,\mathrm{mm}
$$

**Trägheitsmoment um y**

$$
I_y = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Trägheitsmoment um z**

$$
I_z = 1350\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Deviationsmoment**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Teilung einer Stablinie: gleiche Felder, auf die Länge gerundet**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Bewehrung**

| Element | $\text{Lage}\ [\mathrm{mm}]$ | Bewehrung | Stahl | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Linie 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $4 \varnothing 20\ @\ 66.7$ | B500B | $1257$ |
| Linie 2 | $(50;\ 550) \rightarrow (250;\ 550)$ | $2 \varnothing 12\ @\ 200.0$ | B500B | $226$ |

**Stahlfläche der Bewehrung**

$$
A_{s,tot} = 1483\,\mathrm{mm}^{2}
$$

**Bügelquerschnitt je Länge einer Schubwand (n Schnitte)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

**Schubwände**

| Wand | $\text{Achse}\ [\mathrm{mm}]$ | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | Bügel | $A_{sw}/s\ [\mathrm{mm}^2/\mathrm{m}]$ |
| :--- | :--- | ---: | ---: | :--- | ---: |
| Wand 1 | $(50;\ 50) \rightarrow (250;\ 50)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Wand 2 | $(250;\ 50) \rightarrow (250;\ 550)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Wand 3 | $(250;\ 550) \rightarrow (50;\ 550)$ | $200$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |
| Wand 4 | $(50;\ 550) \rightarrow (50;\ 50)$ | $500$ | $100$ | $1 \times \varnothing 10\ @\ 150$ | $524$ |

### Stellen aus dem Balkensystem

Aus dem Balkensystem «Rahmen»: die Stäbe mit dieser Querschnittsanalyse als Querschnitt, L2. Je Kombination über diese Stäbe zusammen die Stellen mit max M\_y, min M\_y, max M\_z, min M\_z, max N, min N, max \|V\_z\|, max \|V\_y\|, max \|T\| – was überall null ist, gibt keine –, je mit den übrigen Schnittgrössen an derselben Stelle. Jede ist ein Lastfall. Wo etwas springt, sagt ihr Name die Seite – links zum Anfang des Stabs hin, rechts zu seinem Ende –, und hat eine Grösse dort ihren Extremwert auf beiden Seiten, zählen beide.

Tragsicherheit: ihre Stellen gehen in jeden Nachweis, der je Lastfall rechnet.

Gebrauch, quasi-ständig: ihre Stellen gehen in die Stahlspannung aus der Rissbreite.

Kombinationen unter «Gebrauch, selten» gehen in keinen Nachweis dieser Analyse.

> **Annahme:** Die Achse des Stabs liegt im Schwerpunkt des Querschnitts, y\_S = 150 mm und z\_S = 300 mm: dort wirken die Schnittgrössen des Systems wie jeder Lastfall der Analyse.

> **Annahme:** Der Querschnitt ist vom Anfang des Stabs her gesehen, seine Unterseite auf der gestrichelten Faser: N, V\_z, M\_y und T sind die des Systems, M\_z und V\_y haben das andere Vorzeichen (nach Vorgabe, nicht nachgeschlagen).

**Die massgebenden Stellen – Tragsicherheit**

| Lastfall | massgebend für | $N\ [\mathrm{kN}]$ | $V_y\ [\mathrm{kN}]$ | $V_z\ [\mathrm{kN}]$ | $T\ [\mathrm{kNm}]$ | $M_y\ [\mathrm{kNm}]$ | $M_z\ [\mathrm{kNm}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT, L2 bei x = 2.99 m | max M\_y | $0.00$ | $0.00$ | $0.00$ | $0.00$ | $150.11$ | $0.00$ |
| GZT, L2 bei x = 6.00 m | max \|V\_z\| | $0.00$ | $0.00$ | $-99.65$ | $0.00$ | $0.00$ | $0.00$ |

**Die massgebenden Stellen – Gebrauch, quasi-ständig**

| Lastfall | massgebend für | $N\ [\mathrm{kN}]$ | $V_y\ [\mathrm{kN}]$ | $V_z\ [\mathrm{kN}]$ | $T\ [\mathrm{kNm}]$ | $M_y\ [\mathrm{kNm}]$ | $M_z\ [\mathrm{kNm}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Quasi-ständig, L2 bei x = 3.04 m | max M\_y | $0.00$ | $0.00$ | $0.00$ | $0.00$ | $107.03$ | $0.00$ |
| Quasi-ständig, L2 bei x = 0.00 m | min M\_y, max \|V\_z\| | $0.00$ | $0.00$ | $74.58$ | $0.00$ | $-6.48$ | $0.00$ |

**Querkraft über die Federn der Wände**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsion in den Zellen (Bredt, mehrzellig)** *(SIA 262:2025, 4.3.5.2, (55), Figur 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Kraft einer Wand: ihr Schubfluss über ihre Länge** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Widerstand einer Wand (Fachwerk, ihre Länge l als Hebelarm)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Druckfeld**

| Grenze | Wert |
| :--- | ---: |
| $\alpha_{min}$ | $30{}^{\circ}$ |
| $\alpha_{max}$ | $45{}^{\circ}$ |
| $k_c$ | $0.55$ |

**Schubwände und ihre Steifigkeit**

| Wand | $l\ [\mathrm{mm}]$ | $b_w\ [\mathrm{mm}]$ | $k = b_w l\ [\mathrm{mm}^2]$ | $A_{sw}/s\ [\mathrm{mm^2/m}]$ | Zelle |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Wand 1 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Wand 2 | $500$ | $100$ | $50000$ | $524$ | 1 |
| Wand 3 | $200$ | $100$ | $20000$ | $524$ | 1 |
| Wand 4 | $500$ | $100$ | $50000$ | $524$ | 1 |

#### Feld

**Einwirkung**

| Einwirkung | Wert |  |
| :--- | ---: | :--- |
| V\_y,Ed | $0.0$ | kN |
| V\_z,Ed | $150.0$ | kN |
| T\_Ed | $15.0$ | kNm |

**Versatz: Moment der Querkraftanteile um den Schwerpunkt**

$$
\Delta T = \sum_i V_i \cdot r_i = 0\,\mathrm{kNm}
$$

**Was die Zellen tragen**

$$
T_{Zellen} = T_{Ed} - \Delta T = 15\,\mathrm{kNm} - 0\,\mathrm{kNm} = 15\,\mathrm{kNm}
$$

**Umlauf-Schubfluss der Zellen (Bredt)**

| Zelle | $A_k\ [\mathrm{mm}^2]$ | $q_k\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: |
| Zelle 1 | $100000$ | $75.0$ |

**Je Wand: Kraft der Feder, ganze Kraft, Widerstand**

| Wand | $V_i\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd,s}\ [\mathrm{kN}]$ | $V_{Rd,c}\ [\mathrm{kN}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $\alpha_{eff}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wand 1 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Wand 2 | $75.0$ | $112.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $1.75$ |
| Wand 3 | $0.0$ | $15.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $5.26$ |
| Wand 4 | $-75.0$ | $37.5$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $5.26$ |

Massgebend: Wand 2.

**Erfüllungsgrad**

$$
\alpha_{eff,V,\text{Feld}} = \frac{V_{Rd}}{V_{Ed}} = \frac{197.2\,\mathrm{kN}}{112.5\,\mathrm{kN}} = 1.75 \quad \Rightarrow \quad \text{erfüllt}
$$

**Längszugkraft aus dem Druckfeld der Wände, je Wand in ihrer Mitte**

| Längszugkraft | Wert |  |
| :--- | ---: | :--- |
| $\Delta N = \sum \vert q\vert \, l \cot\alpha$ | $311.8$ | kN |
| $\Delta M_y = -\sum \Delta N_i (z_i - z_S)$ | $0.0$ | kNm |
| $\Delta M_z = -\sum \Delta N_i (y_i - y_S)$ | $-13.0$ | kNm |

Je Wand ΔN\_i = \|q\|·l·cot α, halb in jedem Gurt (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4).

#### GZT, L2 bei x = 6.00 m

**Einwirkung**

| Einwirkung | Wert |  |
| :--- | ---: | :--- |
| V\_y,Ed | $0.0$ | kN |
| V\_z,Ed | $-99.6$ | kN |
| T\_Ed | $0.0$ | kNm |

**Versatz: Moment der Querkraftanteile um den Schwerpunkt**

$$
\Delta T = \sum_i V_i \cdot r_i = 0\,\mathrm{kNm}
$$

**Was die Zellen tragen**

$$
T_{Zellen} = T_{Ed} - \Delta T = 0\,\mathrm{kNm} - \left(0\,\mathrm{kNm}\right) = 0\,\mathrm{kNm}
$$

**Umlauf-Schubfluss der Zellen (Bredt)**

| Zelle | $A_k\ [\mathrm{mm}^2]$ | $q_k\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: |
| Zelle 1 | $100000$ | $0.0$ |

**Je Wand: Kraft der Feder, ganze Kraft, Widerstand**

| Wand | $V_i\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd,s}\ [\mathrm{kN}]$ | $V_{Rd,c}\ [\mathrm{kN}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $\alpha_{eff}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wand 1 | $0.0$ | $0.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $\infty$ |
| Wand 2 | $-49.8$ | $49.8$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $3.96$ |
| Wand 3 | $0.0$ | $0.0$ | $30$ | $78.9$ | $95.3$ | $78.9$ | $\infty$ |
| Wand 4 | $49.8$ | $49.8$ | $30$ | $197.2$ | $238.2$ | $197.2$ | $3.96$ |

Massgebend: Wand 2.

**Erfüllungsgrad**

$$
\alpha_{eff,V,\text{GZT, L2 bei x = 6.00 m}} = \frac{V_{Rd}}{V_{Ed}} = \frac{197.2\,\mathrm{kN}}{49.8\,\mathrm{kN}} = 3.96 \quad \Rightarrow \quad \text{erfüllt}
$$

**Längszugkraft aus dem Druckfeld der Wände, je Wand in ihrer Mitte**

| Längszugkraft | Wert |  |
| :--- | ---: | :--- |
| $\Delta N = \sum \vert q\vert \, l \cot\alpha$ | $172.6$ | kN |
| $\Delta M_y = -\sum \Delta N_i (z_i - z_S)$ | $0.0$ | kNm |
| $\Delta M_z = -\sum \Delta N_i (y_i - y_S)$ | $0.0$ | kNm |

Je Wand ΔN\_i = \|q\|·l·cot α, halb in jedem Gurt (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4).

**Dehnungsebene und innere Kräfte** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Erfüllungsgrad bei fester Normalkraft und fester Richtung**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Beiwert der Parabel** *(SIA 262:2025, 4.2.1.6, (27); Untergrenze 1 nach Vorgabe)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Beton, Parabel-Rechteck** *(SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{jenseits der Bruchstauchung}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{Zug, gerissen}) \end{cases}
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Werte des Betons**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Werkstoffgesetz B500B, Bemessungswerte: Stahl, bilinear** *(SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{jenseits der Bruchdehnung}) \end{cases}
$$

**Werkstoffgesetz B500B, Bemessungswerte: Werte des Stahls**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Reine Normalkraft**

| Grenze | Wert |
| :--- | ---: |
| reiner Zug, gleichmässig | $N_{Rd}^{+} = 644.7\,\mathrm{kN}$ |
| reiner Druck, gleichmässig | $N_{Rd}^{-} = -4163.5\,\mathrm{kN}$ |

#### Feld

**Einwirkung**

| Einwirkung | Wert |  |
| :--- | ---: | :--- |
| N\_Ed | $0.0$ | kN |
| M\_y,Ed | $150.0$ | kNm |
| M\_z,Ed | $0.0$ | kNm |
| ΔN aus Querkraft und Torsion | $311.8$ | kN |
| ΔM\_y | $0.0$ | kNm |
| ΔM\_z | $-13.0$ | kNm |
| N (nachgewiesen) | $311.8$ | kN |
| M\_y (nachgewiesen) | $150.0$ | kNm |
| M\_z (nachgewiesen) | $-13.0$ | kNm |

Bruchzustand: Zugrichtung n = (0.282; -0.959), -73.6° gegen die y-Achse. Die Nulllinie steht senkrecht zur Zugrichtung, 239.0 mm auf der Druckseite des Schwerpunkts.

**Dehnungsebene**

| $\varepsilon_0\ [\text{‰}]$ | $\kappa\ [\mathrm{1/m}]$ |
| ---: | ---: |
| $9.183$ | $0.03841$ |

**Kräfte im Bruchzustand – Beton als Resultierende, Bewehrung je Element**

| Teil | $F\ [\mathrm{kN}]$ | $y\ [\mathrm{mm}]$ | $z\ [\mathrm{mm}]$ | $\varepsilon\ [\text{‰}]$ | $\sigma\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| C30/37 | $-235.3$ | $96.2$ | $571.6$ | – | – |
| Linie 1 | $546.4$ | $150.0$ | $50.0$ | $17.31 \ldots 19.48$ | $435$ |
| Linie 2 | $0.7$ | $7006.6$ | $550.0$ | $-1.12 \ldots 1.05$ | $-223 \ldots 211$ |

**Probe: Normalkraft**

$$
N_{Rd} = \sum F_i = 311.8\,\mathrm{kN}
$$

**Probe: Moment um y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S) = 200.3\,\mathrm{kNm}
$$

**Probe: Moment um z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S) = -17.3\,\mathrm{kNm}
$$

**Widerstand in der Richtung der Einwirkung**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(200.3\,\mathrm{kNm}\right)^{2} + \left(-17.3\,\mathrm{kNm}\right)^{2}} = 201.1\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{201.1\,\mathrm{kNm}}{150.6\,\mathrm{kNm}} = 1.34 \quad \Rightarrow \quad \text{erfüllt}
$$

#### GZT, L2 bei x = 2.99 m

Massgebend von 2 Stellen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur diese.

**Einwirkung**

| Einwirkung | Wert |  |
| :--- | ---: | :--- |
| N\_Ed | $0.0$ | kN |
| M\_y,Ed | $150.1$ | kNm |
| M\_z,Ed | $0.0$ | kNm |
| ΔN aus Querkraft und Torsion | $0.0$ | kN |
| ΔM\_y | $0.0$ | kNm |
| ΔM\_z | $0.0$ | kNm |
| N (nachgewiesen) | $0.0$ | kN |
| M\_y (nachgewiesen) | $150.1$ | kNm |
| M\_z (nachgewiesen) | $0.0$ | kNm |

ΔN und ΔM rechnet «Querkraft und Torsion» für diesen Lastfall; hergeleitet steht dort nur der massgebende.

Bruchzustand: Zugrichtung n = (0.000; -1.000), -90.0° gegen die y-Achse. Die Nulllinie steht senkrecht zur Zugrichtung, 208.1 mm auf der Druckseite des Schwerpunkts.

**Dehnungsebene**

| $\varepsilon_0\ [\text{‰}]$ | $\kappa\ [\mathrm{1/m}]$ |
| ---: | ---: |
| $7.929$ | $0.03810$ |

**Kräfte im Bruchzustand – Beton als Resultierende, Bewehrung je Element**

| Teil | $F\ [\mathrm{kN}]$ | $y\ [\mathrm{mm}]$ | $z\ [\mathrm{mm}]$ | $\varepsilon\ [\text{‰}]$ | $\sigma\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| C30/37 | $-478.7$ | $150.0$ | $559.4$ | – | – |
| Linie 1 | $546.4$ | $150.0$ | $50.0$ | $17.45$ | $435$ |
| Linie 2 | $-67.7$ | $150.0$ | $550.0$ | $-1.60$ | $-319$ |

**Probe: Normalkraft**

$$
N_{Rd} = \sum F_i = 0\,\mathrm{kN}
$$

**Probe: Moment um y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S) = 277.7\,\mathrm{kNm}
$$

**Probe: Moment um z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S) = 0\,\mathrm{kNm}
$$

**Widerstand in der Richtung der Einwirkung**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}} = \sqrt{\left(277.7\,\mathrm{kNm}\right)^{2} + \left(0\,\mathrm{kNm}\right)^{2}} = 277.7\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,\text{GZT, L2 bei x = 2.99 m}} = \frac{M_{Rd}}{M_{Ed}} = \frac{277.7\,\mathrm{kNm}}{150.1\,\mathrm{kNm}} = 1.85 \quad \Rightarrow \quad \text{erfüllt}
$$

### Stahlspannung unter quasi-ständiger Einwirkung

**Rechenwahl**

$$
\varphi = 0 \qquad \text{charakteristisch}\ f_{ck},\ f_{yk} \qquad \text{Präzise ohne Vereinfachung}
$$

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Welche Werte angesetzt werden

**Wirksamer Elastizitätsmodul C30/37** *(SIA 262:2025, 3.1.2.6.1, (12))*

$$
E_{c,eff} = \frac{E_{cm}}{1 + \varphi} = \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{1 + 0} = 33620\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Werkstoffgesetze im Gebrauchszustand, C30/37: Beiwert der Parabel** *(SIA 262:2025, 4.2.1.6, (27); Untergrenze 1 nach Vorgabe)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{c,eff}}{400 \cdot f_{ck}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 2.8
$$

**Werkstoffgesetze im Gebrauchszustand, C30/37: Beton, Parabel-Rechteck** *(SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{ck} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{ck} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{jenseits der Bruchstauchung}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{Zug, gerissen}) \end{cases}
$$

**Werkstoffgesetze im Gebrauchszustand, C30/37: Werte des Betons**

$$
f_{ck} = 30\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Werkstoffgesetze im Gebrauchszustand, B500B: Stahl, bilinear** *(SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yk}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yk}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{jenseits der Bruchdehnung}) \end{cases}
$$

**Werkstoffgesetze im Gebrauchszustand, B500B: Werte des Stahls**

$$
f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yk}^{-} = 500\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

#### Wie die Dehnungsebene gefunden wird

**Dehnungsebene und innere Kräfte** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

#### Quasi-ständiger Lastfall – Quasi-ständig, L2 bei x = 3.04 m

Massgebend von 2 Stellen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur diese.

**Einwirkung**

$$
N_{Ed,\text{quasi-ständig}} = 0.0\ \mathrm{kN} \qquad M_{y,Ed,\text{quasi-ständig}} = 107.0\ \mathrm{kNm} \qquad M_{z,Ed,\text{quasi-ständig}} = 0.0\ \mathrm{kNm}
$$

**Gefundene Dehnungsebene: Zugrichtung, Dehnung im Schwerpunkt, Krümmung**

$$
\psi = -90.0^\circ \qquad \varepsilon_0 = 0.3375\,\text{‰} \qquad \kappa = 0.00203\,\mathrm{m}^{-1}
$$

**Probe: die Ebene erzeugt die Einwirkung**

$$
N_{int} = 0\,\mathrm{kN} \;\checkmark \qquad M_{y,int} = 107\,\mathrm{kNm} \;\checkmark \qquad M_{z,int} = 0\,\mathrm{kNm} \;\checkmark
$$

**Gezogene Bewehrung, je Element der ungünstigste Stab**

| Element | $\varepsilon_s\ [‰]$ | $\sigma_s\ [\mathrm{N/mm^2}]$ | $\sigma_{s,adm}\ [\mathrm{N/mm^2}]$ |
| :--- | ---: | ---: | ---: |
| Linie 1 | $0.845$ | $169$ | $500$ |

Massgebend: Linie 1 (y = 50 mm, z = 50 mm).

**Grösste Zugspannung in der Bewehrung**

$$
\sigma_s = 169\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{s,adm} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\begin{aligned}
  \alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 3.04 m}} &= \frac{\sigma_{s,adm}}{\sigma_s} \\
  &= \frac{500\,\mathrm{N}/\mathrm{mm}^{2}}{169\,\mathrm{N}/\mathrm{mm}^{2}} \\
  &= 2.96 \quad \Rightarrow \quad \text{erfüllt}
\end{aligned}
$$

### Kennzahlen

**Bewehrungsmass je Kubikmeter Beton, ohne Bügel**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{1483\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{180000\,\mathrm{mm}^{2}} = 65\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Biegung und Normalkraft

**Momentenwiderstand bei N\_Ed = 0, Zug unten**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 277.7\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{91.9\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.167
$$

**Momentenwiderstand bei N\_Ed = 0, Zug oben**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -56.2\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug oben**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{43.6\,\mathrm{mm}}{550\,\mathrm{mm}} = 0.079
$$

**Momentenwiderstand bei N\_Ed = 0, Zug links**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 70.4\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug links**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Momentenwiderstand bei N\_Ed = 0, Zug rechts**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -70.4\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug rechts**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{87.3\,\mathrm{mm}}{275.1\,\mathrm{mm}} = 0.317
$$

**Reiner Zug, gleichmässig gedehnt**

$$
N_{Rd}^{+} = 644.7\,\mathrm{kN}
$$

**Reiner Druck, gleichmässig gedehnt**

$$
N_{Rd}^{-} = -4163.5\,\mathrm{kN}
$$

#### Querkraft und Torsion der Schubwände

**Querkraftwiderstand in z: je Wand**

| Wand | $V_1\ [\mathrm{kN}\ \text{je}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Wand 1 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Wand 2 | $0.500$ | $30$ | $197.2$ | $394.3$ |
| Wand 3 | $0.000$ | $30$ | $78.9$ | $\infty$ |
| Wand 4 | $0.500$ | $30$ | $197.2$ | $394.3$ |

**Querkraftwiderstand in z, allein – massgebend Wand 2** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{z,Rd} = 394.3\,\mathrm{kN}
$$

**Querkraftwiderstand in y: je Wand**

| Wand | $V_1\ [\mathrm{kN}\ \text{je}\ \mathrm{kN}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Wand 1 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Wand 2 | $0.000$ | $30$ | $197.2$ | $\infty$ |
| Wand 3 | $0.500$ | $30$ | $78.9$ | $157.7$ |
| Wand 4 | $0.000$ | $30$ | $197.2$ | $\infty$ |

**Querkraftwiderstand in y, allein – massgebend Wand 1** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{y,Rd} = 157.7\,\mathrm{kN}
$$

**Torsionswiderstand: je Wand**

| Wand | $V_1\ [\mathrm{kN}\ \text{je}\ \mathrm{kNm}]$ | $\alpha\ [{}^{\circ}]$ | $V_{Rd}\ [\mathrm{kN}]$ | $V_{Rd}/V_1\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| Wand 1 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Wand 2 | $2.500$ | $30$ | $197.2$ | $78.9$ |
| Wand 3 | $1.000$ | $30$ | $78.9$ | $78.9$ |
| Wand 4 | $2.500$ | $30$ | $197.2$ | $78.9$ |

**Torsionswiderstand, allein – massgebend Wand 1** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5; 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
T_{Rd} = 78.9\,\mathrm{kNm}
$$

### Querschnittsanalyse: Kern aus vier Wänden

**Fläche und Schwerpunkt eines Polygons (Satz von Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Trägheitsmomente eines Polygons, bezogen auf den Schwerpunkt**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Polygone des Querschnitts**

| Polygon | Material | liegt in | Ecken | $\pm A\ [\mathrm{mm}^2]$ | $y_S\ [\mathrm{mm}]$ | $z_S\ [\mathrm{mm}]$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| Polygon 1 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $125.0$ |
| Polygon 2 | C30/37 | – | $4$ | $1250000$ | $6000.0$ | $9875.0$ |
| Polygon 3 | C30/37 | – | $4$ | $1250000$ | $125.0$ | $5000.0$ |
| Polygon 4 | C30/37 | – | $4$ | $1250000$ | $11875.0$ | $5000.0$ |

**Fläche des Bruttoquerschnitts**

$$
A = 5000000\,\mathrm{mm}^{2}
$$

**Schwerpunkt, y**

$$
y_S = 6000\,\mathrm{mm}
$$

**Schwerpunkt, z**

$$
z_S = 5000\,\mathrm{mm}
$$

**Trägheitsmoment um y**

$$
I_y = 64635416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Trägheitsmoment um z**

$$
I_z = 91510416.7\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Deviationsmoment**

$$
I_{yz} = 0\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Teilung einer Stablinie: gleiche Felder, auf die Länge gerundet**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Bewehrung**

| Element | $\text{Lage}\ [\mathrm{mm}]$ | Bewehrung | Stahl | $A_s\ [\mathrm{mm}^2]$ |
| :--- | :--- | :--- | ---: | ---: |
| Linie 1 | $(3550;\ 50) \rightarrow (8450;\ 50)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |
| Linie 2 | $(3550;\ 200) \rightarrow (8450;\ 200)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |
| Linie 3 | $(3550;\ 9800) \rightarrow (8450;\ 9800)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |
| Linie 4 | $(3550;\ 9950) \rightarrow (8450;\ 9950)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |
| Linie 5 | $(50;\ 2550) \rightarrow (50;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |
| Linie 6 | $(200;\ 2550) \rightarrow (200;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |
| Linie 7 | $(11800;\ 2550) \rightarrow (11800;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |
| Linie 8 | $(11950;\ 2550) \rightarrow (11950;\ 7450)$ | $34 \varnothing 12\ @\ 148.5\ (\text{gewählt } 150)$ | B500B | $3845$ |

**Stahlfläche der Bewehrung**

$$
A_{s,tot} = 30762\,\mathrm{mm}^{2}
$$

**Dehnungsebene und innere Kräfte** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Erfüllungsgrad bei fester Normalkraft und fester Richtung**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Beiwert der Parabel** *(SIA 262:2025, 4.2.1.6, (27); Untergrenze 1 nach Vorgabe)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Beton, Parabel-Rechteck** *(SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{jenseits der Bruchstauchung}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{Zug, gerissen}) \end{cases}
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Werte des Betons**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Werkstoffgesetz B500B, Bemessungswerte: Stahl, bilinear** *(SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{jenseits der Bruchdehnung}) \end{cases}
$$

**Werkstoffgesetz B500B, Bemessungswerte: Werte des Stahls**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

**Reine Normalkraft**

| Grenze | Wert |
| :--- | ---: |
| reiner Zug, gleichmässig | $N_{Rd}^{+} = 13375.0\,\mathrm{kN}$ |
| reiner Druck, gleichmässig | $N_{Rd}^{-} = -111689.7\,\mathrm{kN}$ |

### Kennzahlen

**Bewehrungsmass je Kubikmeter Beton, ohne Bügel**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A} = \frac{30762\,\mathrm{mm}^{2} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{5000000\,\mathrm{mm}^{2}} = 48\,\mathrm{kg}/\mathrm{m}^{3}
$$

#### Biegung und Normalkraft

**Momentenwiderstand bei N\_Ed = 0, Zug unten**

$$
M_{y,Rd}^{+}(N_{Ed} = 0) = 65766.6\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten**

$$
\left(x/d\right)_{y}^{+} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Momentenwiderstand bei N\_Ed = 0, Zug oben**

$$
M_{y,Rd}^{-}(N_{Ed} = 0) = -65766.6\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug oben**

$$
\left(x/d\right)_{y}^{-} = \frac{x}{d} = \frac{184.4\,\mathrm{mm}}{8068.6\,\mathrm{mm}} = 0.023
$$

**Momentenwiderstand bei N\_Ed = 0, Zug links**

$$
M_{z,Rd}^{+}(N_{Ed} = 0) = 79089.7\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug links**

$$
\left(x/d\right)_{z}^{+} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Momentenwiderstand bei N\_Ed = 0, Zug rechts**

$$
M_{z,Rd}^{-}(N_{Ed} = 0) = -79089.7\,\mathrm{kNm}
$$

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug rechts**

$$
\left(x/d\right)_{z}^{-} = \frac{x}{d} = \frac{196.5\,\mathrm{mm}}{9568.6\,\mathrm{mm}} = 0.021
$$

**Reiner Zug, gleichmässig gedehnt**

$$
N_{Rd}^{+} = 13375\,\mathrm{kN}
$$

**Reiner Druck, gleichmässig gedehnt**

$$
N_{Rd}^{-} = -111689.7\,\mathrm{kN}
$$

### Schnee und Wind: Halle mit Satteldach

**Meereshöhe des Standorts** *(SIA 261:2020, Anhang D)*

$$
H_M = 600\,\mathrm{m}
$$

**Breite des Gebäudes längs des Firsts**

$$
b = 30\,\mathrm{m}
$$

**Tiefe des Gebäudes quer zum First**

$$
d = 15\,\mathrm{m}
$$

**Höhe des Gebäudes bis zum höchsten Punkt** *(SIA 261:2020, 6.2.2.3)*

$$
h = 10\,\mathrm{m}
$$

**Neigung der linken Dachseite** *(SIA 261:2020, 5.2.3, Figur 2)*

$$
\alpha_1 = 20{}^{\circ}
$$

**Neigung der rechten Dachseite** *(SIA 261:2020, 5.2.3, Figur 2)*

$$
\alpha_2 = 45{}^{\circ}
$$

**Thermischer Beiwert** *(SIA 261:2020, 5.2.5)*

$$
C_T = 1
$$

**Dynamischer Faktor** *(SIA 261:2020, 6.3.5)*

$$
c_d = 1
$$

#### Schnee auf dem Gelände

> **Annahme:** Die Schneelast wirkt lotrecht und gilt je m² Grundriss, nicht je m² Dachfläche (SIA 261:2020, 5.2.2, Gl. (9)). Alle Werte sind charakteristisch, ohne Lastbeiwert.

> **Annahme:** Der Zuschlag zur Meereshöhe ist in der Karte abgelesen (SIA 261:2020, Anhang D); das Werkzeug kennt sie nicht und prüft ihn nicht.

**Bezugshöhe** *(SIA 261:2020, Anhang D)*

$$
h_0 = H_M + \Delta h_0 = 600\,\mathrm{m} + 0\,\mathrm{m} = 600\,\mathrm{m}
$$

**Schneelast auf waagrechtem Gelände** *(SIA 261:2020, 5.2.6, Gl. (10))*

$$
\begin{aligned}
  s_k &= \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= \max\left\{\left[1 + \left(\frac{600}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \\
  &= 1.58\,\mathrm{kN}/\mathrm{m}^{2} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
\end{aligned}
$$

#### Schnee auf dem Dach

**Expositionsbeiwert, Lage zum Wind normal** *(SIA 261:2020, 5.2.4)*

$$
C_e = 1
$$

**Dachformbeiwert: Dach links** *(SIA 261:2020, 5.2.3, Figur 2)*

$$
\begin{aligned}
  \mu_{1,1} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 20}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Schneelast: Dach links** *(SIA 261:2020, 5.2.2, Gl. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k = 0.8 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 1.26\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Dachformbeiwert: Dach rechts** *(SIA 261:2020, 5.2.3, Figur 2)*

$$
\begin{aligned}
  \mu_{1,2} &= 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_2}{30};\ 0\right);\ 1\right] \\
  &= 0.8 \cdot \min\left[\max\left(\frac{60 - 45}{30};\ 0\right);\ 1\right] \\
  &= 0.4 \quad \left(\alpha_2\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Schneelast: Dach rechts** *(SIA 261:2020, 5.2.2, Gl. (9))*

$$
q_{k,2} = \mu_{1,2} \cdot C_e \cdot C_T \cdot s_k = 0.4 \cdot 1 \cdot 1 \cdot 1.58\,\mathrm{kN}/\mathrm{m}^{2} = 0.63\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Lastmodelle, q in kN/m²**

| Lastmodell | Dach links | Dach rechts |
| ---: | ---: | ---: |
| 1, gleichmässig | $1.26$ | $0.63$ |
| 2, links verweht | $0.63$ | $0.63$ |
| 2, rechts verweht | $1.26$ | $0.32$ |

#### Reduktionsbeiwerte

**Reduktionsbeiwert, selten** *(SIA 260:2013, Tabelle 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) = \max\left(1 - \frac{60}{600};\ 0\right) = 0.9 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduktionsbeiwert, häufig** *(SIA 260:2013, Tabelle 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) = \max\left(1 - \frac{250}{600};\ 0\right) = 0.58 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduktionsbeiwert, quasi-ständig** *(SIA 260:2013, Tabelle 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) = \max\left(1 - \frac{1000}{600};\ 0\right) = 0 \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

#### Nicht gerechnet

> **Hinweis:** Nicht dabei sind die Lastbilder aneinandergereihter Satteldächer und gewölbter Dächer (SIA 261:2020, Figur 3).

#### Staudruck

> **Annahme:** Der Referenzwert des Staudrucks ist in der Karte abgelesen (SIA 261:2020, Anhang E); das Werkzeug kennt sie nicht und prüft ihn nicht.

> **Annahme:** Der Staudruck gilt am höchsten Punkt des Gebäudes und über seine ganze Höhe gleich (SIA 261:2020, 6.2.2.3). Alle Werte sind charakteristisch, ohne Lastbeiwert.

**Profilbeiwert in der Geländekategorie III** *(SIA 261:2020, 6.2.1.2, Gl. (12), Tabelle 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2 = 1.6 \cdot \left[\left(\frac{10\,\mathrm{m}}{450\,\mathrm{m}}\right)^{0.23} + 0.375\right]^2 = 1.003
$$

**Staudruck am höchsten Punkt** *(SIA 261:2020, 6.2.1.1, Gl. (11))*

$$
q_p = c_h \cdot q_{p0} = 1.003 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Beiwerte

Das Gebäude hat h : b : d = 0.67 : 2.00 : 1. Es gelten die Beiwerte der Tabelle 36 für h : b : d = 0.5 : 2 : 1, Satteldach 30° (SIA 261:2020, Anhang C); zwischen den Tabellen wird nicht gerechnet.

Der Wind von rechts ist der gespiegelte von links.

**Druckbeiwerte, Druck positiv, Sog negativ**

| Fläche | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Wand links | $0.60$ | $0.35$ | $0.30$ | $-0.20$ | $-0.35$ |
| Wand rechts | $-0.35$ | $-0.35$ | $-0.35$ | $-0.20$ | $0.60$ |
| Giebel hinten | $-0.30$ | $-0.20$ | $0.30$ | $0.65$ | $-0.30$ |
| Giebel vorn | $-0.30$ | $-0.30$ | $-0.35$ | $-0.25$ | $-0.30$ |
| Dach links hinten | $0.30$ | $0.30$ | $0.20\ /\ -0.20$ | $-0.45$ | $-0.55$ |
| Dach links vorn | $0.30$ | $0.20\ /\ -0.20$ | $-0.15$ | $-0.20$ | $-0.55$ |
| Dach rechts hinten | $-0.55$ | $-0.55$ | $-0.80$ | $-0.45$ | $0.30$ |
| Dach rechts vorn | $-0.55$ | $-0.55$ | $-0.55$ | $-0.20$ | $0.30$ |
| Dachrand m | $-0.65$ | $-0.85$ | $-1.10$ | $-0.25$ | $-0.65$ |
| Dachrand n | $-0.55$ | $-0.60$ | $-0.95$ | $-1.20$ | $-0.55$ |
| Wandrand o | $-0.90$ | $-1.00$ | $-0.65$ | $-0.50$ | $-0.90$ |
| Innen, undicht: überall gleich | $0.10\ /\ -0.10$ | $-0.15$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ | $0.10\ /\ -0.10$ |

#### Winddruck auf die Flächen

**Zum Beispiel: Wand links, Wind 0°, von links** *(SIA 261:2020, 6.2.2.1, Gl. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p = 0.6 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} = 0.54\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Winddruck aussen und innen, in kN/m²**

| Fläche | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Wand links | $0.54$ | $0.32$ | $0.27$ | $-0.18$ | $-0.32$ |
| Wand rechts | $-0.32$ | $-0.32$ | $-0.32$ | $-0.18$ | $0.54$ |
| Giebel hinten | $-0.27$ | $-0.18$ | $0.27$ | $0.59$ | $-0.27$ |
| Giebel vorn | $-0.27$ | $-0.27$ | $-0.32$ | $-0.23$ | $-0.27$ |
| Dach links hinten | $0.27$ | $0.27$ | $0.18\ /\ -0.18$ | $-0.41$ | $-0.50$ |
| Dach links vorn | $0.27$ | $0.18\ /\ -0.18$ | $-0.14$ | $-0.18$ | $-0.50$ |
| Dach rechts hinten | $-0.50$ | $-0.50$ | $-0.72$ | $-0.41$ | $0.27$ |
| Dach rechts vorn | $-0.50$ | $-0.50$ | $-0.50$ | $-0.18$ | $0.27$ |
| Dachrand m | $-0.59$ | $-0.77$ | $-0.99$ | $-0.23$ | $-0.59$ |
| Dachrand n | $-0.50$ | $-0.54$ | $-0.86$ | $-1.08$ | $-0.50$ |
| Wandrand o | $-0.81$ | $-0.90$ | $-0.59$ | $-0.45$ | $-0.81$ |
| Innen | $0.09\ /\ -0.09$ | $-0.14$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ | $0.09\ /\ -0.09$ |

**Aussen weniger innen, in kN/m²: was die Fläche trägt**

| Fläche | $\varphi = 0^{\circ}$ | $\varphi = 15^{\circ}$ | $\varphi = 45^{\circ}$ | $\varphi = 90^{\circ}$ | $\varphi = 180^{\circ}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Wand links | $0.63\ /\ 0.45$ | $0.45$ | $0.36\ /\ 0.18$ | $-0.09\ /\ -0.27$ | $-0.23\ /\ -0.41$ |
| Wand rechts | $-0.23\ /\ -0.41$ | $-0.18$ | $-0.23\ /\ -0.41$ | $-0.09\ /\ -0.27$ | $0.63\ /\ 0.45$ |
| Giebel hinten | $-0.18\ /\ -0.36$ | $-0.05$ | $0.36\ /\ 0.18$ | $0.68\ /\ 0.50$ | $-0.18\ /\ -0.36$ |
| Giebel vorn | $-0.18\ /\ -0.36$ | $-0.14$ | $-0.23\ /\ -0.41$ | $-0.14\ /\ -0.32$ | $-0.18\ /\ -0.36$ |
| Dach links hinten | $0.36\ /\ 0.18$ | $0.41$ | $0.27\ /\ -0.27$ | $-0.32\ /\ -0.50$ | $-0.41\ /\ -0.59$ |
| Dach links vorn | $0.36\ /\ 0.18$ | $0.32\ /\ -0.05$ | $-0.05\ /\ -0.23$ | $-0.09\ /\ -0.27$ | $-0.41\ /\ -0.59$ |
| Dach rechts hinten | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.63\ /\ -0.81$ | $-0.32\ /\ -0.50$ | $0.36\ /\ 0.18$ |
| Dach rechts vorn | $-0.41\ /\ -0.59$ | $-0.36$ | $-0.41\ /\ -0.59$ | $-0.09\ /\ -0.27$ | $0.36\ /\ 0.18$ |
| Dachrand m | $-0.50\ /\ -0.68$ | $-0.63$ | $-0.90\ /\ -1.08$ | $-0.14\ /\ -0.32$ | $-0.50\ /\ -0.68$ |
| Dachrand n | $-0.41\ /\ -0.59$ | $-0.41$ | $-0.77\ /\ -0.95$ | $-0.99\ /\ -1.17$ | $-0.41\ /\ -0.59$ |
| Wandrand o | $-0.72\ /\ -0.90$ | $-0.77$ | $-0.50\ /\ -0.68$ | $-0.36\ /\ -0.54$ | $-0.72\ /\ -0.90$ |

An den Rändern m, n und o ist der Druck örtlich höher; diese Streifen sind b/10 und d/10 breit, wo sie liegen, zeigt die Figur zur Tabelle 36. Ihre Kräfte zählen nicht zu denen der grossen Flächen dazu. Für Ziegel, Scheiben und ihre Befestigung gilt an ungünstigen Stellen der Beiwert −2.0 (SIA 261:2020, Anhang C, Figur 22).

#### Windkräfte auf das ganze Gebäude

Längs einer Achse gilt der Reduktionsfaktor der Wand, die der Wind trifft, schräg der ungünstigere der beiden; für die Kraft auf das Dach ist er 1.0. Er ist aus dem Diagramm der Norm abgelesen (SIA 261:2020, 6.3.3, Figur 9).

**Windkraft quer zum First, Wind 0°, von links** *(SIA 261:2020, 6.2.3.2, Gl. (15))*

$$
\begin{aligned}
  Q_{k,1} &= c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1} \\
  &= 0.81 \cdot 1 \cdot 0.89 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 300\,\mathrm{m}^{2} \\
  &= 194.9\,\mathrm{kN}
\end{aligned}
$$

**Windkraft längs des Firsts, Wind 90°, von hinten** *(SIA 261:2020, 6.2.3.2, Gl. (15))*

$$
\begin{aligned}
  Q_{k,2} &= c_{red,2} \cdot c_d \cdot c_{f2} \cdot q_p \cdot A_{ref,2} \\
  &= 0.86 \cdot 1 \cdot 0.9 \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 120\,\mathrm{m}^{2} \\
  &= 83.7\,\mathrm{kN}
\end{aligned}
$$

**Windkraft lotrecht, Wind 45°, schräg von links** *(SIA 261:2020, 6.2.3.2, Gl. (15))*

$$
\begin{aligned}
  Q_{k,3} &= c_{red,3} \cdot c_d \cdot c_{f3} \cdot q_p \cdot A_{ref,3} \\
  &= 1 \cdot 1 \cdot \left(-0.43\right) \cdot 0.9\,\mathrm{kN}/\mathrm{m}^{2} \cdot 450\,\mathrm{m}^{2} \\
  &= -174.6\,\mathrm{kN}
\end{aligned}
$$

**Kräfte in kN: quer nach rechts, längs nach vorn, nach unten**

| Wind | $c_{red}$ | $Q_{k,1}$ | $Q_{k,2}$ | $Q_{k,3}$ |
| ---: | ---: | ---: | ---: | ---: |
| 0°, von links | $0.81$ | $194.9$ | $0.0$ | $-52.8$ |
| 15°, schräg von links | $0.86$ | $176.8$ | $9.3$ | $-101.5$ |
| 45°, schräg von links | $0.86$ | $158.2$ | $60.5$ | $-174.6$ |
| 90°, von hinten | $0.86$ | $0.0$ | $83.7$ | $-134.0$ |
| 180°, von rechts | $0.81$ | $-194.9$ | $0.0$ | $-52.8$ |

Sie greifen mindestens 5 % der Gebäudelänge neben der Mitte an und verdrehen das Gebäude (SIA 261:2020, 6.2.3.4).

#### Reduktionsbeiwerte des Winds

$$
\psi_0 = 0.6
$$

$$
\psi_1 = 0.5
$$

$$
\psi_2 = 0
$$

#### Nicht gerechnet

> **Hinweis:** Nicht dabei sind offene Hallen, Vordächer, Sheddächer und Hochhäuser, die Reibung längs grosser Flächen, Nachbarbauten und ein Steilabfall neben dem Gebäude.

### Balkensystem: Rahmen

**Querschnittsfläche, «Stütze 300×300» (Rechteck)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}} = 300\,\mathrm{mm} \cdot 300\,\mathrm{mm} = 90000\,\mathrm{mm}^{2}
$$

**Flächenträgheitsmoment um y, «Stütze 300×300» (Rechteck)**

$$
I_{y,\text{Q1}} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12} = \frac{300\,\mathrm{mm} \cdot \left(300\,\mathrm{mm}\right)^{3}}{12} = 675\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Querschnittsfläche, «Unterzug» (Bruttoquerschnitt der Querschnittsanalyse «Unterzug»)**

$$
A_{\text{Q2}} = 180000\,\mathrm{mm}^{2}
$$

**Flächenträgheitsmoment, «Unterzug» (Bruttoquerschnitt der Querschnittsanalyse «Unterzug»)**

$$
I_{\text{Q2}} = 5400\,\cdot 10^{6}\,\mathrm{mm}^{4}
$$

**Dehnsteifigkeit, «Stütze 300×300» aus C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 90000\,\mathrm{mm}^{2} = 3026\,\mathrm{MN}
$$

**Biegesteifigkeit, «Stütze 300×300» aus C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y,\text{Q1}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 675\,\cdot 10^{6}\,\mathrm{mm}^{4} = 22693\,\mathrm{kNm}^{2}
$$

**Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Eigengewicht, «Stütze 300×300» aus C30/37**

$$
g_{k,\text{Q1}} = \rho_{sb} \cdot g \cdot A_{\text{Q1}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 90000\,\mathrm{mm}^{2} = 2.25\,\mathrm{kN}/\mathrm{m}
$$

**Dehnsteifigkeit, «Unterzug» aus C30/37**

$$
EA_{\text{Q2}} = E_{cm} \cdot A_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 180000\,\mathrm{mm}^{2} = 6052\,\mathrm{MN}
$$

**Biegesteifigkeit, «Unterzug» aus C30/37**

$$
EI_{\text{Q2}} = E_{cm} \cdot I_{\text{Q2}} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot 5400\,\cdot 10^{6}\,\mathrm{mm}^{4} = 181547\,\mathrm{kNm}^{2}
$$

**Eigengewicht, «Unterzug» aus C30/37**

$$
g_{k,\text{Q2}} = \rho_{sb} \cdot g \cdot A_{\text{Q2}} = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 180000\,\mathrm{mm}^{2} = 4.5\,\mathrm{kN}/\mathrm{m}
$$

> **Annahme:** Steifigkeit: E\_cm des Betons, E\_a des Baustahls oder das E eines eigenen Materials; bei einem Querschnitt aus Platte oder Querschnittsanalyse wahlweise sein E\_eq bei N und M, eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). Gerechnet am ungerissenen Querschnitt, wie die Norm es für die Analyse in der Regel vorsieht (4.1.4.1.3), aber ohne die Bewehrung und ohne Schubverformung. Gleichgewicht am unverformten System (Theorie 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2). Schlanke Druckglieder sind nach 4.3.7 nachzuweisen; eine Schiefstellung nach 4.1.3.2.3, (17) lässt sich als waagrechte Last ansetzen.

> **Annahme:** Die Durchbiegung w zählt gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten im Feld unterbrechen sie nicht. Hängt an einem Knoten noch ein anderer Stab, gilt das strengere: das Feld bis zu ihm oder das über ihn hinweg (nach Vorgabe, nicht nachgeschlagen). w gilt kurzzeitig, mit dem eingesetzten E und dem ungerissenen Querschnitt, beim Beton die untere Grenze (SIA 262:2025, 4.4.3.2.2); Risse und Kriechen fehlen.

**Stäbe**

| Stab | Knoten | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Querschnitt | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Gelenk | Linienlager |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $4.000$ | $90.0$ | Stütze 300×300 | $3026$ | $22693$ | – | – |
| L2 | K2 – K3 | $6.000$ | $0.0$ | Unterzug | $6052$ | $181547$ | – | – |
| L3 | K3 – K4 | $4.000$ | $-90.0$ | Stütze 300×300 | $3026$ | $22693$ | Anfang | – |

**Lager**

| Lager | Knoten | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fest | fest | fest |
| A2 | K4 | fest | fest | frei |

**Steifigkeitsmatrix eines Stabs, in seinen Achsen**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Von den Achsen des Systems in die des Stabs**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Gesamtsteifigkeitsmatrix und Gleichungssystem**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

Ein Gelenk gibt dem Stabende eine eigene Drehung als Unbekannte; der Knoten dreht sich unabhängig davon.

**Steifigkeitsmatrix L1, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Steifigkeitsmatrix L2, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 1.009 \cdot 10^{6} & 0 & 0 & -1.009 \cdot 10^{6} & 0 & 0 \\ 0 & 10086 & 30258 & 0 & -10086 & 30258 \\ 0 & 30258 & 121031 & 0 & -30258 & 60516 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.009 \cdot 10^{6} & 0 & 0 \\ 0 & -10086 & -30258 & 0 & 10086 & -30258 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 \end{bmatrix}
$$

**Steifigkeitsmatrix L3, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 756444 & 0 & 0 & -756444 & 0 & 0 \\ 0 & 4255 & 8510 & 0 & -4255 & 8510 \\ 0 & 8510 & 22693 & 0 & -8510 & 11347 \\ -756444 & 0 & 0 & 756444 & 0 & 0 \\ 0 & -4255 & -8510 & 0 & 4255 & -8510 \\ 0 & 8510 & 11347 & 0 & -8510 & 22693 \end{bmatrix}
$$

**Schnittgrössen aus den Kräften an den Stabenden**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Biegelinie und Längsverschiebung**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

8 Unbekannte: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. φ(L3, Anfang), 8. φ(K4).

**Gesamtsteifigkeitsmatrix (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 1.013 \cdot 10^{6} & 0 & 8510 & -1.009 \cdot 10^{6} & 0 & 0 & 0 & 0 \\ 0 & 766530 & 30258 & 0 & -10086 & 30258 & 0 & 0 \\ 8510 & 30258 & 143724 & 0 & -30258 & 60516 & 0 & 0 \\ -1.009 \cdot 10^{6} & 0 & 0 & 1.013 \cdot 10^{6} & 0 & 0 & 8510 & 8510 \\ 0 & -10086 & -30258 & 0 & 766530 & -30258 & 0 & 0 \\ 0 & 30258 & 60516 & 0 & -30258 & 121031 & 0 & 0 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 22693 & 11347 \\ 0 & 0 & 0 & 8510 & 0 & 0 & 11347 & 22693 \end{bmatrix}
$$

#### Lastfall «Eigengewicht»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -18.00 \\ -13.50 \\ 0 \\ -18.00 \\ 13.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 4.198 \cdot 10^{-4} \\ -2.406 \cdot 10^{-5} \\ -2.099 \cdot 10^{-4} \\ 4.198 \cdot 10^{-4} \\ -2.353 \cdot 10^{-5} \\ 2.166 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \\ -1.049 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.42$ | $-0.02$ | $-0.210$ |
| K3 | $0.42$ | $-0.02$ | $0.217$ |
| K4 | $0.00$ | $0.00$ | $-0.105$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-22.7$ | $0.0$ | $-1.2$ | $-13.7$ | $0.0$ | $-1.2$ |
| L2 | $0.0$ | $13.7$ | $-1.2$ | $0.0$ | $-13.3$ | $0.0$ |
| L3 | $-13.3$ | $0.0$ | $0.0$ | $-22.3$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $22.7$ | $1.2$ |
| A2 (K4) | $0.0$ | $22.3$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-22.7\ \mathrm{kN}$ | $0.00$ | $-13.7\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-1.2\ \mathrm{kNm}$ | $0.00$ | $-1.2\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.10\ \mathrm{mm}$ | $2.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-13.3\ \mathrm{kN}$ | $6.00$ | $13.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-1.2\ \mathrm{kNm}$ | $0.00$ | $19.7\ \mathrm{kNm}$ | $3.04$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.40\ \mathrm{mm}$ | $3.02$ |
| L3 | $N$ | $-22.3\ \mathrm{kN}$ | $4.00$ | $-13.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $0.40$ | $14869$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.10$ | $38117$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-45.000$ | $45.000$ | $0.000$ | kN |
| $\sum M_0$ | $-135.000$ | $135.000$ | $0.000$ | kNm |

#### Lastfall «Auflast»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -60.00 \\ -60.00 \\ 0 \\ -60.00 \\ 60.00 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001866 \\ -8.048 \cdot 10^{-5} \\ -9.328 \cdot 10^{-4} \\ 0.001866 \\ -7.815 \cdot 10^{-5} \\ 9.627 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \\ -4.664 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.87$ | $-0.08$ | $-0.933$ |
| K3 | $1.87$ | $-0.08$ | $0.963$ |
| K4 | $0.00$ | $0.00$ | $-0.466$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-60.9$ | $0.0$ | $-5.3$ | $-60.9$ | $0.0$ | $-5.3$ |
| L2 | $0.0$ | $60.9$ | $-5.3$ | $0.0$ | $-59.1$ | $0.0$ |
| L3 | $-59.1$ | $0.0$ | $0.0$ | $-59.1$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $60.9$ | $5.3$ |
| A2 (K4) | $0.0$ | $59.1$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-60.9\ \mathrm{kN}$ | $0.00$ | $-60.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-5.3\ \mathrm{kNm}$ | $0.00$ | $-5.3\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.47\ \mathrm{mm}$ | $2.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-59.1\ \mathrm{kN}$ | $6.00$ | $60.9\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-5.3\ \mathrm{kNm}$ | $0.00$ | $87.4\ \mathrm{kNm}$ | $3.04$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $1.79\ \mathrm{mm}$ | $3.02$ |
| L3 | $N$ | $-59.1\ \mathrm{kN}$ | $0.00$ | $-59.1\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $1.79$ | $3345$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.47$ | $8576$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-120.000$ | $120.000$ | $0.000$ | kN |
| $\sum M_0$ | $-360.000$ | $360.000$ | $0.000$ | kNm |

#### Lastfall «Wind»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ 0 \\ 4.000 \\ 0 \\ 0 \\ 0 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.001577 \\ 1.658 \cdot 10^{-6} \\ -8.347 \cdot 10^{-5} \\ 0.001577 \\ -1.658 \cdot 10^{-6} \\ 4.090 \cdot 10^{-5} \\ -3.943 \cdot 10^{-4} \\ -3.943 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $1.58$ | $0.00$ | $-0.083$ |
| K3 | $1.58$ | $0.00$ | $0.041$ |
| K4 | $0.00$ | $0.00$ | $-0.394$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $1.3$ | $12.0$ | $-16.5$ | $1.3$ | $0.0$ | $7.5$ |
| L2 | $0.0$ | $-1.3$ | $7.5$ | $0.0$ | $-1.3$ | $0.0$ |
| L3 | $-1.3$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $-1.3$ | $16.5$ |
| A2 (K4) | $0.0$ | $1.3$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $1.3\ \mathrm{kN}$ | $0.00$ | $1.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $4.00$ | $12.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-16.5\ \mathrm{kNm}$ | $0.00$ | $7.5\ \mathrm{kNm}$ | $4.00$ |
| L1 | $w$ | $-0.13\ \mathrm{mm}$ | $0.72$ | $0.15\ \mathrm{mm}$ | $3.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-1.3\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $6.00$ | $7.5\ \mathrm{kNm}$ | $0.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.10\ \mathrm{mm}$ | $2.54$ |
| L3 | $N$ | $-1.3\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $4.00$ | L1 | $3.00$ | $0.15$ | $26583$ |
| L2 | $6.00$ | L2 | $2.54$ | $0.10$ | $62669$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum M_0$ | $-24.000$ | $24.000$ | $0.000$ | kNm |

#### Kombination «GZT»

1\.35 · Eigengewicht + 1.35 · Auflast + 1.5 · Wind

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 9.000 \\ -105.3 \\ -93.22 \\ 0 \\ -105.3 \\ 99.23 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.005451 \\ -1.386 \cdot 10^{-4} \\ -0.001668 \\ 0.005451 \\ -1.398 \cdot 10^{-4} \\ 0.001653 \\ -0.001363 \\ -0.001363 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $5.45$ | $-0.14$ | $-1.668$ |
| K3 | $5.45$ | $-0.14$ | $1.653$ |
| K4 | $0.00$ | $0.00$ | $-1.363$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-111.0$ | $18.0$ | $-33.5$ | $-98.8$ | $0.0$ | $2.5$ |
| L2 | $0.0$ | $98.8$ | $2.5$ | $0.0$ | $-99.6$ | $0.0$ |
| L3 | $-99.6$ | $0.0$ | $0.0$ | $-111.8$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-18.0$ | $111.0$ | $33.5$ |
| A2 (K4) | $0.0$ | $111.8$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-111.0\ \mathrm{kN}$ | $0.00$ | $-98.8\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $4.00$ | $18.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-33.5\ \mathrm{kNm}$ | $0.00$ | $2.5\ \mathrm{kNm}$ | $4.00$ |
| L1 | $w$ | $-0.79\ \mathrm{mm}$ | $1.37$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-99.6\ \mathrm{kN}$ | $6.00$ | $98.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $6.00$ | $150.1\ \mathrm{kNm}$ | $2.99$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $3.11\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-111.8\ \mathrm{kN}$ | $4.00$ | $-99.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $3.11$ | $1932$ |
| L1 | $4.00$ | L1 | $1.37$ | $-0.79$ | $5038$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $18.000$ | $-18.000$ | $0.000$ | kN |
| $\sum F_z$ | $-222.750$ | $222.750$ | $0.000$ | kN |
| $\sum M_0$ | $-704.250$ | $704.250$ | $0.000$ | kNm |

#### Kombination «GZG»

1 · Eigengewicht + 1 · Auflast + 1 · Wind

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 6.000 \\ -78.00 \\ -69.50 \\ 0 \\ -78.00 \\ 73.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.003862 \\ -1.029 \cdot 10^{-4} \\ -0.001226 \\ 0.003862 \\ -1.033 \cdot 10^{-4} \\ 0.001220 \\ -9.656 \cdot 10^{-4} \\ -9.656 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $3.86$ | $-0.10$ | $-1.226$ |
| K3 | $3.86$ | $-0.10$ | $1.220$ |
| K4 | $0.00$ | $0.00$ | $-0.966$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-82.3$ | $12.0$ | $-23.0$ | $-73.3$ | $0.0$ | $1.0$ |
| L2 | $0.0$ | $73.3$ | $1.0$ | $0.0$ | $-73.7$ | $0.0$ |
| L3 | $-73.7$ | $0.0$ | $0.0$ | $-82.7$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.0$ | $82.3$ | $23.0$ |
| A2 (K4) | $0.0$ | $82.7$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-82.3\ \mathrm{kN}$ | $0.00$ | $-73.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $4.00$ | $12.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-23.0\ \mathrm{kNm}$ | $0.00$ | $1.0\ \mathrm{kNm}$ | $4.00$ |
| L1 | $w$ | $-0.58\ \mathrm{mm}$ | $1.42$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-73.7\ \mathrm{kN}$ | $6.00$ | $73.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $6.00$ | $110.8\ \mathrm{kNm}$ | $2.99$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.29\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-82.7\ \mathrm{kN}$ | $4.00$ | $-73.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $2.29$ | $2620$ |
| L1 | $4.00$ | L1 | $1.42$ | $-0.58$ | $6882$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $12.000$ | $-12.000$ | $0.000$ | kN |
| $\sum F_z$ | $-165.000$ | $165.000$ | $0.000$ | kN |
| $\sum M_0$ | $-519.000$ | $519.000$ | $0.000$ | kNm |

#### Kombination «Quasi-ständig»

1 · Eigengewicht + 1 · Auflast

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -78.00 \\ -73.50 \\ 0 \\ -78.00 \\ 73.50 \\ 0 \\ 0 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.002285 \\ -1.045 \cdot 10^{-4} \\ -0.001143 \\ 0.002285 \\ -1.017 \cdot 10^{-4} \\ 0.001179 \\ -5.713 \cdot 10^{-4} \\ -5.713 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $2.29$ | $-0.10$ | $-1.143$ |
| K3 | $2.29$ | $-0.10$ | $1.179$ |
| K4 | $0.00$ | $0.00$ | $-0.571$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-83.6$ | $0.0$ | $-6.5$ | $-74.6$ | $0.0$ | $-6.5$ |
| L2 | $0.0$ | $74.6$ | $-6.5$ | $0.0$ | $-72.4$ | $0.0$ |
| L3 | $-72.4$ | $0.0$ | $0.0$ | $-81.4$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $83.6$ | $6.5$ |
| A2 (K4) | $0.0$ | $81.4$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-83.6\ \mathrm{kN}$ | $0.00$ | $-74.6\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-6.5\ \mathrm{kNm}$ | $0.00$ | $-6.5\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.57\ \mathrm{mm}$ | $2.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-72.4\ \mathrm{kN}$ | $6.00$ | $74.6\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-6.5\ \mathrm{kNm}$ | $0.00$ | $107.0\ \mathrm{kNm}$ | $3.04$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.20\ \mathrm{mm}$ | $3.02$ |
| L3 | $N$ | $-81.4\ \mathrm{kN}$ | $4.00$ | $-72.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.02$ | $2.20$ | $2731$ |
| L1 | $4.00$ | L1 | $2.00$ | $-0.57$ | $7001$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-165.000$ | $165.000$ | $0.000$ | kN |
| $\sum M_0$ | $-495.000$ | $495.000$ | $0.000$ | kNm |

### Balkensystem: Hallenbinder

**Querschnittsfläche, «HEA 300» (HEA 300, um y, die starke Achse)**

$$
\begin{aligned}
  A &= 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2} \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 14\,\mathrm{mm} + \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right) \cdot 8.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \\
  &= 112.53\,\mathrm{cm}^{2}
\end{aligned}
$$

**Flächenträgheitsmoment um y, «HEA 300» (HEA 300, um y, die starke Achse)**

$$
\begin{aligned}
  I_y &= \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right) \\
  &= \frac{8.5\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 2 \cdot 14\,\mathrm{mm}\right)^{3}}{12} + \frac{300\,\mathrm{mm} \cdot \left(14\,\mathrm{mm}\right)^{3}}{6} + \frac{300\,\mathrm{mm} \cdot 14\,\mathrm{mm} \cdot \left(290\,\mathrm{mm} - 14\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(27\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(27\,\mathrm{mm}\right)^{2} \cdot \left(\frac{290\,\mathrm{mm}}{2} - 14\,\mathrm{mm} - 0.2234 \cdot 27\,\mathrm{mm}\right)^{2}\right) \\
  &= 18263.48\,\mathrm{cm}^{4}
\end{aligned}
$$

**Dehnsteifigkeit, «HEA 300» aus S355**

$$
EA = E_a \cdot A = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 2363\,\mathrm{MN}
$$

**Biegesteifigkeit, «HEA 300» aus S355**

$$
EI = E_a \cdot I_y = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 18263.48\,\mathrm{cm}^{4} = 38353\,\mathrm{kNm}^{2}
$$

**Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Eigengewicht, «HEA 300» aus S355**

$$
g_k = \rho_a \cdot g \cdot A = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 112.53\,\mathrm{cm}^{2} = 0.88\,\mathrm{kN}/\mathrm{m}
$$

> **Annahme:** Steifigkeit: E\_cm des Betons, E\_a des Baustahls oder das E eines eigenen Materials; bei einem Querschnitt aus Platte oder Querschnittsanalyse wahlweise sein E\_eq bei N und M, eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). Gerechnet am ungerissenen Querschnitt, wie die Norm es für die Analyse in der Regel vorsieht (4.1.4.1.3), aber ohne die Bewehrung und ohne Schubverformung. Gleichgewicht am unverformten System (Theorie 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2). Schlanke Druckglieder sind nach 4.3.7 nachzuweisen; eine Schiefstellung nach 4.1.3.2.3, (17) lässt sich als waagrechte Last ansetzen.

> **Annahme:** Die Durchbiegung w zählt gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten im Feld unterbrechen sie nicht. Hängt an einem Knoten noch ein anderer Stab, gilt das strengere: das Feld bis zu ihm oder das über ihn hinweg (nach Vorgabe, nicht nachgeschlagen). w gilt kurzzeitig, mit dem eingesetzten E und dem ungerissenen Querschnitt, beim Beton die untere Grenze (SIA 262:2025, 4.4.3.2.2); Risse und Kriechen fehlen.

**Stäbe**

| Stab | Knoten | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Querschnitt | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Gelenk | Linienlager |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $6.000$ | $90.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L2 | K2 – K3 | $11.705$ | $20.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L3 | K3 – K4 | $5.657$ | $-45.0$ | HEA 300 | $2363$ | $38353$ | – | – |
| L4 | K4 – K5 | $6.000$ | $-90.0$ | HEA 300 | $2363$ | $38353$ | – | – |

**Lager**

| Lager | Knoten | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fest | fest | fest |
| A2 | K5 | fest | fest | fest |

Linienlast ist Flächenlast mal Einflussbreite. Schnee und Nutzlast wirken lotrecht je m Grundriss, Wind quer zum Stab: Druck ist positiv, Sog negativ.

**Lasten aus Schnee, Wind und Nutzung**

| Last | Woher | Flächenlast [kN/m²] | Einflussbreite [m] | Linienlast [kN/m] |
| ---: | ---: | ---: | ---: | ---: |
| P5 | Halle mit Satteldach – Wind 0°, von links: Wand links, grösster Druck | $0.63$ | $5.00$ | $3.16$ |
| P1 | Halle mit Satteldach – Schnee, gleichmässig: Dach links | $1.26$ | $5.00$ | $6.30$ |
| P2 | Nutzlast H: Dach | $0.40$ | $5.00$ | $2.00$ |
| P6 | Halle mit Satteldach – Wind 0°, von links: Dach links vorn, grösster Druck | $0.36$ | $5.00$ | $1.80$ |
| P3 | Halle mit Satteldach – Schnee, gleichmässig: Dach rechts | $0.63$ | $5.00$ | $3.15$ |
| P4 | Nutzlast H: Dach | $0.40$ | $5.00$ | $2.00$ |
| P7 | Halle mit Satteldach – Wind 0°, von links: Dach rechts vorn, grösster Druck | $-0.41$ | $5.00$ | $-2.03$ |
| P8 | Halle mit Satteldach – Wind 0°, von links: Wand rechts, grösster Druck | $-0.23$ | $5.00$ | $-1.13$ |

Die Nutzlasten sind charakteristische Werte nach SIA 261:2020, Tabelle 8.

#### Kombinationen aus den Einwirkungen

Die ständigen Lasten wirken alle mit 1.35 oder alle mit 0.8 (SIA 260:2013, Tabelle 1). Von den veränderlichen führt je eine, die übrigen begleiten sie mit ψ₀; eine, die entlastet, fällt weg. Im Namen steht die führende zuerst. Von Schnee, Wind und Temperatur wirkt immer nur ein Lastfall.

**Tragsicherheit** *(SIA 260:2013, 4.4.3.4, Gl. (16))*

$$
E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Gebrauch, selten** *(SIA 260:2013, 4.4.4.4, Gl. (20))*

$$
E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Gebrauch, häufig** *(SIA 260:2013, 4.4.4.4, Gl. (21))*

$$
E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Gebrauch, quasi-ständig** *(SIA 260:2013, 4.4.4.4, Gl. (22))*

$$
E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Beiwerte je Lastfall (SIA 260:2013, Tabelle 2)**

| Lastfall | Einwirkung | $\gamma$ | $\psi_0$ | $\psi_1$ | $\psi_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Eigengewicht | ständig | $1.35\ /\ 0.80$ | – | – | – |
| Schnee | Schnee, h₀ = 600 m aus «Halle mit Satteldach» | $1.50$ | $0.90$ | $0.58$ | $0.00$ |
| Wind | Wind | $1.50$ | $0.60$ | $0.50$ | $0.00$ |
| Nutzlast | Nutzlast, Dach | $1.50$ | $0.00$ | $0.00$ | $0.00$ |

**Kombinationen: Tragsicherheit**

| Kombination | Eigengewicht | Schnee | Wind | Nutzlast |
| ---: | ---: | ---: | ---: | ---: |
| GZT: nur ständige Lasten | $1.35$ | – | – | – |
| GZT: Schnee | $1.35$ | $1.50$ | – | – |
| GZT: Wind | $1.35$ | – | $1.50$ | – |
| GZT: Nutzlast | $1.35$ | – | – | $1.50$ |
| GZT: Schnee + Wind | $1.35$ | $1.50$ | $0.60$ | – |
| GZT: Wind + Schnee | $1.35$ | $0.90$ | $1.50$ | – |
| GZT: Nutzlast + Schnee | $1.35$ | $0.90$ | – | $1.50$ |
| GZT: Nutzlast + Wind | $1.35$ | – | $0.60$ | $1.50$ |
| GZT: Nutzlast + Schnee + Wind | $1.35$ | $0.90$ | $0.60$ | $1.50$ |
| GZT günstig: nur ständige Lasten | $0.80$ | – | – | – |
| GZT günstig: Schnee | $0.80$ | $1.50$ | – | – |
| GZT günstig: Wind | $0.80$ | – | $1.50$ | – |
| GZT günstig: Nutzlast | $0.80$ | – | – | $1.50$ |
| GZT günstig: Schnee + Wind | $0.80$ | $1.50$ | $0.60$ | – |
| GZT günstig: Wind + Schnee | $0.80$ | $0.90$ | $1.50$ | – |
| GZT günstig: Nutzlast + Schnee | $0.80$ | $0.90$ | – | $1.50$ |
| GZT günstig: Nutzlast + Wind | $0.80$ | – | $0.60$ | $1.50$ |
| GZT günstig: Nutzlast + Schnee + Wind | $0.80$ | $0.90$ | $0.60$ | $1.50$ |

**Kombinationen: Gebrauch, selten**

| Kombination | Eigengewicht | Schnee | Wind | Nutzlast |
| ---: | ---: | ---: | ---: | ---: |
| GZG selten: nur ständige Lasten | $1.00$ | – | – | – |
| GZG selten: Schnee | $1.00$ | $1.00$ | – | – |
| GZG selten: Wind | $1.00$ | – | $1.00$ | – |
| GZG selten: Nutzlast | $1.00$ | – | – | $1.00$ |
| GZG selten: Schnee + Wind | $1.00$ | $1.00$ | $0.60$ | – |
| GZG selten: Wind + Schnee | $1.00$ | $0.90$ | $1.00$ | – |
| GZG selten: Nutzlast + Schnee | $1.00$ | $0.90$ | – | $1.00$ |
| GZG selten: Nutzlast + Wind | $1.00$ | – | $0.60$ | $1.00$ |
| GZG selten: Nutzlast + Schnee + Wind | $1.00$ | $0.90$ | $0.60$ | $1.00$ |

**Kombinationen: Gebrauch, häufig**

| Kombination | Eigengewicht | Schnee | Wind | Nutzlast |
| ---: | ---: | ---: | ---: | ---: |
| GZG häufig: nur ständige Lasten | $1.00$ | – | – | – |
| GZG häufig: Schnee | $1.00$ | $0.58$ | – | – |
| GZG häufig: Wind | $1.00$ | – | $0.50$ | – |

**Kombinationen: Gebrauch, quasi-ständig**

| Kombination | Eigengewicht | Schnee | Wind | Nutzlast |
| ---: | ---: | ---: | ---: | ---: |
| GZG quasi-ständig: nur ständige Lasten | $1.00$ | – | – | – |

**Steifigkeitsmatrix eines Stabs, in seinen Achsen**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Von den Achsen des Systems in die des Stabs**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Gesamtsteifigkeitsmatrix und Gleichungssystem**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Steifigkeitsmatrix L1, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Steifigkeitsmatrix L2, L = 11.705 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 201892 & 0 & 0 & -201892 & 0 & 0 \\ 0 & 287.0 & 1680 & 0 & -287.0 & 1680 \\ 0 & 1680 & 13107 & 0 & -1680 & 6553 \\ -201892 & 0 & 0 & 201892 & 0 & 0 \\ 0 & -287.0 & -1680 & 0 & 287.0 & -1680 \\ 0 & 1680 & 6553 & 0 & -1680 & 13107 \end{bmatrix}
$$

**Steifigkeitsmatrix L3, L = 5.657 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 417738 & 0 & 0 & -417738 & 0 & 0 \\ 0 & 2542 & 7191 & 0 & -2542 & 7191 \\ 0 & 7191 & 27120 & 0 & -7191 & 13560 \\ -417738 & 0 & 0 & 417738 & 0 & 0 \\ 0 & -2542 & -7191 & 0 & 2542 & -7191 \\ 0 & 7191 & 13560 & 0 & -7191 & 27120 \end{bmatrix}
$$

**Steifigkeitsmatrix L4, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L4}} = \begin{bmatrix} 393847 & 0 & 0 & -393847 & 0 & 0 \\ 0 & 2131 & 6392 & 0 & -2131 & 6392 \\ 0 & 6392 & 25569 & 0 & -6392 & 12784 \\ -393847 & 0 & 0 & 393847 & 0 & 0 \\ 0 & -2131 & -6392 & 0 & 2131 & -6392 \\ 0 & 6392 & 12784 & 0 & -6392 & 25569 \end{bmatrix}
$$

**Schnittgrössen aus den Kräften an den Stabenden**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Biegelinie und Längsverschiebung**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

9 Unbekannte: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. u\_x(K3), 5. u\_z(K3), 6. φ(K3), 7. u\_x(K4), 8. u\_z(K4), 9. φ(K4).

**Gesamtsteifigkeitsmatrix (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 180477 & 64749 & 5818 & -178347 & -64749 & -574.0 & 0 & 0 & 0 \\ 64749 & 417679 & 1579 & -64749 & -23832 & 1579 & 0 & 0 & 0 \\ 5818 & 1579 & 38676 & 574.0 & -1579 & 6553 & 0 & 0 & 0 \\ -178347 & -64749 & 574.0 & 388487 & -142849 & 5659 & -210140 & 207598 & 5085 \\ -64749 & -23832 & -1579 & -142849 & 233972 & 3506 & 207598 & -210140 & 5085 \\ -574.0 & 1579 & 6553 & 5659 & 3506 & 40227 & -5085 & -5085 & 13560 \\ 0 & 0 & 0 & -210140 & 207598 & -5085 & 212271 & -207598 & 1307 \\ 0 & 0 & 0 & 207598 & -210140 & -5085 & -207598 & 603987 & -5085 \\ 0 & 0 & 0 & 5085 & 5085 & 13560 & 1307 & -5085 & 52689 \end{bmatrix}
$$

#### Umhüllende GZT

Der kleinste und der grösste Wert aus 18 Kombinationen, je mit der, aus der er kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | aus | grösst | $x\ [\mathrm{m}]$ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-91.5\ \mathrm{kN}$ | $0.00$ | GZT: Schnee + Wind | $-5.9\ \mathrm{kN}$ | $6.00$ | GZT günstig: nur ständige Lasten |
| L1 | $V$ | $-32.7\ \mathrm{kN}$ | $0.00$ | GZT: Schnee | $31.7\ \mathrm{kN}$ | $0.00$ | GZT günstig: Wind |
| L1 | $M$ | $-124.4\ \mathrm{kNm}$ | $6.00$ | GZT: Schnee | $71.8\ \mathrm{kNm}$ | $0.00$ | GZT: Schnee |
| L2 | $N$ | $-58.1\ \mathrm{kN}$ | $0.00$ | GZT: Schnee | $0.2\ \mathrm{kN}$ | $11.70$ | GZT günstig: Wind |
| L2 | $V$ | $-54.6\ \mathrm{kN}$ | $11.70$ | GZT: Schnee + Wind | $68.9\ \mathrm{kN}$ | $0.00$ | GZT: Schnee + Wind |
| L2 | $M$ | $-124.4\ \mathrm{kNm}$ | $0.00$ | GZT: Schnee | $107.2\ \mathrm{kNm}$ | $6.53$ | GZT: Schnee + Wind |
| L3 | $N$ | $-74.8\ \mathrm{kN}$ | $5.66$ | GZT: Schnee + Wind | $-3.6\ \mathrm{kN}$ | $0.00$ | GZT günstig: nur ständige Lasten |
| L3 | $V$ | $-23.4\ \mathrm{kN}$ | $5.66$ | GZT: Nutzlast + Schnee | $4.5\ \mathrm{kN}$ | $5.66$ | GZT günstig: Wind |
| L3 | $M$ | $-108.9\ \mathrm{kNm}$ | $5.66$ | GZT: Schnee + Wind | $-0.9\ \mathrm{kNm}$ | $0.35$ | GZT günstig: nur ständige Lasten |
| L4 | $N$ | $-74.4\ \mathrm{kN}$ | $6.00$ | GZT: Nutzlast + Schnee + Wind | $-6.4\ \mathrm{kN}$ | $0.00$ | GZT günstig: nur ständige Lasten |
| L4 | $V$ | $2.6\ \mathrm{kN}$ | $0.00$ | GZT günstig: nur ständige Lasten | $48.7\ \mathrm{kN}$ | $6.00$ | GZT: Wind + Schnee |
| L4 | $M$ | $-108.9\ \mathrm{kNm}$ | $0.00$ | GZT: Schnee + Wind | $161.8\ \mathrm{kNm}$ | $6.00$ | GZT: Wind + Schnee |

**Lagerkräfte, auf das Tragwerk**

| Lager | Grösse | kleinst | aus | grösst | aus |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-31.7\ \mathrm{kN}$ | GZT günstig: Wind | $32.7\ \mathrm{kN}$ | GZT: Schnee |
| A1 (K1) | $R_z$ | $10.1\ \mathrm{kN}$ | GZT günstig: nur ständige Lasten | $91.5\ \mathrm{kN}$ | GZT: Schnee + Wind |
| A1 (K1) | $M$ | $-71.8\ \mathrm{kNm}$ | GZT: Schnee | $98.1\ \mathrm{kNm}$ | GZT günstig: Wind |
| A2 (K5) | $R_x$ | $-48.7\ \mathrm{kN}$ | GZT: Wind + Schnee | $-2.6\ \mathrm{kN}$ | GZT günstig: nur ständige Lasten |
| A2 (K5) | $R_z$ | $10.6\ \mathrm{kN}$ | GZT günstig: nur ständige Lasten | $74.4\ \mathrm{kN}$ | GZT: Nutzlast + Schnee + Wind |
| A2 (K5) | $M$ | $7.9\ \mathrm{kNm}$ | GZT günstig: nur ständige Lasten | $161.8\ \mathrm{kNm}$ | GZT: Wind + Schnee |

#### Umhüllende GZG selten

Der kleinste und der grösste Wert aus 9 Kombinationen, je mit der, aus der er kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | aus | grösst | $x\ [\mathrm{m}]$ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-74.3\ \mathrm{kN}$ | $0.00$ | GZG selten: Nutzlast + Schnee + Wind | $-7.3\ \mathrm{kN}$ | $6.00$ | GZG selten: nur ständige Lasten |
| L1 | $V$ | $-26.9\ \mathrm{kN}$ | $0.00$ | GZG selten: Nutzlast + Schnee | $19.6\ \mathrm{kN}$ | $0.00$ | GZG selten: Wind |
| L1 | $M$ | $-101.3\ \mathrm{kNm}$ | $6.00$ | GZG selten: Nutzlast + Schnee | $59.8\ \mathrm{kNm}$ | $0.00$ | GZG selten: Nutzlast + Schnee |
| L1 | $w$ | $-4.00\ \mathrm{mm}$ | $3.32$ | GZG selten: Wind + Schnee | $0.08\ \mathrm{mm}$ | $0.33$ | GZG selten: Nutzlast + Schnee |
| L2 | $N$ | $-47.4\ \mathrm{kN}$ | $0.00$ | GZG selten: Nutzlast + Schnee | $-0.8\ \mathrm{kN}$ | $11.70$ | GZG selten: Wind |
| L2 | $V$ | $-45.2\ \mathrm{kN}$ | $11.70$ | GZG selten: Nutzlast + Schnee + Wind | $56.5\ \mathrm{kN}$ | $0.00$ | GZG selten: Nutzlast + Schnee + Wind |
| L2 | $M$ | $-101.3\ \mathrm{kNm}$ | $0.00$ | GZG selten: Nutzlast + Schnee | $88.9\ \mathrm{kNm}$ | $6.50$ | GZG selten: Nutzlast + Schnee + Wind |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG selten: nur ständige Lasten | $27.95\ \mathrm{mm}$ | $6.22$ | GZG selten: Nutzlast + Schnee + Wind |
| L3 | $N$ | $-64.2\ \mathrm{kN}$ | $5.66$ | GZG selten: Nutzlast + Schnee + Wind | $-4.4\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L3 | $V$ | $-19.4\ \mathrm{kN}$ | $5.66$ | GZG selten: Nutzlast + Schnee | $1.4\ \mathrm{kN}$ | $5.66$ | GZG selten: Wind |
| L3 | $M$ | $-92.9\ \mathrm{kNm}$ | $5.66$ | GZG selten: Nutzlast + Schnee + Wind | $-1.1\ \mathrm{kNm}$ | $0.35$ | GZG selten: nur ständige Lasten |
| L3 | $w$ | $-6.13\ \mathrm{mm}$ | $3.03$ | GZG selten: Wind + Schnee | $0.00\ \mathrm{mm}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L4 | $N$ | $-62.4\ \mathrm{kN}$ | $6.00$ | GZG selten: Nutzlast + Schnee + Wind | $-8.0\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten | $38.4\ \mathrm{kN}$ | $6.00$ | GZG selten: Wind + Schnee |
| L4 | $M$ | $-92.9\ \mathrm{kNm}$ | $0.00$ | GZG selten: Nutzlast + Schnee + Wind | $126.7\ \mathrm{kNm}$ | $6.00$ | GZG selten: Wind + Schnee |
| L4 | $w$ | $-0.98\ \mathrm{mm}$ | $1.15$ | GZG selten: Nutzlast + Schnee | $3.11\ \mathrm{mm}$ | $4.32$ | GZG selten: Wind + Schnee |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.22$ | $27.95$ | $419$ | GZG selten: Nutzlast + Schnee + Wind |
| L3 | $5.66$ | L3 | $3.03$ | $-6.13$ | $923$ | GZG selten: Wind + Schnee |
| L1 | $6.00$ | L1 | $3.32$ | $-4.00$ | $1499$ | GZG selten: Wind + Schnee |
| L4 | $6.00$ | L4 | $4.32$ | $3.11$ | $1928$ | GZG selten: Wind + Schnee |

**Lagerkräfte, auf das Tragwerk**

| Lager | Grösse | kleinst | aus | grösst | aus |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-19.6\ \mathrm{kN}$ | GZG selten: Wind | $26.9\ \mathrm{kN}$ | GZG selten: Nutzlast + Schnee |
| A1 (K1) | $R_z$ | $12.6\ \mathrm{kN}$ | GZG selten: nur ständige Lasten | $74.3\ \mathrm{kN}$ | GZG selten: Nutzlast + Schnee + Wind |
| A1 (K1) | $M$ | $-59.8\ \mathrm{kNm}$ | GZG selten: Nutzlast + Schnee | $61.7\ \mathrm{kNm}$ | GZG selten: Wind |
| A2 (K5) | $R_x$ | $-38.4\ \mathrm{kN}$ | GZG selten: Wind + Schnee | $-3.3\ \mathrm{kN}$ | GZG selten: nur ständige Lasten |
| A2 (K5) | $R_z$ | $13.3\ \mathrm{kN}$ | GZG selten: nur ständige Lasten | $62.4\ \mathrm{kN}$ | GZG selten: Nutzlast + Schnee + Wind |
| A2 (K5) | $M$ | $9.9\ \mathrm{kNm}$ | GZG selten: nur ständige Lasten | $126.7\ \mathrm{kNm}$ | GZG selten: Wind + Schnee |

#### Umhüllende GZG häufig

Der kleinste und der grösste Wert aus 3 Kombinationen, je mit der, aus der er kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | aus | grösst | $x\ [\mathrm{m}]$ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-40.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: Schnee | $-7.3\ \mathrm{kN}$ | $6.00$ | GZG häufig: nur ständige Lasten |
| L1 | $V$ | $-14.3\ \mathrm{kN}$ | $0.00$ | GZG häufig: Schnee | $8.1\ \mathrm{kN}$ | $0.00$ | GZG häufig: Wind |
| L1 | $M$ | $-54.0\ \mathrm{kNm}$ | $6.00$ | GZG häufig: Schnee | $31.7\ \mathrm{kNm}$ | $0.00$ | GZG häufig: Schnee |
| L1 | $w$ | $-1.67\ \mathrm{mm}$ | $4.12$ | GZG häufig: Schnee | $0.04\ \mathrm{mm}$ | $0.32$ | GZG häufig: Schnee |
| L2 | $N$ | $-25.3\ \mathrm{kN}$ | $0.00$ | GZG häufig: Schnee | $-1.4\ \mathrm{kN}$ | $11.70$ | GZG häufig: Wind |
| L2 | $V$ | $-20.0\ \mathrm{kN}$ | $11.70$ | GZG häufig: Schnee | $27.7\ \mathrm{kN}$ | $0.00$ | GZG häufig: Schnee |
| L2 | $M$ | $-54.0\ \mathrm{kNm}$ | $0.00$ | GZG häufig: Schnee | $40.1\ \mathrm{kNm}$ | $6.79$ | GZG häufig: Schnee |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG häufig: nur ständige Lasten | $12.05\ \mathrm{mm}$ | $6.41$ | GZG häufig: Schnee |
| L3 | $N$ | $-30.2\ \mathrm{kN}$ | $5.66$ | GZG häufig: Schnee | $-4.4\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L3 | $V$ | $-10.0\ \mathrm{kN}$ | $5.66$ | GZG häufig: Schnee | $0.2\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L3 | $M$ | $-41.1\ \mathrm{kNm}$ | $5.66$ | GZG häufig: Schnee | $-1.1\ \mathrm{kNm}$ | $0.35$ | GZG häufig: nur ständige Lasten |
| L3 | $w$ | $-2.12\ \mathrm{mm}$ | $3.21$ | GZG häufig: Schnee | $0.00\ \mathrm{mm}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L4 | $N$ | $-33.8\ \mathrm{kN}$ | $6.00$ | GZG häufig: Schnee | $-8.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten | $14.3\ \mathrm{kN}$ | $0.00$ | GZG häufig: Schnee |
| L4 | $M$ | $-41.1\ \mathrm{kNm}$ | $0.00$ | GZG häufig: Schnee | $44.6\ \mathrm{kNm}$ | $6.00$ | GZG häufig: Schnee |
| L4 | $w$ | $-0.51\ \mathrm{mm}$ | $1.14$ | GZG häufig: Schnee | $1.15\ \mathrm{mm}$ | $4.20$ | GZG häufig: Wind |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.41$ | $12.05$ | $972$ | GZG häufig: Schnee |
| L3 | $5.66$ | L3 | $3.21$ | $-2.12$ | $2670$ | GZG häufig: Schnee |
| L1 | $6.00$ | L1 | $4.12$ | $-1.67$ | $3598$ | GZG häufig: Schnee |
| L4 | $6.00$ | L4 | $4.20$ | $1.15$ | $5235$ | GZG häufig: Wind |

**Lagerkräfte, auf das Tragwerk**

| Lager | Grösse | kleinst | aus | grösst | aus |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $-8.1\ \mathrm{kN}$ | GZG häufig: Wind | $14.3\ \mathrm{kN}$ | GZG häufig: Schnee |
| A1 (K1) | $R_z$ | $12.6\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten | $40.0\ \mathrm{kN}$ | GZG häufig: Schnee |
| A1 (K1) | $M$ | $-31.7\ \mathrm{kNm}$ | GZG häufig: Schnee | $26.9\ \mathrm{kNm}$ | GZG häufig: Wind |
| A2 (K5) | $R_x$ | $-14.3\ \mathrm{kN}$ | GZG häufig: Schnee | $-3.3\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten |
| A2 (K5) | $R_z$ | $13.3\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten | $33.8\ \mathrm{kN}$ | GZG häufig: Schnee |
| A2 (K5) | $M$ | $9.9\ \mathrm{kNm}$ | GZG häufig: nur ständige Lasten | $44.6\ \mathrm{kNm}$ | GZG häufig: Schnee |

Ausgeschrieben sind die Lastfälle, die Kombinationen von Hand und die, die im ganzen System etwas bestimmen: den kleinsten oder den grössten Wert einer Schnittgrösse oder die strengste Durchbiegung. 24 weitere stehen nur in den Tabellen oben.

#### Lastfall «Eigengewicht»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-12.6\ \mathrm{kN}$ | $0.00$ | $-7.3\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-3.3\ \mathrm{kN}$ | $0.00$ | $-3.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-11.9\ \mathrm{kNm}$ | $6.00$ | $7.9\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.33\ \mathrm{mm}$ | $4.22$ | $0.03\ \mathrm{mm}$ | $0.55$ |
| L2 | $N$ | $-5.6\ \mathrm{kN}$ | $0.00$ | $-2.1\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-3.9\ \mathrm{kN}$ | $11.70$ | $5.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-11.9\ \mathrm{kNm}$ | $0.00$ | $8.2\ \mathrm{kNm}$ | $6.96$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.41\ \mathrm{mm}$ | $6.52$ |
| L3 | $N$ | $-8.0\ \mathrm{kN}$ | $5.66$ | $-4.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-3.3\ \mathrm{kN}$ | $5.66$ | $0.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-9.9\ \mathrm{kNm}$ | $5.66$ | $-1.1\ \mathrm{kNm}$ | $0.35$ |
| L3 | $w$ | $-0.38\ \mathrm{mm}$ | $3.41$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-13.3\ \mathrm{kN}$ | $6.00$ | $-8.0\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | $3.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-9.9\ \mathrm{kNm}$ | $0.00$ | $9.9\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.15\ \mathrm{mm}$ | $1.27$ | $0.15\ \mathrm{mm}$ | $4.74$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

#### Lastfall «Schnee»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -34.66 \\ -63.55 \\ 0 \\ -40.96 \\ 59.34 \\ 0 \\ -6.302 \\ 4.201 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001470 \\ -1.189 \cdot 10^{-4} \\ -0.002455 \\ 0.001594 \\ -0.008863 \\ 0.003852 \\ 0.01025 \\ -8.911 \cdot 10^{-5} \\ -4.730 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.47$ | $-0.12$ | $-2.455$ |
| K3 | $1.59$ | $-8.86$ | $3.852$ |
| K4 | $10.25$ | $-0.09$ | $-0.473$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-46.8$ | $-18.8$ | $40.8$ | $-46.8$ | $-18.8$ | $-72.2$ |
| L2 | $-33.7$ | $37.6$ | $-72.2$ | $-10.0$ | $-27.6$ | $-13.6$ |
| L3 | $-29.2$ | $-2.6$ | $-13.6$ | $-38.1$ | $-11.5$ | $-53.5$ |
| L4 | $-35.1$ | $18.8$ | $-53.5$ | $-35.1$ | $18.8$ | $59.5$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $18.8$ | $46.8$ | $-40.8$ |
| A2 (K5) | $-18.8$ | $35.1$ | $59.5$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-46.8\ \mathrm{kN}$ | $0.00$ | $-46.8\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $-18.8\ \mathrm{kN}$ | $0.00$ | $-18.8\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-72.2\ \mathrm{kNm}$ | $6.00$ | $40.8\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-2.29\ \mathrm{mm}$ | $4.09$ | $0.03\ \mathrm{mm}$ | $0.24$ |
| L2 | $N$ | $-33.7\ \mathrm{kN}$ | $0.00$ | $-10.0\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-27.6\ \mathrm{kN}$ | $11.70$ | $37.6\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-72.2\ \mathrm{kNm}$ | $0.00$ | $54.7\ \mathrm{kNm}$ | $6.75$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $16.52\ \mathrm{mm}$ | $6.39$ |
| L3 | $N$ | $-38.1\ \mathrm{kN}$ | $5.66$ | $-29.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-11.5\ \mathrm{kN}$ | $5.66$ | $-2.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-53.5\ \mathrm{kNm}$ | $5.66$ | $-13.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-2.99\ \mathrm{mm}$ | $3.16$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-35.1\ \mathrm{kN}$ | $0.00$ | $-35.1\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $18.8\ \mathrm{kN}$ | $0.00$ | $18.8\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-53.5\ \mathrm{kNm}$ | $0.00$ | $59.5\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.63\ \mathrm{mm}$ | $1.10$ | $1.10\ \mathrm{mm}$ | $4.58$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.39$ | $16.52$ | $708$ |
| L3 | $5.66$ | L3 | $3.16$ | $-2.99$ | $1892$ |
| L1 | $6.00$ | L1 | $4.09$ | $-2.29$ | $2615$ |
| L4 | $6.00$ | L4 | $4.58$ | $1.10$ | $5469$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-81.927$ | $81.927$ | $0.000$ | kN |
| $\sum M_0$ | $-545.127$ | $545.127$ | $0.000$ | kNm |

#### Lastfall «Wind»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 13.09 \\ -9.927 \\ -11.13 \\ 7.671 \\ -5.866 \\ 26.02 \\ 7.445 \\ 4.061 \\ -2.030 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.01565 \\ -1.783 \cdot 10^{-5} \\ -0.003122 \\ 0.01528 \\ 0.001027 \\ 0.001748 \\ 0.01420 \\ -1.196 \cdot 10^{-5} \\ -0.002415 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $15.65$ | $-0.02$ | $-3.122$ |
| K3 | $15.28$ | $1.03$ | $1.748$ |
| K4 | $14.20$ | $-0.01$ | $-2.415$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-7.0$ | $22.9$ | $-69.6$ | $-7.0$ | $3.9$ | $10.7$ |
| L2 | $1.3$ | $7.9$ | $10.7$ | $1.3$ | $-13.2$ | $-20.0$ |
| L3 | $-11.4$ | $-6.7$ | $-20.0$ | $-11.4$ | $4.8$ | $-25.6$ |
| L4 | $-4.7$ | $11.4$ | $-25.6$ | $-4.7$ | $18.2$ | $63.3$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-22.9$ | $7.0$ | $69.6$ |
| A2 (K5) | $-18.2$ | $4.7$ | $63.3$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-7.0\ \mathrm{kN}$ | $0.00$ | $-7.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $3.9\ \mathrm{kN}$ | $6.00$ | $22.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-69.6\ \mathrm{kNm}$ | $0.00$ | $10.7\ \mathrm{kNm}$ | $6.00$ |
| L1 | $w$ | $-2.33\ \mathrm{mm}$ | $2.08$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $1.3\ \mathrm{kN}$ | $0.00$ | $1.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-13.2\ \mathrm{kN}$ | $11.70$ | $7.9\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-20.0\ \mathrm{kNm}$ | $11.70$ | $28.2\ \mathrm{kNm}$ | $4.40$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $9.54\ \mathrm{mm}$ | $5.30$ |
| L3 | $N$ | $-11.4\ \mathrm{kN}$ | $0.00$ | $-11.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-6.7\ \mathrm{kN}$ | $0.00$ | $4.8\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-31.2\ \mathrm{kNm}$ | $3.32$ | $-20.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-3.09\ \mathrm{mm}$ | $2.87$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-4.7\ \mathrm{kN}$ | $0.00$ | $-4.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $11.4\ \mathrm{kN}$ | $0.00$ | $18.2\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-25.6\ \mathrm{kNm}$ | $0.00$ | $63.3\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.05\ \mathrm{mm}$ | $4.03$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.30$ | $9.54$ | $1227$ |
| L3 | $5.66$ | L3 | $2.87$ | $-3.09$ | $1833$ |
| L1 | $6.00$ | L1 | $2.08$ | $-2.33$ | $2575$ |
| L4 | $6.00$ | L4 | $4.03$ | $2.05$ | $2931$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $41.061$ | $-41.061$ | $0.000$ | kN |
| $\sum F_z$ | $-11.732$ | $11.732$ | $0.000$ | kN |
| $\sum M_0$ | $-203.500$ | $203.500$ | $0.000$ | kNm |

#### Lastfall «Nutzlast»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -11.00 \\ -20.17 \\ 0 \\ -15.00 \\ 17.50 \\ 0 \\ -4.000 \\ 2.667 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -9.512 \cdot 10^{-4} \\ -3.892 \cdot 10^{-5} \\ -7.167 \cdot 10^{-4} \\ 1.550 \cdot 10^{-4} \\ -0.003192 \\ 0.001223 \\ 0.003269 \\ -3.725 \cdot 10^{-5} \\ -5.583 \cdot 10^{-5} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.95$ | $-0.04$ | $-0.717$ |
| K3 | $0.15$ | $-3.19$ | $1.223$ |
| K4 | $3.27$ | $-0.04$ | $-0.056$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-15.3$ | $-6.6$ | $15.2$ | $-15.3$ | $-6.6$ | $-24.4$ |
| L2 | $-11.4$ | $12.1$ | $-24.4$ | $-3.9$ | $-8.5$ | $-3.2$ |
| L3 | $-9.4$ | $0.0$ | $-3.2$ | $-15.0$ | $-5.7$ | $-19.5$ |
| L4 | $-14.7$ | $6.6$ | $-19.5$ | $-14.7$ | $6.6$ | $20.2$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $6.6$ | $15.3$ | $-15.2$ |
| A2 (K5) | $-6.6$ | $14.7$ | $20.2$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-15.3\ \mathrm{kN}$ | $0.00$ | $-15.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $-6.6\ \mathrm{kN}$ | $0.00$ | $-6.6\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-24.4\ \mathrm{kNm}$ | $6.00$ | $15.2\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.71\ \mathrm{mm}$ | $4.17$ | $0.03\ \mathrm{mm}$ | $0.44$ |
| L2 | $N$ | $-11.4\ \mathrm{kN}$ | $0.00$ | $-3.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-8.5\ \mathrm{kN}$ | $11.70$ | $12.1\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-24.4\ \mathrm{kNm}$ | $0.00$ | $17.4\ \mathrm{kNm}$ | $6.88$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $5.17\ \mathrm{mm}$ | $6.46$ |
| L3 | $N$ | $-15.0\ \mathrm{kN}$ | $5.66$ | $-9.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-5.7\ \mathrm{kN}$ | $5.66$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-19.5\ \mathrm{kNm}$ | $5.66$ | $-3.2\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-0.86\ \mathrm{mm}$ | $3.30$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-14.7\ \mathrm{kN}$ | $0.00$ | $-14.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $6.6\ \mathrm{kN}$ | $0.00$ | $6.6\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-19.5\ \mathrm{kNm}$ | $0.00$ | $20.2\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.27\ \mathrm{mm}$ | $1.21$ | $0.33\ \mathrm{mm}$ | $4.68$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.46$ | $5.17$ | $2263$ |
| L3 | $5.66$ | L3 | $3.30$ | $-0.86$ | $6581$ |
| L1 | $6.00$ | L1 | $4.17$ | $-0.71$ | $8426$ |
| L4 | $6.00$ | L4 | $4.68$ | $0.33$ | $18363$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-30.000$ | $30.000$ | $0.000$ | kN |
| $\sum M_0$ | $-225.000$ | $225.000$ | $0.000$ | kNm |

#### Kombination «GZT: Schnee»

1\.35 · Eigengewicht + 1.5 · Schnee

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -62.55 \\ -108.1 \\ 0 \\ -71.80 \\ 99.56 \\ 0 \\ -16.40 \\ 8.551 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.003011 \\ -2.126 \cdot 10^{-4} \\ -0.004111 \\ 0.002343 \\ -0.01549 \\ 0.006554 \\ 0.01746 \\ -1.701 \cdot 10^{-4} \\ -7.056 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-3.01$ | $-0.21$ | $-4.111$ |
| K3 | $2.34$ | $-15.49$ | $6.554$ |
| K4 | $17.46$ | $-0.17$ | $-0.706$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-87.3$ | $-32.7$ | $71.8$ | $-80.2$ | $-32.7$ | $-124.4$ |
| L2 | $-58.1$ | $64.2$ | $-124.4$ | $-17.8$ | $-46.7$ | $-22.0$ |
| L3 | $-49.8$ | $-3.6$ | $-22.0$ | $-68.0$ | $-21.7$ | $-93.6$ |
| L4 | $-63.4$ | $32.7$ | $-93.6$ | $-70.6$ | $32.7$ | $102.6$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $32.7$ | $87.3$ | $-71.8$ |
| A2 (K5) | $-32.7$ | $70.6$ | $102.6$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-87.3\ \mathrm{kN}$ | $0.00$ | $-80.2\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-32.7\ \mathrm{kN}$ | $0.00$ | $-32.7\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-124.4\ \mathrm{kNm}$ | $6.00$ | $71.8\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.89\ \mathrm{mm}$ | $4.11$ | $0.07\ \mathrm{mm}$ | $0.29$ |
| L2 | $N$ | $-58.1\ \mathrm{kN}$ | $0.00$ | $-17.8\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-46.7\ \mathrm{kN}$ | $11.70$ | $64.2\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-124.4\ \mathrm{kNm}$ | $0.00$ | $93.0\ \mathrm{kNm}$ | $6.78$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $28.03\ \mathrm{mm}$ | $6.40$ |
| L3 | $N$ | $-68.0\ \mathrm{kN}$ | $5.66$ | $-49.8\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-21.7\ \mathrm{kN}$ | $5.66$ | $-3.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-93.6\ \mathrm{kNm}$ | $5.66$ | $-22.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-4.99\ \mathrm{mm}$ | $3.19$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-70.6\ \mathrm{kN}$ | $6.00$ | $-63.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $32.7\ \mathrm{kN}$ | $0.00$ | $32.7\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-93.6\ \mathrm{kNm}$ | $0.00$ | $102.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-1.14\ \mathrm{mm}$ | $1.12$ | $1.84\ \mathrm{mm}$ | $4.60$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.40$ | $28.03$ | $418$ |
| L3 | $5.66$ | L3 | $3.19$ | $-4.99$ | $1134$ |
| L1 | $6.00$ | L1 | $4.11$ | $-3.89$ | $1544$ |
| L4 | $6.00$ | L4 | $4.60$ | $1.84$ | $3256$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-157.904$ | $157.904$ | $0.000$ | kN |
| $\sum M_0$ | $-1089.481$ | $1089.481$ | $0.000$ | kNm |

#### Kombination «GZT: Schnee + Wind»

1\.35 · Eigengewicht + 1.5 · Schnee + 0.6 · Wind

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -68.50 \\ -114.8 \\ 4.602 \\ -75.32 \\ 115.2 \\ 4.467 \\ -13.97 \\ 7.332 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006379 \\ -2.233 \cdot 10^{-4} \\ -0.005985 \\ 0.01151 \\ -0.01487 \\ 0.007603 \\ 0.02598 \\ -1.773 \cdot 10^{-4} \\ -0.002155 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.38$ | $-0.22$ | $-5.985$ |
| K3 | $11.51$ | $-14.87$ | $7.603$ |
| K4 | $25.98$ | $-0.18$ | $-2.155$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-91.5$ | $-19.0$ | $30.0$ | $-84.4$ | $-30.3$ | $-117.9$ |
| L2 | $-57.4$ | $68.9$ | $-117.9$ | $-17.1$ | $-54.6$ | $-34.0$ |
| L3 | $-56.7$ | $-7.6$ | $-34.0$ | $-74.8$ | $-18.9$ | $-108.9$ |
| L4 | $-66.2$ | $39.6$ | $-108.9$ | $-73.4$ | $43.6$ | $140.6$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $19.0$ | $91.5$ | $-30.0$ |
| A2 (K5) | $-43.6$ | $73.4$ | $140.6$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-91.5\ \mathrm{kN}$ | $0.00$ | $-84.4\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-30.3\ \mathrm{kN}$ | $6.00$ | $-19.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-117.9\ \mathrm{kNm}$ | $6.00$ | $30.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-4.74\ \mathrm{mm}$ | $3.81$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-57.4\ \mathrm{kN}$ | $0.00$ | $-17.1\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-54.6\ \mathrm{kN}$ | $11.70$ | $68.9\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-117.9\ \mathrm{kNm}$ | $0.00$ | $107.2\ \mathrm{kNm}$ | $6.53$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $33.54\ \mathrm{mm}$ | $6.24$ |
| L3 | $N$ | $-74.8\ \mathrm{kN}$ | $5.66$ | $-56.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-18.9\ \mathrm{kN}$ | $5.66$ | $-7.6\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-108.9\ \mathrm{kNm}$ | $5.66$ | $-34.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-6.82\ \mathrm{mm}$ | $3.10$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-73.4\ \mathrm{kN}$ | $6.00$ | $-66.2\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $39.6\ \mathrm{kN}$ | $0.00$ | $43.6\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-108.9\ \mathrm{kNm}$ | $0.00$ | $140.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.93\ \mathrm{mm}$ | $0.92$ | $3.01\ \mathrm{mm}$ | $4.45$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.24$ | $33.54$ | $349$ |
| L3 | $5.66$ | L3 | $3.10$ | $-6.82$ | $829$ |
| L1 | $6.00$ | L1 | $3.81$ | $-4.74$ | $1265$ |
| L4 | $6.00$ | L4 | $4.45$ | $3.01$ | $1993$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-164.943$ | $164.943$ | $0.000$ | kN |
| $\sum M_0$ | $-1211.581$ | $1211.581$ | $0.000$ | kNm |

#### Kombination «GZT: Wind + Schnee»

1\.35 · Eigengewicht + 1.5 · Wind + 0.9 · Schnee

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -56.64 \\ -86.68 \\ 11.51 \\ -56.02 \\ 103.0 \\ 11.17 \\ -6.531 \\ 2.984 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02135 \\ -1.680 \cdot 10^{-4} \\ -0.007322 \\ 0.02430 \\ -0.008629 \\ 0.006866 \\ 0.03261 \\ -1.346 \cdot 10^{-4} \\ -0.004045 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $21.35$ | $-0.17$ | $-7.322$ |
| K3 | $24.30$ | $-8.63$ | $6.866$ |
| K4 | $32.61$ | $-0.13$ | $-4.045$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-69.8$ | $12.9$ | $-57.1$ | $-62.6$ | $-15.5$ | $-65.0$ |
| L2 | $-36.0$ | $53.5$ | $-65.0$ | $-9.9$ | $-49.9$ | $-43.8$ |
| L3 | $-49.4$ | $-12.1$ | $-43.8$ | $-62.2$ | $-7.7$ | $-99.9$ |
| L4 | $-49.4$ | $38.5$ | $-99.9$ | $-56.6$ | $48.7$ | $161.8$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-12.9$ | $69.8$ | $57.1$ |
| A2 (K5) | $-48.7$ | $56.6$ | $161.8$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-69.8\ \mathrm{kN}$ | $0.00$ | $-62.6\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-15.5\ \mathrm{kN}$ | $6.00$ | $12.9\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-65.0\ \mathrm{kNm}$ | $6.00$ | $-39.5\ \mathrm{kNm}$ | $2.72$ |
| L1 | $w$ | $-5.08\ \mathrm{mm}$ | $3.05$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-36.0\ \mathrm{kN}$ | $0.00$ | $-9.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-49.9\ \mathrm{kN}$ | $11.70$ | $53.5\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-65.0\ \mathrm{kNm}$ | $0.00$ | $97.1\ \mathrm{kNm}$ | $6.06$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $32.03\ \mathrm{mm}$ | $5.96$ |
| L3 | $N$ | $-62.2\ \mathrm{kN}$ | $5.66$ | $-49.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-12.1\ \mathrm{kN}$ | $0.00$ | $-7.7\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-99.9\ \mathrm{kNm}$ | $5.66$ | $-43.8\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-7.80\ \mathrm{mm}$ | $3.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-56.6\ \mathrm{kN}$ | $6.00$ | $-49.4\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $38.5\ \mathrm{kN}$ | $0.00$ | $48.7\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-99.9\ \mathrm{kNm}$ | $0.00$ | $161.8\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.40\ \mathrm{mm}$ | $0.60$ | $4.17\ \mathrm{mm}$ | $4.27$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.96$ | $32.03$ | $365$ |
| L3 | $5.66$ | L3 | $3.00$ | $-7.80$ | $725$ |
| L1 | $6.00$ | L1 | $3.05$ | $-5.08$ | $1182$ |
| L4 | $6.00$ | L4 | $4.27$ | $4.17$ | $1439$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-126.345$ | $126.345$ | $0.000$ | kN |
| $\sum M_0$ | $-1067.656$ | $1067.656$ | $0.000$ | kNm |

#### Kombination «GZT günstig: Wind»

0\.8 · Eigengewicht + 1.5 · Wind

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 19.63 \\ -21.15 \\ -24.28 \\ 11.51 \\ -14.93 \\ 45.28 \\ 11.17 \\ 1.973 \\ -1.713 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.02300 \\ -4.706 \cdot 10^{-5} \\ -0.004938 \\ 0.02289 \\ 2.413 \cdot 10^{-4} \\ 0.003083 \\ 0.02253 \\ -3.954 \cdot 10^{-5} \\ -0.003621 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $23.00$ | $-0.05$ | $-4.938$ |
| K3 | $22.89$ | $0.24$ | $3.083$ |
| K4 | $22.53$ | $-0.04$ | $-3.621$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-20.7$ | $31.7$ | $-98.1$ | $-16.4$ | $3.2$ | $6.5$ |
| L2 | $-2.6$ | $16.5$ | $6.5$ | $0.2$ | $-22.9$ | $-31.0$ |
| L3 | $-20.7$ | $-9.9$ | $-31.0$ | $-23.5$ | $4.5$ | $-46.4$ |
| L4 | $-13.5$ | $19.8$ | $-46.4$ | $-17.7$ | $29.9$ | $102.8$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $-31.7$ | $20.7$ | $98.1$ |
| A2 (K5) | $-29.9$ | $17.7$ | $102.8$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-20.7\ \mathrm{kN}$ | $0.00$ | $-16.4\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $3.2\ \mathrm{kN}$ | $6.00$ | $31.7\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-98.1\ \mathrm{kNm}$ | $0.00$ | $6.5\ \mathrm{kNm}$ | $6.00$ |
| L1 | $w$ | $-3.59\ \mathrm{mm}$ | $2.18$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-2.6\ \mathrm{kN}$ | $0.00$ | $0.2\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-22.9\ \mathrm{kN}$ | $11.70$ | $16.5\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-31.0\ \mathrm{kNm}$ | $11.70$ | $47.0\ \mathrm{kNm}$ | $4.90$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $16.13\ \mathrm{mm}$ | $5.46$ |
| L3 | $N$ | $-23.5\ \mathrm{kN}$ | $5.66$ | $-20.7\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-9.9\ \mathrm{kN}$ | $0.00$ | $4.5\ \mathrm{kN}$ | $5.66$ |
| L3 | $M$ | $-50.3\ \mathrm{kNm}$ | $3.90$ | $-31.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-4.92\ \mathrm{mm}$ | $2.90$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-17.7\ \mathrm{kN}$ | $6.00$ | $-13.5\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $19.8\ \mathrm{kN}$ | $0.00$ | $29.9\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-46.4\ \mathrm{kNm}$ | $0.00$ | $102.8\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.01\ \mathrm{mm}$ | $0.11$ | $3.16\ \mathrm{mm}$ | $4.08$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $5.46$ | $16.13$ | $726$ |
| L3 | $5.66$ | L3 | $2.90$ | $-4.92$ | $1150$ |
| L1 | $6.00$ | L1 | $2.18$ | $-3.59$ | $1673$ |
| L4 | $6.00$ | L4 | $4.08$ | $3.16$ | $1896$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $61.591$ | $-61.591$ | $0.000$ | kN |
| $\sum F_z$ | $-38.347$ | $38.347$ | $0.000$ | kN |
| $\sum M_0$ | $-466.312$ | $466.312$ | $0.000$ | kNm |

#### Kombination «GZG selten: Nutzlast + Schnee + Wind»

1 · Eigengewicht + 1 · Nutzlast + 0.9 · Schnee + 0.6 · Wind

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 7.851 \\ -55.97 \\ -93.51 \\ 4.602 \\ -63.05 \\ 94.33 \\ 4.467 \\ -12.38 \\ 6.895 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0.006519 \\ -1.820 \cdot 10^{-4} \\ -0.005117 \\ 0.01072 \\ -0.01218 \\ 0.006314 \\ 0.02256 \\ -1.516 \cdot 10^{-4} \\ -0.001928 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $6.52$ | $-0.18$ | $-5.117$ |
| K3 | $10.72$ | $-12.18$ | $6.314$ |
| K4 | $22.56$ | $-0.15$ | $-1.928$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-74.3$ | $-13.1$ | $18.1$ | $-69.0$ | $-24.5$ | $-94.9$ |
| L2 | $-46.6$ | $56.5$ | $-94.9$ | $-14.3$ | $-45.2$ | $-28.6$ |
| L3 | $-47.0$ | $-6.2$ | $-28.6$ | $-64.2$ | $-16.5$ | $-92.9$ |
| L4 | $-57.1$ | $33.7$ | $-92.9$ | $-62.4$ | $37.8$ | $121.6$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $13.1$ | $74.3$ | $-18.1$ |
| A2 (K5) | $-37.8$ | $62.4$ | $121.6$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-74.3\ \mathrm{kN}$ | $0.00$ | $-69.0\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-24.5\ \mathrm{kN}$ | $6.00$ | $-13.1\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-94.9\ \mathrm{kNm}$ | $6.00$ | $18.1\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-3.97\ \mathrm{mm}$ | $3.76$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $-46.6\ \mathrm{kN}$ | $0.00$ | $-14.3\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-45.2\ \mathrm{kN}$ | $11.70$ | $56.5\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-94.9\ \mathrm{kNm}$ | $0.00$ | $88.9\ \mathrm{kNm}$ | $6.50$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $27.95\ \mathrm{mm}$ | $6.22$ |
| L3 | $N$ | $-64.2\ \mathrm{kN}$ | $5.66$ | $-47.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-16.5\ \mathrm{kN}$ | $5.66$ | $-6.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-92.9\ \mathrm{kNm}$ | $5.66$ | $-28.6\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-5.76\ \mathrm{mm}$ | $3.10$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-62.4\ \mathrm{kN}$ | $6.00$ | $-57.1\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $33.7\ \mathrm{kN}$ | $0.00$ | $37.8\ \mathrm{kN}$ | $6.00$ |
| L4 | $M$ | $-92.9\ \mathrm{kNm}$ | $0.00$ | $121.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.78\ \mathrm{mm}$ | $0.91$ | $2.63\ \mathrm{mm}$ | $4.44$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.22$ | $27.95$ | $419$ |
| L3 | $5.66$ | L3 | $3.10$ | $-5.76$ | $983$ |
| L1 | $6.00$ | L1 | $3.76$ | $-3.97$ | $1512$ |
| L4 | $6.00$ | L4 | $4.44$ | $2.63$ | $2284$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $24.637$ | $-24.637$ | $0.000$ | kN |
| $\sum F_z$ | $-136.709$ | $136.709$ | $0.000$ | kN |
| $\sum M_0$ | $-1039.041$ | $1039.041$ | $0.000$ | kNm |

#### Kombination «GZG häufig: Schnee»

1 · Eigengewicht + 0.583333 · Schnee

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -28.04 \\ -46.55 \\ 0 \\ -31.56 \\ 42.43 \\ 0 \\ -8.825 \\ 4.116 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -0.001455 \\ -9.475 \cdot 10^{-5} \\ -0.001750 \\ 8.943 \cdot 10^{-4} \\ -0.006795 \\ 0.002822 \\ 0.007522 \\ -7.899 \cdot 10^{-5} \\ -2.730 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-1.45$ | $-0.09$ | $-1.750$ |
| K3 | $0.89$ | $-6.79$ | $2.822$ |
| K4 | $7.52$ | $-0.08$ | $-0.273$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-40.0$ | $-14.3$ | $31.7$ | $-34.7$ | $-14.3$ | $-54.0$ |
| L2 | $-25.3$ | $27.7$ | $-54.0$ | $-7.9$ | $-20.0$ | $-9.1$ |
| L3 | $-21.5$ | $-1.3$ | $-9.1$ | $-30.2$ | $-10.0$ | $-41.1$ |
| L4 | $-28.5$ | $14.3$ | $-41.1$ | $-33.8$ | $14.3$ | $44.6$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $14.3$ | $40.0$ | $-31.7$ |
| A2 (K5) | $-14.3$ | $33.8$ | $44.6$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-40.0\ \mathrm{kN}$ | $0.00$ | $-34.7\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-14.3\ \mathrm{kN}$ | $0.00$ | $-14.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-54.0\ \mathrm{kNm}$ | $6.00$ | $31.7\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-1.67\ \mathrm{mm}$ | $4.12$ | $0.04\ \mathrm{mm}$ | $0.32$ |
| L2 | $N$ | $-25.3\ \mathrm{kN}$ | $0.00$ | $-7.9\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-20.0\ \mathrm{kN}$ | $11.70$ | $27.7\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-54.0\ \mathrm{kNm}$ | $0.00$ | $40.1\ \mathrm{kNm}$ | $6.79$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $12.05\ \mathrm{mm}$ | $6.41$ |
| L3 | $N$ | $-30.2\ \mathrm{kN}$ | $5.66$ | $-21.5\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-10.0\ \mathrm{kN}$ | $5.66$ | $-1.3\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-41.1\ \mathrm{kNm}$ | $5.66$ | $-9.1\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $-2.12\ \mathrm{mm}$ | $3.21$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-33.8\ \mathrm{kN}$ | $6.00$ | $-28.5\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $14.3\ \mathrm{kN}$ | $0.00$ | $14.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-41.1\ \mathrm{kNm}$ | $0.00$ | $44.6\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.51\ \mathrm{mm}$ | $1.14$ | $0.79\ \mathrm{mm}$ | $4.61$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.41$ | $12.05$ | $972$ |
| L3 | $5.66$ | L3 | $3.21$ | $-2.12$ | $2670$ |
| L1 | $6.00$ | L1 | $4.12$ | $-1.67$ | $3598$ |
| L4 | $6.00$ | L4 | $4.61$ | $0.79$ | $7632$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-73.727$ | $73.727$ | $0.000$ | kN |
| $\sum M_0$ | $-519.317$ | $519.317$ | $0.000$ | kNm |

#### Kombination «GZG quasi-ständig: nur ständige Lasten»

1 · Eigengewicht

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -7.820 \\ -9.478 \\ 0 \\ -7.668 \\ 7.812 \\ 0 \\ -5.148 \\ 1.666 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} -5.969 \cdot 10^{-4} \\ -2.539 \cdot 10^{-5} \\ -3.175 \cdot 10^{-4} \\ -3.574 \cdot 10^{-5} \\ -0.001624 \\ 5.754 \cdot 10^{-4} \\ 0.001541 \\ -2.701 \cdot 10^{-5} \\ 2.928 \cdot 10^{-6} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $-0.60$ | $-0.03$ | $-0.317$ |
| K3 | $-0.04$ | $-1.62$ | $0.575$ |
| K4 | $1.54$ | $-0.03$ | $0.003$ |
| K5 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-12.6$ | $-3.3$ | $7.9$ | $-7.3$ | $-3.3$ | $-11.9$ |
| L2 | $-5.6$ | $5.8$ | $-11.9$ | $-2.1$ | $-3.9$ | $-1.2$ |
| L3 | $-4.4$ | $0.2$ | $-1.2$ | $-8.0$ | $-3.3$ | $-9.9$ |
| L4 | $-8.0$ | $3.3$ | $-9.9$ | $-13.3$ | $3.3$ | $9.9$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $3.3$ | $12.6$ | $-7.9$ |
| A2 (K5) | $-3.3$ | $13.3$ | $9.9$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-12.6\ \mathrm{kN}$ | $0.00$ | $-7.3\ \mathrm{kN}$ | $6.00$ |
| L1 | $V$ | $-3.3\ \mathrm{kN}$ | $0.00$ | $-3.3\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $-11.9\ \mathrm{kNm}$ | $6.00$ | $7.9\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $-0.33\ \mathrm{mm}$ | $4.22$ | $0.03\ \mathrm{mm}$ | $0.55$ |
| L2 | $N$ | $-5.6\ \mathrm{kN}$ | $0.00$ | $-2.1\ \mathrm{kN}$ | $11.70$ |
| L2 | $V$ | $-3.9\ \mathrm{kN}$ | $11.70$ | $5.8\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $-11.9\ \mathrm{kNm}$ | $0.00$ | $8.2\ \mathrm{kNm}$ | $6.96$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $2.41\ \mathrm{mm}$ | $6.52$ |
| L3 | $N$ | $-8.0\ \mathrm{kN}$ | $5.66$ | $-4.4\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $-3.3\ \mathrm{kN}$ | $5.66$ | $0.2\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $-9.9\ \mathrm{kNm}$ | $5.66$ | $-1.1\ \mathrm{kNm}$ | $0.35$ |
| L3 | $w$ | $-0.38\ \mathrm{mm}$ | $3.41$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L4 | $N$ | $-13.3\ \mathrm{kN}$ | $6.00$ | $-8.0\ \mathrm{kN}$ | $0.00$ |
| L4 | $V$ | $3.3\ \mathrm{kN}$ | $0.00$ | $3.3\ \mathrm{kN}$ | $0.00$ |
| L4 | $M$ | $-9.9\ \mathrm{kNm}$ | $0.00$ | $9.9\ \mathrm{kNm}$ | $6.00$ |
| L4 | $w$ | $-0.15\ \mathrm{mm}$ | $1.27$ | $0.15\ \mathrm{mm}$ | $4.74$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $11.70$ | L2 | $6.52$ | $2.41$ | $4857$ |
| L3 | $5.66$ | L3 | $3.41$ | $-0.38$ | $14974$ |
| L1 | $6.00$ | L1 | $4.22$ | $-0.33$ | $18171$ |
| L4 | $6.00$ | L4 | $1.27$ | $-0.15$ | $39853$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-25.936$ | $25.936$ | $0.000$ | kN |
| $\sum M_0$ | $-201.327$ | $201.327$ | $0.000$ | kNm |

### Balkensystem: Stahlrahmen

**Querschnittsfläche, «HEA 200» (HEA 200, um y, die starke Achse)**

$$
\begin{aligned}
  A_{\text{Q1}} &= 2 \cdot b_{\text{Q1}} \cdot t_{f,\text{Q1}} + \left(h_{\text{Q1}} - 2 \cdot t_{f,\text{Q1}}\right) \cdot t_{w,\text{Q1}} + 4 \cdot 0.2146 \cdot \left(r_{\text{Q1}}\right)^{2} \\
  &= 2 \cdot 200\,\mathrm{mm} \cdot 10\,\mathrm{mm} + \left(190\,\mathrm{mm} - 2 \cdot 10\,\mathrm{mm}\right) \cdot 6.5\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(18\,\mathrm{mm}\right)^{2} \\
  &= 53.83\,\mathrm{cm}^{2}
\end{aligned}
$$

**Flächenträgheitsmoment um y, «HEA 200» (HEA 200, um y, die starke Achse)**

$$
\begin{aligned}
  I_{y,\text{Q1}} &= \frac{t_{w,\text{Q1}} \cdot \left(h_{\text{Q1}} - 2 \cdot t_{f,\text{Q1}}\right)^{3}}{12} + \frac{b_{\text{Q1}} \cdot \left(t_{f,\text{Q1}}\right)^{3}}{6} + \frac{b_{\text{Q1}} \cdot t_{f,\text{Q1}} \cdot \left(h_{\text{Q1}} - t_{f,\text{Q1}}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r_{\text{Q1}}\right)^{4} + 0.2146 \cdot \left(r_{\text{Q1}}\right)^{2} \cdot \left(\frac{h_{\text{Q1}}}{2} - t_{f,\text{Q1}} - 0.2234 \cdot r_{\text{Q1}}\right)^{2}\right) \\
  &= \frac{6.5\,\mathrm{mm} \cdot \left(190\,\mathrm{mm} - 2 \cdot 10\,\mathrm{mm}\right)^{3}}{12} + \frac{200\,\mathrm{mm} \cdot \left(10\,\mathrm{mm}\right)^{3}}{6} + \frac{200\,\mathrm{mm} \cdot 10\,\mathrm{mm} \cdot \left(190\,\mathrm{mm} - 10\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(18\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(18\,\mathrm{mm}\right)^{2} \cdot \left(\frac{190\,\mathrm{mm}}{2} - 10\,\mathrm{mm} - 0.2234 \cdot 18\,\mathrm{mm}\right)^{2}\right) \\
  &= 3692.15\,\mathrm{cm}^{4}
\end{aligned}
$$

**Querschnittsfläche, «IPE 300» (IPE 300, um y, die starke Achse)**

$$
\begin{aligned}
  A_{\text{Q2}} &= 2 \cdot b_{\text{Q2}} \cdot t_{f,\text{Q2}} + \left(h_{\text{Q2}} - 2 \cdot t_{f,\text{Q2}}\right) \cdot t_{w,\text{Q2}} + 4 \cdot 0.2146 \cdot \left(r_{\text{Q2}}\right)^{2} \\
  &= 2 \cdot 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} + \left(300\,\mathrm{mm} - 2 \cdot 10.7\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} + 4 \cdot 0.2146 \cdot \left(15\,\mathrm{mm}\right)^{2} \\
  &= 53.81\,\mathrm{cm}^{2}
\end{aligned}
$$

**Flächenträgheitsmoment um y, «IPE 300» (IPE 300, um y, die starke Achse)**

$$
\begin{aligned}
  I_{y,\text{Q2}} &= \frac{t_{w,\text{Q2}} \cdot \left(h_{\text{Q2}} - 2 \cdot t_{f,\text{Q2}}\right)^{3}}{12} + \frac{b_{\text{Q2}} \cdot \left(t_{f,\text{Q2}}\right)^{3}}{6} + \frac{b_{\text{Q2}} \cdot t_{f,\text{Q2}} \cdot \left(h_{\text{Q2}} - t_{f,\text{Q2}}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r_{\text{Q2}}\right)^{4} + 0.2146 \cdot \left(r_{\text{Q2}}\right)^{2} \cdot \left(\frac{h_{\text{Q2}}}{2} - t_{f,\text{Q2}} - 0.2234 \cdot r_{\text{Q2}}\right)^{2}\right) \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(300\,\mathrm{mm} - 2 \cdot 10.7\,\mathrm{mm}\right)^{3}}{12} + \frac{150\,\mathrm{mm} \cdot \left(10.7\,\mathrm{mm}\right)^{3}}{6} + \frac{150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(300\,\mathrm{mm} - 10.7\,\mathrm{mm}\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(15\,\mathrm{mm}\right)^{4} + 0.2146 \cdot \left(15\,\mathrm{mm}\right)^{2} \cdot \left(\frac{300\,\mathrm{mm}}{2} - 10.7\,\mathrm{mm} - 0.2234 \cdot 15\,\mathrm{mm}\right)^{2}\right) \\
  &= 8356.1\,\mathrm{cm}^{4}
\end{aligned}
$$

**Dehnsteifigkeit, «HEA 200» aus S355**

$$
EA_{\text{Q1}} = E_a \cdot A_{\text{Q1}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 53.83\,\mathrm{cm}^{2} = 1130\,\mathrm{MN}
$$

**Biegesteifigkeit, «HEA 200» aus S355**

$$
EI_{\text{Q1}} = E_a \cdot I_{y,\text{Q1}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 3692.15\,\mathrm{cm}^{4} = 7754\,\mathrm{kNm}^{2}
$$

**Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

**Eigengewicht, «HEA 200» aus S355**

$$
g_{k,\text{Q1}} = \rho_a \cdot g \cdot A_{\text{Q1}} = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 53.83\,\mathrm{cm}^{2} = 0.42\,\mathrm{kN}/\mathrm{m}
$$

**Dehnsteifigkeit, «IPE 300» aus S355**

$$
EA_{\text{Q2}} = E_a \cdot A_{\text{Q2}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 53.81\,\mathrm{cm}^{2} = 1130\,\mathrm{MN}
$$

**Biegesteifigkeit, «IPE 300» aus S355**

$$
EI_{\text{Q2}} = E_a \cdot I_{y,\text{Q2}} = 210000\,\mathrm{N}/\mathrm{mm}^{2} \cdot 8356.1\,\mathrm{cm}^{4} = 17548\,\mathrm{kNm}^{2}
$$

**Eigengewicht, «IPE 300» aus S355**

$$
g_{k,\text{Q2}} = \rho_a \cdot g \cdot A_{\text{Q2}} = 7850\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} \cdot 53.81\,\mathrm{cm}^{2} = 0.42\,\mathrm{kN}/\mathrm{m}
$$

> **Annahme:** Steifigkeit: E\_cm des Betons, E\_a des Baustahls oder das E eines eigenen Materials; bei einem Querschnitt aus Platte oder Querschnittsanalyse wahlweise sein E\_eq bei N und M, eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). Gerechnet am ungerissenen Querschnitt, wie die Norm es für die Analyse in der Regel vorsieht (4.1.4.1.3), aber ohne die Bewehrung und ohne Schubverformung. Gleichgewicht am unverformten System (Theorie 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2). Schlanke Druckglieder sind nach 4.3.7 nachzuweisen; eine Schiefstellung nach 4.1.3.2.3, (17) lässt sich als waagrechte Last ansetzen.

> **Annahme:** Die Durchbiegung w zählt gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten im Feld unterbrechen sie nicht. Hängt an einem Knoten noch ein anderer Stab, gilt das strengere: das Feld bis zu ihm oder das über ihn hinweg (nach Vorgabe, nicht nachgeschlagen). w gilt kurzzeitig, mit dem eingesetzten E und dem ungerissenen Querschnitt, beim Beton die untere Grenze (SIA 262:2025, 4.4.3.2.2); Risse und Kriechen fehlen.

**Stäbe**

| Stab | Knoten | $L\ [\mathrm{m}]$ | $\alpha\ [°]$ | Querschnitt | $EA\ [\mathrm{MN}]$ | $EI\ [\mathrm{kNm}^{2}]$ | Gelenk | Linienlager |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | K1 – K2 | $4.000$ | $90.0$ | HEA 200 | $1130$ | $7754$ | – | – |
| L2 | K2 – K3 | $6.000$ | $0.0$ | IPE 300 | $1130$ | $17548$ | beide | – |
| L3 | K4 – K3 | $4.000$ | $90.0$ | HEA 200 | $1130$ | $7754$ | – | – |

**Lager**

| Lager | Knoten | $x$ | $z$ | $\varphi$ |
| ---: | ---: | ---: | ---: | ---: |
| A1 | K1 | fest | fest | fest |
| A2 | K4 | fest | fest | fest |

#### Kombinationen aus den Einwirkungen

Die ständigen Lasten wirken alle mit 1.35 oder alle mit 0.8 (SIA 260:2013, Tabelle 1). Von den veränderlichen führt je eine, die übrigen begleiten sie mit ψ₀; eine, die entlastet, fällt weg. Im Namen steht die führende zuerst. Von Schnee, Wind und Temperatur wirkt immer nur ein Lastfall.

**Tragsicherheit** *(SIA 260:2013, 4.4.3.4, Gl. (16))*

$$
E_d = E\left\{\gamma_G \cdot G_k,\ \gamma_{Q1} \cdot Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Gebrauch, selten** *(SIA 260:2013, 4.4.4.4, Gl. (20))*

$$
E_d = E\left\{G_k,\ Q_{k1},\ \psi_{0i} \cdot Q_{ki}\right\}
$$

**Gebrauch, häufig** *(SIA 260:2013, 4.4.4.4, Gl. (21))*

$$
E_d = E\left\{G_k,\ \psi_{11} \cdot Q_{k1},\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Gebrauch, quasi-ständig** *(SIA 260:2013, 4.4.4.4, Gl. (22))*

$$
E_d = E\left\{G_k,\ \psi_{2i} \cdot Q_{ki}\right\}
$$

**Beiwerte je Lastfall (SIA 260:2013, Tabelle 2)**

| Lastfall | Einwirkung | $\gamma$ | $\psi_0$ | $\psi_1$ | $\psi_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Eigengewicht | ständig | $1.35\ /\ 0.80$ | – | – | – |
| Auflast | ständig | $1.35\ /\ 0.80$ | – | – | – |
| Nutzlast | Nutzlast, Wohnen | $1.50$ | $0.70$ | $0.50$ | $0.30$ |

**Kombinationen: Tragsicherheit**

| Kombination | Eigengewicht | Auflast | Nutzlast |
| ---: | ---: | ---: | ---: |
| GZT: nur ständige Lasten | $1.35$ | $1.35$ | – |
| GZT: Nutzlast | $1.35$ | $1.35$ | $1.50$ |
| GZT günstig: nur ständige Lasten | $0.80$ | $0.80$ | – |
| GZT günstig: Nutzlast | $0.80$ | $0.80$ | $1.50$ |

**Kombinationen: Gebrauch, selten**

| Kombination | Eigengewicht | Auflast | Nutzlast |
| ---: | ---: | ---: | ---: |
| GZG selten: nur ständige Lasten | $1.00$ | $1.00$ | – |
| GZG selten: Nutzlast | $1.00$ | $1.00$ | $1.00$ |

**Kombinationen: Gebrauch, häufig**

| Kombination | Eigengewicht | Auflast | Nutzlast |
| ---: | ---: | ---: | ---: |
| GZG häufig: nur ständige Lasten | $1.00$ | $1.00$ | – |
| GZG häufig: Nutzlast | $1.00$ | $1.00$ | $0.50$ |

**Kombinationen: Gebrauch, quasi-ständig**

| Kombination | Eigengewicht | Auflast | Nutzlast |
| ---: | ---: | ---: | ---: |
| GZG quasi-ständig: nur ständige Lasten | $1.00$ | $1.00$ | – |
| GZG quasi-ständig: Nutzlast | $1.00$ | $1.00$ | $0.30$ |

**Steifigkeitsmatrix eines Stabs, in seinen Achsen**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Von den Achsen des Systems in die des Stabs**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Gesamtsteifigkeitsmatrix und Gleichungssystem**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

Ein Gelenk gibt dem Stabende eine eigene Drehung als Unbekannte; der Knoten dreht sich unabhängig davon.

**Steifigkeitsmatrix L1, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L1}} = \begin{bmatrix} 282614 & 0 & 0 & -282614 & 0 & 0 \\ 0 & 1454 & 2908 & 0 & -1454 & 2908 \\ 0 & 2908 & 7754 & 0 & -2908 & 3877 \\ -282614 & 0 & 0 & 282614 & 0 & 0 \\ 0 & -1454 & -2908 & 0 & 1454 & -2908 \\ 0 & 2908 & 3877 & 0 & -2908 & 7754 \end{bmatrix}
$$

**Steifigkeitsmatrix L2, L = 6.000 m (kN, m)**

$$
\mathbf{k}_{\text{L2}} = \begin{bmatrix} 188342 & 0 & 0 & -188342 & 0 & 0 \\ 0 & 974.9 & 2925 & 0 & -974.9 & 2925 \\ 0 & 2925 & 11699 & 0 & -2925 & 5849 \\ -188342 & 0 & 0 & 188342 & 0 & 0 \\ 0 & -974.9 & -2925 & 0 & 974.9 & -2925 \\ 0 & 2925 & 5849 & 0 & -2925 & 11699 \end{bmatrix}
$$

**Steifigkeitsmatrix L3, L = 4.000 m (kN, m)**

$$
\mathbf{k}_{\text{L3}} = \begin{bmatrix} 282614 & 0 & 0 & -282614 & 0 & 0 \\ 0 & 1454 & 2908 & 0 & -1454 & 2908 \\ 0 & 2908 & 7754 & 0 & -2908 & 3877 \\ -282614 & 0 & 0 & 282614 & 0 & 0 \\ 0 & -1454 & -2908 & 0 & 1454 & -2908 \\ 0 & 2908 & 3877 & 0 & -2908 & 7754 \end{bmatrix}
$$

**Schnittgrössen aus den Kräften an den Stabenden**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Biegelinie und Längsverschiebung**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

8 Unbekannte: 1. u\_x(K2), 2. u\_z(K2), 3. φ(K2), 4. φ(L2, Anfang), 5. u\_x(K3), 6. u\_z(K3), 7. φ(K3), 8. φ(L2, Ende).

**Gesamtsteifigkeitsmatrix (kN, m)**

$$
\mathbf{K} = \begin{bmatrix} 189796 & 0 & 2908 & 0 & -188342 & 0 & 0 & 0 \\ 0 & 283589 & 0 & 2925 & 0 & -974.9 & 0 & 2925 \\ 2908 & 0 & 7754 & 0 & 0 & 0 & 0 & 0 \\ 0 & 2925 & 0 & 11699 & 0 & -2925 & 0 & 5849 \\ -188342 & 0 & 0 & 0 & 189796 & 0 & 2908 & 0 \\ 0 & -974.9 & 0 & -2925 & 0 & 283589 & 0 & -2925 \\ 0 & 0 & 0 & 0 & 2908 & 0 & 7754 & 0 \\ 0 & 2925 & 0 & 5849 & 0 & -2925 & 0 & 11699 \end{bmatrix}
$$

#### Umhüllende GZT

Der kleinste und der grösste Wert aus 4 Kombinationen, je mit der, aus der er kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | aus | grösst | $x\ [\mathrm{m}]$ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | GZT: Nutzlast | $-20.2\ \mathrm{kN}$ | $4.00$ | GZT günstig: nur ständige Lasten |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZT: nur ständige Lasten |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZT: nur ständige Lasten |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZT: nur ständige Lasten |
| L2 | $V$ | $-88.1\ \mathrm{kN}$ | $6.00$ | GZT: Nutzlast | $88.1\ \mathrm{kN}$ | $0.00$ | GZT: Nutzlast |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZT: nur ständige Lasten | $132.2\ \mathrm{kNm}$ | $3.00$ | GZT: Nutzlast |
| L3 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | GZT: Nutzlast | $-20.2\ \mathrm{kN}$ | $4.00$ | GZT günstig: nur ständige Lasten |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZT: nur ständige Lasten |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZT: nur ständige Lasten |

**Lagerkräfte, auf das Tragwerk**

| Lager | Grösse | kleinst | aus | grösst | aus |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZT: nur ständige Lasten |
| A1 (K1) | $R_z$ | $21.6\ \mathrm{kN}$ | GZT günstig: nur ständige Lasten | $90.4\ \mathrm{kN}$ | GZT: Nutzlast |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZT: nur ständige Lasten |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZT: nur ständige Lasten |
| A2 (K4) | $R_z$ | $21.6\ \mathrm{kN}$ | GZT günstig: nur ständige Lasten | $90.4\ \mathrm{kN}$ | GZT: Nutzlast |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | GZT: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZT: nur ständige Lasten |

#### Umhüllende GZG selten

Der kleinste und der grösste Wert aus 2 Kombinationen, je mit der, aus der er kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | aus | grösst | $x\ [\mathrm{m}]$ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | GZG selten: Nutzlast | $-25.3\ \mathrm{kN}$ | $4.00$ | GZG selten: nur ständige Lasten |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG selten: nur ständige Lasten | $0.00\ \mathrm{mm}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L2 | $V$ | $-61.3\ \mathrm{kN}$ | $6.00$ | GZG selten: Nutzlast | $61.3\ \mathrm{kN}$ | $0.00$ | GZG selten: Nutzlast |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG selten: nur ständige Lasten | $91.9\ \mathrm{kNm}$ | $3.00$ | GZG selten: Nutzlast |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG selten: nur ständige Lasten | $19.64\ \mathrm{mm}$ | $3.00$ | GZG selten: Nutzlast |
| L3 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | GZG selten: Nutzlast | $-25.3\ \mathrm{kN}$ | $4.00$ | GZG selten: nur ständige Lasten |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG selten: nur ständige Lasten |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG selten: nur ständige Lasten | $0.00\ \mathrm{mm}$ | $0.00$ | GZG selten: nur ständige Lasten |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $19.64$ | $306$ | GZG selten: Nutzlast |

**Lagerkräfte, auf das Tragwerk**

| Lager | Grösse | kleinst | aus | grösst | aus |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZG selten: nur ständige Lasten |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | GZG selten: nur ständige Lasten | $63.0\ \mathrm{kN}$ | GZG selten: Nutzlast |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZG selten: nur ständige Lasten |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZG selten: nur ständige Lasten |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | GZG selten: nur ständige Lasten | $63.0\ \mathrm{kN}$ | GZG selten: Nutzlast |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | GZG selten: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZG selten: nur ständige Lasten |

#### Umhüllende GZG häufig

Der kleinste und der grösste Wert aus 2 Kombinationen, je mit der, aus der er kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | aus | grösst | $x\ [\mathrm{m}]$ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: Nutzlast | $-25.3\ \mathrm{kN}$ | $4.00$ | GZG häufig: nur ständige Lasten |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG häufig: nur ständige Lasten | $0.00\ \mathrm{mm}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L2 | $V$ | $-43.3\ \mathrm{kN}$ | $6.00$ | GZG häufig: Nutzlast | $43.3\ \mathrm{kN}$ | $0.00$ | GZG häufig: Nutzlast |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG häufig: nur ständige Lasten | $64.9\ \mathrm{kNm}$ | $3.00$ | GZG häufig: Nutzlast |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG häufig: nur ständige Lasten | $13.87\ \mathrm{mm}$ | $3.00$ | GZG häufig: Nutzlast |
| L3 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: Nutzlast | $-25.3\ \mathrm{kN}$ | $4.00$ | GZG häufig: nur ständige Lasten |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG häufig: nur ständige Lasten |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG häufig: nur ständige Lasten | $0.00\ \mathrm{mm}$ | $0.00$ | GZG häufig: nur ständige Lasten |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $13.87$ | $433$ | GZG häufig: Nutzlast |

**Lagerkräfte, auf das Tragwerk**

| Lager | Grösse | kleinst | aus | grösst | aus |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten | $45.0\ \mathrm{kN}$ | GZG häufig: Nutzlast |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZG häufig: nur ständige Lasten |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | GZG häufig: nur ständige Lasten | $45.0\ \mathrm{kN}$ | GZG häufig: Nutzlast |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | GZG häufig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZG häufig: nur ständige Lasten |

#### Umhüllende GZG quasi-ständig

Der kleinste und der grösste Wert aus 2 Kombinationen, je mit der, aus der er kommt. Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig.

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | aus | grösst | $x\ [\mathrm{m}]$ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: Nutzlast | $-25.3\ \mathrm{kN}$ | $4.00$ | GZG quasi-ständig: nur ständige Lasten |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $0.00\ \mathrm{mm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten |
| L2 | $V$ | $-36.1\ \mathrm{kN}$ | $6.00$ | GZG quasi-ständig: Nutzlast | $36.1\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: Nutzlast |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $54.1\ \mathrm{kNm}$ | $3.00$ | GZG quasi-ständig: Nutzlast |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $11.56\ \mathrm{mm}$ | $3.00$ | GZG quasi-ständig: Nutzlast |
| L3 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: Nutzlast | $-25.3\ \mathrm{kN}$ | $4.00$ | GZG quasi-ständig: nur ständige Lasten |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten | $0.00\ \mathrm{mm}$ | $0.00$ | GZG quasi-ständig: nur ständige Lasten |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ | aus |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.56$ | $519$ | GZG quasi-ständig: Nutzlast |

**Lagerkräfte, auf das Tragwerk**

| Lager | Grösse | kleinst | aus | grösst | aus |
| ---: | ---: | ---: | ---: | ---: | ---: |
| A1 (K1) | $R_x$ | $0.0\ \mathrm{kN}$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZG quasi-ständig: nur ständige Lasten |
| A1 (K1) | $R_z$ | $27.0\ \mathrm{kN}$ | GZG quasi-ständig: nur ständige Lasten | $37.8\ \mathrm{kN}$ | GZG quasi-ständig: Nutzlast |
| A1 (K1) | $M$ | $0.0\ \mathrm{kNm}$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZG quasi-ständig: nur ständige Lasten |
| A2 (K4) | $R_x$ | $0.0\ \mathrm{kN}$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kN}$ | GZG quasi-ständig: nur ständige Lasten |
| A2 (K4) | $R_z$ | $27.0\ \mathrm{kN}$ | GZG quasi-ständig: nur ständige Lasten | $37.8\ \mathrm{kN}$ | GZG quasi-ständig: Nutzlast |
| A2 (K4) | $M$ | $0.0\ \mathrm{kNm}$ | GZG quasi-ständig: nur ständige Lasten | $0.0\ \mathrm{kNm}$ | GZG quasi-ständig: nur ständige Lasten |

Ausgeschrieben sind die Lastfälle, die Kombinationen von Hand und die, die im ganzen System etwas bestimmen: den kleinsten oder den grössten Wert einer Schnittgrösse oder die strengste Durchbiegung. 6 weitere stehen nur in den Tabellen oben.

#### Lastfall «Eigengewicht»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -2.112 \\ 0 \\ -1.267 \\ 0 \\ -2.112 \\ 0 \\ 1.267 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -7.475 \cdot 10^{-6} \\ 0 \\ -2.167 \cdot 10^{-4} \\ 0 \\ -7.475 \cdot 10^{-6} \\ 0 \\ 2.167 \cdot 10^{-4} \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.01$ | $0.000$ |
| K3 | $0.00$ | $-0.01$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-3.0$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $1.3$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ |
| L3 | $-3.0$ | $0.0$ | $0.0$ | $-1.3$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $3.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $3.0$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-3.0\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-1.3\ \mathrm{kN}$ | $6.00$ | $1.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $1.9\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.41\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-3.0\ \mathrm{kN}$ | $0.00$ | $-1.3\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $0.41$ | $14770$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-5.915$ | $5.915$ | $0.000$ | kN |
| $\sum M_0$ | $-17.745$ | $17.745$ | $0.000$ | kNm |

#### Lastfall «Auflast»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -24.00 \\ 0 \\ -24.00 \\ 0 \\ -24.00 \\ 0 \\ 24.00 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -8.492 \cdot 10^{-5} \\ 0 \\ -0.004103 \\ 0 \\ -8.492 \cdot 10^{-5} \\ 0 \\ 0.004103 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.08$ | $0.000$ |
| K3 | $0.00$ | $-0.08$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ |
| L3 | $-24.0$ | $0.0$ | $0.0$ | $-24.0$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $24.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $24.0$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-24.0\ \mathrm{kN}$ | $0.00$ | $-24.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-24.0\ \mathrm{kN}$ | $6.00$ | $24.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $36.0\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $7.69\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-24.0\ \mathrm{kN}$ | $0.00$ | $-24.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $7.69$ | $780$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-48.000$ | $48.000$ | $0.000$ | kN |
| $\sum M_0$ | $-144.000$ | $144.000$ | $0.000$ | kNm |

#### Lastfall «Nutzlast»

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -36.00 \\ 0 \\ -36.00 \\ 0 \\ -36.00 \\ 0 \\ 36.00 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.274 \cdot 10^{-4} \\ 0 \\ -0.006155 \\ 0 \\ -1.274 \cdot 10^{-4} \\ 0 \\ 0.006155 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.13$ | $0.000$ |
| K3 | $0.00$ | $-0.13$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ |
| L3 | $-36.0$ | $0.0$ | $0.0$ | $-36.0$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $36.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $36.0$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-36.0\ \mathrm{kN}$ | $0.00$ | $-36.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-36.0\ \mathrm{kN}$ | $6.00$ | $36.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $54.0\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $11.54\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-36.0\ \mathrm{kN}$ | $0.00$ | $-36.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.54$ | $520$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-72.000$ | $72.000$ | $0.000$ | kN |
| $\sum M_0$ | $-216.000$ | $216.000$ | $0.000$ | kNm |

#### Kombination «GZT: Nutzlast»

1\.35 · Eigengewicht + 1.35 · Auflast + 1.5 · Nutzlast

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -89.25 \\ 0 \\ -88.11 \\ 0 \\ -89.25 \\ 0 \\ 88.11 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -3.158 \cdot 10^{-4} \\ 0 \\ -0.01506 \\ 0 \\ -3.158 \cdot 10^{-4} \\ 0 \\ 0.01506 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.32$ | $0.000$ |
| K3 | $0.00$ | $-0.32$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-90.4$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $88.1$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ |
| L3 | $-90.4$ | $0.0$ | $0.0$ | $-88.1$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $90.4$ | $0.0$ |
| A2 (K4) | $0.0$ | $90.4$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | $-88.1\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-88.1\ \mathrm{kN}$ | $6.00$ | $88.1\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $132.2\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $28.24\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-90.4\ \mathrm{kN}$ | $0.00$ | $-88.1\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $28.24$ | $212$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-180.785$ | $180.785$ | $0.000$ | kN |
| $\sum M_0$ | $-542.356$ | $542.356$ | $0.000$ | kNm |

#### Kombination «GZG selten: Nutzlast»

1 · Eigengewicht + 1 · Auflast + 1 · Nutzlast

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -62.11 \\ 0 \\ -61.27 \\ 0 \\ -62.11 \\ 0 \\ 61.27 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -2.198 \cdot 10^{-4} \\ 0 \\ -0.01047 \\ 0 \\ -2.198 \cdot 10^{-4} \\ 0 \\ 0.01047 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.22$ | $0.000$ |
| K3 | $0.00$ | $-0.22$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-63.0$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $61.3$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ |
| L3 | $-63.0$ | $0.0$ | $0.0$ | $-61.3$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $63.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $63.0$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | $-61.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-61.3\ \mathrm{kN}$ | $6.00$ | $61.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $91.9\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $19.64\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-63.0\ \mathrm{kN}$ | $0.00$ | $-61.3\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $19.64$ | $306$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-125.915$ | $125.915$ | $0.000$ | kN |
| $\sum M_0$ | $-377.745$ | $377.745$ | $0.000$ | kNm |

#### Kombination «GZG häufig: Nutzlast»

1 · Eigengewicht + 1 · Auflast + 0.5 · Nutzlast

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -44.11 \\ 0 \\ -43.27 \\ 0 \\ -44.11 \\ 0 \\ 43.27 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.561 \cdot 10^{-4} \\ 0 \\ -0.007397 \\ 0 \\ -1.561 \cdot 10^{-4} \\ 0 \\ 0.007397 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.16$ | $0.000$ |
| K3 | $0.00$ | $-0.16$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-45.0$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $43.3$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ |
| L3 | $-45.0$ | $0.0$ | $0.0$ | $-43.3$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $45.0$ | $0.0$ |
| A2 (K4) | $0.0$ | $45.0$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | $-43.3\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-43.3\ \mathrm{kN}$ | $6.00$ | $43.3\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $64.9\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $13.87\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-45.0\ \mathrm{kN}$ | $0.00$ | $-43.3\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $13.87$ | $433$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-89.915$ | $89.915$ | $0.000$ | kN |
| $\sum M_0$ | $-269.745$ | $269.745$ | $0.000$ | kNm |

#### Kombination «GZG quasi-ständig: Nutzlast»

1 · Eigengewicht + 1 · Auflast + 0.3 · Nutzlast

**Lastvektor (kN, kNm) und Lösung (m, rad)**

$$
\mathbf{F} = \begin{bmatrix} 0 \\ -36.91 \\ 0 \\ -36.07 \\ 0 \\ -36.91 \\ 0 \\ 36.07 \end{bmatrix} \qquad \mathbf{x} = \mathbf{K}^{-1} \cdot \mathbf{F} = \begin{bmatrix} 0 \\ -1.306 \cdot 10^{-4} \\ 0 \\ -0.006166 \\ 0 \\ -1.306 \cdot 10^{-4} \\ 0 \\ 0.006166 \end{bmatrix}
$$

**Verschiebungen der Knoten**

| Knoten | $u_x\ [\mathrm{mm}]$ | $u_z\ [\mathrm{mm}]$ | $\varphi\ [\mathrm{mrad}]$ |
| ---: | ---: | ---: | ---: |
| K1 | $0.00$ | $0.00$ | $0.000$ |
| K2 | $0.00$ | $-0.13$ | $0.000$ |
| K3 | $0.00$ | $-0.13$ | $0.000$ |
| K4 | $0.00$ | $0.00$ | $0.000$ |

**Schnittgrössen an den Stabenden**

| Stab | $N_{a}\ [\mathrm{kN}]$ | $V_{a}\ [\mathrm{kN}]$ | $M_{a}\ [\mathrm{kNm}]$ | $N_{b}\ [\mathrm{kN}]$ | $V_{b}\ [\mathrm{kN}]$ | $M_{b}\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $-37.8$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ | $0.0$ |
| L2 | $0.0$ | $36.1$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ |
| L3 | $-37.8$ | $0.0$ | $0.0$ | $-36.1$ | $0.0$ | $0.0$ |

**Lagerkräfte, auf das Tragwerk**

| Lager | $R_x\ [\mathrm{kN}]$ | $R_z\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| ---: | ---: | ---: | ---: |
| A1 (K1) | $0.0$ | $37.8$ | $0.0$ |
| A2 (K4) | $0.0$ | $37.8$ | $0.0$ |

**Extremwerte**

| Stab | Grösse | kleinst | $x\ [\mathrm{m}]$ | grösst | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | $-36.1\ \mathrm{kN}$ | $4.00$ |
| L1 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L1 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L1 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |
| L2 | $N$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L2 | $V$ | $-36.1\ \mathrm{kN}$ | $6.00$ | $36.1\ \mathrm{kN}$ | $0.00$ |
| L2 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $54.1\ \mathrm{kNm}$ | $3.00$ |
| L2 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $11.56\ \mathrm{mm}$ | $3.00$ |
| L3 | $N$ | $-37.8\ \mathrm{kN}$ | $0.00$ | $-36.1\ \mathrm{kN}$ | $4.00$ |
| L3 | $V$ | $0.0\ \mathrm{kN}$ | $0.00$ | $0.0\ \mathrm{kN}$ | $0.00$ |
| L3 | $M$ | $0.0\ \mathrm{kNm}$ | $0.00$ | $0.0\ \mathrm{kNm}$ | $0.00$ |
| L3 | $w$ | $0.00\ \mathrm{mm}$ | $0.00$ | $0.00\ \mathrm{mm}$ | $0.00$ |

**Durchbiegung gegenüber den Auflagern**

| Feld | $L\ [\mathrm{m}]$ | Stab | $x\ [\mathrm{m}]$ | $w\ [\mathrm{mm}]$ | $L/\vert w\vert $ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| L2 | $6.00$ | L2 | $3.00$ | $11.56$ | $519$ |

**Gleichgewichtsprobe (Moment um den Ursprung)**

|  | Lasten | Lager | Summe |  |
| ---: | ---: | ---: | ---: | ---: |
| $\sum F_x$ | $0.000$ | $0.000$ | $0.000$ | kN |
| $\sum F_z$ | $-75.515$ | $75.515$ | $0.000$ | kN |
| $\sum M_0$ | $-226.545$ | $226.545$ | $0.000$ | kNm |

### Fahnenblech: Träger an Stütze

**Schrauben übereinander**

$$
n_1 = 3
$$

**Abstand der Schrauben übereinander** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Randabstand im Blech oben und unten** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Randabstand im Blech zu seinem Ende** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Randabstand im Steg zum Ende des Trägers** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_T = 40\,\mathrm{mm}
$$

**Dicke des Fahnenblechs**

$$
t = 10\,\mathrm{mm}
$$

**Spalt zwischen dem Träger und dem tragenden Bauteil**

$$
g = 10\,\mathrm{mm}
$$

**Dicke der Kehlnaht, auf jeder Seite des Blechs**

$$
a = 7\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

IPE 300 an HEA 200, Flansch der Stütze: ein Fahnenblech mit 3 Schrauben M20 8.8, einschnittig.

**Höhe des Blechs**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Hebelarm von der Naht zu den Schrauben** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T = 10\,\mathrm{mm} + 40\,\mathrm{mm} = 50\,\mathrm{mm}
$$

> **Annahme:** Das Gelenk kann an der Naht oder in den Schrauben liegen: beide tragen V · z, je für sich.

#### Nicht geprüft

Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.

Der Versatz zwischen der Mitte des Stegs und der Mitte des Blechs.

Das Knicken des Blechs unter Druck.

Kippen des Trägers: das Blech hält ihn nur, wo es sitzt.

Ermüdung, Erdbeben und Brand.

### Abscheren der Schrauben

#### Abscheren der Schrauben – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 41.7\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{100\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 33.3\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(41.7\,\mathrm{kN}\right)^{2} + \left(33.3\,\mathrm{kN}\right)^{2}} = 53.4\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 53.4\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{53.4\,\mathrm{kN}} = 1.76 \quad \Rightarrow \quad \text{erfüllt}
$$

### Lochleibung

#### Lochleibung – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 41.7\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{100\,\mathrm{kN}}{3} + \frac{5\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 33.3\,\mathrm{kN}
$$

**Steg des Trägers: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: beide Richtungen zusammen**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{41.7\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{33.3\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.556
$$

**Fahnenblech: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: beide Richtungen zusammen**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{41.7\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{33.3\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.423
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.556} = 1.80 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

#### Riss durch die Löcher – GZT

**Steg des Trägers: Schub durch die Lochreihe**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Steg des Trägers: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Steg des Trägers: ein Block reisst aus, unter V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 206\,\mathrm{mm}^{2}
$$

**Steg des Trägers: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Steg des Trägers: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 206\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 307.6\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: Schub durch die Lochreihe**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Fahnenblech: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Fahnenblech: ein Block reisst aus, unter V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 290\,\mathrm{mm}^{2}
$$

**Fahnenblech: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Fahnenblech: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 290\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 368.8\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: Widerstandsmoment ohne die Löcher**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Fahnenblech: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{284.1\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.84 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

#### Spannung im Blech – GZT

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 75\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{100\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(75\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(50\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 114.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 114.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{114.6\,\mathrm{N}/\mathrm{mm}^{2}} = 2.95 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnaht

#### Kehlnaht – GZT

**Je Naht am äussersten Punkt, aus N und M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 5\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Je Naht aus V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{100\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 250\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(375\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(250\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 451\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1714\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 7\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 2249\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{Ed} = 451\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1714\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1714\,\mathrm{N}/\mathrm{mm}}{451\,\mathrm{N}/\mathrm{mm}} = 3.80 \quad \Rightarrow \quad \text{erfüllt}
$$

### Schlitzblech: Zugstab am Schlitzblech

**Reihen übereinander**

$$
n_1 = 3
$$

**Hintereinander, längs der Faser**

$$
n_2 = 4
$$

**Zugfestigkeit des Stabdübels** *(SIA 265:2012, 6.1.4.4, (87))*

$$
f_{u,k} = 360\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Abstand untereinander, längs der Faser** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_1 = 85\,\mathrm{mm}
$$

**Abstand der Reihen quer zur Faser** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_2 = 50\,\mathrm{mm}
$$

**Von der vordersten Spalte bis zum Hirnholz** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_3 = 85\,\mathrm{mm}
$$

**Breite des Holzes**

$$
b = 160\,\mathrm{mm}
$$

**Höhe des Holzes**

$$
h = 240\,\mathrm{mm}
$$

**Vom Gelenk bis zum Hirnholz**

$$
u = 20\,\mathrm{mm}
$$

**Dicke eines Schlitzblechs**

$$
t = 8\,\mathrm{mm}
$$

**Breite eines Schlitzes**

$$
s = 10\,\mathrm{mm}
$$

**Randabstand im Blech zu seinem Ende**

$$
e_x = 40\,\mathrm{mm}
$$

**Randabstand im Blech oben und unten**

$$
e_z = 40\,\mathrm{mm}
$$

**Durchmesser der Stifte**

$$
d = 12\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

#### Form

GL24h, 160 × 240 mm: 1 Schlitzblech mit 12 Stabdübeln ⌀12.

**Dicke des Seitenholzes**

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m} = \frac{160\,\mathrm{mm} - 1 \cdot 10\,\mathrm{mm}}{2 \cdot 1} = 75\,\mathrm{mm}
$$

**Hebelarm vom Gelenk zu den Stiften** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 20\,\mathrm{mm} + 85\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 85\,\mathrm{mm}}{2} = 232.5\,\mathrm{mm}
$$

> **Annahme:** Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, und das Loch im Blech ist 1 mm grösser als der Stabdübel (SIA 265:2012, 8.5.4).

**Verschiebungsmodul je Stift und Fuge, längs der Faser** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
\begin{aligned}
  K_{ser,1} &= 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 6 \cdot \sqrt{380} \cdot \left(12\right)^{1.7} \\
  &= 7992\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 12 \cdot 2 \cdot 7992\,\mathrm{N}/\mathrm{mm} = 191.8\,\mathrm{MN}/\mathrm{m}
$$

#### Nicht geprüft

Wie die Bleche auf der anderen Seite befestigt sind.

Das Knicken der Bleche unter Druck.

Das Holz neben dem Anschluss, auch sein Knicken und Kippen.

In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der Stäbe (SIA 265:2012, 5.3.6.2.2).

Ermüdung, Erdbeben und Brand.

### Stabdübel im Holz

#### Stabdübel im Holz – GZT

**Anteil längs des Stabs, aus N und M** *(nach Vorgabe)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{110\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 9.2\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(nach Vorgabe)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 127.5\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft des am stärksten ausgenützten Stifts**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(9.2\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 9.17\,\mathrm{kN}
$$

**Lochleibungsfestigkeit längs der Faser, vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 360 \cdot \left(12\right)^{2.6} \\
  &= 69071\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Ab dieser Dicke trägt das Seitenholz voll** *(SIA 265:2012, Tabelle 42, (129))*

$$
\begin{aligned}
  t_{1,2} &= 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 2.52 \cdot \sqrt{\frac{360}{27.42}} \cdot \left(12\right)^{0.8} \\
  &= 66.7\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Das Seitenholz ist dick genug** *(SIA 265:2012, Tabelle 42, (129))*

$$
k_{\beta,1} = 2
$$

**Zwei Scherfugen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1} = 2 \cdot 2 = 4
$$

**Mehrere hintereinander tragen je weniger** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{85\,\mathrm{mm}}{10 \cdot 12\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.799
\end{aligned}
$$

**Widerstand eines Stifts, alle Fugen zusammen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.799 \cdot 4 \cdot \sqrt{69071\,\mathrm{Nmm} \cdot 27.42\,\mathrm{N}/\mathrm{mm}^{2} \cdot 12\,\mathrm{mm}} \\
  &= 11.12\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand eines Stifts**

$$
F_{Ed} = 9.17\,\mathrm{kN} \quad \le \quad R_d = 11.12\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{11.12\,\mathrm{kN}}{9.17\,\mathrm{kN}} = 1.21 \quad \Rightarrow \quad \text{erfüllt}
$$

### Holz im Anschluss

#### Holz im Anschluss – GZT

**Restquerschnitt, ohne Schlitze und Löcher** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right) = 150\,\mathrm{mm} \cdot \left(240\,\mathrm{mm} - 3 \cdot 12\,\mathrm{mm}\right) = 30600\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 30600\,\mathrm{mm}^{2} = 367.2\,\mathrm{kN}
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot \left(3 - 1\right) \cdot \left(50\,\mathrm{mm} - 12\,\mathrm{mm}\right) \\
  &= 136.8\,\mathrm{kN}
\end{aligned}
$$

**Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm} \cdot 340\,\mathrm{mm} \\
  &= 146.9\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{146.9\,\mathrm{kN}}{110\,\mathrm{kN}} = 1.34 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querzug im Holz

#### Querzug im Holz – GZT

Keine Einwirkung → kein Nachweis.

### Lochleibung

#### Lochleibung – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{110\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 9.2\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{12} + \frac{0\,\mathrm{kNm} \cdot 127.5\,\mathrm{mm}}{128375\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Schlitzblech: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 12\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 94\,\mathrm{kN}
$$

**Schlitzblech: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,p,z} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 12\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 94\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{94\,\mathrm{kN}}{9.2\,\mathrm{kN}} = 10.25 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

#### Riss durch die Löcher – GZT

**Schlitzblech: ein Block reisst aus, unter Zug**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(100\,\mathrm{mm} - 2 \cdot 13\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 592\,\mathrm{mm}^{2}
$$

**Schlitzblech: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,p,N} = l_{v,p,N} \cdot t_p = 590\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 4720\,\mathrm{mm}^{2}
$$

**Schlitzblech: ein Block reisst aus, unter Zug** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 592\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4720\,\mathrm{mm}^{2}}{1.25} \\
  &= 991.3\,\mathrm{kN}
\end{aligned}
$$

**Schlitzblech: Fläche ohne die Löcher**

$$
A_{net} = 1128\,\mathrm{mm}^{2}
$$

**Schlitzblech: Zug in der Lochreihe** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1128\,\mathrm{mm}^{2}}{1.25} = 414.2\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{414.2\,\mathrm{kN}}{110\,\mathrm{kN}} = 3.77 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

#### Spannung im Blech – GZT

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{110\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 180\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{8\,\mathrm{mm} \cdot \left(180\,\mathrm{mm}\right)^{2}} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{0\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 180\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(76.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 76.4\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{76.4\,\mathrm{N}/\mathrm{mm}^{2}} = 4.43 \quad \Rightarrow \quad \text{erfüllt}
$$

### Stützenfuss: Stützenfuss

**Länge der Fussplatte, in der Richtung des Stegs**

$$
h_p = 300\,\mathrm{mm}
$$

**Breite der Fussplatte, in der Richtung der Flansche**

$$
b_p = 300\,\mathrm{mm}
$$

**Dicke der Fussplatte**

$$
t = 25\,\mathrm{mm}
$$

**Dicke der Kehlnaht rings um die Stütze**

$$
a = 6\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Dicke der Mörtelfuge** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 30\,\mathrm{mm}
$$

**Druckfestigkeit des Mörtels, charakteristisch** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Länge des Betons unter der Stütze, in der Richtung des Stegs**

$$
L = 1200\,\mathrm{mm}
$$

**Breite des Betons unter der Stütze, in der Richtung der Flansche**

$$
B = 1200\,\mathrm{mm}
$$

**Höhe des Betons unter der Stütze**

$$
H = 500\,\mathrm{mm}
$$

**Reibbeiwert zwischen Fussplatte und Mörtel** *(nach Vorgabe)*

$$
\mu = 0.2
$$

#### Form

HEB 200 auf einer Fussplatte 300 × 300 × 25 mm, auf 30 mm Mörtel. N und V gelten an der Unterkante der Platte.

**Seite der Verteilfläche** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[1200\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 0.5\,\mathrm{m}
$$

**Fläche der Fussplatte**

$$
A_{c0} = 0.09\,\mathrm{m}^{2}
$$

**Verteilfläche, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
A_{c1} = 0.25\,\mathrm{m}^{2}
$$

**Beiwert der örtlichen Pressung** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.25\,\mathrm{m}^{2}}{0.09\,\mathrm{m}^{2}}}\right]\right] = 1.667
$$

> **Annahme:** Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es verlangt.

**Druckfestigkeit des Mörtels, gerechnet wie Beton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was unter der Platte drücken darf: Beton oder Mörtel** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[1.667 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**So weit neben Flansch und Steg drückt die Platte, elastisch** *(nach Vorgabe)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 25\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 61.6\,\mathrm{mm}
$$

**Streifen unter einem Flansch, Länge** *(nach Vorgabe)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

**Streifen unter einem Flansch, Tiefe** *(nach Vorgabe)*

$$
\begin{aligned}
  d_f &= t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 15\,\mathrm{mm} + \min\left[61.6\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] + \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 126.6\,\mathrm{mm}
\end{aligned}
$$

**Streifen unter dem Steg, Breite** *(nach Vorgabe)*

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 9\,\mathrm{mm} + 2 \cdot 61.6\,\mathrm{mm}\right] = 132.2\,\mathrm{mm}
$$

**Streifen unter dem Steg, Länge zwischen den Flanschstreifen** *(nach Vorgabe)*

$$
\begin{aligned}
  l_s &= h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot \min\left[61.6\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 46.8\,\mathrm{mm}
\end{aligned}
$$

**Wirksame Fläche** *(nach Vorgabe)*

$$
\begin{aligned}
  A_{eff} &= 2 \cdot b_f \cdot d_f + b_s \cdot l_s \\
  &= 2 \cdot 300\,\mathrm{mm} \cdot 126.6\,\mathrm{mm} + 132.2\,\mathrm{mm} \cdot 46.8\,\mathrm{mm} \\
  &= 82144\,\mathrm{mm}^{2}
\end{aligned}
$$

**Naht rings um die Stütze**

$$
\begin{aligned}
  U_w &= 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r \\
  &= 4 \cdot 200\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} - 2 \cdot 9\,\mathrm{mm} - \left(8 - 2 \cdot \pi\right) \cdot 18\,\mathrm{mm} \\
  &= 1151\,\mathrm{mm}
\end{aligned}
$$

**Naht in der Richtung von V: beidseits des Stegs**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right) = 2 \cdot \left(200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot 18\,\mathrm{mm}\right) = 268\,\mathrm{mm}
$$

#### Nicht geprüft

Die Anker: sie halten den Fuss beim Montieren und zählen hier nicht.

Die Stütze selbst, auch ihr Knicken.

Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug unter der Platte.

Ermüdung, Erdbeben und Brand.

### Druck unter der Fussplatte

#### Druck unter der Fussplatte – GZT

**Was die wirksame Fläche trägt** *(nach Vorgabe)*

$$
N_{Rd} = A_{eff} \cdot f_{Rd} = 82144\,\mathrm{mm}^{2} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 1525.1\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
N_{Ed} = 1100\,\mathrm{kN} \quad \le \quad N_{Rd} = 1525.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{N,\text{GZT}} = \frac{N_{Rd}}{N_{Ed}} = \frac{1525.1\,\mathrm{kN}}{1100\,\mathrm{kN}} = 1.39 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querkraft am Fuss

#### Querkraft am Fuss – GZT

**Reibung unter der Fussplatte, mit dem Druck dieser Kombination** *(nach Vorgabe)*

$$
V_{Rd} = \mu \cdot N_{Ed} = 0.2 \cdot 1100\,\mathrm{kN} = 220\,\mathrm{kN}
$$

**Querkraft gegen Reibung**

$$
V_{Ed} = 40\,\mathrm{kN} \quad \le \quad V_{Rd} = 220\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{220\,\mathrm{kN}}{40\,\mathrm{kN}} = 5.50 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnähte am Fuss

#### Kehlnähte am Fuss – GZT

**Normalkraft je Länge, auf die Naht ringsum** *(nach Vorgabe)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w} = \frac{1100\,\mathrm{kN}}{1151\,\mathrm{mm}} = 956\,\mathrm{N}/\mathrm{mm}
$$

**Querkraft je Länge, auf die Nähte in ihrer Richtung** *(nach Vorgabe)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V} = \frac{40\,\mathrm{kN}}{268\,\mathrm{mm}} = 149\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{N,Ed}\right)^{2} + \left(q_{V,Ed}\right)^{2}} = \sqrt{\left(956\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(149\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 967\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{Ed} = 967\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{967\,\mathrm{N}/\mathrm{mm}} = 1.52 \quad \Rightarrow \quad \text{erfüllt}
$$

### Fahnenblech: Träger im Stahlrahmen

### Kräfte vom Stabende

Aus dem Balkensystem «Stahlrahmen»: L2 am Anfang und L2 am Ende. Je Kombination der Tragsicherheit die Schnittgrössen gleich neben dem Knoten; jede ist eine Kombination dieser Verbindung.

> **Annahme:** Das Gelenk der Verbindung liegt im Knoten des Systems. Es zählen nur die Kräfte dieses Stabs: was sonst noch am Knoten zieht oder drückt, eine Last, ein Lager oder ein anderer Stab, geht nicht durch diese Verbindung.

> **Annahme:** V und M sind vom Knoten in den Stab hinein geschaut, unten ist die Seite der gestrichelten Faser: am Ende des Stabs kehrt sich V um.

**Die äussersten Kräfte**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| GZT: Nutzlast, L2 am Anfang | $88.11$ | $0.00$ |

Das sind die äussersten Werte. Gerechnet sind alle 8.

**Schrauben übereinander**

$$
n_1 = 3
$$

**Abstand der Schrauben übereinander** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Randabstand im Blech oben und unten** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Randabstand im Blech zu seinem Ende** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Randabstand im Steg zum Ende des Trägers** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_T = 40\,\mathrm{mm}
$$

**Dicke des Fahnenblechs**

$$
t = 10\,\mathrm{mm}
$$

**Spalt zwischen dem Träger und dem tragenden Bauteil**

$$
g = 10\,\mathrm{mm}
$$

**Dicke der Kehlnaht, auf jeder Seite des Blechs**

$$
a = 6\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

IPE 300 an HEA 200, Flansch der Stütze: ein Fahnenblech mit 3 Schrauben M20 8.8, einschnittig.

**Höhe des Blechs**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Hebelarm von der Naht zu den Schrauben** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T = 10\,\mathrm{mm} + 40\,\mathrm{mm} = 50\,\mathrm{mm}
$$

> **Annahme:** Das Gelenk kann an der Naht oder in den Schrauben liegen: beide tragen V · z, je für sich.

#### Nicht geprüft

Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.

Der Versatz zwischen der Mitte des Stegs und der Mitte des Blechs.

Das Knicken des Blechs unter Druck.

Kippen des Trägers: das Blech hält ihn nur, wo es sitzt.

Ermüdung, Erdbeben und Brand.

> **Hinweis:** Die Naht ist schwächer als das Blech: erst ab a = 6.9 mm fliesst das Blech vor ihr. Verdreht sich der Träger stark, reisst sie zuerst.

### Abscheren der Schrauben

#### Abscheren der Schrauben – GZT: Nutzlast, L2 am Anfang

Massgebend von 8 Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur diese.

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 36.7\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{88.1\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 29.4\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(36.7\,\mathrm{kN}\right)^{2} + \left(29.4\,\mathrm{kN}\right)^{2}} = 47\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 47\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{47\,\mathrm{kN}} = 2.00 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT: Nutzlast, L2 am Anfang (kleinster Erfüllungsgrad).

### Lochleibung

#### Lochleibung – GZT: Nutzlast, L2 am Anfang

Massgebend von 8 Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur diese.

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 36.7\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{88.1\,\mathrm{kN}}{3} + \frac{4.41\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 29.4\,\mathrm{kN}
$$

**Steg des Trägers: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: beide Richtungen zusammen**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{36.7\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{29.4\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.49
$$

**Fahnenblech: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: beide Richtungen zusammen**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{36.7\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{29.4\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.373
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{1}{\eta_w} = \frac{1}{0.49} = 2.04 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT: Nutzlast, L2 am Anfang (kleinster Erfüllungsgrad).

### Riss durch die Löcher

#### Riss durch die Löcher – GZT: Nutzlast, L2 am Anfang

Massgebend von 8 Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur diese.

**Steg des Trägers: Schub durch die Lochreihe**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Steg des Trägers: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Steg des Trägers: ein Block reisst aus, unter V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 206\,\mathrm{mm}^{2}
$$

**Steg des Trägers: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Steg des Trägers: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 206\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 307.6\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: Schub durch die Lochreihe**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Fahnenblech: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Fahnenblech: ein Block reisst aus, unter V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(40\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 290\,\mathrm{mm}^{2}
$$

**Fahnenblech: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Fahnenblech: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 290\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 368.8\,\mathrm{kN}
\end{aligned}
$$

**Fahnenblech: Widerstandsmoment ohne die Löcher**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Fahnenblech: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{284.1\,\mathrm{kN}}{88.1\,\mathrm{kN}} = 3.22 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT: Nutzlast, L2 am Anfang (kleinster Erfüllungsgrad).

### Spannung im Blech

#### Spannung im Blech – GZT: Nutzlast, L2 am Anfang

Massgebend von 8 Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur diese.

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.41\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 66.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{88.1\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 44.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(66.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(44.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 100.9\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 100.9\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{100.9\,\mathrm{N}/\mathrm{mm}^{2}} = 3.35 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT: Nutzlast, L2 am Anfang (kleinster Erfüllungsgrad).

### Kehlnaht

#### Kehlnaht – GZT: Nutzlast, L2 am Anfang

Massgebend von 8 Kombinationen aus dem Balkensystem: gerechnet sind alle, hergeleitet ist nur diese.

**Je Naht am äussersten Punkt, aus N und M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.41\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 330\,\mathrm{N}/\mathrm{mm}
$$

**Je Naht aus V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{88.1\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 220\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(330\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(220\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 397\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{Ed} = 397\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT: Nutzlast, L2 am Anfang}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{397\,\mathrm{N}/\mathrm{mm}} = 3.70 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT: Nutzlast, L2 am Anfang (kleinster Erfüllungsgrad).

### Stab an Knotenblech: Verband am Knotenblech

**Schrauben hintereinander**

$$
n = 3
$$

**Abstand der Schrauben längs des Stabs** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Randabstand zum Ende des Stabs** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Randabstand im Blech zu seinem Ende** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_K = 40\,\mathrm{mm}
$$

**Vom Rücken des Winkels zu den Schrauben**

$$
w = 45\,\mathrm{mm}
$$

**Dicke des Knotenblechs**

$$
t = 10\,\mathrm{mm}
$$

**Breite des Blechs an seinem Ende, quer zum Stab**

$$
b_K = 120\,\mathrm{mm}
$$

**Winkel zwischen Stab und Naht**

$$
\alpha = 45{}^{\circ}
$$

**Von der Naht zum Ende des Stabs, auf der Systemlinie**

$$
g = 60\,\mathrm{mm}
$$

**Länge der Naht**

$$
l_K = 260\,\mathrm{mm}
$$

**Von der Systemlinie zur Mitte der Naht, längs der Naht**

$$
e_N = 0\,\mathrm{mm}
$$

**Dicke der Kehlnaht, auf jeder Seite des Blechs**

$$
a = 4\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

L 80 x 80 x 8 an einem Knotenblech von 10 mm, mit 3 Schrauben M20 8.8 hintereinander, einschnittig.

**Vom Rücken des Winkels zu seiner Schwerachse**

$$
e_s = 22.6\,\mathrm{mm}
$$

**Abstand der Schrauben von der Schwerachse**

$$
e_r = \left|w - e_s\right| = \left|45\,\mathrm{mm} - 22.6\,\mathrm{mm}\right| = 22.4\,\mathrm{mm}
$$

**Breite, die im Knotenblech an der hintersten Schraube trägt** *(nach Vorgabe)*

$$
\begin{aligned}
  b_{eff} &= 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right) \\
  &= 2 \cdot \min\left(\left(3 - 1\right) \cdot 60\,\mathrm{mm} \cdot \tan 30^{\circ};\ 69\,\mathrm{mm}\right) \\
  &= 138\,\mathrm{mm}
\end{aligned}
$$

> **Annahme:** Die Kraft des Stabs liegt auf seiner Schwerachse. Die Schrauben sitzen daneben und tragen dazu das Moment N · e\_r.

> **Annahme:** Im Knotenblech breitet sich die Kraft ab der vordersten Schraube unter 30° aus, höchstens bis zum näheren Rand; c ist der Abstand bis dorthin.

> **Annahme:** An der Naht teilt sich N nach dem Winkel α: N · sin α quer zu ihr, N · cos α längs. Liegt ihre Mitte neben der Systemlinie, kommt das Moment N · sin α · e\_N dazu.

#### Nicht geprüft

Der Gurt oder die Stütze an der Naht.

Das Knicken des Stabs.

Das Knicken des Blechs unter Druck.

Ob neben der Ausrundung des Winkels Platz für den Schlüssel ist.

Ermüdung, Erdbeben und Brand.

### Abscheren der Schrauben

#### Abscheren der Schrauben – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{130\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 43.3\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 24.3\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(43.3\,\mathrm{kN}\right)^{2} + \left(24.3\,\mathrm{kN}\right)^{2}} = 49.7\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 49.7\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{49.7\,\mathrm{kN}} = 1.89 \quad \Rightarrow \quad \text{erfüllt}
$$

### Lochleibung

#### Lochleibung – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{130\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 43.3\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{2.92\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 24.3\,\mathrm{kN}
$$

**Winkel: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,x} &= 0.85 \cdot \frac{e_{1,s,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Winkel: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{e_{1,s,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{35\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 88.3\,\mathrm{kN}
\end{aligned}
$$

**Winkel: beide Richtungen zusammen**

$$
\eta_s = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,s,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,s,z}}\right)^{2}} = \sqrt{\left(\frac{43.3\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{24.3\,\mathrm{kN}}{88.3\,\mathrm{kN}}\right)^{2}} = 0.51
$$

**Knotenblech: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Knotenblech: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,p,z} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Knotenblech: beide Richtungen zusammen**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{43.3\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2} + \left(\frac{24.3\,\mathrm{kN}}{195.8\,\mathrm{kN}}\right)^{2}} = 0.365
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_s} = \frac{1}{0.51} = 1.96 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

#### Riss durch die Löcher – GZT

**Winkel: der volle Querschnitt fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}} = \frac{1227\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 414.8\,\mathrm{kN}
$$

**Winkel: Riss durch die vorderste Schraube**

$$
\begin{aligned}
  A_{t,s,net} &= \left(l_{t,s,net} - n_{t,s,net} \cdot d_0\right) \cdot t_s \\
  &= \left(153.3\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} \\
  &= 1051\,\mathrm{mm}^{2}
\end{aligned}
$$

**Winkel: Riss durch die vorderste Schraube** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,s,net} = \frac{0.9 \cdot f_u \cdot A_{t,s,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1051\,\mathrm{mm}^{2}}{1.25} = 385.8\,\mathrm{kN}
$$

**Winkel: ein Block reisst aus dem Schenkel**

$$
A_{t,s,b} = \left(l_{t,s,b} - n_{t,s,b} \cdot d_0\right) \cdot t_s = \left(35\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 192\,\mathrm{mm}^{2}
$$

**Winkel: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,s,b} = l_{v,s,b} \cdot t_s = 160\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1280\,\mathrm{mm}^{2}
$$

**Winkel: ein Block reisst aus dem Schenkel** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,s,b} &= \frac{0.9 \cdot f_u \cdot A_{t,s,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,s,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 192\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1280\,\mathrm{mm}^{2}}{1.25} \\
  &= 280.4\,\mathrm{kN}
\end{aligned}
$$

**Knotenblech: Riss durch die hinterste Schraube**

$$
\begin{aligned}
  A_{t,p,net} &= \left(l_{t,p,net} - n_{t,p,net} \cdot d_0\right) \cdot t_p \\
  &= \left(138\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} \\
  &= 1160\,\mathrm{mm}^{2}
\end{aligned}
$$

**Knotenblech: Riss durch die hinterste Schraube** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,p,net} = \frac{0.9 \cdot f_u \cdot A_{t,p,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1160\,\mathrm{mm}^{2}}{1.25} = 426.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{R_{Rd,s,b}}{N_{Ed}} = \frac{280.4\,\mathrm{kN}}{130\,\mathrm{kN}} = 2.16 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

#### Spannung im Blech – GZT

##### Im Streifen hinter den Schrauben

**Grösste Normalspannung im Blech**

$$
\begin{aligned}
  \sigma_{Ed} &= \frac{N_{Ed}}{t \cdot b_{eff}} + \frac{6 \cdot M_{Ed}}{t \cdot \left(b_{eff}\right)^{2}} \\
  &= \frac{130\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 138\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(138\,\mathrm{mm}\right)^{2}} \\
  &= 94.2\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot b_{eff}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 138\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(94.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 94.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 94.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### An der Naht

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot l_K} + \frac{6 \cdot M_{Ed}}{t \cdot \left(l_K\right)^{2}} = \frac{91.9\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 260\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(260\,\mathrm{mm}\right)^{2}} = 35.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot l_K} = \frac{91.9\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 260\,\mathrm{mm}} = 35.4\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(35.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(35.4\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 70.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 70.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{94.2\,\mathrm{N}/\mathrm{mm}^{2}} = 3.59 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnaht

#### Kehlnaht – GZT

**Je Naht am äussersten Punkt, aus N und M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{91.9\,\mathrm{kN}}{2 \cdot 260\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{2 \cdot \left(260\,\mathrm{mm}\right)^{2}} = 177\,\mathrm{N}/\mathrm{mm}
$$

**Je Naht aus V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{91.9\,\mathrm{kN}}{2 \cdot 260\,\mathrm{mm}} = 177\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(177\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(177\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 250\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{Ed} = 250\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{250\,\mathrm{N}/\mathrm{mm}} = 3.92 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kurze Stirnplatte: Träger mit Stirnplatte

**Schrauben übereinander, je Seite des Stegs**

$$
n_1 = 3
$$

**Abstand der beiden Spalten, quer zum Steg**

$$
w = 110\,\mathrm{mm}
$$

**Abstand der Schrauben übereinander** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Randabstand in der Platte oben und unten** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Randabstand in der Platte zur Seite** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_2 = 40\,\mathrm{mm}
$$

**Dicke der Stirnplatte**

$$
t = 10\,\mathrm{mm}
$$

**Dicke der Kehlnaht, auf jeder Seite des Stegs**

$$
a = 4\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

IPE 300 an HEA 200, Flansch der Stütze: eine kurze Stirnplatte mit 2 × 3 Schrauben M20 8.8, einschnittig.

**Höhe der Platte**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Breite der Platte**

$$
b_p = w + 2 \cdot e_2 = 110\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 190\,\mathrm{mm}
$$

**Vom Steg zu den Schrauben einer Seite**

$$
b_a = \frac{w - t_w}{2} = \frac{110\,\mathrm{mm} - 7.1\,\mathrm{mm}}{2} = 51.5\,\mathrm{mm}
$$

> **Annahme:** Die Platte ist nur am Steg geschweisst und biegt sich, wenn sich der Träger verdreht: das Gelenk liegt an ihr. V verteilt sich gleichmässig auf alle Schrauben.

> **Annahme:** Jede Hälfte der Platte trägt V/2 vom Steg zu ihren Schrauben, mit dem Moment V/2 · b\_a in ihrer Ebene.

#### Nicht geprüft

Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.

Kippen des Trägers: die Platte hält ihn nur, wo sie sitzt.

Ermüdung, Erdbeben und Brand.

> **Hinweis:** Die Naht ist schwächer als der Steg: erst ab a = 4.9 mm fliesst der Steg vor ihr. Verdreht sich der Träger stark, reisst sie zuerst.

### Abscheren der Schrauben

#### Abscheren der Schrauben – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{kN}\right)^{2} + \left(25\,\mathrm{kN}\right)^{2}} = 25\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 25\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{25\,\mathrm{kN}} = 3.76 \quad \Rightarrow \quad \text{erfüllt}
$$

### Lochleibung

#### Lochleibung – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Stirnplatte: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Stirnplatte: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Flansch der Stütze: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,s,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Flansch der Stütze: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{p_{1,s,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 154.5\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,z}}{F_{z,Ed}} = \frac{126.1\,\mathrm{kN}}{25\,\mathrm{kN}} = 5.04 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

#### Riss durch die Löcher – GZT

**Stirnplatte: Schub durch beide Lochreihen**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(400\,\mathrm{mm} - 6 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 2680\,\mathrm{mm}^{2}
$$

**Stirnplatte: Schub durch beide Lochreihen** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2680\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 568.2\,\mathrm{kN}
$$

**Stirnplatte: beidseits reisst ein Block aus, unter V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(80\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 580\,\mathrm{mm}^{2}
$$

**Stirnplatte: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 320\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 3200\,\mathrm{mm}^{2}
$$

**Stirnplatte: beidseits reisst ein Block aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 580\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3200\,\mathrm{mm}^{2}}{1.25} \\
  &= 737.7\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,p,v}}{V_{Ed}} = \frac{568.2\,\mathrm{kN}}{150\,\mathrm{kN}} = 3.79 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

#### Spannung im Blech – GZT

##### In der Platte neben dem Steg

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 3.86\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 57.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(57.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 87\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 87\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Im Steg des Trägers neben der Naht

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{0\,\mathrm{kN}}{7.1\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{7.1\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{150\,\mathrm{kN}}{7.1\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 105.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(105.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 183\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 183\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{183\,\mathrm{N}/\mathrm{mm}^{2}} = 1.85 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnaht

#### Kehlnaht – GZT

**Je Naht am äussersten Punkt, aus N und M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{2 \cdot \left(200\,\mathrm{mm}\right)^{2}} = 0\,\mathrm{N}/\mathrm{mm}
$$

**Je Naht aus V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{150\,\mathrm{kN}}{2 \cdot 200\,\mathrm{mm}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(0\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(375\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 375\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{Ed} = 375\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{375\,\mathrm{N}/\mathrm{mm}} = 2.61 \quad \Rightarrow \quad \text{erfüllt}
$$

### Winkelanschluss: Träger an zwei Winkeln

**Schrauben übereinander, in jedem Schenkel**

$$
n_1 = 3
$$

**Abstand der Schrauben übereinander** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Randabstand im Winkel oben und unten** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Vom Rücken des Winkels zu den Schrauben im Trägersteg**

$$
w_1 = 55\,\mathrm{mm}
$$

**Vom Rücken des Winkels zu den Schrauben am tragenden Bauteil**

$$
w_2 = 55\,\mathrm{mm}
$$

**Spalt zwischen dem Träger und dem tragenden Bauteil**

$$
g = 10\,\mathrm{mm}
$$

#### Form

IPE 300 an HEA 200, Flansch der Stütze: zwei Winkel L 100 x 100 x 10, je Schenkel 3 Schrauben M20 8.8, am Trägersteg zweischnittig.

**Länge der Winkel**

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1 = \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Randabstand im Trägersteg, bis zu seinem Ende**

$$
e_T = w_1 - g = 55\,\mathrm{mm} - 10\,\mathrm{mm} = 45\,\mathrm{mm}
$$

**Randabstand im Schenkel am Trägersteg**

$$
e_S = b_1 - w_1 = 100\,\mathrm{mm} - 55\,\mathrm{mm} = 45\,\mathrm{mm}
$$

**Randabstand im Schenkel am tragenden Bauteil**

$$
e_A = b_2 - w_2 = 100\,\mathrm{mm} - 55\,\mathrm{mm} = 45\,\mathrm{mm}
$$

> **Annahme:** Die Schenkel am tragenden Bauteil biegen sich, wenn sich der Träger verdreht: das Gelenk liegt an ihnen. Die Schrauben am Trägersteg tragen dazu das Moment V · w\_1.

> **Annahme:** Jeder Winkel trägt V/2. Seine Schrauben am tragenden Bauteil bekommen dazu das Moment V/2 · w\_2 in der Ebene des Schenkels und tragen es allein.

#### Nicht geprüft

Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.

Ob die Schrauben der beiden Schenkel und der Schlüssel aneinander vorbeikommen.

Das Knicken der Schenkel unter Druck.

Kippen des Trägers: die Winkel halten ihn nur, wo sie sitzen.

Ermüdung, Erdbeben und Brand.

### Abscheren der Schrauben

#### Abscheren der Schrauben – GZT

##### In den Schrauben am Trägersteg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 68.8\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 50\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(68.8\,\mathrm{kN}\right)^{2} + \left(50\,\mathrm{kN}\right)^{2}} = 85\,\mathrm{kN}
$$

**Kraft je Scherfuge**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{85\,\mathrm{kN}}{2} = 42.5\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed,1} = 42.5\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### In den Schrauben eines Winkels am tragenden Bauteil

**Waagrechter Anteil, aus M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 34.4\,\mathrm{kN}
$$

**Lotrechter Anteil, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{75\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(34.4\,\mathrm{kN}\right)^{2} + \left(25\,\mathrm{kN}\right)^{2}} = 42.5\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 42.5\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed,1}} = \frac{94.1\,\mathrm{kN}}{42.5\,\mathrm{kN}} = 2.21 \quad \Rightarrow \quad \text{erfüllt}
$$

### Lochleibung

#### Lochleibung – GZT

##### In den Schrauben am Trägersteg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 68.8\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{150\,\mathrm{kN}}{3} + \frac{8.25\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 50\,\mathrm{kN}
$$

**Steg des Trägers: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 100.7\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 109.7\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: beide Richtungen zusammen**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{68.8\,\mathrm{kN}}{100.7\,\mathrm{kN}}\right)^{2} + \left(\frac{50\,\mathrm{kN}}{109.7\,\mathrm{kN}}\right)^{2}} = 0.821
$$

**Winkel am Trägersteg: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 141.9\,\mathrm{kN}
\end{aligned}
$$

**Winkel am Trägersteg: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Winkel am Trägersteg: Kraft in einem von 2**

$$
F_{x,Ed,p} = \frac{F_{x,Ed}}{m} = \frac{68.8\,\mathrm{kN}}{2} = 34.4\,\mathrm{kN}
$$

**Winkel am Trägersteg: Kraft in einem von 2**

$$
F_{z,Ed,p} = \frac{F_{z,Ed}}{m} = \frac{50\,\mathrm{kN}}{2} = 25\,\mathrm{kN}
$$

**Winkel am Trägersteg: beide Richtungen zusammen**

$$
\eta_p = \sqrt{\left(\frac{F_{x,Ed,p}}{F_{b,Rd,p,x}}\right)^{2} + \left(\frac{F_{z,Ed,p}}{F_{b,Rd,p,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{141.9\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.313
$$

##### In den Schrauben eines Winkels am tragenden Bauteil

**Waagrechter Anteil, aus M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 34.4\,\mathrm{kN}
$$

**Lotrechter Anteil, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{75\,\mathrm{kN}}{3} + \frac{4.12\,\mathrm{kNm} \cdot 0\,\mathrm{mm}}{7200\,\mathrm{mm}^{2}} = 25\,\mathrm{kN}
$$

**Winkel am tragenden Bauteil: Lochleibung waagrecht** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,a,x} &= 0.85 \cdot \frac{e_{1,a,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_a \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 141.9\,\mathrm{kN}
\end{aligned}
$$

**Winkel am tragenden Bauteil: Lochleibung lotrecht** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,a,z} &= 0.85 \cdot \frac{e_{1,a,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_a \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 126.1\,\mathrm{kN}
\end{aligned}
$$

**Winkel am tragenden Bauteil: beide Richtungen zusammen**

$$
\eta_a = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,a,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,a,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{141.9\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{126.1\,\mathrm{kN}}\right)^{2}} = 0.313
$$

**Flansch der Stütze: Lochleibung waagrecht** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,s,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s = 2.4 \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 195.8\,\mathrm{kN}
$$

**Flansch der Stütze: Lochleibung lotrecht** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,s,z} &= 0.85 \cdot \frac{p_{1,s,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_s \\
  &= 0.85 \cdot \frac{60\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10\,\mathrm{mm} \\
  &= 154.5\,\mathrm{kN}
\end{aligned}
$$

**Flansch der Stütze: beide Richtungen zusammen**

$$
\eta_s = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,s,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,s,z}}\right)^{2}} = \sqrt{\left(\frac{34.4\,\mathrm{kN}}{195.8\,\mathrm{kN}}\right)^{2} + \left(\frac{25\,\mathrm{kN}}{154.5\,\mathrm{kN}}\right)^{2}} = 0.239
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.821} = 1.22 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

#### Riss durch die Löcher – GZT

##### In den Schrauben am Trägersteg

**Steg des Trägers: Schub durch die Lochreihe**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Steg des Trägers: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Steg des Trägers: ein Block reisst aus, unter V**

$$
A_{t,w,b} = \left(l_{t,w,b} - n_{t,w,b} \cdot d_0\right) \cdot t_w = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} = 241\,\mathrm{mm}^{2}
$$

**Steg des Trägers: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w = 199.3\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} = 1415\,\mathrm{mm}^{2}
$$

**Steg des Trägers: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,b} &= \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 241\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1415\,\mathrm{mm}^{2}}{1.25} \\
  &= 320.7\,\mathrm{kN}
\end{aligned}
$$

**Winkel am Trägersteg: Kraft in einem von 2**

$$
F_{V,Ed,p} = \frac{V_{Ed}}{m} = \frac{150\,\mathrm{kN}}{2} = 75\,\mathrm{kN}
$$

**Winkel am Trägersteg: Schub durch die Lochreihe**

$$
A_{v,p,v} = \left(l_{v,p,v} - n_{v,p,v} \cdot d_0\right) \cdot t_p = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Winkel am Trägersteg: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,p,v} = \frac{0.9 \cdot f_u \cdot A_{v,p,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Winkel am Trägersteg: ein Block reisst aus, unter V**

$$
A_{t,p,b} = \left(l_{t,p,b} - n_{t,p,b} \cdot d_0\right) \cdot t_p = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 340\,\mathrm{mm}^{2}
$$

**Winkel am Trägersteg: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,p,b} = l_{v,p,b} \cdot t_p = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Winkel am Trägersteg: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,b} &= \frac{0.9 \cdot f_u \cdot A_{t,p,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 340\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.2\,\mathrm{kN}
\end{aligned}
$$

**Winkel am Trägersteg: Widerstandsmoment ohne die Löcher, alle 2 zusammen**

$$
W_{net} = 101.1\,\mathrm{cm}^{3}
$$

**Winkel am Trägersteg: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 101.1\,\mathrm{cm}^{3}}{1.25} = 37.13\,\mathrm{kNm}
$$

##### In den Schrauben eines Winkels am tragenden Bauteil

**Winkel am tragenden Bauteil: Schub durch die Lochreihe**

$$
A_{v,a,v} = \left(l_{v,a,v} - n_{v,a,v} \cdot d_0\right) \cdot t_a = \left(200\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 1340\,\mathrm{mm}^{2}
$$

**Winkel am tragenden Bauteil: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,a,v} = \frac{0.9 \cdot f_u \cdot A_{v,a,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 284.1\,\mathrm{kN}
$$

**Winkel am tragenden Bauteil: ein Block reisst aus, unter V**

$$
A_{t,a,b} = \left(l_{t,a,b} - n_{t,a,b} \cdot d_0\right) \cdot t_a = \left(45\,\mathrm{mm} - 0.5 \cdot 22\,\mathrm{mm}\right) \cdot 10\,\mathrm{mm} = 340\,\mathrm{mm}^{2}
$$

**Winkel am tragenden Bauteil: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,a,b} = l_{v,a,b} \cdot t_a = 160\,\mathrm{mm} \cdot 10\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Winkel am tragenden Bauteil: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,a,b} &= \frac{0.9 \cdot f_u \cdot A_{t,a,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,a,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 340\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.2\,\mathrm{kN}
\end{aligned}
$$

**Winkel am tragenden Bauteil: Widerstandsmoment ohne die Löcher**

$$
W_{net} = 50.6\,\mathrm{cm}^{3}
$$

**Winkel am tragenden Bauteil: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 50.6\,\mathrm{cm}^{3}}{1.25} = 18.57\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{V_{Rd,w,v}}{V_{Ed}} = \frac{320\,\mathrm{kN}}{150\,\mathrm{kN}} = 2.13 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

#### Spannung im Blech – GZT

##### Im Schenkel am Trägersteg

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_W} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_W\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.12\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 61.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_W} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(61.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 89.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### Im Schenkel am tragenden Bauteil

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_W} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_W\right)^{2}} = \frac{0\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 4.12\,\mathrm{kNm}}{10\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 61.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_W} = \frac{75\,\mathrm{kN}}{10\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 37.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(61.9\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(37.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 89.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{89.7\,\mathrm{N}/\mathrm{mm}^{2}} = 3.77 \quad \Rightarrow \quad \text{erfüllt}
$$

### Bleche aussen: Zugstab zwischen zwei Blechen

**Reihen übereinander**

$$
n_1 = 2
$$

**Hintereinander, längs der Faser**

$$
n_2 = 3
$$

**Abstand untereinander, längs der Faser** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_1 = 115\,\mathrm{mm}
$$

**Abstand der Reihen quer zur Faser** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_2 = 65\,\mathrm{mm}
$$

**Von der vordersten Spalte bis zum Hirnholz** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_3 = 115\,\mathrm{mm}
$$

**Breite des Holzes**

$$
b = 120\,\mathrm{mm}
$$

**Höhe des Holzes**

$$
h = 200\,\mathrm{mm}
$$

**Vom Gelenk bis zum Hirnholz**

$$
u = 20\,\mathrm{mm}
$$

**Dicke eines Blechs**

$$
t = 8\,\mathrm{mm}
$$

**Randabstand im Blech zu seinem Ende**

$$
e_x = 40\,\mathrm{mm}
$$

**Randabstand im Blech oben und unten**

$$
e_z = 40\,\mathrm{mm}
$$

**Durchmesser der Stifte**

$$
d = 16\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

**Zugfestigkeit der Bolzen** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

GL24h, 120 × 200 mm, zwischen zwei Blechen von 8 mm, mit 6 Bolzen M16 4.6.

Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel (SIA 265:2012, 6.3.1.4).

**Hebelarm vom Gelenk zu den Stiften** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 20\,\mathrm{mm} + 115\,\mathrm{mm} + \frac{\left(3 - 1\right) \cdot 115\,\mathrm{mm}}{2} = 250\,\mathrm{mm}
$$

> **Annahme:** Holz und Bleche sind miteinander gebohrt, das Loch ist überall 1 mm grösser als der Bolzen (SIA 265:2012, 6.3.1.1), und in den Fugen liegt der glatte Schaft.

**Verschiebungsmodul je Stift und Fuge, längs der Faser** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
\begin{aligned}
  K_{ser,1} &= 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 6 \cdot \sqrt{380} \cdot \left(16\right)^{1.7} \\
  &= 13033\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 6 \cdot 2 \cdot 13033\,\mathrm{N}/\mathrm{mm} = 156.4\,\mathrm{MN}/\mathrm{m}
$$

#### Nicht geprüft

Wie die Bleche auf der anderen Seite befestigt sind.

Das Knicken der Bleche unter Druck.

Das Holz neben dem Anschluss, auch sein Knicken und Kippen.

In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der Stäbe (SIA 265:2012, 5.3.6.2.2).

Ermüdung, Erdbeben und Brand.

### Bolzen im Holz

#### Bolzen im Holz – GZT

**Anteil längs des Stabs, aus N und M** *(nach Vorgabe)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{80\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 13.3\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(nach Vorgabe)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft des am stärksten ausgenützten Stifts**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(13.3\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 13.33\,\mathrm{kN}
$$

**Lochleibungsfestigkeit längs der Faser, vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(16\right)^{2.6} \\
  &= 162141\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Ab dieser Dicke trägt das Holz voll** *(SIA 265:2012, Tabelle 42, (128))*

$$
\begin{aligned}
  t_{2,2} &= 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.78 \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 63.9\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Hilfswert je Scherfuge** *(SIA 265:2012, Tabelle 42, (128))*

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = \sqrt{2} \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{63.9\,\mathrm{mm}}\right) = 1.414
$$

**Zwei Scherfugen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_\beta = 2 \cdot 1.414 = 2.828
$$

**Mehrere hintereinander tragen je weniger** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 3^{-0.1} \cdot \sqrt[4]{\frac{115\,\mathrm{mm}}{10 \cdot 16\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.825
\end{aligned}
$$

**Widerstand eines Stifts, alle Fugen zusammen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.825 \cdot 2.828 \cdot \sqrt{162141\,\mathrm{Nmm} \cdot 26.17\,\mathrm{N}/\mathrm{mm}^{2} \cdot 16\,\mathrm{mm}} \\
  &= 14.04\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand eines Stifts**

$$
F_{Ed} = 13.33\,\mathrm{kN} \quad \le \quad R_d = 14.04\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{14.04\,\mathrm{kN}}{13.33\,\mathrm{kN}} = 1.05 \quad \Rightarrow \quad \text{erfüllt}
$$

### Holz im Anschluss

#### Holz im Anschluss – GZT

**Restquerschnitt, ohne die Löcher** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 120\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 19920\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19920\,\mathrm{mm}^{2} = 239\,\mathrm{kN}
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 69.1\,\mathrm{kN}
\end{aligned}
$$

**Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 119.2\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{119.2\,\mathrm{kN}}{80\,\mathrm{kN}} = 1.49 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querzug im Holz

#### Querzug im Holz – GZT

Keine Einwirkung → kein Nachweis.

### Lochleibung

Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt 50 % der ganzen.

#### Lochleibung – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{40\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 6.7\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Blech: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{17\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 16\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 104.4\,\mathrm{kN}
\end{aligned}
$$

**Blech: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{17\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 16\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 104.4\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{104.4\,\mathrm{kN}}{6.7\,\mathrm{kN}} = 15.67 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt 50 % der ganzen.

#### Riss durch die Löcher – GZT

**Blech: ein Block reisst aus, unter Zug**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(65\,\mathrm{mm} - 1 \cdot 17\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 384\,\mathrm{mm}^{2}
$$

**Blech: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,p,N} = l_{v,p,N} \cdot t_p = 540\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 4320\,\mathrm{mm}^{2}
$$

**Blech: ein Block reisst aus, unter Zug** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 384\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4320\,\mathrm{mm}^{2}}{1.25} \\
  &= 849.3\,\mathrm{kN}
\end{aligned}
$$

**Blech: Fläche ohne die Löcher**

$$
A_{net} = 888\,\mathrm{mm}^{2}
$$

**Blech: Zug in der Lochreihe** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 888\,\mathrm{mm}^{2}}{1.25} = 326.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{326.1\,\mathrm{kN}}{40\,\mathrm{kN}} = 8.15 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt 50 % der ganzen.

#### Spannung im Blech – GZT

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}} = \frac{40\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 145\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{8\,\mathrm{mm} \cdot \left(145\,\mathrm{mm}\right)^{2}} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p} = \frac{0\,\mathrm{kN}}{8\,\mathrm{mm} \cdot 145\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(34.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 34.5\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{34.5\,\mathrm{N}/\mathrm{mm}^{2}} = 9.80 \quad \Rightarrow \quad \text{erfüllt}
$$

### Laschenstoss: Zugstab mit Laschen

**Reihen übereinander**

$$
n_1 = 2
$$

**Hintereinander, längs der Faser**

$$
n_2 = 3
$$

**Abstand untereinander, längs der Faser** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_1 = 115\,\mathrm{mm}
$$

**Abstand der Reihen quer zur Faser** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_2 = 65\,\mathrm{mm}
$$

**Von der vordersten Spalte bis zum Hirnholz** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_3 = 115\,\mathrm{mm}
$$

**Breite des Holzes**

$$
b = 120\,\mathrm{mm}
$$

**Höhe des Holzes**

$$
h = 200\,\mathrm{mm}
$$

**Von der Mitte des Stosses bis zum Hirnholz**

$$
u = 0\,\mathrm{mm}
$$

**Dicke einer Lasche**

$$
t_L = 80\,\mathrm{mm}
$$

**Durchmesser der Stifte**

$$
d = 16\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

**Zugfestigkeit der Bolzen** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

GL24h, 120 × 200 mm, zwischen zwei Laschen aus GL24h von 80 mm, auf jeder Seite des Stosses mit 6 Bolzen M16 4.6.

Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel (SIA 265:2012, 6.3.1.4).

**Hebelarm von der Mitte des Stosses zu den Bolzen** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 0\,\mathrm{mm} + 115\,\mathrm{mm} + \frac{\left(3 - 1\right) \cdot 115\,\mathrm{mm}}{2} = 230\,\mathrm{mm}
$$

> **Annahme:** Stab und Laschen sind miteinander gebohrt, 1 mm grösser als der Bolzen (SIA 265:2012, 6.3.1.1). In den Fugen liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die Stäbe aufeinander drücken, zählt nicht.

**Verschiebungsmodul je Stift und Fuge, längs der Faser** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
\begin{aligned}
  K_{ser,1} &= 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 3 \cdot \sqrt{380} \cdot \left(16\right)^{1.7} \\
  &= 6517\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Einer Seite, mit der Holzfeuchte – der ganze Stoss ist halb so steif** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 6 \cdot 2 \cdot 6517\,\mathrm{N}/\mathrm{mm} = 78.2\,\mathrm{MN}/\mathrm{m}
$$

#### Nicht geprüft

Das Knicken der Laschen unter Druck.

Das Holz neben dem Anschluss, auch sein Knicken und Kippen.

In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der Stäbe (SIA 265:2012, 5.3.6.2.2).

Ermüdung, Erdbeben und Brand.

### Bolzen im Holz

#### Bolzen im Holz – GZT

**Anteil längs des Stabs, aus N und M** *(nach Vorgabe)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 32.5\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 10\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(nach Vorgabe)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 115\,\mathrm{mm}}{59238\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft des am stärksten ausgenützten Stifts**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(10\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 10\,\mathrm{kN}
$$

Eine Lasche

**Lochleibungsfestigkeit längs der Faser, vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,1,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

Der Stab

**Lochleibungsfestigkeit längs der Faser, vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,2,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 16\right) \cdot 380 \\
  &= 26.17\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(16\right)^{2.6} \\
  &= 162141\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Mittelholz zu Seitenholz** *(SIA 265:2012, Tabelle 41, (120))*

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}} = \frac{26.17\,\mathrm{N}/\mathrm{mm}^{2}}{26.17\,\mathrm{N}/\mathrm{mm}^{2}} = 1
$$

**Hilfswert, wenn beide Hölzer dick genug sind** *(SIA 265:2012, Tabelle 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}} = \sqrt{\frac{4 \cdot 1}{1 + 1}} = 1.414
$$

**Ab dieser Dicke trägt das Seitenholz voll** *(SIA 265:2012, Tabelle 41, (120))*

$$
\begin{aligned}
  t_{1,2} &= 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\sqrt{\frac{1}{1 + 1}} + 1\right) \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 77.3\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Das Seitenholz ist dick genug** *(SIA 265:2012, Tabelle 41, (120))*

$$
k_{\beta,1} = 1.414
$$

**Ab dieser Dicke trägt das Mittelholz voll** *(SIA 265:2012, Tabelle 41, (121))*

$$
\begin{aligned}
  t_{2,2} &= \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= \frac{2.52}{\sqrt{1 + 1}} \cdot \sqrt{\frac{400}{26.17}} \cdot \left(16\right)^{0.8} \\
  &= 64\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Hilfswert je Fuge am Mittelholz** *(SIA 265:2012, Tabelle 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 1.414 \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{64\,\mathrm{mm}}\right) = 1.414
$$

**Zwei Scherfugen, je mit dem kleineren Hilfswert** *(SIA 265:2012, Anhang A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right) = 2 \cdot \min\left(1.414;\ 1.414\right) = 2.828
$$

**Mehrere hintereinander tragen je weniger** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 3^{-0.1} \cdot \sqrt[4]{\frac{115\,\mathrm{mm}}{10 \cdot 16\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.825
\end{aligned}
$$

**Widerstand eines Stifts, alle Fugen zusammen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,1,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.825 \cdot 2.828 \cdot \sqrt{162141\,\mathrm{Nmm} \cdot 26.17\,\mathrm{N}/\mathrm{mm}^{2} \cdot 16\,\mathrm{mm}} \\
  &= 14.04\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand eines Stifts**

$$
F_{Ed} = 10\,\mathrm{kN} \quad \le \quad R_d = 14.04\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{14.04\,\mathrm{kN}}{10\,\mathrm{kN}} = 1.40 \quad \Rightarrow \quad \text{erfüllt}
$$

### Holz im Anschluss

#### Holz im Anschluss – GZT

##### Eine Lasche

**Restquerschnitt, ohne die Löcher** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 80\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 13280\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 13280\,\mathrm{mm}^{2} = 159.4\,\mathrm{kN}
$$

**Die Kraft greift an der Fuge an: das biegt das Holz quer** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 30\,\mathrm{kN} \cdot \frac{80\,\mathrm{mm}}{2} = 1.2\,\mathrm{kNm}
$$

**Biegewiderstand des Restquerschnitts quer** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{80\,\mathrm{mm} \cdot 13280\,\mathrm{mm}^{2}}{6} = 2.83\,\mathrm{kNm}
$$

**Beide zusammen, linear**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{30\,\mathrm{kN}}{159.4\,\mathrm{kN}} + \frac{1.2\,\mathrm{kNm}}{2.83\,\mathrm{kNm}} = 0.612
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 46.1\,\mathrm{kN}
\end{aligned}
$$

**Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 79.5\,\mathrm{kN}
\end{aligned}
$$

##### Der Stab

**Restquerschnitt, ohne die Löcher** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 120\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 17\,\mathrm{mm}\right) = 19920\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19920\,\mathrm{mm}^{2} = 239\,\mathrm{kN}
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(65\,\mathrm{mm} - 17\,\mathrm{mm}\right) \\
  &= 69.1\,\mathrm{kN}
\end{aligned}
$$

**Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm} \cdot 345\,\mathrm{mm} \\
  &= 119.2\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Hn,\text{GZT}} = \frac{1}{\eta_{net}} = \frac{1}{0.612} = 1.63 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querzug im Holz

#### Querzug im Holz – GZT

##### Eine Lasche

##### Der Stab

Keine Einwirkung → kein Nachweis.

### Gekreuzte Hölzer: Zange an der Stütze

**Reihen übereinander**

$$
n_1 = 2
$$

**Hintereinander, längs der Faser**

$$
n_2 = 2
$$

**Abstand untereinander, längs der Faser des Stabs** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_1 = 85\,\mathrm{mm}
$$

**Abstand der Reihen, quer zur Faser des Stabs** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_2 = 85\,\mathrm{mm}
$$

**Von der äussersten Spalte bis zum Hirnholz des Stabs** *(SIA 265:2012, 6.2.1.2, Tabelle 20)*

$$
a_3 = 85\,\mathrm{mm}
$$

**Breite des Holzes**

$$
b = 60\,\mathrm{mm}
$$

**Höhe des Holzes**

$$
h = 200\,\mathrm{mm}
$$

**Breite des zweiten Holzes, bei zweien die eines einzelnen**

$$
b_2 = 120\,\mathrm{mm}
$$

**Höhe des zweiten Holzes, quer zu seiner Faser**

$$
h_2 = 200\,\mathrm{mm}
$$

**Winkel zwischen Stab und zweitem Holz**

$$
\gamma = 90{}^{\circ}
$$

**Durchmesser der Stifte**

$$
d = 12\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

**Zugfestigkeit der Bolzen** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{u,k} = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

Eine Zange aus zweimal GL24h, je 60 × 200 mm, um GL24h, 120 × 200 mm, unter 90°, mit 4 M12 4.6.

Zur Verschiebung kommt der Schlupf dazu, das halbe bis ganze Lochspiel (SIA 265:2012, 6.3.1.4).

V, N und M gelten im Schnittpunkt der Achsen. Dort liegt die Mitte der Bolzen: es gibt keinen Hebelarm.

> **Annahme:** Die Hölzer sind miteinander gebohrt, 1 mm grösser als der Bolzen (SIA 265:2012, 6.3.1.1). In den Fugen liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass die Hölzer aufeinander reiben, zählt nicht.

**Verschiebungsmodul je Stift und Fuge, längs der Faser** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
\begin{aligned}
  K_{ser,1} &= 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \\
  &= 3 \cdot \sqrt{380} \cdot \left(12\right)^{1.7} \\
  &= 3996\,\mathrm{N}/\mathrm{mm} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Im zweiten Holz liegt die Kraft schräg oder quer** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
\begin{aligned}
  K_{ser,1,\gamma} &= K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right) \\
  &= 3996\,\mathrm{N}/\mathrm{mm} \cdot \left(1 - 0.5 \cdot \frac{90{}^{\circ}}{90^{\circ}}\right) \\
  &= 1998\,\mathrm{N}/\mathrm{mm}
\end{aligned}
$$

**Der ganzen Kreuzung längs des Stabs, mit der Holzfeuchte** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1,\gamma} = 1 \cdot 4 \cdot 2 \cdot 1998\,\mathrm{N}/\mathrm{mm} = 16\,\mathrm{MN}/\mathrm{m}
$$

#### Nicht geprüft

Das zweite Holz unter seinen eigenen Kräften, geschwächt durch die Löcher; auch, dass es auf beiden Seiten weit genug weiterläuft.

Das Holz neben dem Anschluss, auch sein Knicken und Kippen.

In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der Stäbe (SIA 265:2012, 5.3.6.2.2).

Ermüdung, Erdbeben und Brand.

### Bolzen im Holz

#### Bolzen im Holz – GZT

**Anteil längs des Stabs, aus N und M** *(nach Vorgabe)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{0\,\mathrm{kNm} \cdot 42.5\,\mathrm{mm}}{14450\,\mathrm{mm}^{2}} = 5\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(nach Vorgabe)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{0\,\mathrm{kNm} \cdot 42.5\,\mathrm{mm}}{14450\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft des am stärksten ausgenützten Stifts**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(5\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 5\,\mathrm{kN}
$$

**Richtung der Kraft, vom Stab aus nach oben gedreht**

$$
\varphi = 0{}^{\circ}
$$

**Ihr Winkel zur Faser des zweiten Holzes**

$$
\begin{aligned}
  \alpha_2 &= \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right) \\
  &= \min\left(\left|90{}^{\circ} - 0{}^{\circ}\right|;\ 180^{\circ} - \left|90{}^{\circ} - 0{}^{\circ}\right|\right) \\
  &= 90{}^{\circ}
\end{aligned}
$$

Ein Holz des Stabs

**Lochleibungsfestigkeit längs der Faser, vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,1,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

Das zweite Holz

**Lochleibungsfestigkeit längs der Faser, vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,2,0,k} &= 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \\
  &= 0.082 \cdot \left(1 - 0.01 \cdot 12\right) \cdot 380 \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Quer zur Faser** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,2,90,k} &= \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \\
  &= \frac{27.42}{1.35 + 0.015 \cdot 12} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Schräg zur Faser, geradlinig dazwischen** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,2,\alpha,k} &= f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}} \\
  &= 27.42\,\mathrm{N}/\mathrm{mm}^{2} + \left(17.92\,\mathrm{N}/\mathrm{mm}^{2} - 27.42\,\mathrm{N}/\mathrm{mm}^{2}\right) \cdot \frac{90{}^{\circ}}{90^{\circ}} \\
  &= 17.92\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 400 \cdot \left(12\right)^{2.6} \\
  &= 76745\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Mittelholz zu Seitenholz** *(SIA 265:2012, Tabelle 41, (120))*

$$
\beta_f = \frac{f_{h,2,\alpha,k}}{f_{h,1,0,k}} = \frac{17.92\,\mathrm{N}/\mathrm{mm}^{2}}{27.42\,\mathrm{N}/\mathrm{mm}^{2}} = 0.654
$$

**Hilfswert, wenn beide Hölzer dick genug sind** *(SIA 265:2012, Tabelle 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}} = \sqrt{\frac{4 \cdot 0.654}{1 + 0.654}} = 1.257
$$

**Ab dieser Dicke trägt das Seitenholz voll** *(SIA 265:2012, Tabelle 41, (120))*

$$
\begin{aligned}
  t_{1,2} &= 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \\
  &= 1.26 \cdot \left(\sqrt{\frac{0.654}{1 + 0.654}} + 1\right) \cdot \sqrt{\frac{400}{27.42}} \cdot \left(12\right)^{0.8} \\
  &= 57.2\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Das Seitenholz ist dick genug** *(SIA 265:2012, Tabelle 41, (120))*

$$
k_{\beta,1} = 1.257
$$

**Ab dieser Dicke trägt das Mittelholz voll** *(SIA 265:2012, Tabelle 41, (121))*

$$
\begin{aligned}
  t_{2,2} &= \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,\alpha,k}}} \cdot \left(d\right)^{0.8} \\
  &= \frac{2.52}{\sqrt{1 + 0.654}} \cdot \sqrt{\frac{400}{17.92}} \cdot \left(12\right)^{0.8} \\
  &= 67.6\,\mathrm{mm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,\alpha,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Hilfswert je Fuge am Mittelholz** *(SIA 265:2012, Tabelle 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right) = 1.257 \cdot \min\left(1;\ \frac{120\,\mathrm{mm}}{67.6\,\mathrm{mm}}\right) = 1.257
$$

**Zwei Scherfugen, je mit dem kleineren Hilfswert** *(SIA 265:2012, Anhang A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right) = 2 \cdot \min\left(1.257;\ 1.257\right) = 2.515
$$

**Mehrere hintereinander tragen je weniger** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha_1}{90^{\circ}} + \frac{\alpha_1}{90^{\circ}}\right) \\
  &= \min\left(1;\ 2^{-0.1} \cdot \sqrt[4]{\frac{85\,\mathrm{mm}}{10 \cdot 12\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.856
\end{aligned}
$$

**Widerstand eines Stifts, alle Fugen zusammen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\begin{aligned}
  R_d &= 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,1,0,k} \cdot d} \\
  &= 0.73 \cdot 1 \cdot 0.856 \cdot 2.515 \cdot \sqrt{76745\,\mathrm{Nmm} \cdot 27.42\,\mathrm{N}/\mathrm{mm}^{2} \cdot 12\,\mathrm{mm}} \\
  &= 7.9\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand eines Stifts**

$$
F_{Ed} = 5\,\mathrm{kN} \quad \le \quad R_d = 7.9\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{7.9\,\mathrm{kN}}{5\,\mathrm{kN}} = 1.58 \quad \Rightarrow \quad \text{erfüllt}
$$

### Holz im Anschluss

#### Holz im Anschluss – GZT

##### Ein Holz des Stabs

**Restquerschnitt, ohne die Löcher** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot \left(h - n_1 \cdot d_0\right) = 60\,\mathrm{mm} \cdot \left(200\,\mathrm{mm} - 2 \cdot 13\,\mathrm{mm}\right) = 10440\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 10440\,\mathrm{mm}^{2} = 125.3\,\mathrm{kN}
$$

**Die Kraft greift an der Fuge an: das biegt das Holz quer** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 10\,\mathrm{kN} \cdot \frac{60\,\mathrm{mm}}{2} = 0.3\,\mathrm{kNm}
$$

**Biegewiderstand des Restquerschnitts quer** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{60\,\mathrm{mm} \cdot 10440\,\mathrm{mm}^{2}}{6} = 1.67\,\mathrm{kNm}
$$

**Beide zusammen, linear**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{10\,\mathrm{kN}}{125.3\,\mathrm{kN}} + \frac{0.3\,\mathrm{kNm}}{1.67\,\mathrm{kNm}} = 0.259
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
\begin{aligned}
  R_{t,d} &= \eta_w \cdot f_{t,0,d} \cdot b \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d_0\right) \\
  &= 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 60\,\mathrm{mm} \cdot \left(2 - 1\right) \cdot \left(85\,\mathrm{mm} - 13\,\mathrm{mm}\right) \\
  &= 51.8\,\mathrm{kN}
\end{aligned}
$$

**Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot b \cdot l \\
  &= 1 \cdot 2 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 60\,\mathrm{mm} \cdot 170\,\mathrm{mm} \\
  &= 29.4\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Hn,\text{GZT}} = \frac{1}{\eta_{net}} = \frac{1}{0.259} = 3.85 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querzug im Holz

#### Querzug im Holz – GZT

##### Ein Holz des Stabs

##### Das zweite Holz

**Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel** *(SIA 265:2012, Anhang D.2, (140))*

$$
a = 142\,\mathrm{mm}
$$

**Anteil an der Höhe**

$$
a/h = \frac{a}{h_2} = \frac{142\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.713
$$

> **Annahme:** Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus dem Anhang D.2 geschlossen).

Keine Einwirkung → kein Nachweis.

### Stütze auf Schwelle: Stütze auf der Schwelle

**Breite der Stütze, quer zur Schwelle**

$$
b = 140\,\mathrm{mm}
$$

**Tiefe der Stütze, längs der Schwelle**

$$
h = 140\,\mathrm{mm}
$$

**Breite der Schwelle**

$$
b_2 = 140\,\mathrm{mm}
$$

**Höhe der Schwelle**

$$
h_2 = 140\,\mathrm{mm}
$$

**Vorholz der Schwelle links der Stütze**

$$
v_l = 200\,\mathrm{mm}
$$

**Vorholz der Schwelle rechts der Stütze**

$$
v_r = 200\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

#### Form

Stütze 140 × 140 mm aus GL24h auf einer Schwelle 140 × 140 mm aus GL24h. N wirkt in der Achse der Stütze.

#### Nicht geprüft

Die Stütze selbst, auch ihr Knicken.

Was die Stütze seitlich hält, und eine Kraft, die sie abhebt.

Was unter der Schwelle liegt.

Ermüdung, Erdbeben und Brand.

### Druck zwischen den Hölzern

#### Druck zwischen den Hölzern – GZT

##### Die Schwelle

**Druckfestigkeit quer zur Faser, mit Vorholz auf beiden Seiten** *(SIA 265:2012, Tabelle 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Kontaktfläche trägt, quer zur Faser gedrückt** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
F_{Ed} = 40\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

##### Die Stirn der Stütze

**Was die Stirn trägt, längs der Faser gedrückt** *(SIA 265:2012, 6.9.1.1)*

$$
\begin{aligned}
  R_{c,0,d} &= 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K \\
  &= 0.8 \cdot 1 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} \\
  &= 227.4\,\mathrm{kN}
\end{aligned}
$$

**Druck gegen Widerstand**

$$
F_{Ed} = 40\,\mathrm{kN} \quad \le \quad R_{c,0,d} = 227.4\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fc90,\text{GZT}} = \frac{R_{c,90,d}}{F_{Ed}} = \frac{49\,\mathrm{kN}}{40\,\mathrm{kN}} = 1.23 \quad \Rightarrow \quad \text{erfüllt}
$$

### Trägerauflager: Träger auf dem Unterzug

**Breite des Trägers**

$$
b = 140\,\mathrm{mm}
$$

**Höhe des Trägers**

$$
h = 240\,\mathrm{mm}
$$

**Auflagerlänge, längs des Trägers**

$$
l = 140\,\mathrm{mm}
$$

**Überstand des Trägers über das Auflager hinaus**

$$
ü = 0\,\mathrm{mm}
$$

**Breite des Unterzugs, längs des Trägers**

$$
b_2 = 140\,\mathrm{mm}
$$

**Höhe des Unterzugs**

$$
h_2 = 280\,\mathrm{mm}
$$

**Vorholz des Unterzugs auf der einen Seite des Trägers**

$$
v_l = 400\,\mathrm{mm}
$$

**Vorholz des Unterzugs auf der anderen Seite des Trägers**

$$
v_r = 400\,\mathrm{mm}
$$

**Tiefe der Ausklinkung**

$$
\Delta h = 40\,\mathrm{mm}
$$

**Vom Rand des Auflagers bis zur Ecke der Ausklinkung**

$$
s = 10\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

#### Form

Träger 140 × 240 mm aus GL24h, 140 mm aufgelegt auf einen Unterzug 140 × 280 mm aus GL24h. V ist die ganze Kraft, die er hier abgibt.

#### Nicht geprüft

Der Träger selbst, auch sein Kippen am Auflager.

Die Biegung im Rest des Trägers an der Ecke der Ausklinkung.

Was den Träger seitlich hält, und eine Kraft, die ihn abhebt.

Der Unterzug selbst.

Ermüdung, Erdbeben und Brand.

### Druck zwischen den Hölzern

#### Druck zwischen den Hölzern – GZT

##### Der Träger

**Druckfestigkeit quer zur Faser, am Ende eines Trägers** *(SIA 265:2012, Tabelle 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Kontaktfläche trägt, quer zur Faser gedrückt** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
F_{Ed} = 20\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

##### Der Unterzug

**Druckfestigkeit quer zur Faser, mit Vorholz auf beiden Seiten** *(SIA 265:2012, Tabelle 7)*

$$
f_{c,90,d} = 2.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Kontaktfläche trägt, quer zur Faser gedrückt** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K = 1 \cdot 2.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 49\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
F_{Ed} = 20\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 49\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fc90,\text{GZT}} = \frac{R_{c,90,d}}{F_{Ed}} = \frac{49\,\mathrm{kN}}{20\,\mathrm{kN}} = 2.45 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querkraft an der Ausklinkung

#### Querkraft an der Ausklinkung – GZT

**Höhe, die über dem Auflager bleibt**

$$
h_{ef} = h - \Delta h = 240\,\mathrm{mm} - 40\,\mathrm{mm} = 200\,\mathrm{mm}
$$

**Von der Auflagerkraft bis zur Ecke der Ausklinkung**

$$
c = \frac{l}{2} + s = \frac{140\,\mathrm{mm}}{2} + 10\,\mathrm{mm} = 80\,\mathrm{mm}
$$

**Festwert der Holzart** *(SIA 265:2012, Tabelle 12)*

$$
\Delta h_0 = 45\,\mathrm{mm}
$$

**Minderung, weil die Ecke das Holz quer zur Faser aufreisst** *(SIA 265:2012, Tabelle 12, (58))*

$$
\begin{aligned}
  k_{red} &= \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right] \\
  &= \min\left[1;\ \frac{\sqrt{\frac{45\,\mathrm{mm}}{240\,\mathrm{mm}}}}{\sqrt{\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}} + 0.8 \cdot \frac{80\,\mathrm{mm}}{240\,\mathrm{mm}} \cdot \sqrt{\frac{240\,\mathrm{mm}}{200\,\mathrm{mm}} - \left(\frac{200\,\mathrm{mm}}{240\,\mathrm{mm}}\right)^{2}}}\right] \\
  &= 0.77
\end{aligned}
$$

**Querkraft, die der Rest des Trägers trägt** *(SIA 265:2012, 5.2.2.1, (57))*

$$
\begin{aligned}
  V_{Rd} &= \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5} \\
  &= \frac{1 \cdot 0.77 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 200\,\mathrm{mm}}{1.5} \\
  &= 25.9\,\mathrm{kN}
\end{aligned}
$$

**Querkraft gegen Schubwiderstand**

$$
V_{Ed} = 20\,\mathrm{kN} \quad \le \quad V_{Rd} = 25.9\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv90,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{25.9\,\mathrm{kN}}{20\,\mathrm{kN}} = 1.29 \quad \Rightarrow \quad \text{erfüllt}
$$

### Versatz: Strebe im Versatz

**Breite der Strebe**

$$
b = 140\,\mathrm{mm}
$$

**Höhe der Strebe, quer zu ihrer Achse**

$$
d = 160\,\mathrm{mm}
$$

**Winkel zwischen Strebe und Gurt**

$$
\beta = 45{}^{\circ}
$$

**Breite des Gurts**

$$
b_2 = 140\,\mathrm{mm}
$$

**Höhe des Gurts**

$$
h = 200\,\mathrm{mm}
$$

**Vorholz des Gurts, von seinem Ende bis zum Einschnitt**

$$
a_v = 250\,\mathrm{mm}
$$

**Tiefe des Einschnitts**

$$
t_v = 40\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

#### Form

Strebe 140 × 160 mm aus GL24h, unter 45° auf einem Gurt 140 × 200 mm aus GL24h. N ist die Kraft in der Strebe.

#### Nicht geprüft

Die Strebe selbst, auch ihr Knicken.

Der Gurt neben dem Einschnitt, und was die Kraft quer zu ihm hält: sein Auflager gehört unter den Schnittpunkt der Achsen.

Was die Strebe seitlich hält und gegen Abheben sichert, etwa ein Bolzen.

Ermüdung, Erdbeben und Brand.

### Druck am Versatz

#### Druck am Versatz – GZT

**Winkel zwischen der Kraft und der Faser an der Stirn** *(SIA 265:2012, 6.9.2.1, (115))*

$$
\alpha = \frac{\beta}{2} = \frac{45{}^{\circ}}{2} = 22.5{}^{\circ}
$$

**Druckfestigkeit schräg zur Faser, Holz auf Holz** *(SIA 265:2012, 6.9.1.2, (113))*

$$
\begin{aligned}
  f_{c,\alpha,d} &= \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha} \\
  &= \frac{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2}}{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin^{2} 22.5{}^{\circ} + 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cos^{2} 22.5{}^{\circ}} \\
  &= 6.64\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was die Stirn des Einschnitts trägt** *(SIA 265:2012, 6.9.2.1, (115))*

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta} = \frac{1 \cdot 6.64\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 40\,\mathrm{mm}}{\cos 45{}^{\circ}} = 52.6\,\mathrm{kN}
$$

**Druckfestigkeit schräg zur Faser, Holz auf Holz** *(SIA 265:2012, 6.9.1.2, (113))*

$$
\begin{aligned}
  f_{c,\alpha,d} &= \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \beta + f_{c,90,d} \cdot \cos^{2} \beta} \\
  &= \frac{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2}}{0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin^{2} 45{}^{\circ} + 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cos^{2} 45{}^{\circ}} \\
  &= 3.27\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was der Gurt unter der ganzen Strebe trägt** *(SIA 265:2012, 6.9.2.1, (116))*

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d = 1 \cdot 3.27\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 73.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fca,\text{GZT}} = \frac{R_{S,d}}{F_{Ed}} = \frac{52.6\,\mathrm{kN}}{45\,\mathrm{kN}} = 1.17 \quad \Rightarrow \quad \text{erfüllt}
$$

### Gurt am Versatz

#### Gurt am Versatz – GZT

**Länge, auf der das Vorholz abschert**

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2} = 250\,\mathrm{mm} + 40\,\mathrm{mm} \cdot \tan \frac{45{}^{\circ}}{2} = 267\,\mathrm{mm}
$$

**Kraft in der Strebe, bei der das Vorholz abschert** *(SIA 265:2012, 6.9.2.1, (114))*

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta} = \frac{1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 267\,\mathrm{mm}}{\cos 45{}^{\circ}} = 76\,\mathrm{kN}
$$

**Zug, den die Strebe in den Gurt bringt**

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta = 45\,\mathrm{kN} \cdot \cos 45{}^{\circ} = 31.8\,\mathrm{kN}
$$

**Höhe, die unter dem Einschnitt bleibt** *(SIA 265:2012, 6.1.1.8)*

$$
h_{net} = h - t_v = 200\,\mathrm{mm} - 40\,\mathrm{mm} = 160\,\mathrm{mm}
$$

**Moment, weil der Zug in der Achse des ganzen Gurts angreift**

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2} = 31.8\,\mathrm{kN} \cdot \frac{40\,\mathrm{mm}}{2} = 0.64\,\mathrm{kNm}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 140\,\mathrm{mm} \cdot 160\,\mathrm{mm} = 268.8\,\mathrm{kN}
$$

**Widerstandsmoment des Restquerschnitts**

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6} = \frac{140\,\mathrm{mm} \cdot \left(160\,\mathrm{mm}\right)^{2}}{6} = 597.3\,\mathrm{cm}^{3}
$$

**Biegewiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.4.1, (21))*

$$
M_{Rd} = \eta_w \cdot f_{m,d} \cdot W_{net} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot 597.3\,\mathrm{cm}^{3} = 9.56\,\mathrm{kNm}
$$

**Beide zusammen, linear**

$$
\eta_{net} = \frac{N_{x,Ed}}{N_{Rd}} + \frac{M_{x,Ed}}{M_{Rd}} = \frac{31.8\,\mathrm{kN}}{268.8\,\mathrm{kN}} + \frac{0.64\,\mathrm{kNm}}{9.56\,\mathrm{kNm}} = 0.185
$$

**Erfüllungsgrad**

$$
\alpha_{Fva,\text{GZT}} = \frac{R_{a,d}}{F_{Ed}} = \frac{76\,\mathrm{kN}}{45\,\mathrm{kN}} = 1.69 \quad \Rightarrow \quad \text{erfüllt}
$$

### Eingespannter Stützenfuss: Eingespannte Stütze

**Länge der Fussplatte, in der Richtung des Stegs**

$$
h_p = 400\,\mathrm{mm}
$$

**Breite der Fussplatte, in der Richtung der Flansche**

$$
b_p = 300\,\mathrm{mm}
$$

**Dicke der Fussplatte**

$$
t = 30\,\mathrm{mm}
$$

**Dicke der Kehlnaht rings um die Stütze**

$$
a = 6\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Anker je Seite der Stütze**

$$
n_A = 2
$$

**Abstand der Anker untereinander, längs des Flanschs** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_A = 150\,\mathrm{mm}
$$

**Abstand der Anker vom Rand der Platte, in der Richtung des Stegs** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_A = 50\,\mathrm{mm}
$$

**Durchmesser des gerippten Stabs**

$$
\varnothing_A = 20\,\mathrm{mm}
$$

**Länge der Anker im Beton, gerade** *(SIA 262:2025, 5.2.6.6)*

$$
l_v = 900\,\mathrm{mm}
$$

**Lichter Abstand der Anker zu den Stäben im Fundament** *(SIA 262:2025, 5.2.6.3)*

$$
s_A = 0\,\mathrm{mm}
$$

**Dicke der Mörtelfuge** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 30\,\mathrm{mm}
$$

**Druckfestigkeit des Mörtels, charakteristisch** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Länge des Betons unter der Stütze, in der Richtung des Stegs**

$$
L = 1500\,\mathrm{mm}
$$

**Breite des Betons unter der Stütze, in der Richtung der Flansche**

$$
B = 1500\,\mathrm{mm}
$$

**Höhe des Betons unter der Stütze**

$$
H = 1000\,\mathrm{mm}
$$

**Reibbeiwert zwischen Fussplatte und Mörtel** *(nach Vorgabe)*

$$
\mu = 0.2
$$

#### Form

HEB 200 auf einer Fussplatte 400 × 300 × 30 mm, auf 30 mm Mörtel, mit 2 Ankern M20 auf jeder Seite. N, V und M gelten an der Unterkante der Platte, V längs des Stegs und M um die starke Achse.

**Seite der Verteilfläche** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[1500\,\mathrm{mm};\ 1000\,\mathrm{mm}\right] = 1\,\mathrm{m}
$$

**Fläche der Fussplatte**

$$
A_{c0} = 0.12\,\mathrm{m}^{2}
$$

**Verteilfläche, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
A_{c1} = 0.9\,\mathrm{m}^{2}
$$

**Beiwert der örtlichen Pressung** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.9\,\mathrm{m}^{2}}{0.12\,\mathrm{m}^{2}}}\right]\right] = 2.739
$$

> **Annahme:** Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es verlangt.

**Druckfestigkeit des Mörtels, gerechnet wie Beton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was unter der Platte drücken darf: Beton oder Mörtel** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[2.739 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**So weit neben Flansch und Steg drückt die Platte, elastisch** *(nach Vorgabe)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 30\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 73.9\,\mathrm{mm}
$$

**Streifen unter einem Flansch, Länge** *(nach Vorgabe)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right] = \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot 73.9\,\mathrm{mm}\right] = 300\,\mathrm{mm}
$$

**Streifen unter einem Flansch, Tiefe** *(nach Vorgabe)*

$$
\begin{aligned}
  d_f &= t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right] \\
  &= 15\,\mathrm{mm} + \min\left[73.9\,\mathrm{mm};\ \frac{400\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] + \min\left[73.9\,\mathrm{mm};\ \frac{200\,\mathrm{mm}}{2} - 15\,\mathrm{mm}\right] \\
  &= 162.8\,\mathrm{mm}
\end{aligned}
$$

**Von der Achse der Stütze zur Mitte des Drucks** *(nach Vorgabe)*

$$
\begin{aligned}
  z_c &= \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2} \\
  &= \frac{200\,\mathrm{mm}}{2} + \min\left[73.9\,\mathrm{mm};\ \frac{400\,\mathrm{mm} - 200\,\mathrm{mm}}{2}\right] - \frac{162.8\,\mathrm{mm}}{2} \\
  &= 92.5\,\mathrm{mm}
\end{aligned}
$$

**Von der Achse der Stütze zu den Ankern**

$$
z_t = \frac{h_p}{2} - e_A = \frac{400\,\mathrm{mm}}{2} - 50\,\mathrm{mm} = 150\,\mathrm{mm}
$$

> **Annahme:** N und M gehen als Kräftepaar in den Beton: Druck unter einem Flansch, Zug in den Ankern der anderen Seite. Was unter dem Steg drückt, zählt nicht.

**Vom Flansch zu den Ankern: so weit kragt die Platte aus**

$$
m = z_t - \frac{h}{2} = 150\,\mathrm{mm} - \frac{200\,\mathrm{mm}}{2} = 50\,\mathrm{mm}
$$

**Breite der Platte, die den Zug zum Flansch trägt: je Anker unter 45°** *(nach Vorgabe)*

$$
\begin{aligned}
  b_t &= \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right] \\
  &= \min\left[200\,\mathrm{mm};\ \left(2 - 1\right) \cdot \min\left[150\,\mathrm{mm};\ 20\,\mathrm{mm} + 2 \cdot 50\,\mathrm{mm}\right] + 2 \cdot \min\left[\frac{20\,\mathrm{mm}}{2} + 50\,\mathrm{mm};\ \frac{300\,\mathrm{mm} - \left(2 - 1\right) \cdot 150\,\mathrm{mm}}{2}\right]\right] \\
  &= 200\,\mathrm{mm}
\end{aligned}
$$

> **Annahme:** Die Platte hält die Anker allein, als Kragarm ab dem Flansch. Ihr Rand muss sich dafür nicht abstützen: darum keine Hebelkräfte in den Ankern.

> **Annahme:** Die Anker sind gerippte Stäbe aus B500B mit geschnittenem Gewinde. Verankert wird ihre Fliessgrenze, nicht nur der Zug, der wirkt: der Stahl gibt so vor dem Beton nach (SIA 263:2013, 6.8.2.1).

**Naht rings um die Stütze**

$$
\begin{aligned}
  U_w &= 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r \\
  &= 4 \cdot 200\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} - 2 \cdot 9\,\mathrm{mm} - \left(8 - 2 \cdot \pi\right) \cdot 18\,\mathrm{mm} \\
  &= 1151\,\mathrm{mm}
\end{aligned}
$$

**Naht in der Richtung von V: beidseits des Stegs**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right) = 2 \cdot \left(200\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} - 2 \cdot 18\,\mathrm{mm}\right) = 268\,\mathrm{mm}
$$

#### Nicht geprüft

Ein Moment um die schwache Achse und eine Querkraft längs der Flansche.

Die Querbewehrung am Stoss der Anker (SIA 262:2025, 5.2.6.2), und wie das Fundament ihren Zug weiterträgt.

Wie weit sich der Fuss verdreht: ganz starr ist er nie.

Die Stütze selbst, auch ihr Knicken.

Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug unter der Platte.

Ermüdung, Erdbeben und Brand.

### Druck unter dem Flansch

#### Druck unter dem Flansch – GZT

**Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält** *(nach Vorgabe)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Druck unter dem Flansch, im Gleichgewicht mit den Ankern** *(nach Vorgabe)*

$$
C_{Ed} = T_{Ed} + N_{Ed} = 50.5\,\mathrm{kN} + 300\,\mathrm{kN} = 350.5\,\mathrm{kN}
$$

**Was der Streifen unter einem Flansch trägt** *(nach Vorgabe)*

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd} = 300\,\mathrm{mm} \cdot 162.8\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 906.9\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
C_{Ed} = 350.5\,\mathrm{kN} \quad \le \quad C_{Rd} = 906.9\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{C,\text{GZT}} = \frac{C_{Rd}}{C_{Ed}} = \frac{906.9\,\mathrm{kN}}{350.5\,\mathrm{kN}} = 2.59 \quad \Rightarrow \quad \text{erfüllt}
$$

### Anker auf Zug

#### Anker auf Zug – GZT

**Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält** *(nach Vorgabe)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Zug je Anker**

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A} = \frac{50.5\,\mathrm{kN}}{2} = 25.3\,\mathrm{kN}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Zugfestigkeit des Betonstahls, mindestens** *(SIA 262:2025, 3.2.2.3, Tabelle 5)*

$$
f_{ub} = 1.05 \cdot f_{yk} = 1.05 \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 525\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was das Gewinde eines Ankers trägt** *(SIA 263:2013, Tabelle 16, (77); 6.2.1.4; 6.2.2.7)*

$$
\begin{aligned}
  F_{t,Rd} &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} \\
  &= 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{525\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} \\
  &= 59\,\mathrm{kN}
\end{aligned}
$$

**Zug gegen Widerstand**

$$
F_{t,Ed} = 25.3\,\mathrm{kN} \quad \le \quad F_{t,Rd} = 59\,\mathrm{kN}
$$

**Lichter Abstand der Stösse, beide Stäbe gleich dick** *(SIA 262:2025, 5.2.6.4, Figur 39)*

$$
c_s = p_A - 2 \cdot \varnothing_A = 150\,\mathrm{mm} - 2 \cdot 20\,\mathrm{mm} = 110\,\mathrm{mm}
$$

**Rechnerische Überdeckung** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right] \\
  &= \min\left[0.5 \cdot 110\,\mathrm{mm};\ 590\,\mathrm{mm};\ 665\,\mathrm{mm};\ 3.75 \cdot 20\,\mathrm{mm}\right] \\
  &= 55\,\mathrm{mm}
\end{aligned}
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 20 \cdot \left(\frac{435}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{20}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 20}{55}\right)^{1/2};\ 10 \cdot 20\right] \\
  &= 674\,\mathrm{mm} \quad \left(\varnothing_A\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Stosslänge mit der Bewehrung des Fundaments** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right] = \max\left[1.2 \cdot 674\,\mathrm{mm};\ 15 \cdot 20\,\mathrm{mm}\right] = 808\,\mathrm{mm}
$$

**Nötige gegen vorhandene Länge im Beton**

$$
l_{sd} = 808\,\mathrm{mm} \quad \le \quad l_v = 900\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{T,\text{GZT}} = \frac{l_v}{l_{sd}} = \frac{900\,\mathrm{mm}}{808\,\mathrm{mm}} = 1.11 \quad \Rightarrow \quad \text{erfüllt}
$$

### Biegung der Fussplatte

#### Biegung der Fussplatte – GZT

**Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält** *(nach Vorgabe)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c} = \frac{40\,\mathrm{kNm} - 300\,\mathrm{kN} \cdot 92.5\,\mathrm{mm}}{150\,\mathrm{mm} + 92.5\,\mathrm{mm}} = 50.5\,\mathrm{kN}
$$

**Moment in der Platte am Flansch** *(nach Vorgabe)*

$$
M_{p,Ed} = T_{Ed} \cdot m = 50.5\,\mathrm{kN} \cdot 50\,\mathrm{mm} = 2.53\,\mathrm{kNm}
$$

**Moment, das die Platte plastisch trägt** *(SIA 263:2013, 5.1.1.2; 5.1.3.1)*

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd} = \frac{200\,\mathrm{mm} \cdot \left(30\,\mathrm{mm}\right)^{2}}{4} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 15.21\,\mathrm{kNm}
$$

**Moment gegen Biegewiderstand**

$$
M_{p,Ed} = 2.53\,\mathrm{kNm} \quad \le \quad M_{p,Rd} = 15.21\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{Mp,\text{GZT}} = \frac{M_{p,Rd}}{M_{p,Ed}} = \frac{15.21\,\mathrm{kNm}}{2.53\,\mathrm{kNm}} = 6.02 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querkraft am Fuss

#### Querkraft am Fuss – GZT

**Reibung unter der Fussplatte, mit dem Druck dieser Kombination** *(nach Vorgabe)*

$$
V_{Rd} = \mu \cdot N_{Ed} = 0.2 \cdot 300\,\mathrm{kN} = 60\,\mathrm{kN}
$$

**Querkraft gegen Reibung**

$$
V_{Ed} = 30\,\mathrm{kN} \quad \le \quad V_{Rd} = 60\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{60\,\mathrm{kN}}{30\,\mathrm{kN}} = 2.00 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnähte am Fuss

#### Kehlnähte am Fuss – GZT

**Normalkraft je Länge, auf die Naht ringsum** *(nach Vorgabe)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w} = \frac{300\,\mathrm{kN}}{1151\,\mathrm{mm}} = 261\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge an einem Flansch, aus dem Moment** *(nach Vorgabe)*

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f} = \frac{40\,\mathrm{kNm}}{\left(200\,\mathrm{mm} - 15\,\mathrm{mm}\right) \cdot 355\,\mathrm{mm}} = 609\,\mathrm{N}/\mathrm{mm}
$$

**Am stärker belasteten Flansch zusammen** *(nach Vorgabe)*

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed} = 261\,\mathrm{N}/\mathrm{mm} + 609\,\mathrm{N}/\mathrm{mm} = 870\,\mathrm{N}/\mathrm{mm}
$$

**Querkraft je Länge, auf die Nähte in ihrer Richtung** *(nach Vorgabe)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V} = \frac{30\,\mathrm{kN}}{268\,\mathrm{mm}} = 112\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge am Steg** *(SIA 263:2013, 6.3.2.1)*

$$
F_{w,Ed} = \sqrt{\left(q_{N,Ed}\right)^{2} + \left(q_{V,Ed}\right)^{2}} = \sqrt{\left(261\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(112\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 284\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{f,Ed} = 870\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{w,Ed} = 284\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{f,Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{870\,\mathrm{N}/\mathrm{mm}} = 1.69 \quad \Rightarrow \quad \text{erfüllt}
$$

### Bewehrungsanschluss: Wand auf Fundament

**Breite des Streifens, für den die Kräfte gelten**

$$
b = 1000\,\mathrm{mm}
$$

**Dicke der Fuge, in der Richtung von V**

$$
d = 250\,\mathrm{mm}
$$

**Höhe des Betons unter der Fuge**

$$
H = 500\,\mathrm{mm}
$$

**Durchmesser der Stäbe durch die Fuge**

$$
\varnothing = 12\,\mathrm{mm}
$$

**Abstand der Stäbe von Achse zu Achse**

$$
s = 150\,\mathrm{mm}
$$

**Überdeckung der Stäbe zur Seite**

$$
c = 35\,\mathrm{mm}
$$

**Länge der Stäbe unter der Fuge**

$$
l_u = 300\,\mathrm{mm}
$$

**Länge der Stäbe über der Fuge**

$$
l_o = 650\,\mathrm{mm}
$$

#### Form

Beton C30/37 auf C30/37, die Fuge 250 mm dick. N, V und M gelten für einen Streifen von 1000 mm, N in der Mitte der Dicke.

> **Annahme:** Die Oberfläche des älteren Betons ist glatt, dazu sauber und feucht (SIA 262:2025, 4.3.4.2).

> **Annahme:** Die Stäbe stehen quer zur Fuge und haben guten Verbund. Verankert wird ihre Fliessgrenze, nicht nur die Kraft, die wirkt.

> **Annahme:** Die Bewehrung über der Fuge ist gleich dick, gleich verteilt und liegt an den Stäben an.

#### Nicht geprüft

Die Querbewehrung am Stoss (SIA 262:2025, 5.2.6.2), und wie der untere Beton den Zug der Stäbe weiterträgt.

Die Bauteile neben der Fuge, auch ihre Querkraft.

Schwinden und Temperatur, die Rissbreite und ob die Fuge dicht ist.

Ermüdung, Erdbeben und Brand.

### Normalkraft und Moment in der Fuge

#### Normalkraft und Moment in der Fuge – GZT

**Druckfestigkeit in der Fuge, mit dem schwächeren Beton** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd} = 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 10\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Zugfestigkeit der Stäbe in der Fuge** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd} = 0.8 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 348\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druck in der Fuge, hier positiv**

$$
P_{Ed} = -N_{Ed} = -\left(-150\,\mathrm{kN}\right) = 150\,\mathrm{kN}
$$

**Stäbe einer Lage im Streifen**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s} = \frac{\pi \cdot \left(12\,\mathrm{mm}\right)^{2}}{4} \cdot \frac{1000\,\mathrm{mm}}{150\,\mathrm{mm}} = 754\,\mathrm{mm}^{2}
$$

**Zug einer Lage: die gedrückte Zone reicht höchstens bis d\_s/2** *(nach Vorgabe)*

$$
\begin{aligned}
  Z_{Rd} &= \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right] \\
  &= \min\left[754\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2};\ \max\left[0;\ 0.5 \cdot 209\,\mathrm{mm} \cdot 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} - 150\,\mathrm{kN}\right]\right] \\
  &= 262.3\,\mathrm{kN}
\end{aligned}
$$

**Tiefe der gedrückten Zone, wenn alles ausgenützt ist** *(nach Vorgabe)*

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}} = \frac{262.3\,\mathrm{kN} + 150\,\mathrm{kN}}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}} = 41.2\,\mathrm{mm}
$$

**Moment, das die Fuge mit dieser Normalkraft trägt, um ihre Mitte** *(nach Vorgabe)*

$$
\begin{aligned}
  M_{Rd} &= \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s \\
  &= \left(262.3\,\mathrm{kN} + 150\,\mathrm{kN}\right) \cdot \frac{250\,\mathrm{mm} - 41.2\,\mathrm{mm}}{2} + 262.3\,\mathrm{kN} \cdot 84\,\mathrm{mm} \\
  &= 65.1\,\mathrm{kNm}
\end{aligned}
$$

**Moment gegen Widerstand der Fuge**

$$
M_{Ed} = 35\,\mathrm{kNm} \quad \le \quad M_{Rd} = 65.1\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{MN,\text{GZT}} = \frac{M_{Rd}}{M_{Ed}} = \frac{65.1\,\mathrm{kNm}}{35\,\mathrm{kNm}} = 1.86 \quad \Rightarrow \quad \text{erfüllt}
$$

### Schub in der Fuge

#### Schub in der Fuge – GZT

**Druckfestigkeit in der Fuge, mit dem schwächeren Beton** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd} = 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 10\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Zugfestigkeit der Stäbe in der Fuge** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd} = 0.8 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 348\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druck in der Fuge, hier positiv**

$$
P_{Ed} = -N_{Ed} = -\left(-150\,\mathrm{kN}\right) = 150\,\mathrm{kN}
$$

**Stäbe einer Lage im Streifen**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s} = \frac{\pi \cdot \left(12\,\mathrm{mm}\right)^{2}}{4} \cdot \frac{1000\,\mathrm{mm}}{150\,\mathrm{mm}} = 754\,\mathrm{mm}^{2}
$$

**Stäbe beider Lagen**

$$
A_s = 2 \cdot A_{s,1} = 2 \cdot 754\,\mathrm{mm}^{2} = 1508\,\mathrm{mm}^{2}
$$

**Was die Stäbe für Moment und Normalkraft schon brauchen** *(nach Vorgabe)*

$$
\begin{aligned}
  Z_{Ed} &= b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed} \\
  &= 1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot \left[209\,\mathrm{mm} - \sqrt{\left(209\,\mathrm{mm}\right)^{2} - \frac{2 \cdot \left(35\,\mathrm{kNm} + 150\,\mathrm{kN} \cdot 84\,\mathrm{mm}\right)}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}}}\right] - 150\,\mathrm{kN} \\
  &= 91.7\,\mathrm{kN}
\end{aligned}
$$

**Was die Fuge zusammendrückt: der Druck, und was die Stäbe noch übrig haben** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
\begin{aligned}
  F_c &= \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed} \\
  &= \max\left[0;\ 150\,\mathrm{kN}\right] + 1508\,\mathrm{mm}^{2} \cdot 348\,\mathrm{N}/\mathrm{mm}^{2} - 91.7\,\mathrm{kN} \\
  &= 582.8\,\mathrm{kN}
\end{aligned}
$$

**Gedrückte Breite: nur dort haftet die Fuge** *(nach Vorgabe)*

$$
x = \frac{Z_{Ed} + P_{Ed}}{b \cdot f_{c,F}} = \frac{91.7\,\mathrm{kN} + 150\,\mathrm{kN}}{1000\,\mathrm{mm} \cdot 10\,\mathrm{N}/\mathrm{mm}^{2}} = 24.2\,\mathrm{mm}
$$

**Beiwert der Haftung, Betonierfuge glatt** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
k_{c\tau} = 0.27
$$

**Beiwert der Reibung, Betonierfuge glatt** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
k_{c\sigma} = 0.6
$$

**Haftung und Reibung zusammen, höchstens was der Beton neben der Fuge trägt** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
\begin{aligned}
  V_{Rd} &= \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right] \\
  &= \min\left[0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 24.2\,\mathrm{mm} + 0.6 \cdot 582.8\,\mathrm{kN};\ 0.30 \cdot 10\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1000\,\mathrm{mm} \cdot 209\,\mathrm{mm}\right] \\
  &= 356.8\,\mathrm{kN}
\end{aligned}
$$

**Schub gegen Widerstand der Fuge**

$$
V_{Ed} = 60\,\mathrm{kN} \quad \le \quad V_{Rd} = 356.8\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{356.8\,\mathrm{kN}}{60\,\mathrm{kN}} = 5.95 \quad \Rightarrow \quad \text{erfüllt}
$$

### Länge der Stäbe

#### Länge der Stäbe – GZT

##### Unter der Fuge

**Lichter Abstand der Stäbe**

$$
c_s = s - \varnothing = 150\,\mathrm{mm} - 12\,\mathrm{mm} = 138\,\mathrm{mm}
$$

**Rechnerische Überdeckung** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 138\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 12\,\mathrm{mm}\right] \\
  &= 35\,\mathrm{mm}
\end{aligned}
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 12 \cdot \left(\frac{435}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{12}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 12}{35}\right)^{1/2};\ 10 \cdot 12\right] \\
  &= 331\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Mit Haken am Ende: 15 Durchmesser kürzer** *(SIA 262:2025, 5.2.5.8)*

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right] \\
  &= \max\left[331\,\mathrm{mm} - 15 \cdot 12\,\mathrm{mm};\ 10 \cdot 12\,\mathrm{mm}\right] \\
  &= 151\,\mathrm{mm}
\end{aligned}
$$

**Nötige Länge gegen Länge der Stäbe**

$$
l_{b,h} = 151\,\mathrm{mm} \quad \le \quad l_u = 300\,\mathrm{mm}
$$

##### Über der Fuge

**Der Stahl könnte hier fliessen: der Stoss hält mehr als seine Fliessgrenze** *(SIA 262:2025, 5.2.6.6)*

$$
\sigma_{sd} = 1.2 \cdot f_{yd} = 1.2 \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 522\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Lichter Abstand der Stösse, beide Stäbe gleich dick** *(SIA 262:2025, 5.2.6.4, Figur 39)*

$$
c_s = s - 2 \cdot \varnothing = 150\,\mathrm{mm} - 2 \cdot 12\,\mathrm{mm} = 126\,\mathrm{mm}
$$

**Rechnerische Überdeckung** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 126\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 12\,\mathrm{mm}\right] \\
  &= 35\,\mathrm{mm}
\end{aligned}
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 12 \cdot \left(\frac{522}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{12}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 12}{35}\right)^{1/2};\ 10 \cdot 12\right] \\
  &= 435\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Stosslänge mit der Bewehrung über der Fuge** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing\right] = \max\left[1.2 \cdot 435\,\mathrm{mm};\ 15 \cdot 12\,\mathrm{mm}\right] = 522\,\mathrm{mm}
$$

**Nötige Länge gegen Länge der Stäbe**

$$
l_{sd} = 522\,\mathrm{mm} \quad \le \quad l_o = 650\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{l,\text{GZT}} = \frac{l_o}{l_{sd}} = \frac{650\,\mathrm{mm}}{522\,\mathrm{mm}} = 1.24 \quad \Rightarrow \quad \text{erfüllt}
$$

### Holzstütze auf Beton: Holzstütze auf Beton

**Breite der Stütze**

$$
b = 140\,\mathrm{mm}
$$

**Tiefe der Stütze**

$$
h = 140\,\mathrm{mm}
$$

**Breite der Fussplatte, längs b**

$$
b_p = 180\,\mathrm{mm}
$$

**Länge der Fussplatte, längs h**

$$
h_p = 180\,\mathrm{mm}
$$

**Dicke der Fussplatte**

$$
t = 15\,\mathrm{mm}
$$

**Dicke der Mörtelfuge** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 20\,\mathrm{mm}
$$

**Druckfestigkeit des Mörtels, charakteristisch** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Breite des Betons unter der Stütze, längs b**

$$
B = 500\,\mathrm{mm}
$$

**Länge des Betons unter der Stütze, längs h**

$$
L = 500\,\mathrm{mm}
$$

**Höhe des Betons unter der Stütze**

$$
H = 500\,\mathrm{mm}
$$

**Widerstand des Stützenschuhs gegen die Querkraft** *(nach Vorgabe)*

$$
V_{R,d} = 12\,\mathrm{kN}
$$

**Widerstand des Stützenschuhs gegen Zug** *(nach Vorgabe)*

$$
Z_{R,d} = 20\,\mathrm{kN}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 0.8
$$

#### Form

Stütze 140 × 140 mm aus GL24h auf einer Fussplatte 180 × 180 × 15 mm, auf 20 mm Mörtel. N und V gelten an der Unterkante der Platte, N in der Achse der Stütze.

**Stirn der Stütze**

$$
A_H = b \cdot h = 140\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 19600\,\mathrm{mm}^{2}
$$

**Seite der Verteilfläche** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
a_1 = \min\left[L;\ H\right] = \min\left[500\,\mathrm{mm};\ 500\,\mathrm{mm}\right] = 0.5\,\mathrm{m}
$$

**Fläche der Fussplatte**

$$
A_{c0} = 0.032\,\mathrm{m}^{2}
$$

**Verteilfläche, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
A_{c1} = 0.25\,\mathrm{m}^{2}
$$

**Beiwert der örtlichen Pressung** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.25\,\mathrm{m}^{2}}{0.032\,\mathrm{m}^{2}}}\right]\right] = 2.778
$$

> **Annahme:** Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es verlangt.

**Druckfestigkeit des Mörtels, gerechnet wie Beton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was unter der Platte drücken darf: Beton oder Mörtel** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[2.778 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**So weit neben der Stütze drückt die Platte, elastisch** *(nach Vorgabe)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 15\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 37\,\mathrm{mm}
$$

**Fläche, die unter der Platte drückt** *(nach Vorgabe)*

$$
\begin{aligned}
  A_{eff} &= \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right] \\
  &= \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \cdot \min\left[140\,\mathrm{mm} + 2 \cdot 37\,\mathrm{mm};\ 180\,\mathrm{mm}\right] \\
  &= 32400\,\mathrm{mm}^{2}
\end{aligned}
$$

> **Annahme:** Die Stirn der Stütze ist eben gesägt und liegt ganz auf.

#### Nicht geprüft

Die Stütze selbst, auch ihr Knicken.

Wie die Stütze am Stützenschuh hängt: das steckt im Widerstand aus dem Datenblatt. Ein Blech im Holz mit Stabdübeln rechnet die Art «Schlitzblech».

Ein Stützenschuh, der die Platte vom Beton abhebt: sein Rohr oder Stab unter Druck.

Das Fundament selbst: Biegung, Durchstanzen und die Bewehrung gegen den Querzug unter der Platte.

Ermüdung, Erdbeben und Brand.

### Druck im Holz

#### Druck im Holz – GZT

**Was die Stirn auf Stahl trägt, längs der Faser gedrückt** *(SIA 265:2012, 6.9.1.3)*

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H = 0.8 \cdot 14.5\,\mathrm{N}/\mathrm{mm}^{2} \cdot 19600\,\mathrm{mm}^{2} = 227.4\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
P_{Ed} = 120\,\mathrm{kN} \quad \le \quad R_{H,d} = 227.4\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fc,\text{GZT}} = \frac{R_{H,d}}{P_{Ed}} = \frac{227.4\,\mathrm{kN}}{120\,\mathrm{kN}} = 1.89 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Druck im Holz – Wind hebt ab

Keine Einwirkung → kein Nachweis.

Massgebend: GZT (kleinster Erfüllungsgrad).

### Druck auf Mörtel und Beton

#### Druck auf Mörtel und Beton – GZT

**Was Mörtel und Beton unter dieser Fläche tragen** *(nach Vorgabe)*

$$
R_{B,d} = f_{Rd} \cdot A_{eff} = 18.57\,\mathrm{N}/\mathrm{mm}^{2} \cdot 32400\,\mathrm{mm}^{2} = 601.5\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
P_{Ed} = 120\,\mathrm{kN} \quad \le \quad R_{B,d} = 601.5\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{N,\text{GZT}} = \frac{R_{B,d}}{P_{Ed}} = \frac{601.5\,\mathrm{kN}}{120\,\mathrm{kN}} = 5.01 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Druck auf Mörtel und Beton – Wind hebt ab

Keine Einwirkung → kein Nachweis.

Massgebend: GZT (kleinster Erfüllungsgrad).

### Querkraft und Abheben am Holz

#### Querkraft und Abheben am Holz – GZT

**Querkraft gegen Widerstand**

$$
V_{Ed} = 5\,\mathrm{kN} \quad \le \quad V_{Rd} = 12\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{GZT}} = \frac{V_{Rd}}{V_{Ed}} = \frac{12\,\mathrm{kN}}{5\,\mathrm{kN}} = 2.40 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Querkraft und Abheben am Holz – Wind hebt ab

**Wie viel vom Widerstand des Produkts Querkraft und Zug zusammen brauchen** *(nach Vorgabe)*

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}} = \frac{6\,\mathrm{kN}}{12\,\mathrm{kN}} + \frac{8\,\mathrm{kN}}{20\,\mathrm{kN}} = 0.9
$$

**Querkraft und Zug zusammen**

$$
n = 0.9 \quad \le \quad 1 = 1
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{Wind hebt ab}} = \frac{1}{n} = \frac{1}{0.9} = 1.11 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Wind hebt ab (kleinster Erfüllungsgrad).

### Rahmenknoten: Träger biegesteif an Stütze

**Dicke der Kehlnähte an den Flanschen des Trägers**

$$
a_f = 6\,\mathrm{mm}
$$

**Dicke der Kehlnähte am Steg des Trägers**

$$
a_w = 4\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Längsdruckspannung in der Stütze am Knoten, bezogen auf f\_y/γ\_M1** *(SIA 263:2013, 4.6.3.1)*

$$
\eta_S = 1
$$

#### Form

IPE 300, biegesteif an den Flansch einer Stütze HEA 200 geschweisst. N, V und M gelten an der Fläche der Stütze.

**Zwischen den Achsen der Flansche des Trägers**

$$
z = h_T - t_{f,T} = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

**Was der Steg des Trägers vom Moment trägt** *(SIA 263:2013, 6.6.2.3)*

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd} = \frac{7.1\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2}}{6} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 33.5\,\mathrm{kNm}
$$

##### An jedem Flansch des Trägers

**Breite, auf der der Steg der Stütze mitträgt** *(SIA 263:2013, 4.6.2.1, Figur 10)*

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S} = 10.7\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm} = 110.7\,\mathrm{mm}
$$

**Der Steg der Stütze, bis er fliesst** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd} = 110.7\,\mathrm{mm} \cdot 6.5\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 243.3\,\mathrm{kN}
$$

**Breite, auf der der Flansch des Trägers mitträgt** *(SIA 263:2013, 4.6.2.1, Figur 10)*

$$
\begin{aligned}
  b_{f} &= \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right] \\
  &= \min\left[6.5\,\mathrm{mm} + 10 \cdot 10\,\mathrm{mm};\ 150\,\mathrm{mm};\ 200\,\mathrm{mm}\right] \\
  &= 106.5\,\mathrm{mm}
\end{aligned}
$$

**Der Flansch des Trägers, bis er fliesst** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd} = 106.5\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 385.3\,\mathrm{kN}
$$

**Beiwert für die Schlankheit des Flanschs** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right] = \min\left[\sqrt[4]{\frac{200\,\mathrm{mm} / 2}{5 \cdot 10\,\mathrm{mm}}};\ 1.25\right] = 1.189
$$

**Beiwert für die Schlankheit des Stegs** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right] = \max\left[\sqrt{\frac{60 \cdot 6.5\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}}};\ 1\right] = 1.472
$$

**Beiwert für die Länge, auf der die Kraft angreift** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right] = \min\left[1 + \frac{10.7\,\mathrm{mm}}{190\,\mathrm{mm} - 10\,\mathrm{mm}};\ 1.5\right] = 1.059
$$

**Beiwert für die Druckspannung in der Stütze** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right] = \min\left[1.5 - 1;\ 1\right] = 0.5
$$

**Der Steg der Stütze, bis er ausweicht** *(SIA 263:2013, 4.6.3.1, (15))*

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4 \\
  &= \frac{0.5 \cdot \left(6.5\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10\,\mathrm{mm}}{6.5\,\mathrm{mm}}} \cdot 1.189 \cdot 1.472 \cdot 1.059 \cdot 0.5 \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

**Auf Zug überträgt der Flansch** *(SIA 263:2013, 6.6.2.4)*

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN}\right] = 243.3\,\mathrm{kN}
$$

**Auf Druck überträgt der Flansch** *(SIA 263:2013, 6.6.2.4)*

$$
\begin{aligned}
  H_{D,Rd} &= \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right] \\
  &= \min\left[243.3\,\mathrm{kN};\ 385.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] \\
  &= 199.8\,\mathrm{kN}
\end{aligned}
$$

##### Schubfeld in der Stütze

**Schubfläche der Stütze** *(SIA 263:2013, 5.1.4.1, (41a))*

$$
A_v = 1808\,\mathrm{mm}^{2}
$$

**Was der Steg der Stütze im Schubfeld trägt** *(SIA 263:2013, 6.6.3.3, (89))*

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}} = \frac{205\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1808\,\mathrm{mm}^{2}}{1.05} = 353\,\mathrm{kN}
$$

> **Annahme:** Das Moment geht als Kräftepaar durch die Flansche, dazu trägt der Steg elastisch mit. Eine Normalkraft geht je zur Hälfte durch die Flansche, die Querkraft durch den Steg.

> **Annahme:** Die Querkraft der Stütze entlastet das Schubfeld in der Regel. Sie ist hier nicht abgezogen.

#### Nicht geprüft

Träger und Stütze selbst, auch das Moment, das die Stütze aus dem Träger bekommt.

Ein zweiter Träger auf der anderen Seite der Stütze: das Schubfeld bekommt dann beide Momente, je nach ihrer Richtung zusammen oder gegeneinander.

Ob die Flansche von Träger und Stütze seitlich gehalten sind.

Wie weit sich der Knoten verdreht: ganz starr ist er nur mit Rippen und starkem Schubfeld.

Ermüdung, Erdbeben und Brand.

> **Hinweis:** Schubfeld und Steg der Stütze sind zugleich über die Hälfte ausgenützt. Wie sich beides am selben Ort beeinflusst, ist nicht gerechnet: Rippen oder ein Stegblech schaffen Abstand.

### Biegung im Knoten

#### Biegung im Knoten – GZT

**Der schwächere der beiden Flansche**

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right] = \min\left[243.3\,\mathrm{kN};\ 199.8\,\mathrm{kN}\right] = 199.8\,\mathrm{kN}
$$

**Biegewiderstand des Knotens** *(SIA 263:2013, 6.6.2.3)*

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd} = 199.8\,\mathrm{kN} \cdot 289.3\,\mathrm{mm} + 33.5\,\mathrm{kNm} = 91.3\,\mathrm{kNm}
$$

**Moment gegen Biegewiderstand**

$$
M_{Ed} = 60\,\mathrm{kNm} \quad \le \quad M_{Rd} = 91.3\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{M,\text{GZT}} = \frac{M_{Rd}}{M_{Ed}} = \frac{91.3\,\mathrm{kNm}}{60\,\mathrm{kNm}} = 1.52 \quad \Rightarrow \quad \text{erfüllt}
$$

### Schubfeld in der Stütze

#### Schubfeld in der Stütze – GZT

**Schub im Schubfeld, ohne die Querkraft der Stütze** *(nach Vorgabe)*

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 207.4\,\mathrm{kN}
$$

**Schub gegen Schubwiderstand**

$$
V_{Kn,Ed} = 207.4\,\mathrm{kN} \quad \le \quad V_{Rd} = 353\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{VKn,\text{GZT}} = \frac{V_{Rd}}{V_{Kn,Ed}} = \frac{353\,\mathrm{kN}}{207.4\,\mathrm{kN}} = 1.70 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnaht am Flansch

#### Kehlnaht am Flansch – GZT

**Kraft im stärker belasteten Flansch** *(SIA 263:2013, 6.6.2.5)*

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2} = \frac{60\,\mathrm{kNm} - 22\,\mathrm{kNm}}{289.3\,\mathrm{mm}} + \frac{0\,\mathrm{kN}}{2} = 131.3\,\mathrm{kN}
$$

**Länge der beiden Nähte, aussen und innen am Flansch** *(SIA 263:2013, 6.3.4)*

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r = 2 \cdot 106.5\,\mathrm{mm} - 7.1\,\mathrm{mm} - 2 \cdot 15\,\mathrm{mm} = 176\,\mathrm{mm}
$$

**Kraft je Länge in den Nähten**

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f} = \frac{131.3\,\mathrm{kN}}{1 \cdot 176\,\mathrm{mm}} = 747\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a_f \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a_f \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 6\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1928\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
q_{f,Ed} = 747\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Ff,\text{GZT}} = \frac{F_{w,Rd}}{q_{f,Ed}} = \frac{1469\,\mathrm{N}/\mathrm{mm}}{747\,\mathrm{N}/\mathrm{mm}} = 1.97 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnaht am Steg

#### Kehlnaht am Steg – GZT

Die Naht trägt V und den Teil des Moments, der durch den Steg geht: 22.0 kNm von 60.0 kNm.

**Je Naht am äussersten Punkt, aus N und M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{0\,\mathrm{kN}}{2 \cdot 279\,\mathrm{mm}} + \frac{6 \cdot 22.01\,\mathrm{kNm}}{2 \cdot \left(279\,\mathrm{mm}\right)^{2}} = 851\,\mathrm{N}/\mathrm{mm}
$$

**Je Naht aus V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{80\,\mathrm{kN}}{2 \cdot 279\,\mathrm{mm}} = 144\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(851\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(144\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 863\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a_w \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a_w \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 4\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1285\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{Ed} = 863\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{979\,\mathrm{N}/\mathrm{mm}}{863\,\mathrm{N}/\mathrm{mm}} = 1.14 \quad \Rightarrow \quad \text{erfüllt}
$$

### Trägerstoss: Träger mit Laschen gestossen

**Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite**

$$
n_f = 3
$$

**Schrauben übereinander am Steg**

$$
n_w = 3
$$

**Schrauben hintereinander am Steg, auf einer Seite des Stosses**

$$
m_w = 2
$$

**Abstand der beiden Reihen am Flansch, quer zum Steg**

$$
w = 90\,\mathrm{mm}
$$

**Abstand der Schrauben am Steg übereinander**

$$
p_z = 70\,\mathrm{mm}
$$

**Abstand der Schrauben hintereinander, am Flansch und am Steg** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Fuge zwischen den beiden Trägern**

$$
g = 10\,\mathrm{mm}
$$

**Dicke der Laschen aussen am Flansch**

$$
t_L = 12\,\mathrm{mm}
$$

**Breite der Laschen aussen am Flansch**

$$
b_L = 150\,\mathrm{mm}
$$

**Dicke einer Lasche am Steg**

$$
t_S = 8\,\mathrm{mm}
$$

#### Form

IPE 300, gestossen mit Laschen an beiden Flanschen und am Steg. Je Seite des Stosses 6 Schrauben M20 8.8 an jedem Flansch und 6 am Steg.

**Länge der Laschen am Flansch**

$$
\begin{aligned}
  L_f &= 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g \\
  &= 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} + 10\,\mathrm{mm} \\
  &= 410\,\mathrm{mm}
\end{aligned}
$$

**Länge der Laschen am Steg**

$$
\begin{aligned}
  L_w &= 2 \cdot \left(m_w - 1\right) \cdot p_1 + 4 \cdot e_1 + g \\
  &= 2 \cdot \left(2 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} + 10\,\mathrm{mm} \\
  &= 290\,\mathrm{mm}
\end{aligned}
$$

**Höhe der Laschen am Steg**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1 = \left(3 - 1\right) \cdot 70\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 220\,\mathrm{mm}
$$

**Zwischen den Achsen der Flansche**

$$
z = h - t_f = 300\,\mathrm{mm} - 10.7\,\mathrm{mm} = 289.3\,\mathrm{mm}
$$

**Teil des Moments, der durch den Steg geht** *(nach Vorgabe)*

$$
\begin{aligned}
  \kappa_M &= \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2} \\
  &= \frac{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12}{7.1\,\mathrm{mm} \cdot \left(278.6\,\mathrm{mm}\right)^{3} / 12 + 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot \left(289.3\,\mathrm{mm}\right)^{2} / 2} \\
  &= 0.16
\end{aligned}
$$

**Teil der Normalkraft, der durch den Steg geht** *(nach Vorgabe)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f} = \frac{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm}}{7.1\,\mathrm{mm} \cdot 278.6\,\mathrm{mm} + 2 \cdot 150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm}} = 0.381
$$

**Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg**

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = \frac{10\,\mathrm{mm}}{2} + 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 75\,\mathrm{mm}
$$

> **Annahme:** Moment und Normalkraft verteilen sich nach der Steifigkeit auf Flansche und Steg, die Querkraft geht durch den Steg.

> **Annahme:** Die Schrauben am Steg sitzen neben der Mitte des Stosses: die Querkraft bringt ihnen dazu das Moment V · e\_S.

> **Annahme:** Auch Druck geht ganz durch die Laschen: in der Fuge berühren sich die Stücke nicht.

#### Nicht geprüft

Der Träger selbst, auch sein Kippen: der Stoss gehört dorthin, wo er seitlich gehalten oder wenig beansprucht ist.

Das Rutschen im Spiel der Löcher: der Träger knickt am Stoss etwas ab. Wo das stört, braucht es vorgespannte Schrauben, die nicht gleiten.

Biegung quer zum Steg und Torsion.

Ermüdung, Erdbeben und Brand.

### Abscheren der Schrauben

#### Abscheren der Schrauben – GZT

##### Am gezogenen Flansch

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{203.2\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 45\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 33.9\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(33.9\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 33.9\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 33.9\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### Am Steg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 70\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 44\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 28.8\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(44\,\mathrm{kN}\right)^{2} + \left(28.8\,\mathrm{kN}\right)^{2}} = 52.6\,\mathrm{kN}
$$

**Kraft je Scherfuge**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{52.6\,\mathrm{kN}}{2} = 26.3\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed,1} = 26.3\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{33.9\,\mathrm{kN}} = 2.78 \quad \Rightarrow \quad \text{erfüllt}
$$

### Lochleibung

#### Lochleibung – GZT

##### Am gezogenen Flansch

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{203.2\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 45\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 33.9\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{26550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Lasche aussen: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Lasche aussen: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{30\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Flansch des Trägers: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \\
  &= 134.9\,\mathrm{kN}
\end{aligned}
$$

**Flansch des Trägers: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{30\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \\
  &= 101.2\,\mathrm{kN}
\end{aligned}
$$

##### Am Steg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 70\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 44\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{60\,\mathrm{kN}}{6} + \frac{15.7\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{25000\,\mathrm{mm}^{2}} = 28.8\,\mathrm{kN}
$$

**Lasche am Steg: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{e_{1,S,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Kraft in einem von 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{44\,\mathrm{kN}}{2} = 22\,\mathrm{kN}
$$

**Lasche am Steg: Kraft in einem von 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{28.8\,\mathrm{kN}}{2} = 14.4\,\mathrm{kN}
$$

**Lasche am Steg: beide Richtungen zusammen**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{22\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{14.4\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2}} = 0.261
$$

**Steg des Trägers: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 89.5\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{70\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \\
  &= 132.1\,\mathrm{kN}
\end{aligned}
$$

**Steg des Trägers: beide Richtungen zusammen**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{44\,\mathrm{kN}}{89.5\,\mathrm{kN}}\right)^{2} + \left(\frac{28.8\,\mathrm{kN}}{132.1\,\mathrm{kN}}\right)^{2}} = 0.537
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.537} = 1.86 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

#### Riss durch die Löcher – GZT

##### Am gezogenen Flansch

**Lasche aussen: der volle Querschnitt fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{1800\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 608.6\,\mathrm{kN}
$$

**Lasche aussen: Riss durch die ersten beiden Schrauben**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(150\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1272\,\mathrm{mm}^{2}
\end{aligned}
$$

**Lasche aussen: Riss durch die ersten beiden Schrauben** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1272\,\mathrm{mm}^{2}}{1.25} = 467.1\,\mathrm{kN}
$$

**Lasche aussen: die Streifen neben den Schrauben reissen aus**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(60\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 456\,\mathrm{mm}^{2}
$$

**Lasche aussen: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Lasche aussen: die Streifen neben den Schrauben reissen aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 456\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 797.1\,\mathrm{kN}
\end{aligned}
$$

**Lasche aussen: das Stück zwischen den Schrauben reisst aus**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Lasche aussen: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Lasche aussen: das Stück zwischen den Schrauben reisst aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Flansch des Trägers: die Streifen neben den Schrauben reissen aus**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(60\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 10.7\,\mathrm{mm} = 407\,\mathrm{mm}^{2}
$$

**Flansch des Trägers: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} = 3424\,\mathrm{mm}^{2}
$$

**Flansch des Trägers: die Streifen neben den Schrauben reissen aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 407\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3424\,\mathrm{mm}^{2}}{1.25} \\
  &= 710.7\,\mathrm{kN}
\end{aligned}
$$

##### Am Steg

**Lasche am Steg: Kraft in einem von 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{60\,\mathrm{kN}}{2} = 30\,\mathrm{kN}
$$

**Lasche am Steg: Schub durch die Lochreihe**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(220\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 1232\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1232\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 261.2\,\mathrm{kN}
$$

**Lasche am Steg: ein Block reisst aus, unter V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 180\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1440\,\mathrm{mm}^{2}
$$

**Lasche am Steg: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1440\,\mathrm{mm}^{2}}{1.25} \\
  &= 432.9\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Widerstandsmoment ohne die Löcher, alle 2 zusammen**

$$
W_{net} = 97.3\,\mathrm{cm}^{3}
$$

**Lasche am Steg: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 97.3\,\mathrm{cm}^{3}}{1.25} = 35.74\,\mathrm{kNm}
$$

**Steg des Trägers: Schub durch die Lochreihe**

$$
\begin{aligned}
  A_{v,w,v} &= \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w \\
  &= \left(278.6\,\mathrm{mm} - 3 \cdot 22\,\mathrm{mm}\right) \cdot 7.1\,\mathrm{mm} \\
  &= 1509\,\mathrm{mm}^{2}
\end{aligned}
$$

**Steg des Trägers: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1509\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 320\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{M_{Rd,net}}{M_{Ed}} = \frac{35.74\,\mathrm{kNm}}{15.7\,\mathrm{kNm}} = 2.28 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

#### Spannung im Blech – GZT

##### In den beiden Laschen am Steg

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{0\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 11.2\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} = 86.8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{60\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 220\,\mathrm{mm}} = 17\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(86.8\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(17\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 91.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 91.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{91.7\,\mathrm{N}/\mathrm{mm}^{2}} = 3.69 \quad \Rightarrow \quad \text{erfüllt}
$$

### Zug im Flansch am Stoss

#### Zug im Flansch am Stoss – GZT

**Moment am äussersten Loch, höchstens**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 70\,\mathrm{kNm} + 60\,\mathrm{kN} \cdot 165\,\mathrm{mm} = 79.9\,\mathrm{kNm}
$$

**Kraft im gezogenen Flansch** *(nach Vorgabe)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 79.9\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 232\,\mathrm{kN}
$$

**Der volle Flansch fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{150\,\mathrm{mm} \cdot 10.7\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 542.6\,\mathrm{kN}
$$

**Flansch ohne die Löcher**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(150\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 10.7\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**Der Flansch reisst durch die Löcher** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{1.25} = 416.5\,\mathrm{kN}
$$

**Kraft im Flansch gegen Widerstand**

$$
F_{f,Ed} = 232\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 416.5\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Nf,\text{GZT}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{416.5\,\mathrm{kN}}{232\,\mathrm{kN}} = 1.80 \quad \Rightarrow \quad \text{erfüllt}
$$

### Druck in den Laschen

#### Druck in den Laschen – GZT

##### In der Lasche aussen

**Kraft im gedrückten Flansch** *(nach Vorgabe)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} = \frac{\left(1 - 0.16\right) \cdot 70\,\mathrm{kNm}}{289.3\,\mathrm{mm}} = 203.2\,\mathrm{kN}
$$

**Druckspannung in der Lasche**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{203.2\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 150\,\mathrm{mm}} = 112.9\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bezogene Schlankheit zwischen den Schrauben** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.34
$$

**Abminderung nach der Knickspannungskurve c** *(SIA 263:2013, 4.5.1.4, (8); Tabelle 8)*

$$
\chi_{L} = 0.929
$$

**Druckspannung, bei der sie knickt** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.929 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 314\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druckspannung gegen Knickspannung**

$$
\sigma_{L,Ed} = 112.9\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 314\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In den Laschen am Steg

**Grösste Druckspannung in den beiden Laschen**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 11.2\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} \\
  &= 86.8\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Bezogene Schlankheit zwischen den Schrauben** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 90\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.51
$$

**Abminderung nach der Knickspannungskurve c** *(SIA 263:2013, 4.5.1.4, (8); Tabelle 8)*

$$
\chi_{S} = 0.837
$$

**Druckspannung, bei der sie knickt** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.837 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 283.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druckspannung gegen Knickspannung**

$$
\sigma_{S,Ed} = 86.8\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 283.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{NL,\text{GZT}} = \frac{\sigma_{L,Rd}}{\sigma_{L,Ed}} = \frac{314\,\mathrm{N}/\mathrm{mm}^{2}}{112.9\,\mathrm{N}/\mathrm{mm}^{2}} = 2.78 \quad \Rightarrow \quad \text{erfüllt}
$$

### Stützenstoss: Stütze mit Kontakt gestossen

**Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite**

$$
n_f = 3
$$

**Schrauben übereinander am Steg**

$$
n_w = 2
$$

**Schrauben hintereinander am Steg, auf einer Seite des Stosses**

$$
m_w = 2
$$

**Abstand der beiden Reihen am Flansch, quer zum Steg**

$$
w = 110\,\mathrm{mm}
$$

**Abstand der Schrauben am Steg übereinander**

$$
p_z = 50\,\mathrm{mm}
$$

**Abstand der Schrauben hintereinander, am Flansch und am Steg** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
p_1 = 60\,\mathrm{mm}
$$

**Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten** *(SIA 263:2013, 6.2.6.2, Tabelle 17)*

$$
e_1 = 40\,\mathrm{mm}
$$

**Dicke der Laschen aussen am Flansch**

$$
t_L = 12\,\mathrm{mm}
$$

**Breite der Laschen aussen am Flansch**

$$
b_L = 200\,\mathrm{mm}
$$

**Dicke einer Lasche am Steg**

$$
t_S = 8\,\mathrm{mm}
$$

#### Form

HEB 200, gestossen mit Laschen an beiden Flanschen und am Steg. Je Seite des Stosses 6 Schrauben M20 8.8 an jedem Flansch und 4 am Steg.

**Länge der Laschen am Flansch**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 = 2 \cdot \left(3 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} = 400\,\mathrm{mm}
$$

**Länge der Laschen am Steg**

$$
L_w = 2 \cdot \left(m_w - 1\right) \cdot p_1 + 4 \cdot e_1 = 2 \cdot \left(2 - 1\right) \cdot 60\,\mathrm{mm} + 4 \cdot 40\,\mathrm{mm} = 280\,\mathrm{mm}
$$

**Höhe der Laschen am Steg**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1 = \left(2 - 1\right) \cdot 50\,\mathrm{mm} + 2 \cdot 40\,\mathrm{mm} = 130\,\mathrm{mm}
$$

**Zwischen den Achsen der Flansche**

$$
z = h - t_f = 200\,\mathrm{mm} - 15\,\mathrm{mm} = 185\,\mathrm{mm}
$$

**Teil des Moments, der durch den Steg geht** *(nach Vorgabe)*

$$
\begin{aligned}
  \kappa_M &= \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2} \\
  &= \frac{9\,\mathrm{mm} \cdot \left(170\,\mathrm{mm}\right)^{3} / 12}{9\,\mathrm{mm} \cdot \left(170\,\mathrm{mm}\right)^{3} / 12 + 200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot \left(185\,\mathrm{mm}\right)^{2} / 2} \\
  &= 0.067
\end{aligned}
$$

**Teil der Normalkraft, der durch den Steg geht** *(nach Vorgabe)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f} = \frac{9\,\mathrm{mm} \cdot 170\,\mathrm{mm}}{9\,\mathrm{mm} \cdot 170\,\mathrm{mm} + 2 \cdot 200\,\mathrm{mm} \cdot 15\,\mathrm{mm}} = 0.203
$$

**Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg**

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2} = 40\,\mathrm{mm} + \frac{\left(2 - 1\right) \cdot 60\,\mathrm{mm}}{2} = 70\,\mathrm{mm}
$$

> **Annahme:** Moment und Normalkraft verteilen sich nach der Steifigkeit auf Flansche und Steg, die Querkraft geht durch den Steg.

> **Annahme:** Die Schrauben am Steg sitzen neben der Mitte des Stosses: die Querkraft bringt ihnen dazu das Moment V · e\_S.

> **Annahme:** Druck geht durch die Fuge, von Stück zu Stück. Das ist nur dort erlaubt, wo die Stütze gleich neben dem Stoss seitlich gehalten ist, und mit ebenen Enden.

> **Annahme:** Die Laschen tragen das ganze Moment, als gäbe es keinen Druck, der es entlastet. Quer halten sie in jeder Richtung mindestens 2.5 % des Drucks.

#### Nicht geprüft

Ob die Enden eben genug sind und sich beim Bauen nicht verschieben: das gehört in die Pläne und in die Kontrolle.

Die Stütze selbst, auch ihr Knicken: M und N im Stoss sind die Werte aus der Rechnung, die es enthält, mit dem Moment aus der Verformung.

Das Rutschen im Spiel der Löcher: die Stütze knickt am Stoss etwas ab. Wo das stört, braucht es vorgespannte Schrauben, die nicht gleiten.

Biegung quer zum Steg und Torsion.

Ermüdung, Erdbeben und Brand.

### Abscheren der Schrauben

#### Abscheren der Schrauben – GZT

##### Am gezogenen Flansch

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{126.1\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 22.7\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{10\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 3.5\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(22.7\,\mathrm{kN}\right)^{2} + \left(3.5\,\mathrm{kN}\right)^{2}} = 23\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 23\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### Am Steg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.6\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 20.1\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(12.6\,\mathrm{kN}\right)^{2} + \left(20.1\,\mathrm{kN}\right)^{2}} = 23.7\,\mathrm{kN}
$$

**Kraft je Scherfuge**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{23.7\,\mathrm{kN}}{2} = 11.9\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed,1} = 11.9\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{GZT}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{23\,\mathrm{kN}} = 4.10 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Abscheren der Schrauben – Wind hebt ab

##### Am gezogenen Flansch

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{99.6\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 16.6\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(16.6\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 16.6\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed} = 16.6\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

##### Am Steg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{12.2\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.9\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 16.8\,\mathrm{kN}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(12.9\,\mathrm{kN}\right)^{2} + \left(16.8\,\mathrm{kN}\right)^{2}} = 21.2\,\mathrm{kN}
$$

**Kraft je Scherfuge**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m} = \frac{21.2\,\mathrm{kN}}{2} = 10.6\,\mathrm{kN}
$$

**Zugfestigkeit der Schraube, Klasse 8.8** *(SIA 263:2013, 3.4.2, Tabelle 2)*

$$
f_{ub} = 800\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannungsquerschnitt M20** *(ISO 898-1)*

$$
A_s = 245\,\mathrm{mm}^{2}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}} = 0.6 \cdot \frac{800\,\mathrm{N}/\mathrm{mm}^{2} \cdot 245\,\mathrm{mm}^{2}}{1.25} = 94.1\,\mathrm{kN}
$$

**Schraubenkraft gegen Scherwiderstand**

$$
F_{v,Ed,1} = 10.6\,\mathrm{kN} \quad \le \quad F_{v,Rd} = 94.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fv,\text{Wind hebt ab}} = \frac{F_{v,Rd}}{F_{v,Ed}} = \frac{94.1\,\mathrm{kN}}{16.6\,\mathrm{kN}} = 5.67 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT (kleinster Erfüllungsgrad).

### Lochleibung

#### Lochleibung – GZT

##### Am gezogenen Flansch

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{126.1\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 22.7\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{10\,\mathrm{kN}}{6} + \frac{1\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 3.5\,\mathrm{kN}
$$

**Lasche aussen: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Lasche aussen: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 170.2\,\mathrm{kN}
\end{aligned}
$$

**Lasche aussen: beide Richtungen zusammen**

$$
\eta_L = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,L,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,L,z}}\right)^{2}} = \sqrt{\left(\frac{22.7\,\mathrm{kN}}{151.3\,\mathrm{kN}}\right)^{2} + \left(\frac{3.5\,\mathrm{kN}}{170.2\,\mathrm{kN}}\right)^{2}} = 0.151
$$

**Flansch der Stütze: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 189.2\,\mathrm{kN}
\end{aligned}
$$

**Flansch der Stütze: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 212.8\,\mathrm{kN}
\end{aligned}
$$

**Flansch der Stütze: beide Richtungen zusammen**

$$
\eta_f = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,f,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,f,z}}\right)^{2}} = \sqrt{\left(\frac{22.7\,\mathrm{kN}}{189.2\,\mathrm{kN}}\right)^{2} + \left(\frac{3.5\,\mathrm{kN}}{212.8\,\mathrm{kN}}\right)^{2}} = 0.121
$$

##### Am Steg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.6\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{3.07\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 20.1\,\mathrm{kN}
$$

**Lasche am Steg: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{p_{1,S,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 98.4\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Kraft in einem von 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{12.6\,\mathrm{kN}}{2} = 6.3\,\mathrm{kN}
$$

**Lasche am Steg: Kraft in einem von 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{20.1\,\mathrm{kN}}{2} = 10.1\,\mathrm{kN}
$$

**Lasche am Steg: beide Richtungen zusammen**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{6.3\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{10.1\,\mathrm{kN}}{98.4\,\mathrm{kN}}\right)^{2}} = 0.12
$$

**Steg der Stütze: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Steg der Stütze: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 110.7\,\mathrm{kN}
\end{aligned}
$$

**Steg der Stütze: beide Richtungen zusammen**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{12.6\,\mathrm{kN}}{113.5\,\mathrm{kN}}\right)^{2} + \left(\frac{20.1\,\mathrm{kN}}{110.7\,\mathrm{kN}}\right)^{2}} = 0.213
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{1}{\eta_w} = \frac{1}{0.213} = 4.69 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Lochleibung – Wind hebt ab

##### Am gezogenen Flansch

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{99.6\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 55\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 16.6\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{6} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{32550\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Lasche aussen: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,x} &= 0.85 \cdot \frac{e_{1,L,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 151.3\,\mathrm{kN}
\end{aligned}
$$

**Lasche aussen: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,L,z} &= 0.85 \cdot \frac{e_{1,L,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_L \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 12\,\mathrm{mm} \\
  &= 170.2\,\mathrm{kN}
\end{aligned}
$$

**Flansch der Stütze: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,x} &= 0.85 \cdot \frac{e_{1,f,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 189.2\,\mathrm{kN}
\end{aligned}
$$

**Flansch der Stütze: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,f,z} &= 0.85 \cdot \frac{e_{1,f,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_f \\
  &= 0.85 \cdot \frac{45\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 15\,\mathrm{mm} \\
  &= 212.8\,\mathrm{kN}
\end{aligned}
$$

##### Am Steg

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{12.2\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 25\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 12.9\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{20\,\mathrm{kN}}{4} + \frac{2.4\,\mathrm{kNm} \cdot 30\,\mathrm{mm}}{6100\,\mathrm{mm}^{2}} = 16.8\,\mathrm{kN}
$$

**Lasche am Steg: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,x} &= 0.85 \cdot \frac{e_{1,S,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 100.9\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,S,z} &= 0.85 \cdot \frac{p_{1,S,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_S \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 8\,\mathrm{mm} \\
  &= 98.4\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Kraft in einem von 2**

$$
F_{x,Ed,S} = \frac{F_{x,Ed}}{m} = \frac{12.9\,\mathrm{kN}}{2} = 6.5\,\mathrm{kN}
$$

**Lasche am Steg: Kraft in einem von 2**

$$
F_{z,Ed,S} = \frac{F_{z,Ed}}{m} = \frac{16.8\,\mathrm{kN}}{2} = 8.4\,\mathrm{kN}
$$

**Lasche am Steg: beide Richtungen zusammen**

$$
\eta_S = \sqrt{\left(\frac{F_{x,Ed,S}}{F_{b,Rd,S,x}}\right)^{2} + \left(\frac{F_{z,Ed,S}}{F_{b,Rd,S,z}}\right)^{2}} = \sqrt{\left(\frac{6.5\,\mathrm{kN}}{100.9\,\mathrm{kN}}\right)^{2} + \left(\frac{8.4\,\mathrm{kN}}{98.4\,\mathrm{kN}}\right)^{2}} = 0.107
$$

**Steg der Stütze: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,x} &= 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{40\,\mathrm{mm}}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 113.5\,\mathrm{kN}
\end{aligned}
$$

**Steg der Stütze: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,w,z} &= 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w \\
  &= 0.85 \cdot \frac{50\,\mathrm{mm} - 22\,\mathrm{mm} / 2}{22\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 20\,\mathrm{mm} \cdot 9\,\mathrm{mm} \\
  &= 110.7\,\mathrm{kN}
\end{aligned}
$$

**Steg der Stütze: beide Richtungen zusammen**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}} = \sqrt{\left(\frac{12.9\,\mathrm{kN}}{113.5\,\mathrm{kN}}\right)^{2} + \left(\frac{16.8\,\mathrm{kN}}{110.7\,\mathrm{kN}}\right)^{2}} = 0.19
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{Wind hebt ab}} = \frac{1}{\eta_w} = \frac{1}{0.19} = 5.27 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT (kleinster Erfüllungsgrad).

### Riss durch die Löcher

#### Riss durch die Löcher – GZT

##### Am gezogenen Flansch

**Lasche aussen: Schub durch die Lochreihe**

$$
A_{v,L,v} = \left(l_{v,L,v} - n_{v,L,v} \cdot d_0\right) \cdot t_L = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1872\,\mathrm{mm}^{2}
$$

**Lasche aussen: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,L,v} = \frac{0.9 \cdot f_u \cdot A_{v,L,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 396.9\,\mathrm{kN}
$$

**Lasche aussen: der volle Querschnitt fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{2400\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 811.4\,\mathrm{kN}
$$

**Lasche aussen: Riss durch die ersten beiden Schrauben**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1872\,\mathrm{mm}^{2}
\end{aligned}
$$

**Lasche aussen: Riss durch die ersten beiden Schrauben** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{1.25} = 687.4\,\mathrm{kN}
$$

**Lasche aussen: die Streifen neben den Schrauben reissen aus**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Lasche aussen: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Lasche aussen: die Streifen neben den Schrauben reissen aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Lasche aussen: das Stück zwischen den Schrauben reisst aus**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(110\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1056\,\mathrm{mm}^{2}
$$

**Lasche aussen: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Lasche aussen: das Stück zwischen den Schrauben reisst aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1056\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 1017.4\,\mathrm{kN}
\end{aligned}
$$

**Beide zusammen, linear**

$$
\eta_{L,net} = \frac{V_{Ed}}{V_{Rd,L,v}} + \frac{N_{Ed}}{N_{Rd,L,net}} = \frac{10\,\mathrm{kN}}{396.9\,\mathrm{kN}} + \frac{126.1\,\mathrm{kN}}{687.4\,\mathrm{kN}} = 0.209
$$

**Flansch der Stütze: Schub durch die Lochreihe**

$$
A_{v,f,v} = \left(l_{v,f,v} - n_{v,f,v} \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**Flansch der Stütze: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,f,v} = \frac{0.9 \cdot f_u \cdot A_{v,f,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 496.1\,\mathrm{kN}
$$

**Flansch der Stütze: die Streifen neben den Schrauben reissen aus**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 1020\,\mathrm{mm}^{2}
$$

**Flansch der Stütze: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 15\,\mathrm{mm} = 4800\,\mathrm{mm}^{2}
$$

**Flansch der Stütze: die Streifen neben den Schrauben reissen aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1020\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4800\,\mathrm{mm}^{2}}{1.25} \\
  &= 1161.6\,\mathrm{kN}
\end{aligned}
$$

**Beide zusammen, linear**

$$
\eta_{f,net} = \frac{V_{Ed}}{V_{Rd,f,v}} + \frac{N_{Ed}}{R_{Rd,f,b}} = \frac{10\,\mathrm{kN}}{496.1\,\mathrm{kN}} + \frac{126.1\,\mathrm{kN}}{1161.6\,\mathrm{kN}} = 0.129
$$

##### Am Steg

**Lasche am Steg: Kraft in einem von 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{20\,\mathrm{kN}}{2} = 10\,\mathrm{kN}
$$

**Lasche am Steg: Schub durch die Lochreihe**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(130\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 688\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 688\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 145.9\,\mathrm{kN}
$$

**Lasche am Steg: ein Block reisst aus, unter V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 90\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 720\,\mathrm{mm}^{2}
$$

**Lasche am Steg: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 720\,\mathrm{mm}^{2}}{1.25} \\
  &= 314.9\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Widerstandsmoment ohne die Löcher, alle 2 zusammen**

$$
W_{net} = 37.9\,\mathrm{cm}^{3}
$$

**Lasche am Steg: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 37.9\,\mathrm{cm}^{3}}{1.25} = 13.9\,\mathrm{kNm}
$$

**Steg der Stütze: Schub durch die Lochreihe**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w = \left(170\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**Steg der Stütze: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 240.4\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{M_{Rd,net}}{M_{Ed}} = \frac{13.9\,\mathrm{kNm}}{3.07\,\mathrm{kNm}} = 4.52 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Riss durch die Löcher – Wind hebt ab

##### Am gezogenen Flansch

**Lasche aussen: der volle Querschnitt fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,L,pl} = \frac{A_{L} \cdot f_y}{\gamma_{M1}} = \frac{2400\,\mathrm{mm}^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 811.4\,\mathrm{kN}
$$

**Lasche aussen: Riss durch die ersten beiden Schrauben**

$$
\begin{aligned}
  A_{t,L,net} &= \left(l_{t,L,net} - n_{t,L,net} \cdot d_0\right) \cdot t_L \\
  &= \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} \\
  &= 1872\,\mathrm{mm}^{2}
\end{aligned}
$$

**Lasche aussen: Riss durch die ersten beiden Schrauben** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,L,net} = \frac{0.9 \cdot f_u \cdot A_{t,L,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1872\,\mathrm{mm}^{2}}{1.25} = 687.4\,\mathrm{kN}
$$

**Lasche aussen: die Streifen neben den Schrauben reissen aus**

$$
A_{t,L,b} = \left(l_{t,L,b} - n_{t,L,b} \cdot d_0\right) \cdot t_L = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 816\,\mathrm{mm}^{2}
$$

**Lasche aussen: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,L,b} = l_{v,L,b} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Lasche aussen: die Streifen neben den Schrauben reissen aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,b} &= \frac{0.9 \cdot f_u \cdot A_{t,L,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 816\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 929.3\,\mathrm{kN}
\end{aligned}
$$

**Lasche aussen: das Stück zwischen den Schrauben reisst aus**

$$
A_{t,L,m} = \left(l_{t,L,m} - n_{t,L,m} \cdot d_0\right) \cdot t_L = \left(110\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 12\,\mathrm{mm} = 1056\,\mathrm{mm}^{2}
$$

**Lasche aussen: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,L,m} = l_{v,L,m} \cdot t_L = 320\,\mathrm{mm} \cdot 12\,\mathrm{mm} = 3840\,\mathrm{mm}^{2}
$$

**Lasche aussen: das Stück zwischen den Schrauben reisst aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,L,m} &= \frac{0.9 \cdot f_u \cdot A_{t,L,m} + \frac{f_y}{\sqrt{3}} \cdot A_{v,L,m}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1056\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 3840\,\mathrm{mm}^{2}}{1.25} \\
  &= 1017.4\,\mathrm{kN}
\end{aligned}
$$

**Flansch der Stütze: die Streifen neben den Schrauben reissen aus**

$$
A_{t,f,b} = \left(l_{t,f,b} - n_{t,f,b} \cdot d_0\right) \cdot t_f = \left(90\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 1020\,\mathrm{mm}^{2}
$$

**Flansch der Stütze: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,f,b} = l_{v,f,b} \cdot t_f = 320\,\mathrm{mm} \cdot 15\,\mathrm{mm} = 4800\,\mathrm{mm}^{2}
$$

**Flansch der Stütze: die Streifen neben den Schrauben reissen aus** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,f,b} &= \frac{0.9 \cdot f_u \cdot A_{t,f,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,f,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1020\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 4800\,\mathrm{mm}^{2}}{1.25} \\
  &= 1161.6\,\mathrm{kN}
\end{aligned}
$$

##### Am Steg

**Lasche am Steg: Kraft in einem von 2**

$$
F_{V,Ed,S} = \frac{V_{Ed}}{m} = \frac{20\,\mathrm{kN}}{2} = 10\,\mathrm{kN}
$$

**Lasche am Steg: Schub durch die Lochreihe**

$$
A_{v,S,v} = \left(l_{v,S,v} - n_{v,S,v} \cdot d_0\right) \cdot t_S = \left(130\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 688\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,S,v} = \frac{0.9 \cdot f_u \cdot A_{v,S,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 688\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 145.9\,\mathrm{kN}
$$

**Lasche am Steg: ein Block reisst aus, unter V**

$$
A_{t,S,b} = \left(l_{t,S,b} - n_{t,S,b} \cdot d_0\right) \cdot t_S = \left(100\,\mathrm{mm} - 1.5 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 536\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,S,b} = l_{v,S,b} \cdot t_S = 90\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 720\,\mathrm{mm}^{2}
$$

**Lasche am Steg: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,b} &= \frac{0.9 \cdot f_u \cdot A_{t,S,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,b}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 536\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 720\,\mathrm{mm}^{2}}{1.25} \\
  &= 314.9\,\mathrm{kN}
\end{aligned}
$$

**Lasche am Steg: Kraft in einem von 2**

$$
F_{N,Ed,S} = \frac{N_{Ed}}{m} = \frac{12.2\,\mathrm{kN}}{2} = 6.1\,\mathrm{kN}
$$

**Lasche am Steg: ein Block reisst aus, unter Zug**

$$
A_{t,S,N} = \left(l_{t,S,N} - n_{t,S,N} \cdot d_0\right) \cdot t_S = \left(50\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 8\,\mathrm{mm} = 224\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,S,N} = l_{v,S,N} \cdot t_S = 200\,\mathrm{mm} \cdot 8\,\mathrm{mm} = 1600\,\mathrm{mm}^{2}
$$

**Lasche am Steg: ein Block reisst aus, unter Zug** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,S,N} &= \frac{0.9 \cdot f_u \cdot A_{t,S,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,S,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 224\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1600\,\mathrm{mm}^{2}}{1.25} \\
  &= 344.6\,\mathrm{kN}
\end{aligned}
$$

**Beide zusammen, linear**

$$
\eta_{S,net} = \frac{F_{V,Ed,S}}{V_{Rd,S,v}} + \frac{F_{N,Ed,S}}{R_{Rd,S,N}} = \frac{10\,\mathrm{kN}}{145.9\,\mathrm{kN}} + \frac{6.1\,\mathrm{kN}}{344.6\,\mathrm{kN}} = 0.086
$$

**Lasche am Steg: Fläche ohne die Löcher, alle 2 zusammen**

$$
A_{net} = 1376\,\mathrm{mm}^{2}
$$

**Lasche am Steg: Zug in der Lochreihe** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1376\,\mathrm{mm}^{2}}{1.25} = 505.3\,\mathrm{kN}
$$

**Lasche am Steg: Widerstandsmoment ohne die Löcher, alle 2 zusammen**

$$
W_{net} = 37.9\,\mathrm{cm}^{3}
$$

**Lasche am Steg: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 37.9\,\mathrm{cm}^{3}}{1.25} = 13.9\,\mathrm{kNm}
$$

**Beide zusammen, linear**

$$
\eta_{S,M} = \frac{N_{Ed}}{N_{Rd,net}} + \frac{M_{Ed}}{M_{Rd,net}} = \frac{12.2\,\mathrm{kN}}{505.3\,\mathrm{kN}} + \frac{2.4\,\mathrm{kNm}}{13.9\,\mathrm{kNm}} = 0.197
$$

**Steg der Stütze: Schub durch die Lochreihe**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w = \left(170\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 1134\,\mathrm{mm}^{2}
$$

**Steg der Stütze: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1134\,\mathrm{mm}^{2}}{\sqrt{3} \cdot 1.25} = 240.4\,\mathrm{kN}
$$

**Steg der Stütze: ein Block reisst aus, unter Zug**

$$
A_{t,w,N} = \left(l_{t,w,N} - n_{t,w,N} \cdot d_0\right) \cdot t_w = \left(50\,\mathrm{mm} - 1 \cdot 22\,\mathrm{mm}\right) \cdot 9\,\mathrm{mm} = 252\,\mathrm{mm}^{2}
$$

**Steg der Stütze: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,w,N} = l_{v,w,N} \cdot t_w = 200\,\mathrm{mm} \cdot 9\,\mathrm{mm} = 1800\,\mathrm{mm}^{2}
$$

**Steg der Stütze: ein Block reisst aus, unter Zug** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,w,N} &= \frac{0.9 \cdot f_u \cdot A_{t,w,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 252\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 1800\,\mathrm{mm}^{2}}{1.25} \\
  &= 387.7\,\mathrm{kN}
\end{aligned}
$$

**Beide zusammen, linear**

$$
\eta_{w,net} = \frac{V_{Ed}}{V_{Rd,w,v}} + \frac{N_{Ed}}{R_{Rd,w,N}} = \frac{20\,\mathrm{kN}}{240.4\,\mathrm{kN}} + \frac{12.2\,\mathrm{kN}}{387.7\,\mathrm{kN}} = 0.115
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{Wind hebt ab}} = \frac{1}{\eta_{S,M}} = \frac{1}{0.197} = 5.07 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT (kleinster Erfüllungsgrad).

### Spannung im Blech

#### Spannung im Blech – GZT

##### In den beiden Laschen am Steg

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{0\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1.67\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} = 37.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{20\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} = 9.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(37.1\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(9.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 40.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 40.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In der Lasche aussen

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot b_L} + \frac{6 \cdot M_{Ed}}{t \cdot \left(b_L\right)^{2}} = \frac{126.1\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{12\,\mathrm{mm} \cdot \left(200\,\mathrm{mm}\right)^{2}} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot b_L} = \frac{10\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 4.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(52.5\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(4.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 53\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 53\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{53\,\mathrm{N}/\mathrm{mm}^{2}} = 6.38 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Spannung im Blech – Wind hebt ab

##### In den beiden Laschen am Steg

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_S} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_S\right)^{2}} = \frac{12.2\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1\,\mathrm{kNm}}{16\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} = 28.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_S} = \frac{20\,\mathrm{kN}}{16\,\mathrm{mm} \cdot 130\,\mathrm{mm}} = 9.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(28.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(9.6\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 32.7\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 32.7\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{Wind hebt ab}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{32.7\,\mathrm{N}/\mathrm{mm}^{2}} = 10.34 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT (kleinster Erfüllungsgrad).

### Zug im Flansch am Stoss

#### Zug im Flansch am Stoss – GZT

**Moment am äussersten Loch, höchstens**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 25\,\mathrm{kNm} + 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} = 28.2\,\mathrm{kNm}
$$

**Kraft im gezogenen Flansch** *(nach Vorgabe)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} = \frac{\left(1 - 0.067\right) \cdot 28.2\,\mathrm{kNm}}{185\,\mathrm{mm}} = 142.2\,\mathrm{kN}
$$

**Der volle Flansch fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 1014.3\,\mathrm{kN}
$$

**Flansch ohne die Löcher**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**Der Flansch reisst durch die Löcher** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{1.25} = 859.2\,\mathrm{kN}
$$

**Kraft im Flansch gegen Widerstand**

$$
F_{f,Ed} = 142.2\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 859.2\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Nf,\text{GZT}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{859.2\,\mathrm{kN}}{142.2\,\mathrm{kN}} = 6.04 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Zug im Flansch am Stoss – Wind hebt ab

**Moment am äussersten Loch, höchstens**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a = 15\,\mathrm{kNm} + 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} = 18.2\,\mathrm{kNm}
$$

**Kraft im gezogenen Flansch** *(nach Vorgabe)*

$$
\begin{aligned}
  F_{f,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 18.2\,\mathrm{kNm}}{185\,\mathrm{mm}} + \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 115.7\,\mathrm{kN}
\end{aligned}
$$

**Der volle Flansch fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}} = \frac{200\,\mathrm{mm} \cdot 15\,\mathrm{mm} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} = 1014.3\,\mathrm{kN}
$$

**Flansch ohne die Löcher**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f = \left(200\,\mathrm{mm} - 2 \cdot 22\,\mathrm{mm}\right) \cdot 15\,\mathrm{mm} = 2340\,\mathrm{mm}^{2}
$$

**Der Flansch reisst durch die Löcher** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{f,net,Rd} = \frac{0.9 \cdot f_u \cdot A_{f,net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 2340\,\mathrm{mm}^{2}}{1.25} = 859.2\,\mathrm{kN}
$$

**Kraft im Flansch gegen Widerstand**

$$
F_{f,Ed} = 115.7\,\mathrm{kN} \quad \le \quad N_{f,net,Rd} = 859.2\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Nf,\text{Wind hebt ab}} = \frac{N_{f,net,Rd}}{F_{f,Ed}} = \frac{859.2\,\mathrm{kN}}{115.7\,\mathrm{kN}} = 7.43 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT (kleinster Erfüllungsgrad).

### Druck in den Laschen

#### Druck in den Laschen – GZT

##### In der Lasche aussen

**Kraft im gedrückten Flansch** *(nach Vorgabe)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} = \frac{\left(1 - 0.067\right) \cdot 25\,\mathrm{kNm}}{185\,\mathrm{mm}} = 126.1\,\mathrm{kN}
$$

**Druckspannung in der Lasche**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{126.1\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bezogene Schlankheit zwischen den Schrauben** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.302
$$

**Abminderung nach der Knickspannungskurve c** *(SIA 263:2013, 4.5.1.4, (8); Tabelle 8)*

$$
\chi_{L} = 0.948
$$

**Druckspannung, bei der sie knickt** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.948 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druckspannung gegen Knickspannung**

$$
\sigma_{L,Ed} = 52.5\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In den Laschen am Steg

**Grösste Druckspannung in den beiden Laschen**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1.67\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} \\
  &= 37.1\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Bezogene Schlankheit zwischen den Schrauben** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.453
$$

**Abminderung nach der Knickspannungskurve c** *(SIA 263:2013, 4.5.1.4, (8); Tabelle 8)*

$$
\chi_{S} = 0.869
$$

**Druckspannung, bei der sie knickt** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.869 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druckspannung gegen Knickspannung**

$$
\sigma_{S,Ed} = 37.1\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{NL,\text{GZT}} = \frac{\sigma_{L,Rd}}{\sigma_{L,Ed}} = \frac{320.5\,\mathrm{N}/\mathrm{mm}^{2}}{52.5\,\mathrm{N}/\mathrm{mm}^{2}} = 6.10 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Druck in den Laschen – Wind hebt ab

##### In der Lasche aussen

**Kraft im gedrückten Flansch** *(nach Vorgabe)*

$$
\begin{aligned}
  F_{D,Ed} &= \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2} \\
  &= \frac{\left(1 - 0.067\right) \cdot 15\,\mathrm{kNm}}{185\,\mathrm{mm}} - \frac{\left(1 - 0.203\right) \cdot 60\,\mathrm{kN}}{2} \\
  &= 51.7\,\mathrm{kN}
\end{aligned}
$$

**Druckspannung in der Lasche**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}} = \frac{51.7\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 200\,\mathrm{mm}} = 21.6\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Bezogene Schlankheit zwischen den Schrauben** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 12\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.302
$$

**Abminderung nach der Knickspannungskurve c** *(SIA 263:2013, 4.5.1.4, (8); Tabelle 8)*

$$
\chi_{L} = 0.948
$$

**Druckspannung, bei der sie knickt** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd} = 0.948 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druckspannung gegen Knickspannung**

$$
\sigma_{L,Ed} = 21.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}
$$

##### In den Laschen am Steg

**Grösste Druckspannung in den beiden Laschen**

$$
\begin{aligned}
  \sigma_{S,Ed} &= \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}} \\
  &= \frac{0\,\mathrm{kN}}{2 \cdot 8\,\mathrm{mm} \cdot 130\,\mathrm{mm}} + \frac{6 \cdot 1\,\mathrm{kNm}}{2 \cdot 8\,\mathrm{mm} \cdot \left(130\,\mathrm{mm}\right)^{2}} \\
  &= 22.3\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Bezogene Schlankheit zwischen den Schrauben** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{S} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{S}} \cdot \sqrt{\frac{f_y}{E_a}} = \frac{\sqrt{12} \cdot 80\,\mathrm{mm}}{\pi \cdot 8\,\mathrm{mm}} \cdot \sqrt{\frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{210000\,\mathrm{N}/\mathrm{mm}^{2}}} = 0.453
$$

**Abminderung nach der Knickspannungskurve c** *(SIA 263:2013, 4.5.1.4, (8); Tabelle 8)*

$$
\chi_{S} = 0.869
$$

**Druckspannung, bei der sie knickt** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{S,Rd} = \chi_{S} \cdot f_{yd} = 0.869 \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Druckspannung gegen Knickspannung**

$$
\sigma_{S,Ed} = 22.3\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad \sigma_{S,Rd} = 293.7\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{NL,\text{Wind hebt ab}} = \frac{\sigma_{S,Rd}}{\sigma_{S,Ed}} = \frac{293.7\,\mathrm{N}/\mathrm{mm}^{2}}{22.3\,\mathrm{N}/\mathrm{mm}^{2}} = 13.18 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: GZT (kleinster Erfüllungsgrad).

### Kontakt in der Fuge

#### Kontakt in der Fuge – GZT

**Die Stücke liegen mit dem ganzen Querschnitt auf** *(SIA 263:2013, 6.5.2.1)*

$$
N_{K,Rd} = A \cdot f_{yd} = 7808\,\mathrm{mm}^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 2639.9\,\mathrm{kN}
$$

**So viel halten die Laschen quer mindestens, in jeder Richtung** *(SIA 263:2013, 6.5.2.2)*

$$
V_{Q} = 0.025 \cdot N_{Ed} = 0.025 \cdot 800\,\mathrm{kN} = 20\,\mathrm{kN}
$$

**Druck in der Fuge gegen Widerstand**

$$
N_{Ed} = 800\,\mathrm{kN} \quad \le \quad N_{K,Rd} = 2639.9\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{NK,\text{GZT}} = \frac{N_{K,Rd}}{N_{Ed}} = \frac{2639.9\,\mathrm{kN}}{800\,\mathrm{kN}} = 3.30 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Kontakt in der Fuge – Wind hebt ab

Keine Einwirkung → kein Nachweis.

Massgebend: GZT (kleinster Erfüllungsgrad).

### Vollgewindeschrauben: Nebenträger mit schrägen Schrauben

**Breite des Nebenträgers**

$$
b = 140\,\mathrm{mm}
$$

**Höhe des Nebenträgers**

$$
h = 200\,\mathrm{mm}
$$

**Breite des Hauptträgers**

$$
b_2 = 140\,\mathrm{mm}
$$

**Höhe des Hauptträgers**

$$
h_2 = 240\,\mathrm{mm}
$$

**Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers**

$$
o = 0\,\mathrm{mm}
$$

**Winkel zwischen Schraube und Achse des Nebenträgers**

$$
\alpha = 45{}^{\circ}
$$

**Gewinde im Nebenträger, längs der Schraube**

$$
l_1 = 120\,\mathrm{mm}
$$

**Gewinde im Hauptträger, längs der Schraube**

$$
l_2 = 120\,\mathrm{mm}
$$

**Zugwiderstand einer Schraube, als Bemessungswert**

$$
R_{t,d} = 12\,\mathrm{kN}
$$

**Knickwiderstand einer Schraube im Holz, als Bemessungswert**

$$
R_{k,d} = 7\,\mathrm{kN}
$$

**Mindestabstand zweier Schrauben, die sich kreuzen**

$$
a_{x,min} = 12\,\mathrm{mm}
$$

**Mindestabstand vom Hirnholz zum Schwerpunkt des Gewindes**

$$
a_{e,min} = 40\,\mathrm{mm}
$$

**Paare nebeneinander**

$$
n_y = 2
$$

**Abstand gleich gerichteter Schrauben nebeneinander**

$$
a_y = 56\,\mathrm{mm}
$$

**Abstand der beiden Schrauben eines Paars, wo sie sich kreuzen**

$$
c = 12\,\mathrm{mm}
$$

**Paare übereinander**

$$
n_z = 1
$$

**Abstand der Reihen übereinander, in der Fuge gemessen**

$$
a_z = 70\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

**Nenndurchmesser der Schrauben**

$$
d = 8\,\mathrm{mm}
$$

#### Form

Nebenträger 140 × 200 mm aus GL24h, stirnseitig an einem Hauptträger 140 × 240 mm aus GL24h. V und N wirken in der Fuge, in der Mitte der Schrauben.

4 Vollgewindeschrauben ⌀8, das Gewinde mindestens 240 mm lang: 120 mm im Nebenträger und 120 mm im Hauptträger.

> **Annahme:** Der Kern des Gewindes misst 0.6 bis 0.75 vom Nenndurchmesser: nur dafür gilt die Ausziehfestigkeit der Norm.

> **Annahme:** Jede Schraube wirkt nur in ihrer Achse, und alle gleich gerichteten gleich stark. Reibung in der Fuge zählt nicht mit.

#### Nicht geprüft

Der Hauptträger auf Verdrehen: der Nebenträger hängt nur an einer Seite.

Die Hölzer neben dem Anschluss, auch die Querkraft im Nebenträger.

Wie weit der Hauptträger neben den Schrauben weitergeht: bis zu seinem Ende braucht es zehn Durchmesser.

Ermüdung, Erdbeben und Brand.

### Querzug im Holz

#### Querzug im Holz – GZT

##### Der Nebenträger

**Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel** *(SIA 265:2012, Anhang D.2, (140))*

$$
a = 142\,\mathrm{mm}
$$

**Anteil an der Höhe**

$$
a/h = \frac{a}{h} = \frac{142\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.712
$$

> **Annahme:** Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus dem Anhang D.2 geschlossen).

##### Der Hauptträger

**Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel** *(SIA 265:2012, Anhang D.2, (140))*

$$
a = 182\,\mathrm{mm}
$$

**Anteil an der Höhe**

$$
a/h = \frac{a}{h_2} = \frac{182\,\mathrm{mm}}{240\,\mathrm{mm}} = 0.76
$$

> **Annahme:** Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus dem Anhang D.2 geschlossen).

Der Anschluss reicht über 71 % der Höhe: ab 70 % braucht es keine Verstärkung.

### Gewinde im Holz

#### Gewinde im Holz – GZT

**Kraft in der am stärksten belasteten Schraube**

$$
\begin{aligned}
  F_{ax,Ed} &= \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha} \\
  &= \frac{12\,\mathrm{kN}}{2 \cdot 2 \cdot \sin 45{}^{\circ}} + \frac{0\,\mathrm{kN}}{2 \cdot 2 \cdot \cos 45{}^{\circ}} \\
  &= 4.24\,\mathrm{kN}
\end{aligned}
$$

**Alle Schrauben der Verbindung** *(SIA 265:2012, 6.5.3.5, (103))*

$$
n_{tot} = 4
$$

##### Der Nebenträger

**Ausziehfestigkeit rechtwinklig zur Faser** *(SIA 265:2012, 6.5.3.7, (106))*

$$
\begin{aligned}
  f_{ax,k} &= 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \\
  &= 0.52 \cdot \left(8\right)^{-0.5} \cdot \left(120\right)^{-0.1} \cdot \left(380\right)^{0.8} \cdot \min\left(\frac{8}{8};\ 1\right) \\
  &= 13.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ l_1\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Winkel zwischen Schraube und Faser** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\alpha_F = 45{}^{\circ}
$$

**Scherfestigkeit am Gewinde, unter diesem Winkel** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\begin{aligned}
  f_{v,\alpha,d} &= \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)} \\
  &= \frac{0.62 \cdot 13.2\,\mathrm{N}/\mathrm{mm}^{2}}{\pi \cdot \left(\sin^{2} 45{}^{\circ} + 1.2 \cdot \cos^{2} 45{}^{\circ}\right)} \\
  &= 2.37\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken** *(SIA 265:2012, 6.5.3.5, (103))*

$$
\begin{aligned}
  R_{ax,1,d} &= \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d} \\
  &= 1 \cdot \left(4\right)^{-0.1} \cdot \pi \cdot 8\,\mathrm{mm} \cdot 120\,\mathrm{mm} \cdot 2.37\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 6.21\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand einer Schraube**

$$
F_{ax,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{ax,1,d} = 6.21\,\mathrm{kN}
$$

##### Der Hauptträger

**Ausziehfestigkeit rechtwinklig zur Faser** *(SIA 265:2012, 6.5.3.7, (106))*

$$
\begin{aligned}
  f_{ax,k} &= 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_2\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \\
  &= 0.52 \cdot \left(8\right)^{-0.5} \cdot \left(120\right)^{-0.1} \cdot \left(380\right)^{0.8} \cdot \min\left(\frac{8}{8};\ 1\right) \\
  &= 13.2\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ l_2\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Winkel zwischen Schraube und Faser** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\alpha_F = 90{}^{\circ}
$$

**Scherfestigkeit am Gewinde, unter diesem Winkel** *(SIA 265:2012, 6.5.3.6, (104))*

$$
\begin{aligned}
  f_{v,\alpha,d} &= \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)} \\
  &= \frac{0.62 \cdot 13.2\,\mathrm{N}/\mathrm{mm}^{2}}{\pi \cdot \left(\sin^{2} 90{}^{\circ} + 1.2 \cdot \cos^{2} 90{}^{\circ}\right)} \\
  &= 2.6\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken** *(SIA 265:2012, 6.5.3.5, (103))*

$$
\begin{aligned}
  R_{ax,1,d} &= \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_2 \cdot f_{v,\alpha,d} \\
  &= 1 \cdot \left(4\right)^{-0.1} \cdot \pi \cdot 8\,\mathrm{mm} \cdot 120\,\mathrm{mm} \cdot 2.6\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 6.84\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand einer Schraube**

$$
F_{ax,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{ax,1,d} = 6.84\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Rax,\text{GZT}} = \frac{R_{ax,1,d}}{F_{ax,Ed}} = \frac{6.21\,\mathrm{kN}}{4.24\,\mathrm{kN}} = 1.46 \quad \Rightarrow \quad \text{erfüllt}
$$

### Zug und Knicken der Schrauben

#### Zug und Knicken der Schrauben – GZT

Widerstände der Schraube nach: angenommen, für das Beispiel.

**Grösster Zug in einer Schraube gegen ihren Zugwiderstand**

$$
F_{ax,t,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{t,d} = 12\,\mathrm{kN}
$$

**Grösster Druck in einer Schraube gegen ihren Knickwiderstand**

$$
F_{ax,c,Ed} = 4.24\,\mathrm{kN} \quad \le \quad R_{k,d} = 7\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Rt,\text{GZT}} = \frac{R_{k,d}}{F_{ax,c,Ed}} = \frac{7\,\mathrm{kN}}{4.24\,\mathrm{kN}} = 1.65 \quad \Rightarrow \quad \text{erfüllt}
$$

### Lochbleche: Zugstab mit Lochblechen

**Länge eines Nagels**

$$
l = 50\,\mathrm{mm}
$$

**Reihen übereinander**

$$
n_1 = 5
$$

**Hintereinander, längs der Faser**

$$
n_2 = 4
$$

**Abstand untereinander, längs der Faser** *(SIA 265:2012, 6.4.2.1.3, Tabelle 24)*

$$
a_1 = 40\,\mathrm{mm}
$$

**Abstand der Reihen quer zur Faser** *(SIA 265:2012, 6.4.2.1.3, Tabelle 24)*

$$
a_2 = 20\,\mathrm{mm}
$$

**Von der vordersten Spalte bis zum Hirnholz** *(SIA 265:2012, 6.4.2.1.3, Tabelle 24)*

$$
a_3 = 60\,\mathrm{mm}
$$

**Breite des Holzes**

$$
b = 120\,\mathrm{mm}
$$

**Höhe des Holzes**

$$
h = 200\,\mathrm{mm}
$$

**Vom Gelenk bis zum Hirnholz**

$$
u = 5\,\mathrm{mm}
$$

**Dicke eines Blechs**

$$
t = 2\,\mathrm{mm}
$$

**Durchmesser der Löcher im Blech**

$$
d_0 = 5\,\mathrm{mm}
$$

**Abstand der Löcher im Blech, in beiden Richtungen**

$$
a_L = 20\,\mathrm{mm}
$$

**Randabstand im Blech zu seinem Ende**

$$
e_x = 10\,\mathrm{mm}
$$

**Randabstand im Blech oben und unten**

$$
e_z = 10\,\mathrm{mm}
$$

**Durchmesser der Stifte**

$$
d = 4\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

**Zugfestigkeit der Nägel, mindestens** *(SIA 265:2012, 6.4.1.1)*

$$
f_{u,k} = 600\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

GL24h, 120 × 200 mm, zwischen zwei Lochblechen von 2.0 mm, auf jeder Seite mit 20 Rillennägeln 4.0 × 50.

**Hebelarm vom Gelenk zu den Stiften** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 5\,\mathrm{mm} + 60\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 40\,\mathrm{mm}}{2} = 125\,\mathrm{mm}
$$

> **Annahme:** Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser. Sie haben mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen (SIA 265:2012, 6.4.1.1).

**Verschiebungsmodul je Nagel und Fuge, längs der Faser** *(SIA 265:2012, 6.4.2.1.5, Tabelle 25)*

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} = 120 \cdot \left(4\right)^{1.7} = 1267\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem** *(SIA 265:2012, 6.4.2.1.5, Tabelle 25)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 20 \cdot 2 \cdot 1267\,\mathrm{N}/\mathrm{mm} = 50.7\,\mathrm{MN}/\mathrm{m}
$$

#### Nicht geprüft

Wie die Bleche auf der anderen Seite befestigt sind.

Das Knicken der Bleche unter Druck.

Das Holz neben dem Anschluss, auch sein Knicken und Kippen.

In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der Stäbe (SIA 265:2012, 5.3.6.2.2).

Ermüdung, Erdbeben und Brand.

### Nägel im Holz

#### Nägel im Holz – GZT

**Anteil längs des Stabs, aus N und M** *(nach Vorgabe)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{30\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 40\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 1.5\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(nach Vorgabe)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft an der am stärksten ausgenützten Stelle, für zwei Nägel**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(1.5\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 1.5\,\mathrm{kN}
$$

**So tief steckt ein Nagel im Holz**

$$
s = l - t = 50\,\mathrm{mm} - 2\,\mathrm{mm} = 48\,\mathrm{mm}
$$

**Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech** *(SIA 265:2012, 6.4.2.1.1, Tabelle 22)*

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} = 161 \cdot \left(4\right)^{1.7} = 1700\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Mehrere hintereinander tragen je weniger** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{40\,\mathrm{mm}}{10 \cdot 4\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.871
\end{aligned}
$$

**Widerstand einer Stelle: zwei Nägel, von jeder Seite einer** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d} = 2 \cdot 1 \cdot 0.871 \cdot 1700\,\mathrm{N} = 2.96\,\mathrm{kN}
$$

**Kraft gegen Widerstand einer Stelle**

$$
F_{Ed} = 1.5\,\mathrm{kN} \quad \le \quad R_d = 2.96\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{2.96\,\mathrm{kN}}{1.5\,\mathrm{kN}} = 1.97 \quad \Rightarrow \quad \text{erfüllt}
$$

### Holz im Anschluss

#### Holz im Anschluss – GZT

**Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 120\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 24000\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 24000\,\mathrm{mm}^{2} = 288\,\mathrm{kN}
$$

**Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**So tief reicht der Block, der auf jeder Seite ausreisst** *(nach Vorgabe)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 48\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Seine Breite, neben den Nägeln**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(5 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 64\,\mathrm{mm}
$$

**Beide Blöcke halten hinten auf Zug** *(nach Vorgabe)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 2 \cdot 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 64\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 16\,\mathrm{kN}
$$

**Seine Länge bis zum Hirnholz, neben den Nägeln**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Oder auf Abscheren, am Boden und an beiden Flanken** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(64\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 40.5\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{40.5\,\mathrm{kN}}{30\,\mathrm{kN}} = 1.35 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querzug im Holz

#### Querzug im Holz – GZT

Keine Einwirkung → kein Nachweis.

### Lochleibung

Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt 50 % der ganzen.

#### Lochleibung – GZT

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{15\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 40\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0.75\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{20} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{56000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Blech: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,x} &= 0.85 \cdot \frac{e_{1,p,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{10\,\mathrm{mm}}{5\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 4\,\mathrm{mm} \cdot 2\,\mathrm{mm} \\
  &= 5.5\,\mathrm{kN}
\end{aligned}
$$

**Blech: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
\begin{aligned}
  F_{b,Rd,p,z} &= 0.85 \cdot \frac{e_{1,p,z}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p \\
  &= 0.85 \cdot \frac{10\,\mathrm{mm}}{5\,\mathrm{mm}} \cdot \frac{510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} \cdot 4\,\mathrm{mm} \cdot 2\,\mathrm{mm} \\
  &= 5.5\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Fb,\text{GZT}} = \frac{F_{b,Rd,p,x}}{F_{x,Ed}} = \frac{5.5\,\mathrm{kN}}{0.75\,\mathrm{kN}} = 7.40 \quad \Rightarrow \quad \text{erfüllt}
$$

### Riss durch die Löcher

Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt 50 % der ganzen.

#### Riss durch die Löcher – GZT

**Blech: ein Block reisst aus, unter Zug**

$$
A_{t,p,N} = \left(l_{t,p,N} - n_{t,p,N} \cdot d_0\right) \cdot t_p = \left(80\,\mathrm{mm} - 4 \cdot 5\,\mathrm{mm}\right) \cdot 2\,\mathrm{mm} = 120\,\mathrm{mm}^{2}
$$

**Blech: ein Block reisst aus, unter Zug**

$$
A_{v,p,N} = \left(l_{v,p,N} - n_{v,p,N} \cdot d_0\right) \cdot t_p = \left(260\,\mathrm{mm} - 13 \cdot 5\,\mathrm{mm}\right) \cdot 2\,\mathrm{mm} = 390\,\mathrm{mm}^{2}
$$

**Blech: ein Block reisst aus, unter Zug** *(SIA 263:2013, 6.2.4.3, (83))*

$$
\begin{aligned}
  R_{Rd,p,N} &= \frac{0.9 \cdot f_u \cdot A_{t,p,N} + \frac{f_y}{\sqrt{3}} \cdot A_{v,p,N}}{\gamma_{M2}} \\
  &= \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 120\,\mathrm{mm}^{2} + \frac{355\,\mathrm{N}/\mathrm{mm}^{2}}{\sqrt{3}} \cdot 390\,\mathrm{mm}^{2}}{1.25} \\
  &= 108\,\mathrm{kN}
\end{aligned}
$$

**Blech: Fläche ohne die Löcher**

$$
A_{net} = 150\,\mathrm{mm}^{2}
$$

**Blech: Zug in der Lochreihe** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}} = \frac{0.9 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2} \cdot 150\,\mathrm{mm}^{2}}{1.25} = 55.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{net,\text{GZT}} = \frac{N_{Rd,net}}{N_{Ed}} = \frac{55.1\,\mathrm{kN}}{15\,\mathrm{kN}} = 3.67 \quad \Rightarrow \quad \text{erfüllt}
$$

### Spannung im Blech

Alle Kräfte hier gelten für das am stärksten belastete Blech: es bekommt 50 % der ganzen.

#### Spannung im Blech – GZT

**Ein Lochblech trägt nur zwischen den Löchern** *(nach Vorgabe)*

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right) = 2\,\mathrm{mm} \cdot \left(1 - \frac{5\,\mathrm{mm}}{20\,\mathrm{mm}}\right) = 1.5\,\mathrm{mm}
$$

**Grösste Normalspannung im Blech**

$$
\begin{aligned}
  \sigma_{Ed} &= \frac{N_{Ed}}{t_{ef} \cdot h_p} + \frac{6 \cdot M_{Ed}}{t_{ef} \cdot \left(h_p\right)^{2}} \\
  &= \frac{15\,\mathrm{kN}}{1.5\,\mathrm{mm} \cdot 100\,\mathrm{mm}} + \frac{6 \cdot 0\,\mathrm{kNm}}{1.5\,\mathrm{mm} \cdot \left(100\,\mathrm{mm}\right)^{2}} \\
  &= 100\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t_{ef} \cdot h_p} = \frac{0\,\mathrm{kN}}{1.5\,\mathrm{mm} \cdot 100\,\mathrm{mm}} = 0\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} = \sqrt{\left(100\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(0\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} = 100\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 100\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{N}/\mathrm{mm}^{2}} = 3.38 \quad \Rightarrow \quad \text{erfüllt}
$$

### Genagelte Laschen: Zugstab mit genagelten Laschen

**Länge eines Nagels**

$$
l = 100\,\mathrm{mm}
$$

**Reihen übereinander**

$$
n_1 = 6
$$

**Hintereinander, längs der Faser**

$$
n_2 = 4
$$

**Abstand untereinander, längs der Faser** *(SIA 265:2012, 6.4.2.1.3, Tabelle 24)*

$$
a_1 = 40\,\mathrm{mm}
$$

**Abstand der Reihen quer zur Faser** *(SIA 265:2012, 6.4.2.1.3, Tabelle 24)*

$$
a_2 = 20\,\mathrm{mm}
$$

**Von der vordersten Spalte bis zum Hirnholz** *(SIA 265:2012, 6.4.2.1.3, Tabelle 24)*

$$
a_3 = 60\,\mathrm{mm}
$$

**Breite des Holzes**

$$
b = 100\,\mathrm{mm}
$$

**Höhe des Holzes**

$$
h = 200\,\mathrm{mm}
$$

**Von der Mitte des Stosses bis zum Hirnholz**

$$
u = 0\,\mathrm{mm}
$$

**Dicke einer Lasche**

$$
t_L = 40\,\mathrm{mm}
$$

**Durchmesser der Stifte**

$$
d = 4\,\mathrm{mm}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

**Zugfestigkeit der Nägel, mindestens** *(SIA 265:2012, 6.4.1.1)*

$$
f_{u,k} = 600\,\mathrm{N}/\mathrm{mm}^{2}
$$

#### Form

GL24h, 100 × 200 mm, zwischen zwei Laschen aus GL24h von 40 mm. Durch jede Lasche gehen auf jeder Seite des Stosses 24 glatte Nägel 4.0 × 100.

Zur Verschiebung kommt der Schlupf dazu, etwa 0.5 bis 1 mm (SIA 265:2012, 6.4.2.1.4).

**Hebelarm von der Mitte des Stosses zu den Nägeln** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2} = 0\,\mathrm{mm} + 60\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 40\,\mathrm{mm}}{2} = 120\,\mathrm{mm}
$$

> **Annahme:** Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser, und haben mindestens 600 N/mm² Zugfestigkeit (SIA 265:2012, 6.4.1.1). Dass die Stäbe aufeinander drücken, zählt nicht.

**Verschiebungsmodul je Nagel und Fuge, längs der Faser** *(SIA 265:2012, 6.4.2.1.5, Tabelle 25)*

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} = 60 \cdot \left(4\right)^{1.7} = 633\,\mathrm{N}/\mathrm{mm} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Einer Seite, mit der Holzfeuchte – der ganze Stoss ist halb so steif** *(SIA 265:2012, 6.4.2.1.5, Tabelle 25)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1} = 1 \cdot 24 \cdot 2 \cdot 633\,\mathrm{N}/\mathrm{mm} = 30.4\,\mathrm{MN}/\mathrm{m}
$$

#### Nicht geprüft

Das Knicken der Laschen unter Druck.

Das Holz neben dem Anschluss, auch sein Knicken und Kippen.

In einem Fachwerk, das mit Gelenken gerechnet ist, die Abminderung für die Biegung der Stäbe (SIA 265:2012, 5.3.6.2.2).

Ermüdung, Erdbeben und Brand.

### Nägel im Holz

#### Nägel im Holz – GZT

**Anteil längs des Stabs, aus N und M** *(nach Vorgabe)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}} = \frac{30\,\mathrm{kN}}{24} + \frac{0\,\mathrm{kNm} \cdot 50\,\mathrm{mm}}{76000\,\mathrm{mm}^{2}} = 1.25\,\mathrm{kN}
$$

**Anteil quer zum Stab, aus V und M** *(nach Vorgabe)*

$$
F_{z,Ed} = \frac{V_{Ed}}{n} + \frac{M_{Ed} \cdot r_x}{\Sigma r^{2}} = \frac{0\,\mathrm{kN}}{24} + \frac{0\,\mathrm{kNm} \cdot 60\,\mathrm{mm}}{76000\,\mathrm{mm}^{2}} = 0\,\mathrm{kN}
$$

**Kraft an der am stärksten ausgenützten Stelle, für zwei Nägel**

$$
F_{Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}} = \sqrt{\left(1.25\,\mathrm{kN}\right)^{2} + \left(0\,\mathrm{kN}\right)^{2}} = 1.25\,\mathrm{kN}
$$

**So tief steckt ein Nagel im Holz**

$$
s = l - t_L = 100\,\mathrm{mm} - 40\,\mathrm{mm} = 60\,\mathrm{mm}
$$

**In jeder Richtung zur Faser gleich** *(SIA 265:2012, 6.4.2.1.1, Tabelle 22)*

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} = 92 \cdot \left(4\right)^{1.7} = 971\,\mathrm{N} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Mehrere hintereinander tragen je weniger** *(SIA 265:2012, 6.1.4.2, (86))*

$$
\begin{aligned}
  k_{red} &= \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right) \\
  &= \min\left(1;\ 4^{-0.1} \cdot \sqrt[4]{\frac{40\,\mathrm{mm}}{10 \cdot 4\,\mathrm{mm}}} \cdot \frac{90^{\circ} - 0{}^{\circ}}{90^{\circ}} + \frac{0{}^{\circ}}{90^{\circ}}\right) \\
  &= 0.871
\end{aligned}
$$

**Widerstand einer Stelle: zwei Nägel, von jeder Seite einer** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d} = 2 \cdot 1 \cdot 0.871 \cdot 971\,\mathrm{N} = 1.69\,\mathrm{kN}
$$

**Kraft gegen Widerstand einer Stelle**

$$
F_{Ed} = 1.25\,\mathrm{kN} \quad \le \quad R_d = 1.69\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fh,\text{GZT}} = \frac{R_d}{F_{Ed}} = \frac{1.69\,\mathrm{kN}}{1.25\,\mathrm{kN}} = 1.35 \quad \Rightarrow \quad \text{erfüllt}
$$

### Holz im Anschluss

#### Holz im Anschluss – GZT

##### Eine Lasche

**Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 40\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 8000\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 8000\,\mathrm{mm}^{2} = 96\,\mathrm{kN}
$$

**Die Kraft greift an der Fuge an: das biegt das Holz quer** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2} = 15\,\mathrm{kN} \cdot \frac{40\,\mathrm{mm}}{2} = 0.3\,\mathrm{kNm}
$$

**Biegewiderstand des Restquerschnitts quer** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6} = 1 \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{40\,\mathrm{mm} \cdot 8000\,\mathrm{mm}^{2}}{6} = 0.85\,\mathrm{kNm}
$$

**Beide zusammen, linear**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}} = \frac{15\,\mathrm{kN}}{96\,\mathrm{kN}} + \frac{0.3\,\mathrm{kNm}}{0.85\,\mathrm{kNm}} = 0.508
$$

**Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**So tief reicht der Block, der ausreisst** *(nach Vorgabe)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot t_L;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 40\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Seine Breite, neben den Nägeln**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(6 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 80\,\mathrm{mm}
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 10\,\mathrm{kN}
$$

**Seine Länge bis zum Hirnholz, neben den Nägeln**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Oder auf Abscheren, am Boden und an beiden Flanken** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(80\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 24.1\,\mathrm{kN}
\end{aligned}
$$

##### Der Stab

**Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h = 100\,\mathrm{mm} \cdot 200\,\mathrm{mm} = 20000\,\mathrm{mm}^{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net} = 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 20000\,\mathrm{mm}^{2} = 240\,\mathrm{kN}
$$

**Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
\begin{aligned}
  f_{h,k} &= 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \\
  &= 0.082 \cdot \left(4\right)^{-0.3} \cdot 380 \\
  &= 20.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
\end{aligned}
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
\begin{aligned}
  M_{u,k} &= 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \\
  &= 0.3 \cdot 600 \cdot \left(4\right)^{2.6} \\
  &= 6617\,\mathrm{Nmm} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**So tief reicht der Block, der auf jeder Seite ausreisst** *(nach Vorgabe)*

$$
\begin{aligned}
  t_{ef} &= \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right) \\
  &= \min\left(0.4 \cdot 60\,\mathrm{mm};\ 1.16 \cdot \sqrt{\frac{6617\,\mathrm{Nmm}}{20.6\,\mathrm{N}/\mathrm{mm}^{2} \cdot 4\,\mathrm{mm}}}\right) \\
  &= 10.4\,\mathrm{mm}
\end{aligned}
$$

**Seine Breite, neben den Nägeln**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right) = \left(6 - 1\right) \cdot \left(20\,\mathrm{mm} - 4\,\mathrm{mm}\right) = 80\,\mathrm{mm}
$$

**Beide Blöcke halten hinten auf Zug** *(nach Vorgabe)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef} = 2 \cdot 1 \cdot 12\,\mathrm{N}/\mathrm{mm}^{2} \cdot 80\,\mathrm{mm} \cdot 10.4\,\mathrm{mm} = 20\,\mathrm{kN}
$$

**Seine Länge bis zum Hirnholz, neben den Nägeln**

$$
\begin{aligned}
  l_n &= a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d \\
  &= 60\,\mathrm{mm} + \left(4 - 1\right) \cdot 40\,\mathrm{mm} - \left(4 - 0.5\right) \cdot 4\,\mathrm{mm} \\
  &= 166\,\mathrm{mm}
\end{aligned}
$$

**Oder auf Abscheren, am Boden und an beiden Flanken** *(SIA 265:2012, 4.2.6, (27))*

$$
\begin{aligned}
  R_{v,d} &= 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right) \\
  &= 2 \cdot 1 \cdot 0.8 \cdot 1.8\,\mathrm{N}/\mathrm{mm}^{2} \cdot 166\,\mathrm{mm} \cdot \left(80\,\mathrm{mm} + 2 \cdot 10.4\,\mathrm{mm}\right) \\
  &= 48.2\,\mathrm{kN}
\end{aligned}
$$

**Erfüllungsgrad**

$$
\alpha_{Hn,\text{GZT}} = \frac{R_{v,d}}{N_{Ed}} = \frac{24.1\,\mathrm{kN}}{15\,\mathrm{kN}} = 1.61 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querzug im Holz

#### Querzug im Holz – GZT

##### Eine Lasche

##### Der Stab

Keine Einwirkung → kein Nachweis.

### Balkenschuh: Nebenträger im Balkenschuh

**Breite des Nebenträgers**

$$
b = 100\,\mathrm{mm}
$$

**Höhe des Nebenträgers**

$$
h = 200\,\mathrm{mm}
$$

**Breite des Hauptträgers**

$$
b_2 = 140\,\mathrm{mm}
$$

**Höhe des Hauptträgers**

$$
h_2 = 240\,\mathrm{mm}
$$

**Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers**

$$
o = 0\,\mathrm{mm}
$$

**Höhe des Balkenschuhs, vom Boden aus**

$$
h_S = 150\,\mathrm{mm}
$$

**Von der Unterkante des Nebenträgers zum obersten Nagel**

$$
z_o = 130\,\mathrm{mm}
$$

**Von der Unterkante des Nebenträgers zum untersten Nagel**

$$
z_u = 20\,\mathrm{mm}
$$

**Widerstand gegen eine Last nach unten** *(nach Vorgabe)*

$$
R_{ab,k} = 20\,\mathrm{kN}
$$

**Widerstand gegen Abheben** *(nach Vorgabe)*

$$
R_{auf,k} = 0\,\mathrm{kN}
$$

**Widerstand gegen Zug längs des Nebenträgers** *(nach Vorgabe)*

$$
R_{N,k} = 0\,\mathrm{kN}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

#### Form

Nebenträger 100 × 200 mm aus GL24h, stirnseitig in einem Balkenschuh an einem Hauptträger 140 × 240 mm aus GL24h. V und N wirken in der Fuge.

Der Schuh ist 150 mm hoch, seine Nägel sitzen 20 bis 130 mm über der Unterkante des Nebenträgers.

> **Annahme:** Es gilt, was der Anbieter des Schuhs vorgibt (SIA 265:2012, 8.6): seine Widerstände schliessen Blech, Nägel und den Druck auf dem Boden des Schuhs ein.

#### Nicht geprüft

Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Schuhs verlangt.

Der Hauptträger auf Verdrehen: der Nebenträger hängt nur an einer Seite.

Eine Kraft quer zum Nebenträger.

Die Hölzer neben dem Anschluss, auch die Querkraft im Nebenträger.

Ermüdung, Erdbeben und Brand.

### Formteil nach Datenblatt

#### Formteil nach Datenblatt – GZT

Widerstände nach: angenommen, für das Beispiel.

**Was der Schuh nach unten trägt** *(SIA 265:2012, 2.2.1, (1); Tabelle 1)*

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7} = \frac{1 \cdot 20\,\mathrm{kN}}{1.7} = 11.76\,\mathrm{kN}
$$

**Kraft gegen Widerstand**

$$
V_{Ed} = 8\,\mathrm{kN} \quad \le \quad R_{ab,d} = 11.76\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Rp,\text{GZT}} = \frac{R_{ab,d}}{V_{Ed}} = \frac{11.76\,\mathrm{kN}}{8\,\mathrm{kN}} = 1.47 \quad \Rightarrow \quad \text{erfüllt}
$$

### Querzug im Holz

#### Querzug im Holz – GZT

##### Der Hauptträger

**Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel** *(SIA 265:2012, Anhang D.2, (140))*

$$
a = 170\,\mathrm{mm}
$$

**Anteil an der Höhe**

$$
a/h = \frac{a}{h_2} = \frac{170\,\mathrm{mm}}{240\,\mathrm{mm}} = 0.708
$$

> **Annahme:** Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus dem Anhang D.2 geschlossen).

Der Anschluss reicht über 71 % der Höhe: ab 70 % braucht es keine Verstärkung.

### Druck zwischen den Hölzern

#### Druck zwischen den Hölzern – GZT

Keine Einwirkung → kein Nachweis.

### Winkelverbinder: Balken mit zwei Winkeln

**Breite des oberen Holzes**

$$
b = 100\,\mathrm{mm}
$$

**Höhe des oberen Holzes**

$$
h = 200\,\mathrm{mm}
$$

**Widerstand der Verstärkung gegen Querzug, als Bemessungswert**

$$
R_{90,d} = 5\,\mathrm{kN}
$$

**Breite des unteren Holzes**

$$
b_2 = 140\,\mathrm{mm}
$$

**Höhe des unteren Holzes**

$$
h_2 = 200\,\mathrm{mm}
$$

**Von der Fuge zwischen den Hölzern zum obersten Nagel**

$$
z_o = 80\,\mathrm{mm}
$$

**Wie tief die Nägel von oben ins untere Holz reichen**

$$
z_u = 60\,\mathrm{mm}
$$

**Widerstand eines Winkels gegen Abheben** *(nach Vorgabe)*

$$
R_{auf,k} = 6\,\mathrm{kN}
$$

**Widerstand eines Winkels längs des oberen Holzes** *(nach Vorgabe)*

$$
R_{H,k} = 4\,\mathrm{kN}
$$

**Beiwert der Holzfeuchte** *(SIA 265:2012, 3.2.1.3, Tabelle 4)*

$$
\eta_w = 1
$$

#### Form

Oben 100 × 200 mm aus GL24h, quer auf 140 × 200 mm aus GL24h, gehalten mit 2 Winkeln. V und N wirken in der Fuge.

> **Annahme:** Es gilt, was der Anbieter des Winkels vorgibt (SIA 265:2012, 8.6): seine Widerstände schliessen Blech und Nägel ein. Drückt das obere Holz nach unten, geht das von Holz zu Holz.

#### Nicht geprüft

Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Winkels verlangt.

Eine Kraft quer zum oberen Holz.

Der Querzug im unteren Holz aus der Kraft längs des oberen.

Die Hölzer neben dem Anschluss.

Ermüdung, Erdbeben und Brand.

### Formteil nach Datenblatt

#### Formteil nach Datenblatt – Volle Last

Keine Einwirkung → kein Nachweis.

#### Formteil nach Datenblatt – Wind hebt ab

Widerstände nach: angenommen, für das Beispiel.

**Was ein Winkel gegen Abheben hält** *(SIA 265:2012, 2.2.1, (1); Tabelle 1)*

$$
R_{auf,d} = \frac{\eta_w \cdot R_{auf,k}}{1.7} = \frac{1 \cdot 6\,\mathrm{kN}}{1.7} = 3.53\,\mathrm{kN}
$$

**Alle Teile zusammen** *(nach Vorgabe)*

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d} = 2 \cdot 3.53\,\mathrm{kN} = 7.06\,\mathrm{kN}
$$

**Was ein Winkel längs des oberen Holzes hält** *(SIA 265:2012, 2.2.1, (1); Tabelle 1)*

$$
R_{H,d} = \frac{\eta_w \cdot R_{H,k}}{1.7} = \frac{1 \cdot 4\,\mathrm{kN}}{1.7} = 2.35\,\mathrm{kN}
$$

**Alle Teile zusammen** *(nach Vorgabe)*

$$
R_{H,d,ges} = 2 \cdot R_{H,d} = 2 \cdot 2.35\,\mathrm{kN} = 4.71\,\mathrm{kN}
$$

**Wie viel vom Widerstand beide Richtungen zusammen brauchen** *(nach Vorgabe)*

$$
n = \frac{V_{Ed}}{R_{auf,d,ges}} + \frac{N_{Ed}}{R_{H,d,ges}} = \frac{4\,\mathrm{kN}}{7.06\,\mathrm{kN}} + \frac{1\,\mathrm{kN}}{4.71\,\mathrm{kN}} = 0.78
$$

**Beide Richtungen zusammen**

$$
n = 0.78 \quad \le \quad 1 = 1
$$

**Erfüllungsgrad**

$$
\alpha_{Rp,\text{Wind hebt ab}} = \frac{1}{n} = \frac{1}{0.78} = 1.28 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Wind hebt ab (kleinster Erfüllungsgrad).

### Querzug im Holz

#### Querzug im Holz – Volle Last

Keine Einwirkung → kein Nachweis.

#### Querzug im Holz – Wind hebt ab

##### Das obere Holz

**Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel** *(SIA 265:2012, Anhang D.2, (140))*

$$
a = 80\,\mathrm{mm}
$$

**Anteil an der Höhe**

$$
a/h = \frac{a}{h} = \frac{80\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.4
$$

**Was der Anschluss quer zur Faser bringt**

$$
F_{90,Ed} = 4\,\mathrm{kN}
$$

**Davon reisst das Holz auf** *(SIA 265:2012, Anhang D.2, (140))*

$$
\begin{aligned}
  F_{t,90,Ed} &= \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed} \\
  &= \left(1 - 3 \cdot \left(0.4\right)^{2} + 2 \cdot \left(0.4\right)^{3}\right) \cdot 4\,\mathrm{kN} \\
  &= 2.59\,\mathrm{kN}
\end{aligned}
$$

**Querzug gegen die Verstärkung**

$$
F_{t,90,Ed} = 2.59\,\mathrm{kN} \quad \le \quad R_{90,d} = 5\,\mathrm{kN}
$$

##### Das untere Holz

**Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel** *(SIA 265:2012, Anhang D.2, (140))*

$$
a = 60\,\mathrm{mm}
$$

**Anteil an der Höhe**

$$
a/h = \frac{a}{h_2} = \frac{60\,\mathrm{mm}}{200\,\mathrm{mm}} = 0.3
$$

**Was der Anschluss quer zur Faser bringt**

$$
F_{90,Ed} = 4\,\mathrm{kN}
$$

**Davon reisst das Holz auf** *(SIA 265:2012, Anhang D.2, (140))*

$$
\begin{aligned}
  F_{t,90,Ed} &= \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed} \\
  &= \left(1 - 3 \cdot \left(0.3\right)^{2} + 2 \cdot \left(0.3\right)^{3}\right) \cdot 4\,\mathrm{kN} \\
  &= 3.14\,\mathrm{kN}
\end{aligned}
$$

**Querzug gegen die Verstärkung**

$$
F_{t,90,Ed} = 3.14\,\mathrm{kN} \quad \le \quad R_{90,d} = 5\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Ft90,\text{Wind hebt ab}} = \frac{R_{90,d}}{F_{t,90,Ed}} = \frac{5\,\mathrm{kN}}{3.14\,\mathrm{kN}} = 1.59 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Wind hebt ab (kleinster Erfüllungsgrad).

### Druck zwischen den Hölzern

#### Druck zwischen den Hölzern – Volle Last

**Was die Hölzer aneinander drückt**

$$
N_{K,Ed} = 12\,\mathrm{kN}
$$

**Was die Kontaktfläche trägt, quer zur Faser gedrückt** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot h_K = 1 \cdot 1.9\,\mathrm{N}/\mathrm{mm}^{2} \cdot 100\,\mathrm{mm} \cdot 140\,\mathrm{mm} = 26.6\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
N_{K,Ed} = 12\,\mathrm{kN} \quad \le \quad R_{c,90,d} = 26.6\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Nc,\text{Volle Last}} = \frac{R_{c,90,d}}{N_{K,Ed}} = \frac{26.6\,\mathrm{kN}}{12\,\mathrm{kN}} = 2.22 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Druck zwischen den Hölzern – Wind hebt ab

Keine Einwirkung → kein Nachweis.

Massgebend: Volle Last (kleinster Erfüllungsgrad).

### Träger auf Beton: Träger auf der Wand

**Länge der Lagerplatte, längs des Trägers**

$$
l_p = 150\,\mathrm{mm}
$$

**Breite der Lagerplatte, quer zum Träger**

$$
b_p = 200\,\mathrm{mm}
$$

**Dicke der Lagerplatte**

$$
t = 20\,\mathrm{mm}
$$

**Wie weit der Träger hinter der Lagerplatte weitergeht**

$$
ü = 0\,\mathrm{mm}
$$

**Dicke der Mörtelfuge** *(SIA 262:2025, 5.5.5.5)*

$$
t_m = 20\,\mathrm{mm}
$$

**Druckfestigkeit des Mörtels, charakteristisch** *(SIA 262:2025, 5.5.5.5)*

$$
f_{ck,m} = 50\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Abstand der Lagerplatte vom vorderen Rand des Betons**

$$
a_R = 40\,\mathrm{mm}
$$

**Tiefe des Betons, längs des Trägers**

$$
d = 250\,\mathrm{mm}
$$

**Breite des Betons, quer zum Träger**

$$
B = 1000\,\mathrm{mm}
$$

**Höhe des Betons unter der Lagerplatte**

$$
H = 1000\,\mathrm{mm}
$$

**Reibbeiwert zwischen Lagerplatte und Mörtel** *(nach Vorgabe)*

$$
\mu = 0.2
$$

#### Form

IPE 300 auf einer Lagerplatte 150 × 200 × 20 mm, auf 20 mm Mörtel. V ist die Auflagerkraft, nach unten positiv; N wirkt längs des Trägers.

**Tiefe des Betons, in dessen Mitte die Platte liegt** *(nach Vorgabe)*

$$
\begin{aligned}
  d_c &= l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right] \\
  &= 150\,\mathrm{mm} + 2 \cdot \min\left[40\,\mathrm{mm};\ 250\,\mathrm{mm} - 40\,\mathrm{mm} - 150\,\mathrm{mm}\right] \\
  &= 230\,\mathrm{mm}
\end{aligned}
$$

**Seite der Verteilfläche** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
a_1 = \min\left[d_c;\ H\right] = \min\left[230\,\mathrm{mm};\ 1000\,\mathrm{mm}\right] = 0.23\,\mathrm{m}
$$

**Fläche der Lagerplatte**

$$
A_{c0} = 0.03\,\mathrm{m}^{2}
$$

**Verteilfläche, b\_1 = b\_0 + a\_1 − a\_0** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
A_{c1} = 0.064\,\mathrm{m}^{2}
$$

**Beiwert der örtlichen Pressung** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right] = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{0.064\,\mathrm{m}^{2}}{0.03\,\mathrm{m}^{2}}}\right]\right] = 1.465
$$

> **Annahme:** Die Querzugkräfte unter der Lagerplatte nehmen Querdruck oder Bewehrung auf, wie 4.2.1.11 es verlangt.

**Druckfestigkeit des Mörtels, gerechnet wie Beton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
\begin{aligned}
  f_{cd,m} &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c} \\
  &= \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{50\,\mathrm{N}/\mathrm{mm}^{2}}\right)^{1/3};\ 1.0\right] \cdot \frac{1 \cdot 50\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} \\
  &= 30.94\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Was unter der Platte drücken darf: Beton oder Mörtel** *(SIA 262:2025, 4.3.4.3.2)*

$$
\begin{aligned}
  f_{Rd} &= \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right] \\
  &= \min\left[1.465 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2};\ 0.6 \cdot 30.94\,\mathrm{N}/\mathrm{mm}^{2}\right] \\
  &= 18.57\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**So weit neben dem Steg drücken Flansch und Platte zusammen, elastisch** *(nach Vorgabe)*

$$
\begin{aligned}
  c_w &= \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}} \\
  &= \sqrt{\frac{\left(10.7\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} + \left(20\,\mathrm{mm}\right)^{2} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 55.9\,\mathrm{mm}
\end{aligned}
$$

**So weit neben dem Flansch drückt die Platte allein, elastisch** *(nach Vorgabe)*

$$
c_p = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}} = 20\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2}}} = 49.3\,\mathrm{mm}
$$

**Breite, auf der die Platte drückt** *(nach Vorgabe)*

$$
\begin{aligned}
  b_{eff} &= \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right] \\
  &= \min\left[200\,\mathrm{mm};\ 7.1\,\mathrm{mm} + 2 \cdot 55.9\,\mathrm{mm};\ 150\,\mathrm{mm} + 2 \cdot 49.3\,\mathrm{mm}\right] \\
  &= 118.9\,\mathrm{mm}
\end{aligned}
$$

**Länge, auf der sie drückt: der Träger verdreht sich und drückt vorn mehr** *(nach Vorgabe)*

$$
l_{eff} = \frac{2}{3} \cdot l_p = \frac{2}{3} \cdot 150\,\mathrm{mm} = 100\,\mathrm{mm}
$$

**Breite, auf der der Steg mitträgt, bis zum Ende des Trägers** *(SIA 263:2013, 4.6.2.1, Figur 10)*

$$
\begin{aligned}
  b_w &= l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right] \\
  &= 100\,\mathrm{mm} + 5 \cdot 10.7\,\mathrm{mm} + \min\left[5 \cdot 10.7\,\mathrm{mm};\ 150\,\mathrm{mm} - 100\,\mathrm{mm} + 0\,\mathrm{mm}\right] \\
  &= 203.5\,\mathrm{mm}
\end{aligned}
$$

**Der Steg, bis er fliesst** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_w \cdot t_w \cdot f_{yd} = 203.5\,\mathrm{mm} \cdot 7.1\,\mathrm{mm} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 488.5\,\mathrm{kN}
$$

**Beiwert für die Schlankheit des Flanschs** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b / 2}{5 \cdot t_f}};\ 1.25\right] = \min\left[\sqrt[4]{\frac{150\,\mathrm{mm} / 2}{5 \cdot 10.7\,\mathrm{mm}}};\ 1.25\right] = 1.088
$$

**Beiwert für die Schlankheit des Stegs** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_w}{h - t_f}};\ 1\right] = \max\left[\sqrt{\frac{60 \cdot 7.1\,\mathrm{mm}}{300\,\mathrm{mm} - 10.7\,\mathrm{mm}}};\ 1\right] = 1.213
$$

**Beiwert für die Länge, auf der die Kraft angreift** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{l_{eff}}{h - t_f};\ 1.5\right] = \min\left[1 + \frac{100\,\mathrm{mm}}{300\,\mathrm{mm} - 10.7\,\mathrm{mm}};\ 1.5\right] = 1.346
$$

**Am Ende des Trägers gilt ein Teil: halb am Rand, ganz ab seiner halben Höhe** *(SIA 263:2013, 4.6.3.2)*

$$
k_E = 0.833
$$

**Der Steg, bis er ausweicht** *(SIA 263:2013, 4.6.3.1, (15))*

$$
\begin{aligned}
  F_{D,Rd} &= \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot k_E \\
  &= \frac{0.5 \cdot \left(7.1\,\mathrm{mm}\right)^{2} \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.05} \cdot \sqrt{\frac{210000\,\mathrm{N}/\mathrm{mm}^{2}}{355\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{10.7\,\mathrm{mm}}{7.1\,\mathrm{mm}}} \cdot 1.088 \cdot 1.213 \cdot 1.346 \cdot 0.833 \\
  &= 376.7\,\mathrm{kN}
\end{aligned}
$$

> **Annahme:** Der Träger endet hier: sein Flansch hat über dem Auflager keine Längsspannung. Rippen hat er keine.

#### Nicht geprüft

Der Träger selbst: Biegung, Querkraft und Kippen. Am Auflager muss ihn etwas gegen Verdrehen halten.

Wie der Träger an der Lagerplatte hält, etwa mit zwei Nähten. Auch eine Kraft längs muss dort durch.

Der Beton selbst: die Last neben der Mitte der Wand, die Bewehrung gegen den Querzug und das Abplatzen der Kante vor der Platte.

Eine Kraft quer zum Träger.

Ermüdung, Erdbeben und Brand.

### Druck unter der Lagerplatte

#### Druck unter der Lagerplatte – GZT

**Was die Fläche trägt, die unter der Platte drückt** *(nach Vorgabe)*

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd} = 100\,\mathrm{mm} \cdot 118.9\,\mathrm{mm} \cdot 18.57\,\mathrm{N}/\mathrm{mm}^{2} = 220.7\,\mathrm{kN}
$$

**Auflagerkraft gegen Widerstand**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad R_{P,Rd} = 220.7\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{N,\text{GZT}} = \frac{R_{P,Rd}}{A_{Ed}} = \frac{220.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.21 \quad \Rightarrow \quad \text{erfüllt}
$$

### Steg über dem Auflager

#### Steg über dem Auflager – GZT

**Bis der Steg fliesst**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad F_{w,Rd} = 488.5\,\mathrm{kN}
$$

**Bis der Steg ausweicht**

$$
A_{Ed} = 100\,\mathrm{kN} \quad \le \quad F_{D,Rd} = 376.7\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fcw,\text{GZT}} = \frac{F_{D,Rd}}{A_{Ed}} = \frac{376.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 3.77 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kraft längs des Trägers

#### Kraft längs des Trägers – GZT

**Reibung unter der Lagerplatte, mit der Auflagerkraft dieser Kombination** *(nach Vorgabe)*

$$
H_{Rd} = \mu \cdot A_{Ed} = 0.2 \cdot 100\,\mathrm{kN} = 20\,\mathrm{kN}
$$

**Kraft längs gegen Reibung**

$$
H_{Ed} = 5\,\mathrm{kN} \quad \le \quad H_{Rd} = 20\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{GZT}} = \frac{H_{Rd}}{H_{Ed}} = \frac{20\,\mathrm{kN}}{5\,\mathrm{kN}} = 4.00 \quad \Rightarrow \quad \text{erfüllt}
$$

### Konsole: Konsole an der Stütze

**Wie weit die Konsole vor die Stütze steht**

$$
l_K = 300\,\mathrm{mm}
$$

**Höhe der Konsole an der Stütze**

$$
h = 400\,\mathrm{mm}
$$

**Höhe der Konsole vorn**

$$
h_v = 250\,\mathrm{mm}
$$

**Breite der Konsole**

$$
b = 300\,\mathrm{mm}
$$

**Dicke der Stütze, in der Richtung der Konsole**

$$
h_S = 400\,\mathrm{mm}
$$

**Abstand der Last von der Stütze**

$$
a_c = 150\,\mathrm{mm}
$$

**Länge der Lagerplatte, in der Richtung der Konsole**

$$
l_P = 150\,\mathrm{mm}
$$

**Breite der Lagerplatte, quer zur Konsole**

$$
b_P = 200\,\mathrm{mm}
$$

**Stäbe des Zugbands**

$$
n = 4
$$

**Durchmesser der Stäbe des Zugbands**

$$
\varnothing = 14\,\mathrm{mm}
$$

**Überdeckung des Zugbands, oben, zur Seite und vorn**

$$
c = 35\,\mathrm{mm}
$$

**Länge der Stäbe in der Stütze**

$$
l_S = 350\,\mathrm{mm}
$$

#### Form

Eine Konsole 300 mm vor der Stütze, 400 mm hoch und 300 mm breit. V ist die Last auf der Lagerplatte, nach unten positiv; N wirkt waagrecht an der Oberfläche der Konsole.

**Höhe vom Zugband bis unten**

$$
d = h - c - \frac{\varnothing}{2} = 400\,\mathrm{mm} - 35\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 358\,\mathrm{mm}
$$

> **Annahme:** Die Last geht in einer schrägen Strebe nach unten in die Stütze, oben hält sie das Zugband.

> **Annahme:** N zählt in beiden Richtungen als Zug von der Stütze weg.

> **Annahme:** Das Zugband liegt oben und hat mässigen Verbund.

#### Nicht geprüft

Die Stütze: ihr Moment aus der Last neben ihrer Achse, die Umlenkung des Zugbands in ihr und ihre Bügel.

Die liegenden Bügel, welche die Strebe zusammenhalten: üblich ist zusammen mindestens ein Viertel des Zugbands, über die Höhe unter ihm verteilt.

Das Abplatzen der Ecke vor der Lagerplatte, und wo die Stäbe abgebogen sind, der Beton in der Biegung.

Die Rissbreite. Wie die Last auf die Lagerplatte kommt, und eine Kraft quer zur Konsole.

Ermüdung, Erdbeben und Brand.

### Druck an der Lagerplatte

#### Druck an der Lagerplatte – GZT

**Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,L} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was der Beton an der Lagerplatte trägt**

$$
F_{Rd} = l_P \cdot b_P \cdot f_{c,L} = 150\,\mathrm{mm} \cdot 200\,\mathrm{mm} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} = 480\,\mathrm{kN}
$$

**Last gegen Widerstand**

$$
F_{Ed} = 250\,\mathrm{kN} \quad \le \quad F_{Rd} = 480\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{N,\text{GZT}} = \frac{F_{Rd}}{F_{Ed}} = \frac{480\,\mathrm{kN}}{250\,\mathrm{kN}} = 1.92 \quad \Rightarrow \quad \text{erfüllt}
$$

### Schräge Strebe

#### Schräge Strebe – GZT

**Festigkeit der Strebe: Bewehrung quert sie schief** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd} = 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 11\,\mathrm{N}/\mathrm{mm}^{2}
$$

**So breit drückt die Strebe unten in die Stütze** *(nach Vorgabe)*

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}} = \frac{250\,\mathrm{kN}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}} = 75.8\,\mathrm{mm}
$$

**Hebelarm der Last bis zur Mitte dieses Drucks** *(nach Vorgabe)*

$$
\begin{aligned}
  a &= a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 150\,\mathrm{mm} + \frac{75.8\,\mathrm{mm}}{2} + \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \frac{50\,\mathrm{kN}}{250\,\mathrm{kN}} \\
  &= 196.3\,\mathrm{mm}
\end{aligned}
$$

**So hoch drückt sie am anderen Ende waagrecht** *(nach Vorgabe)*

$$
\begin{aligned}
  y &= d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}} \\
  &= 358\,\mathrm{mm} - \sqrt{\left(358\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 250\,\mathrm{kN} \cdot 196.3\,\mathrm{mm}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 44.3\,\mathrm{mm}
\end{aligned}
$$

**Hebelarm der inneren Kräfte** *(nach Vorgabe)*

$$
z = d - \frac{y}{2} = 358\,\mathrm{mm} - \frac{44.3\,\mathrm{mm}}{2} = 335.9\,\mathrm{mm}
$$

**Winkel der Strebe gegen die Waagrechte**

$$
\theta = \arctan\left[\frac{z}{a}\right] = \arctan\left[\frac{335.9\,\mathrm{mm}}{196.3\,\mathrm{mm}}\right] = 59.7{}^{\circ}
$$

**Druck in der Strebe**

$$
D_{Ed} = \frac{F_{Ed}}{\sin \theta} = \frac{250\,\mathrm{kN}}{\sin 59.7{}^{\circ}} = 289.6\,\mathrm{kN}
$$

**Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens** *(nach Vorgabe)*

$$
\begin{aligned}
  w_S &= l_P \cdot \sin \theta + 2 \cdot \left(h - d\right) \cdot \cos \theta \\
  &= 150\,\mathrm{mm} \cdot \sin 59.7{}^{\circ} + 2 \cdot \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \cos 59.7{}^{\circ} \\
  &= 171.9\,\mathrm{mm}
\end{aligned}
$$

**Ihre Breite: im Knoten breitet sie sich 1 : 2 aus** *(nach Vorgabe)*

$$
\begin{aligned}
  b_S &= \min\left[b;\ b_P + 2 \cdot \left(h - d\right)\right] \\
  &= \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right)\right] \\
  &= 284\,\mathrm{mm}
\end{aligned}
$$

**Was die Strebe trägt** *(SIA 262:2025, 4.2.1.7)*

$$
D_{Rd} = w_S \cdot b_S \cdot f_{c,S} = 171.9\,\mathrm{mm} \cdot 284\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2} = 537\,\mathrm{kN}
$$

**Druck gegen Widerstand der Strebe**

$$
D_{Ed} = 289.6\,\mathrm{kN} \quad \le \quad D_{Rd} = 537\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{D,\text{GZT}} = \frac{D_{Rd}}{D_{Ed}} = \frac{537\,\mathrm{kN}}{289.6\,\mathrm{kN}} = 1.85 \quad \Rightarrow \quad \text{erfüllt}
$$

### Zugband

#### Zugband – GZT

**Festigkeit der Strebe: Bewehrung quert sie schief** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd} = 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 11\,\mathrm{N}/\mathrm{mm}^{2}
$$

**So breit drückt die Strebe unten in die Stütze** *(nach Vorgabe)*

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}} = \frac{250\,\mathrm{kN}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}} = 75.8\,\mathrm{mm}
$$

**Hebelarm der Last bis zur Mitte dieses Drucks** *(nach Vorgabe)*

$$
\begin{aligned}
  a &= a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 150\,\mathrm{mm} + \frac{75.8\,\mathrm{mm}}{2} + \left(400\,\mathrm{mm} - 358\,\mathrm{mm}\right) \cdot \frac{50\,\mathrm{kN}}{250\,\mathrm{kN}} \\
  &= 196.3\,\mathrm{mm}
\end{aligned}
$$

**So hoch drückt sie am anderen Ende waagrecht** *(nach Vorgabe)*

$$
\begin{aligned}
  y &= d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}} \\
  &= 358\,\mathrm{mm} - \sqrt{\left(358\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 250\,\mathrm{kN} \cdot 196.3\,\mathrm{mm}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 44.3\,\mathrm{mm}
\end{aligned}
$$

**Hebelarm der inneren Kräfte** *(nach Vorgabe)*

$$
z = d - \frac{y}{2} = 358\,\mathrm{mm} - \frac{44.3\,\mathrm{mm}}{2} = 335.9\,\mathrm{mm}
$$

**Zug im Zugband, dazu die Kraft längs** *(nach Vorgabe)*

$$
\begin{aligned}
  T_{Ed} &= F_{Ed} \cdot \max\left[\frac{a}{z};\ 0.4\right] + H_{Ed} \\
  &= 250\,\mathrm{kN} \cdot \max\left[\frac{196.3\,\mathrm{mm}}{335.9\,\mathrm{mm}};\ 0.4\right] + 50\,\mathrm{kN} \\
  &= 196.1\,\mathrm{kN}
\end{aligned}
$$

**Querschnitt des Zugbands**

$$
A_s = n \cdot \frac{\pi \cdot \left(\varnothing\right)^{2}}{4} = 4 \cdot \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4} = 616\,\mathrm{mm}^{2}
$$

**Was die Stäbe halten**

$$
T_{Rd} = A_s \cdot f_{yd} = 616\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 267.7\,\mathrm{kN}
$$

**Zug gegen Widerstand der Stäbe**

$$
T_{Ed} = 196.1\,\mathrm{kN} \quad \le \quad T_{Rd} = 267.7\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{T,\text{GZT}} = \frac{T_{Rd}}{T_{Ed}} = \frac{267.7\,\mathrm{kN}}{196.1\,\mathrm{kN}} = 1.37 \quad \Rightarrow \quad \text{erfüllt}
$$

### Verankerung des Zugbands

#### Verankerung des Zugbands – GZT

**Zug im Zugband, wie dort hergeleitet**

$$
T_{Ed} = 196.1\,\mathrm{kN}
$$

**Stahlspannung im Zugband**

$$
\sigma_{sd} = \frac{T_{Ed}}{A_s} = \frac{196.1\,\mathrm{kN}}{616\,\mathrm{mm}^{2}} = 318\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Lichter Abstand der Stäbe**

$$
c_s = \frac{b - 2 \cdot c - n \cdot \varnothing}{n - 1} = \frac{300\,\mathrm{mm} - 2 \cdot 35\,\mathrm{mm} - 4 \cdot 14\,\mathrm{mm}}{4 - 1} = 58\,\mathrm{mm}
$$

**Rechnerische Überdeckung** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 58\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 14\,\mathrm{mm}\right] \\
  &= 29\,\mathrm{mm}
\end{aligned}
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.2 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.2 \cdot 14 \cdot \left(\frac{318}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{14}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 14}{29}\right)^{1/2};\ 10 \cdot 14\right] \\
  &= 363\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Mit Haken am Ende: 15 Durchmesser kürzer** *(SIA 262:2025, 5.2.5.8)*

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right] \\
  &= \max\left[363\,\mathrm{mm} - 15 \cdot 14\,\mathrm{mm};\ 10 \cdot 14\,\mathrm{mm}\right] \\
  &= 153\,\mathrm{mm}
\end{aligned}
$$

##### In der Konsole

**Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe** *(nach Vorgabe)*

$$
l_{vorh} = l_K - a_c + \frac{l_P}{2} - c = 300\,\mathrm{mm} - 150\,\mathrm{mm} + \frac{150\,\mathrm{mm}}{2} - 35\,\mathrm{mm} = 190\,\mathrm{mm}
$$

**Nötige Länge gegen Länge der Stäbe**

$$
l_{b,h} = 153\,\mathrm{mm} \quad \le \quad l_{vorh} = 190\,\mathrm{mm}
$$

##### In der Stütze

**Nötige Länge gegen Länge der Stäbe**

$$
l_{b,h} = 153\,\mathrm{mm} \quad \le \quad l_S = 350\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{l,\text{GZT}} = \frac{l_{vorh}}{l_{b,h}} = \frac{190\,\mathrm{mm}}{153\,\mathrm{mm}} = 1.24 \quad \Rightarrow \quad \text{erfüllt}
$$

### Ausgeklinktes Auflager: Ausgeklinkter Träger

**Höhe des Trägers hinter der Ausklinkung**

$$
h_T = 650\,\mathrm{mm}
$$

**Breite des Trägers und der Nase**

$$
b = 300\,\mathrm{mm}
$$

**Höhe der Nase**

$$
h = 350\,\mathrm{mm}
$$

**Länge der Nase**

$$
l_N = 260\,\mathrm{mm}
$$

**Abstand des Lagers von der Ausklinkung**

$$
a_c = 100\,\mathrm{mm}
$$

**Länge der Lagerplatte, längs des Trägers**

$$
l_P = 100\,\mathrm{mm}
$$

**Breite der Lagerplatte, quer zum Träger**

$$
b_P = 200\,\mathrm{mm}
$$

**Stäbe des Zugbands**

$$
n = 4
$$

**Durchmesser der Stäbe des Zugbands**

$$
\varnothing = 14\,\mathrm{mm}
$$

**Überdeckung aller Stäbe**

$$
c = 35\,\mathrm{mm}
$$

**Länge der Stäbe im Träger, ab der Ausklinkung**

$$
l_S = 650\,\mathrm{mm}
$$

**Bügel der Aufhängung**

$$
n_h = 4
$$

**Durchmesser der Bügel**

$$
\varnothing_h = 10\,\mathrm{mm}
$$

**Abstand des ersten Bügels von der Ausklinkung**

$$
e_1 = 40\,\mathrm{mm}
$$

**Abstand der Bügel unter sich**

$$
s_h = 50\,\mathrm{mm}
$$

**Stäbe unten im Träger, bis zur Stirne**

$$
n_u = 3
$$

**Durchmesser der Stäbe unten im Träger**

$$
\varnothing_u = 16\,\mathrm{mm}
$$

#### Form

Ein Träger von 650 mm Höhe liegt mit einer Nase auf, 350 mm hoch und 260 mm lang. V ist die Auflagerkraft, positiv, wenn er aufliegt; N wirkt waagrecht am Lager.

**Höhe vom Zugband bis zur Oberfläche**

$$
d = h - c - \frac{\varnothing}{2} = 350\,\mathrm{mm} - 35\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 308\,\mathrm{mm}
$$

**Von der Ausklinkung bis zur Mitte der Aufhängung**

$$
e_h = e_1 + \frac{\left(n_h - 1\right) \cdot s_h}{2} = 40\,\mathrm{mm} + \frac{\left(4 - 1\right) \cdot 50\,\mathrm{mm}}{2} = 115\,\mathrm{mm}
$$

> **Annahme:** Die Auflagerkraft geht in einer schrägen Strebe nach oben zur Aufhängung, unten in der Nase hält sie das Zugband.

> **Annahme:** Die Bügel der Aufhängung tragen die ganze Auflagerkraft; hinter ihnen steht die Strebe im Träger unter 45°.

> **Annahme:** N zählt in beiden Richtungen als Zug an der Nase.

> **Annahme:** Das Zugband hat mässigen Verbund, die Stäbe unten im Träger guten.

#### Nicht geprüft

Der Träger hinter der Aufhängung: Biegung und Querkraft, und ob seine Bügel eine Strebe unter 45° erlauben.

Wie die Bügel oben und unten verankert sind: sie umfassen dort Stäbe.

Die liegenden Bügel in der Nase, welche die Strebe zusammenhalten: üblich ist zusammen mindestens ein Viertel des Zugbands.

Die Rissbreite in der Ecke der Ausklinkung. Schräge Stäbe dort helfen, zählen hier aber nicht.

Das Abplatzen der Ecke hinter der Lagerplatte, das Lager selbst und eine Kraft quer zum Träger.

Ermüdung, Erdbeben und Brand.

### Druck an der Lagerplatte

#### Druck an der Lagerplatte – GZT

**Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,L} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was der Beton an der Lagerplatte trägt**

$$
F_{Rd} = l_P \cdot b_P \cdot f_{c,L} = 100\,\mathrm{mm} \cdot 200\,\mathrm{mm} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2} = 320\,\mathrm{kN}
$$

**Last gegen Widerstand**

$$
F_{Ed} = 200\,\mathrm{kN} \quad \le \quad F_{Rd} = 320\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{N,\text{GZT}} = \frac{F_{Rd}}{F_{Ed}} = \frac{320\,\mathrm{kN}}{200\,\mathrm{kN}} = 1.60 \quad \Rightarrow \quad \text{erfüllt}
$$

### Schräge Strebe

#### Schräge Strebe – GZT

**Festigkeit der Strebe: Bewehrung quert sie schief** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd} = 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 11\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung** *(nach Vorgabe)*

$$
\begin{aligned}
  a &= a_c + e_h + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 100\,\mathrm{mm} + 115\,\mathrm{mm} + \left(350\,\mathrm{mm} - 308\,\mathrm{mm}\right) \cdot \frac{40\,\mathrm{kN}}{200\,\mathrm{kN}} \\
  &= 223.4\,\mathrm{mm}
\end{aligned}
$$

**So hoch drückt sie am anderen Ende waagrecht** *(nach Vorgabe)*

$$
\begin{aligned}
  y &= d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}} \\
  &= 308\,\mathrm{mm} - \sqrt{\left(308\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 200\,\mathrm{kN} \cdot 223.4\,\mathrm{mm}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 47.6\,\mathrm{mm}
\end{aligned}
$$

**Hebelarm der inneren Kräfte** *(nach Vorgabe)*

$$
z = d - \frac{y}{2} = 308\,\mathrm{mm} - \frac{47.6\,\mathrm{mm}}{2} = 284.2\,\mathrm{mm}
$$

**Winkel der Strebe gegen die Waagrechte**

$$
\theta = \arctan\left[\frac{z}{a}\right] = \arctan\left[\frac{284.2\,\mathrm{mm}}{223.4\,\mathrm{mm}}\right] = 51.8{}^{\circ}
$$

**Druck in der Strebe**

$$
D_{Ed} = \frac{F_{Ed}}{\sin \theta} = \frac{200\,\mathrm{kN}}{\sin 51.8{}^{\circ}} = 254.4\,\mathrm{kN}
$$

**Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens** *(nach Vorgabe)*

$$
\begin{aligned}
  w_S &= l_P \cdot \sin \theta + 2 \cdot \left(h - d\right) \cdot \cos \theta \\
  &= 100\,\mathrm{mm} \cdot \sin 51.8{}^{\circ} + 2 \cdot \left(350\,\mathrm{mm} - 308\,\mathrm{mm}\right) \cdot \cos 51.8{}^{\circ} \\
  &= 130.5\,\mathrm{mm}
\end{aligned}
$$

**Ihre Breite: im Knoten breitet sie sich 1 : 2 aus** *(nach Vorgabe)*

$$
\begin{aligned}
  b_S &= \min\left[b;\ b_P + 2 \cdot \left(h - d\right)\right] \\
  &= \min\left[300\,\mathrm{mm};\ 200\,\mathrm{mm} + 2 \cdot \left(350\,\mathrm{mm} - 308\,\mathrm{mm}\right)\right] \\
  &= 284\,\mathrm{mm}
\end{aligned}
$$

**Was die Strebe trägt** *(SIA 262:2025, 4.2.1.7)*

$$
D_{Rd} = w_S \cdot b_S \cdot f_{c,S} = 130.5\,\mathrm{mm} \cdot 284\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2} = 407.8\,\mathrm{kN}
$$

**Druck gegen Widerstand der Strebe**

$$
D_{Ed} = 254.4\,\mathrm{kN} \quad \le \quad D_{Rd} = 407.8\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{D,\text{GZT}} = \frac{D_{Rd}}{D_{Ed}} = \frac{407.8\,\mathrm{kN}}{254.4\,\mathrm{kN}} = 1.60 \quad \Rightarrow \quad \text{erfüllt}
$$

### Zugband

#### Zugband – GZT

**Festigkeit der Strebe: Bewehrung quert sie schief** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd} = 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 11\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung** *(nach Vorgabe)*

$$
\begin{aligned}
  a &= a_c + e_h + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}} \\
  &= 100\,\mathrm{mm} + 115\,\mathrm{mm} + \left(350\,\mathrm{mm} - 308\,\mathrm{mm}\right) \cdot \frac{40\,\mathrm{kN}}{200\,\mathrm{kN}} \\
  &= 223.4\,\mathrm{mm}
\end{aligned}
$$

**So hoch drückt sie am anderen Ende waagrecht** *(nach Vorgabe)*

$$
\begin{aligned}
  y &= d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}} \\
  &= 308\,\mathrm{mm} - \sqrt{\left(308\,\mathrm{mm}\right)^{2} - \frac{2 \cdot 200\,\mathrm{kN} \cdot 223.4\,\mathrm{mm}}{300\,\mathrm{mm} \cdot 11\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 47.6\,\mathrm{mm}
\end{aligned}
$$

**Hebelarm der inneren Kräfte** *(nach Vorgabe)*

$$
z = d - \frac{y}{2} = 308\,\mathrm{mm} - \frac{47.6\,\mathrm{mm}}{2} = 284.2\,\mathrm{mm}
$$

**Zug im Zugband, dazu die Kraft längs** *(nach Vorgabe)*

$$
\begin{aligned}
  T_{Ed} &= F_{Ed} \cdot \max\left[\frac{a}{z};\ 0.4\right] + H_{Ed} \\
  &= 200\,\mathrm{kN} \cdot \max\left[\frac{223.4\,\mathrm{mm}}{284.2\,\mathrm{mm}};\ 0.4\right] + 40\,\mathrm{kN} \\
  &= 197.2\,\mathrm{kN}
\end{aligned}
$$

**Querschnitt des Zugbands**

$$
A_s = n \cdot \frac{\pi \cdot \left(\varnothing\right)^{2}}{4} = 4 \cdot \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4} = 616\,\mathrm{mm}^{2}
$$

**Was die Stäbe halten**

$$
T_{Rd} = A_s \cdot f_{yd} = 616\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 267.7\,\mathrm{kN}
$$

**Zug gegen Widerstand der Stäbe**

$$
T_{Ed} = 197.2\,\mathrm{kN} \quad \le \quad T_{Rd} = 267.7\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{T,\text{GZT}} = \frac{T_{Rd}}{T_{Ed}} = \frac{267.7\,\mathrm{kN}}{197.2\,\mathrm{kN}} = 1.36 \quad \Rightarrow \quad \text{erfüllt}
$$

### Verankerung des Zugbands

#### Verankerung des Zugbands – GZT

**Zug im Zugband, wie dort hergeleitet**

$$
T_{Ed} = 197.2\,\mathrm{kN}
$$

**Stahlspannung im Zugband**

$$
\sigma_{sd} = \frac{T_{Ed}}{A_s} = \frac{197.2\,\mathrm{kN}}{616\,\mathrm{mm}^{2}} = 320\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Lichter Abstand der Stäbe**

$$
c_s = \frac{b - 2 \cdot c - n \cdot \varnothing}{n - 1} = \frac{300\,\mathrm{mm} - 2 \cdot 35\,\mathrm{mm} - 4 \cdot 14\,\mathrm{mm}}{4 - 1} = 58\,\mathrm{mm}
$$

**Rechnerische Überdeckung** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing\right] \\
  &= \min\left[0.5 \cdot 58\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 14\,\mathrm{mm}\right] \\
  &= 29\,\mathrm{mm}
\end{aligned}
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.2 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \\
  &= \max\left[50 \cdot 1.2 \cdot 14 \cdot \left(\frac{320}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{14}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 14}{29}\right)^{1/2};\ 10 \cdot 14\right] \\
  &= 366\,\mathrm{mm} \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Mit Haken am Ende: 15 Durchmesser kürzer** *(SIA 262:2025, 5.2.5.8)*

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right] \\
  &= \max\left[366\,\mathrm{mm} - 15 \cdot 14\,\mathrm{mm};\ 10 \cdot 14\,\mathrm{mm}\right] \\
  &= 156\,\mathrm{mm}
\end{aligned}
$$

##### In der Nase

**Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe** *(nach Vorgabe)*

$$
l_{vorh} = l_N - a_c + \frac{l_P}{2} - c = 260\,\mathrm{mm} - 100\,\mathrm{mm} + \frac{100\,\mathrm{mm}}{2} - 35\,\mathrm{mm} = 175\,\mathrm{mm}
$$

**Nötige Länge gegen Länge der Stäbe**

$$
l_{b,h} = 156\,\mathrm{mm} \quad \le \quad l_{vorh} = 175\,\mathrm{mm}
$$

##### Im Träger

**Was hinter der Aufhängung bleibt** *(nach Vorgabe)*

$$
l_T = l_S - 2 \cdot e_h = 650\,\mathrm{mm} - 2 \cdot 115\,\mathrm{mm} = 420\,\mathrm{mm}
$$

**Nötige Länge gegen Länge der Stäbe**

$$
l_{bd} = 366\,\mathrm{mm} \quad \le \quad l_T = 420\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{l,\text{GZT}} = \frac{l_{vorh}}{l_{b,h}} = \frac{175\,\mathrm{mm}}{156\,\mathrm{mm}} = 1.12 \quad \Rightarrow \quad \text{erfüllt}
$$

### Aufhängebewehrung

#### Aufhängebewehrung – GZT

**Querschnitt der Bügel, je zwei Schenkel**

$$
A_{s,h} = 2 \cdot n_h \cdot \frac{\pi \cdot \left(\varnothing_h\right)^{2}}{4} = 2 \cdot 4 \cdot \frac{\pi \cdot \left(10\,\mathrm{mm}\right)^{2}}{4} = 628\,\mathrm{mm}^{2}
$$

**Was die Bügel aufhängen** *(SIA 262:2025, 4.3.3.4.5)*

$$
F_{h,Rd} = A_{s,h} \cdot f_{yd} = 628\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 273.2\,\mathrm{kN}
$$

**Auflagerkraft gegen Widerstand der Bügel**

$$
F_{Ed} = 200\,\mathrm{kN} \quad \le \quad F_{h,Rd} = 273.2\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Fh,\text{GZT}} = \frac{F_{h,Rd}}{F_{Ed}} = \frac{273.2\,\mathrm{kN}}{200\,\mathrm{kN}} = 1.37 \quad \Rightarrow \quad \text{erfüllt}
$$

### Stäbe unten im Träger

#### Stäbe unten im Träger – GZT

**Zug in den Stäben unten, die Strebe im Träger unter 45°** *(nach Vorgabe)*

$$
T_{u,Ed} = F_{Ed} \cdot \cot 45^{\circ} = 200\,\mathrm{kN} \cdot \cot 45^{\circ} = 200\,\mathrm{kN}
$$

**Querschnitt der Stäbe unten**

$$
A_{s,u} = n_u \cdot \frac{\pi \cdot \left(\varnothing_u\right)^{2}}{4} = 3 \cdot \frac{\pi \cdot \left(16\,\mathrm{mm}\right)^{2}}{4} = 603\,\mathrm{mm}^{2}
$$

**Was die Stäbe halten**

$$
T_{u,Rd} = A_{s,u} \cdot f_{yd} = 603\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 262.3\,\mathrm{kN}
$$

**Zug gegen Widerstand der Stäbe**

$$
T_{u,Ed} = 200\,\mathrm{kN} \quad \le \quad T_{u,Rd} = 262.3\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Tu,\text{GZT}} = \frac{T_{u,Rd}}{T_{u,Ed}} = \frac{262.3\,\mathrm{kN}}{200\,\mathrm{kN}} = 1.31 \quad \Rightarrow \quad \text{erfüllt}
$$

### Verankerung der Stäbe unten

#### Verankerung der Stäbe unten – GZT

**Zug in den Stäben unten, die Strebe im Träger unter 45°** *(nach Vorgabe)*

$$
T_{u,Ed} = F_{Ed} \cdot \cot 45^{\circ} = 200\,\mathrm{kN} \cdot \cot 45^{\circ} = 200\,\mathrm{kN}
$$

**Querschnitt der Stäbe unten**

$$
A_{s,u} = n_u \cdot \frac{\pi \cdot \left(\varnothing_u\right)^{2}}{4} = 3 \cdot \frac{\pi \cdot \left(16\,\mathrm{mm}\right)^{2}}{4} = 603\,\mathrm{mm}^{2}
$$

**Stahlspannung in den Stäben unten**

$$
\sigma_{su} = \frac{T_{u,Ed}}{A_{s,u}} = \frac{200\,\mathrm{kN}}{603\,\mathrm{mm}^{2}} = 332\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Lichter Abstand der Stäbe**

$$
c_s = \frac{b - 2 \cdot c - n_u \cdot \varnothing_u}{n_u - 1} = \frac{300\,\mathrm{mm} - 2 \cdot 35\,\mathrm{mm} - 3 \cdot 16\,\mathrm{mm}}{3 - 1} = 91\,\mathrm{mm}
$$

**Rechnerische Überdeckung** *(SIA 262:2025, 5.2.5.3, (105))*

$$
\begin{aligned}
  c_d &= \min\left[0.5 \cdot c_s;\ c;\ c;\ 3.75 \cdot \varnothing_u\right] \\
  &= \min\left[0.5 \cdot 91\,\mathrm{mm};\ 35\,\mathrm{mm};\ 35\,\mathrm{mm};\ 3.75 \cdot 16\,\mathrm{mm}\right] \\
  &= 35\,\mathrm{mm}
\end{aligned}
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
\begin{aligned}
  l_{bd} &= \max\left[50 \cdot 1.0 \cdot \varnothing_u \cdot \left(\frac{\sigma_{su}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_u}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_u}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_u\right] \\
  &= \max\left[50 \cdot 1.0 \cdot 16 \cdot \left(\frac{332}{435}\right)^{3/2} \cdot \left(\frac{25}{30}\right)^{1/2} \cdot \left(\frac{16}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot 16}{35}\right)^{1/2};\ 10 \cdot 16\right] \\
  &= 374\,\mathrm{mm} \quad \left(\varnothing_u\ \text{in}\ \mathrm{mm},\ \sigma_{su}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Mit Haken am Ende: 15 Durchmesser kürzer** *(SIA 262:2025, 5.2.5.8)*

$$
\begin{aligned}
  l_{b,h} &= \max\left[l_{bd} - 15 \cdot \varnothing_u;\ 10 \cdot \varnothing_u\right] \\
  &= \max\left[374\,\mathrm{mm} - 15 \cdot 16\,\mathrm{mm};\ 10 \cdot 16\,\mathrm{mm}\right] \\
  &= 160\,\mathrm{mm}
\end{aligned}
$$

**Von der Stirne bis hinter die Aufhängung** *(nach Vorgabe)*

$$
l_u = 2 \cdot e_h - c = 2 \cdot 115\,\mathrm{mm} - 35\,\mathrm{mm} = 195\,\mathrm{mm}
$$

**Nötige Länge gegen Länge der Stäbe**

$$
l_{b,h} = 160\,\mathrm{mm} \quad \le \quad l_u = 195\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{lu,\text{GZT}} = \frac{l_u}{l_{b,h}} = \frac{195\,\mathrm{mm}}{160\,\mathrm{mm}} = 1.22 \quad \Rightarrow \quad \text{erfüllt}
$$

### Ankerplatte: Träger an der Wand

**Höhe des Blechs, längs der Platte**

$$
h_B = 220\,\mathrm{mm}
$$

**Dicke des Blechs**

$$
t_B = 12\,\mathrm{mm}
$$

**Abstand der Querkraft von der Platte**

$$
e = 60\,\mathrm{mm}
$$

**Dicke der Kehlnaht, auf jeder Seite des Blechs**

$$
a = 5\,\mathrm{mm}
$$

**Zugfestigkeit des Schweissguts** *(SIA 263:2013, 6.3.2.2)*

$$
f_{uE} = 510\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Höhe der Ankerplatte**

$$
h_P = 260\,\mathrm{mm}
$$

**Breite der Ankerplatte**

$$
b_P = 200\,\mathrm{mm}
$$

**Dicke der Ankerplatte**

$$
t_P = 20\,\mathrm{mm}
$$

**Kopfbolzen nebeneinander, in jeder der zwei Reihen**

$$
n = 2
$$

**Abstand der Bolzen nebeneinander**

$$
g = 120\,\mathrm{mm}
$$

**Abstand der zwei Reihen**

$$
p = 160\,\mathrm{mm}
$$

**Durchmesser des Schafts**

$$
d = 22\,\mathrm{mm}
$$

**Länge der Bolzen mit Kopf, nach dem Schweissen**

$$
h = 150\,\mathrm{mm}
$$

**Durchmesser des Kopfs**

$$
d_K = 35\,\mathrm{mm}
$$

**Höhe des Kopfs**

$$
k = 10\,\mathrm{mm}
$$

**Zugfestigkeit der Bolzen** *(SIA 263:2013, 3.4.3, Tabelle 3)*

$$
f_{u,B} = 450\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Streckgrenze der Bolzen** *(SIA 263:2013, 3.4.3, Tabelle 3)*

$$
f_{y,B} = 350\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Von den oberen Bolzen zum oberen Rand des Betons**

$$
c_o = 1500\,\mathrm{mm}
$$

**Von den unteren Bolzen zum unteren Rand des Betons**

$$
c_u = 1500\,\mathrm{mm}
$$

**Von den äussersten Bolzen zum seitlichen Rand des Betons**

$$
c_s = 1500\,\mathrm{mm}
$$

**Dicke des Betons hinter der Platte**

$$
d_W = 250\,\mathrm{mm}
$$

#### Form

Eine Platte 260 × 200 × 20 mm mit zwei Reihen zu 2 Kopfbolzen ⌀22, daran ein Blech von 220 × 12 mm. V wirkt 60 mm vor der Platte, nach unten positiv; N zieht auf der Höhe ihrer Mitte.

**So weit neben dem Blech drückt die Platte noch, elastisch** *(nach Vorgabe)*

$$
c = t_P \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{cd}}} = 20\,\mathrm{mm} \cdot \sqrt{\frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{3 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}} = 47.5\,\mathrm{mm}
$$

**Breite des Streifens, der drückt** *(nach Vorgabe)*

$$
b_c = \min\left[b_P;\ t_B + 2 \cdot c\right] = \min\left[200\,\mathrm{mm};\ 12\,\mathrm{mm} + 2 \cdot 47.5\,\mathrm{mm}\right] = 107\,\mathrm{mm}
$$

**Von der Mitte der Platte bis zum äusseren Ende des Drucks** *(nach Vorgabe)*

$$
r_c = \min\left[\frac{h_P}{2};\ \frac{h_B}{2} + c\right] = \min\left[\frac{260\,\mathrm{mm}}{2};\ \frac{220\,\mathrm{mm}}{2} + 47.5\,\mathrm{mm}\right] = 130\,\mathrm{mm}
$$

**Breite, auf der die Platte den Zug der Bolzen zum Blech trägt** *(nach Vorgabe)*

$$
\begin{aligned}
  b_t &= \min\left[m_1;\ \frac{p}{2}\right] + \min\left[m_1;\ \frac{h_B - p}{2}\right] \\
  &= \min\left[54\,\mathrm{mm};\ \frac{160\,\mathrm{mm}}{2}\right] + \min\left[54\,\mathrm{mm};\ \frac{220\,\mathrm{mm} - 160\,\mathrm{mm}}{2}\right] \\
  &= 84\,\mathrm{mm}
\end{aligned}
$$

> **Annahme:** Auf der einen Seite ziehen die Bolzen, auf der anderen drückt die Platte am Ende des Blechs mit f\_cd auf den Beton.

> **Annahme:** Alle Bolzen teilen sich die Querkraft gleich; Reibung zählt nicht.

> **Annahme:** Durch die Bolzen kann ein Riss im Beton gehen.

> **Annahme:** Was der Beton auf Zug und an seinen Kanten hält, folgt der SN EN 1992-4 aus zweiter Hand: die Norm selbst lag nicht vor.

#### Nicht geprüft

Der Anschluss am Blech selbst, etwa seine Schrauben: das sagt ein Fahnenblech.

Die Wand oder Stütze: wie sie V, N und das Moment weiterträgt, und ihre Bewehrung.

Das Spalten des Betons. Bügel dicht neben den Bolzen helfen gegen alles, was ausbricht; sie zählen hier nicht.

Die Schweissung der Bolzen auf der Platte.

Eine Kraft quer zum Blech und ein Moment aus dem Träger.

Ermüdung, Erdbeben und Brand.

### Spannung im Blech

#### Spannung im Blech – GZT

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_B} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_B\right)^{2}} = \frac{20\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 4.8\,\mathrm{kNm}}{12\,\mathrm{mm} \cdot \left(220\,\mathrm{mm}\right)^{2}} = 57.2\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_B} = \frac{80\,\mathrm{kN}}{12\,\mathrm{mm} \cdot 220\,\mathrm{mm}} = 30.3\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\begin{aligned}
  \sigma_{v,Ed} &= \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}} \\
  &= \sqrt{\left(57.2\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2} + 3 \cdot \left(30.3\,\mathrm{N}/\mathrm{mm}^{2}\right)^{2}} \\
  &= 77.6\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Vergleichsspannung gegen Streckgrenze**

$$
\sigma_{v,Ed} = 77.6\,\mathrm{N}/\mathrm{mm}^{2} \quad \le \quad f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Erfüllungsgrad**

$$
\alpha_{sig,\text{GZT}} = \frac{f_{yd}}{\sigma_{v,Ed}} = \frac{338\,\mathrm{N}/\mathrm{mm}^{2}}{77.6\,\mathrm{N}/\mathrm{mm}^{2}} = 4.36 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kehlnaht

#### Kehlnaht – GZT

**Je Naht am äussersten Punkt, aus N und M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}} = \frac{20\,\mathrm{kN}}{2 \cdot 220\,\mathrm{mm}} + \frac{6 \cdot 4.8\,\mathrm{kNm}}{2 \cdot \left(220\,\mathrm{mm}\right)^{2}} = 343\,\mathrm{N}/\mathrm{mm}
$$

**Je Naht aus V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w} = \frac{80\,\mathrm{kN}}{2 \cdot 220\,\mathrm{mm}} = 182\,\mathrm{N}/\mathrm{mm}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}} = \sqrt{\left(343\,\mathrm{N}/\mathrm{mm}\right)^{2} + \left(182\,\mathrm{N}/\mathrm{mm}\right)^{2}} = 388\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}} = 5\,\mathrm{mm} \cdot \frac{0.6 \cdot 510\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1224\,\mathrm{N}/\mathrm{mm}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}} = 5\,\mathrm{mm} \cdot \sqrt{2} \cdot \frac{0.8 \cdot 355\,\mathrm{N}/\mathrm{mm}^{2}}{1.25} = 1607\,\mathrm{N}/\mathrm{mm}
$$

**Kraft je Länge gegen Widerstand der Naht**

$$
F_{Ed} = 388\,\mathrm{N}/\mathrm{mm} \quad \le \quad F_{w,Rd} = 1224\,\mathrm{N}/\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{Fw,\text{GZT}} = \frac{F_{w,Rd}}{F_{Ed}} = \frac{1224\,\mathrm{N}/\mathrm{mm}}{388\,\mathrm{N}/\mathrm{mm}} = 3.15 \quad \Rightarrow \quad \text{erfüllt}
$$

### Druck unter der Ankerplatte

#### Druck unter der Ankerplatte – GZT

**V greift neben der Platte an und dreht an ihr**

$$
M_{Ed} = V_{Ed} \cdot e = 80\,\mathrm{kN} \cdot 60\,\mathrm{mm} = 4.8\,\mathrm{kNm}
$$

**Von den gezogenen Bolzen bis zum äusseren Ende des Drucks** *(nach Vorgabe)*

$$
D = \frac{p}{2} + r_c = \frac{160\,\mathrm{mm}}{2} + 130\,\mathrm{mm} = 210\,\mathrm{mm}
$$

**Wie hoch der gedrückte Streifen ist** *(nach Vorgabe)*

$$
\begin{aligned}
  y &= D - \sqrt{\left(D\right)^{2} - \frac{2 \cdot \left(M_{Ed} - N_{Ed} \cdot p / 2\right)}{b_c \cdot f_{cd}}} \\
  &= 210\,\mathrm{mm} - \sqrt{\left(210\,\mathrm{mm}\right)^{2} - \frac{2 \cdot \left(4.8\,\mathrm{kNm} - 20\,\mathrm{kN} \cdot 160\,\mathrm{mm} / 2\right)}{107\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}} \\
  &= 7.2\,\mathrm{mm}
\end{aligned}
$$

**Der Druck in ihm** *(nach Vorgabe)*

$$
C_{Ed} = b_c \cdot y \cdot f_{cd} = 107\,\mathrm{mm} \cdot 7.2\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 15.5\,\mathrm{kN}
$$

**Zug der einen Reihe** *(nach Vorgabe)*

$$
T_{Ed} = C_{Ed} + N_{Ed} = 15.5\,\mathrm{kN} + 20\,\mathrm{kN} = 35.5\,\mathrm{kN}
$$

**So hoch darf er höchstens sein: bis zur Mitte der Platte** *(nach Vorgabe)*

$$
y_{max} = r_c = 130\,\mathrm{mm}
$$

**Was der Beton dort trägt** *(nach Vorgabe)*

$$
C_{Rd} = b_c \cdot y_{max} \cdot f_{cd} = 107\,\mathrm{mm} \cdot 130\,\mathrm{mm} \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 278.1\,\mathrm{kN}
$$

**Druck gegen Widerstand**

$$
C_{Ed} = 15.5\,\mathrm{kN} \quad \le \quad C_{Rd} = 278.1\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{C,\text{GZT}} = \frac{C_{Rd}}{C_{Ed}} = \frac{278.1\,\mathrm{kN}}{15.5\,\mathrm{kN}} = 17.93 \quad \Rightarrow \quad \text{erfüllt}
$$

### Biegung der Ankerplatte

#### Biegung der Ankerplatte – GZT

**Zug der einen Reihe, wie unter «Druck unter der Ankerplatte»**

$$
T_{Ed} = 35.5\,\mathrm{kN}
$$

**Zug je Bolzen**

$$
N_{Ed,1} = \frac{T_{Ed}}{n} = \frac{35.5\,\mathrm{kN}}{2} = 17.8\,\mathrm{kN}
$$

**Moment in der Platte am Blech, aus den Bolzen einer Seite** *(nach Vorgabe)*

$$
M_{p,Ed} = N_{Ed,1} \cdot \Sigma m = 17.8\,\mathrm{kN} \cdot 54\,\mathrm{mm} = 0.96\,\mathrm{kNm}
$$

**Moment, das die Platte plastisch trägt** *(SIA 263:2013, 5.1.1.2; 5.1.3.1)*

$$
M_{p,Rd} = \frac{b_t \cdot t_P^{2}}{4} \cdot f_{yd} = \frac{84\,\mathrm{mm} \cdot \left(20\,\mathrm{mm}\right)^{2}}{4} \cdot 338\,\mathrm{N}/\mathrm{mm}^{2} = 2.84\,\mathrm{kNm}
$$

**Moment gegen Biegewiderstand**

$$
M_{p,Ed} = 0.96\,\mathrm{kNm} \quad \le \quad M_{p,Rd} = 2.84\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{Mp,\text{GZT}} = \frac{M_{p,Rd}}{M_{p,Ed}} = \frac{2.84\,\mathrm{kNm}}{0.96\,\mathrm{kNm}} = 2.96 \quad \Rightarrow \quad \text{erfüllt}
$$

### Stahl der Kopfbolzen

#### Stahl der Kopfbolzen – GZT

**Querschnitt eines Bolzens**

$$
A_s = \frac{\pi \cdot \left(d\right)^{2}}{4} = \frac{\pi \cdot \left(22\,\mathrm{mm}\right)^{2}}{4} = 380\,\mathrm{mm}^{2}
$$

**Widerstandsbeiwert des Bolzens auf Zug** *(SN EN 1992-4, 7.2.1.3, aus zweiter Hand)*

$$
\gamma_{Ms} = \max\left[1.2 \cdot \frac{f_{u,B}}{f_{y,B}};\ 1.4\right] = \max\left[1.2 \cdot \frac{450\,\mathrm{N}/\mathrm{mm}^{2}}{350\,\mathrm{N}/\mathrm{mm}^{2}};\ 1.4\right] = 1.54
$$

**Was der Schaft auf Zug trägt** *(SN EN 1992-4, 7.2.1.3, aus zweiter Hand)*

$$
N_{Rd,s} = \frac{A_s \cdot f_{u,B}}{\gamma_{Ms}} = \frac{380\,\mathrm{mm}^{2} \cdot 450\,\mathrm{N}/\mathrm{mm}^{2}}{1.54} = 110.9\,\mathrm{kN}
$$

**Was der Schaft auf Schub trägt** *(SIA 264:2014, 6.1.2.1, (30) und (31))*

$$
V_{Rd,s} = \frac{0.8 \cdot f_{u} \cdot A_s}{1.25} = \frac{0.8 \cdot 450\,\mathrm{N}/\mathrm{mm}^{2} \cdot 380\,\mathrm{mm}^{2}}{1.25} = 109.5\,\mathrm{kN}
$$

**Zug der einen Reihe, wie unter «Druck unter der Ankerplatte»**

$$
T_{Ed} = 35.5\,\mathrm{kN}
$$

**Zug je Bolzen**

$$
N_{Ed,1} = \frac{T_{Ed}}{n} = \frac{35.5\,\mathrm{kN}}{2} = 17.8\,\mathrm{kN}
$$

**Schub je Bolzen, auf alle verteilt** *(nach Vorgabe)*

$$
V_{Ed,1} = \frac{V_{Ed}}{2 \cdot n} = \frac{80\,\mathrm{kN}}{2 \cdot 2} = 20\,\mathrm{kN}
$$

**Zug und Schub zusammen, quadratisch** *(SN EN 1992-4, 7.2.3, aus zweiter Hand)*

$$
\eta_{B} = \sqrt{\left(\frac{N_{Ed,1}}{N_{Rd,s}}\right)^{2} + \left(\frac{V_{Ed,1}}{V_{Rd,s}}\right)^{2}} = \sqrt{\left(\frac{17.8\,\mathrm{kN}}{110.9\,\mathrm{kN}}\right)^{2} + \left(\frac{20\,\mathrm{kN}}{109.5\,\mathrm{kN}}\right)^{2}} = 0.243
$$

**Beides zusammen gegen eins**

$$
\eta_{B} = 0.243 \quad \le \quad 1 = 1
$$

**Erfüllungsgrad**

$$
\alpha_{B,\text{GZT}} = \frac{1}{\eta_{B}} = \frac{1}{0.243} = 4.12 \quad \Rightarrow \quad \text{erfüllt}
$$

### Beton auf Zug

#### Beton auf Zug – GZT

##### Am Kopf eines Bolzens

**Zug der einen Reihe, wie unter «Druck unter der Ankerplatte»**

$$
T_{Ed} = 35.5\,\mathrm{kN}
$$

**Zug je Bolzen**

$$
N_{Ed,1} = \frac{T_{Ed}}{n} = \frac{35.5\,\mathrm{kN}}{2} = 17.8\,\mathrm{kN}
$$

**Womit der Kopf auf den Beton drückt** *(SN EN 1992-4, 7.2.1.5, aus zweiter Hand)*

$$
A_h = \frac{\pi}{4} \cdot \left(\left(d_K\right)^{2} - \left(d\right)^{2}\right) = \frac{\pi}{4} \cdot \left(\left(35\,\mathrm{mm}\right)^{2} - \left(22\,\mathrm{mm}\right)^{2}\right) = 582\,\mathrm{mm}^{2}
$$

**Bis der Kopf durch den Beton zieht** *(SN EN 1992-4, 7.2.1.5, aus zweiter Hand)*

$$
N_{Rd,p} = \frac{k_2 \cdot A_h \cdot f_{ck}}{\gamma_c} = \frac{7.5 \cdot 582\,\mathrm{mm}^{2} \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}{1.5} = 87.3\,\mathrm{kN}
$$

**Kraft gegen Widerstand**

$$
N_{Ed,1} = 17.8\,\mathrm{kN} \quad \le \quad N_{Rd,p} = 87.3\,\mathrm{kN}
$$

##### Ausbruch des Betons

**Zug der einen Reihe**

$$
N_{Ed,g} = 35.5\,\mathrm{kN}
$$

**Tiefe der Bolzen, bis unter den Kopf** *(nach Vorgabe)*

$$
h_{ef} = h - k = 150\,\mathrm{mm} - 10\,\mathrm{mm} = 140\,\mathrm{mm}
$$

**Der Kegel eines Bolzens allein, in N und mm** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\begin{aligned}
  N^{0}_{Rk,c} &= k_1 \cdot \sqrt{f_{ck}} \cdot \left(h_{ef}\right)^{1.5} \\
  &= 8.9 \cdot \sqrt{30} \cdot \left(140\right)^{1.5} \\
  &= 80.8\,\mathrm{kN} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ h_{ef}\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Seine Fläche an der Oberfläche** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
A^{0}_{c,N} = \left(3 \cdot h_{ef}\right)^{2} = \left(3 \cdot 140\,\mathrm{mm}\right)^{2} = 176400\,\mathrm{mm}^{2}
$$

**Die Fläche aller zusammen, bis zu den Rändern des Betons** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
A_{c,N} = h_A \cdot b_A = 420\,\mathrm{mm} \cdot 540\,\mathrm{mm} = 226800\,\mathrm{mm}^{2}
$$

**Beiwert für einen nahen Rand** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\psi_s = \min\left[0.7 + 0.3 \cdot \frac{c}{1.5 \cdot h_{ef}};\ 1\right] = \min\left[0.7 + 0.3 \cdot \frac{1500\,\mathrm{mm}}{1.5 \cdot 140\,\mathrm{mm}};\ 1\right] = 1
$$

**Beiwert für kurze Bolzen in dichter Bewehrung** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\psi_{re} = \min\left[0.5 + \frac{h_{ef}}{200\,\mathrm{mm}};\ 1\right] = \min\left[0.5 + \frac{140\,\mathrm{mm}}{200\,\mathrm{mm}};\ 1\right] = 1
$$

**Bis der Beton mit den Bolzen ausbricht** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\begin{aligned}
  N_{Rd,c} &= \frac{1}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re} \\
  &= \frac{1}{1.5} \cdot 80.8\,\mathrm{kN} \cdot \frac{226800\,\mathrm{mm}^{2}}{176400\,\mathrm{mm}^{2}} \cdot 1 \cdot 1 \\
  &= 69.2\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand**

$$
N_{Ed,g} = 35.5\,\mathrm{kN} \quad \le \quad N_{Rd,c} = 69.2\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{Nc,\text{GZT}} = \frac{N_{Rd,c}}{N_{Ed,g}} = \frac{69.2\,\mathrm{kN}}{35.5\,\mathrm{kN}} = 1.95 \quad \Rightarrow \quad \text{erfüllt}
$$

### Beton auf Schub

#### Beton auf Schub – GZT

##### Vor einem Bolzen

**Schub je Bolzen, auf alle verteilt** *(nach Vorgabe)*

$$
V_{Ed,1} = \frac{V_{Ed}}{2 \cdot n} = \frac{80\,\mathrm{kN}}{2 \cdot 2} = 20\,\mathrm{kN}
$$

**Was der Beton vor einem Bolzen auf Schub trägt** *(SIA 264:2014, 6.1.2.1, (30) und (31))*

$$
\begin{aligned}
  P_{Rd,c} &= \frac{0.29 \cdot \left(d\right)^{2} \cdot \sqrt{f_{ck} \cdot E_{cm}}}{1.25} \\
  &= \frac{0.29 \cdot \left(22\,\mathrm{mm}\right)^{2} \cdot \sqrt{30\,\mathrm{N}/\mathrm{mm}^{2} \cdot 33620\,\mathrm{N}/\mathrm{mm}^{2}}}{1.25} \\
  &= 112.8\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand**

$$
V_{Ed,1} = 20\,\mathrm{kN} \quad \le \quad P_{Rd,c} = 112.8\,\mathrm{kN}
$$

##### Ausbruch nach hinten

**Tiefe der Bolzen, bis unter den Kopf** *(nach Vorgabe)*

$$
h_{ef} = h - k = 150\,\mathrm{mm} - 10\,\mathrm{mm} = 140\,\mathrm{mm}
$$

**Der Kegel eines Bolzens allein, in N und mm** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\begin{aligned}
  N^{0}_{Rk,c} &= k_1 \cdot \sqrt{f_{ck}} \cdot \left(h_{ef}\right)^{1.5} \\
  &= 8.9 \cdot \sqrt{30} \cdot \left(140\right)^{1.5} \\
  &= 80.8\,\mathrm{kN} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ h_{ef}\ \text{in}\ \mathrm{mm}\right)
\end{aligned}
$$

**Seine Fläche an der Oberfläche** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
A^{0}_{c,N} = \left(3 \cdot h_{ef}\right)^{2} = \left(3 \cdot 140\,\mathrm{mm}\right)^{2} = 176400\,\mathrm{mm}^{2}
$$

**Die Fläche aller zusammen, bis zu den Rändern des Betons** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
A_{c,N} = h_A \cdot b_A = 580\,\mathrm{mm} \cdot 540\,\mathrm{mm} = 313200\,\mathrm{mm}^{2}
$$

**Beiwert für einen nahen Rand** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\psi_s = \min\left[0.7 + 0.3 \cdot \frac{c}{1.5 \cdot h_{ef}};\ 1\right] = \min\left[0.7 + 0.3 \cdot \frac{1500\,\mathrm{mm}}{1.5 \cdot 140\,\mathrm{mm}};\ 1\right] = 1
$$

**Beiwert für kurze Bolzen in dichter Bewehrung** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\psi_{re} = \min\left[0.5 + \frac{h_{ef}}{200\,\mathrm{mm}};\ 1\right] = \min\left[0.5 + \frac{140\,\mathrm{mm}}{200\,\mathrm{mm}};\ 1\right] = 1
$$

**Bis die Bolzen den Beton nach hinten ausbrechen** *(SN EN 1992-4, 7.2.2.4, aus zweiter Hand)*

$$
\begin{aligned}
  V_{Rd,cp} &= \frac{k_8}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re} \\
  &= \frac{2}{1.5} \cdot 80.8\,\mathrm{kN} \cdot \frac{313200\,\mathrm{mm}^{2}}{176400\,\mathrm{mm}^{2}} \cdot 1 \cdot 1 \\
  &= 191.2\,\mathrm{kN}
\end{aligned}
$$

**Kraft gegen Widerstand**

$$
V_{Ed} = 80\,\mathrm{kN} \quad \le \quad V_{Rd,cp} = 191.2\,\mathrm{kN}
$$

##### Kante, zu der die Querkraft drückt

Sie ist weiter weg als 10 · h\_ef und 60 · d und zählt nicht (SN EN 1992-4, 7.2.2.5, aus zweiter Hand).

##### Seitliche Kante

Sie ist weiter weg als 10 · h\_ef und 60 · d und zählt nicht (SN EN 1992-4, 7.2.2.5, aus zweiter Hand).

**Erfüllungsgrad**

$$
\alpha_{Vc,\text{GZT}} = \frac{V_{Rd,cp}}{V_{Ed}} = \frac{191.2\,\mathrm{kN}}{80\,\mathrm{kN}} = 2.39 \quad \Rightarrow \quad \text{erfüllt}
$$

### Beton auf Zug und Schub

#### Beton auf Zug und Schub – GZT

**Zug im Beton, ausgenützt**

$$
\beta_N = \frac{N_{Ed,g}}{N_{Rd,c}} = \frac{35.5\,\mathrm{kN}}{69.2\,\mathrm{kN}} = 0.513
$$

**Schub im Beton, ausgenützt**

$$
\beta_V = \frac{V_{Ed}}{V_{Rd,cp}} = \frac{80\,\mathrm{kN}}{191.2\,\mathrm{kN}} = 0.418
$$

**Beide zusammen, als Teil der Last, die der Beton trägt** *(SN EN 1992-4, 7.2.3, aus zweiter Hand)*

$$
\eta_{c} = \left(\left(\beta_N\right)^{1.5} + \left(\beta_V\right)^{1.5}\right)^{2/3} = \left(\left(0.513\right)^{1.5} + \left(0.418\right)^{1.5}\right)^{2/3} = 0.741
$$

**Beides zusammen gegen eins**

$$
\eta_{c} = 0.741 \quad \le \quad 1 = 1
$$

**Erfüllungsgrad**

$$
\alpha_{NV,\text{GZT}} = \frac{1}{\eta_{c}} = \frac{1}{0.741} = 1.35 \quad \Rightarrow \quad \text{erfüllt}
$$

### Grundbruch: Fundament Stütze

**Reibungswinkel, charakteristisch, «Kies, sandig»**

$$
\varphi'_k = 32{}^{\circ}
$$

**Partialfaktor des Reibungswinkels** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Reibungswinkel, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

**Kohäsion, charakteristisch, «Kies, sandig»**

$$
c'_k = 0\,\mathrm{kPa}
$$

**Partialfaktor der Kohäsion** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_c = 1.5
$$

**Kohäsion, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{0\,\mathrm{kPa}}{1.5} = 0\,\mathrm{kPa}
$$

**Raumlast des Bodens, ohne Partialfaktor, «Kies, sandig»** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Bodens unter dem Grundwasser, gesättigt, «Kies, sandig»** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_g = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Grundwassers, «Wasser»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Bodens unter Auftrieb**

$$
\gamma' = \gamma_g - \gamma_w = 22\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 12\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Dauernde Auflast neben dem Fundament** *(Kap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Breite des Fundaments**

$$
b = 2\,\mathrm{m}
$$

**Länge des Fundaments**

$$
L = 2.5\,\mathrm{m}
$$

**Tiefe des höchsten Grundwasserspiegels unter Terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 5\,\mathrm{m}
$$

**Tiefe der Sohle unter Terrain**

$$
t = 1.2\,\mathrm{m}
$$

**Neigung der Sohle**

$$
\alpha = 0{}^{\circ}
$$

**Neigung des Geländes**

$$
\beta = 0{}^{\circ}
$$

**Widerstandsbeiwert des Grundbruchs und des Gleitens** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Grundbruch

**Erweiterte Tragfähigkeitsformel** *(Kap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

> **Hinweis:** Allgemeines Abscheren. Unter Einzel- und Streifenfundamenten, schlaffen Platten und Bauwerken ohne genügende Steifigkeit rät das Buch, örtliches Abscheren anzunehmen oder mit einer Breite von etwa b/2 zu rechnen: der Boden kann dort auf beiden Seiten zugleich brechen (Kap. 9.2.7).

#### Tragfähigkeitsfaktoren

**Tragfähigkeitsfaktor der seitlichen Auflast** *(Kap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 27.51{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) = 13.95
$$

**Tragfähigkeitsfaktor der Kohäsion** *(Kap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{13.95 - 1}{\tan 27.51{}^{\circ}} = 24.86
$$

**Tragfähigkeitsfaktor des Gleitkörpergewichts** *(Kap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(13.95 - 1\right) \cdot \tan 27.51{}^{\circ} = 12.14
$$

#### Gleitkörper und Grundwasser

**Reichweite des Gleitkörpers** *(Kap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 27.51{}^{\circ}} \\
  &= 7.47\,\mathrm{m}
\end{aligned}
$$

**Tiefe des Gleitkörpers** *(Kap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 27.51{}^{\circ}}{2 \cos\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{27.51{}^{\circ}}{2}\right) \tan 27.51{}^{\circ}} \\
  &= 2.92\,\mathrm{m}
\end{aligned}
$$

> **Annahme:** Der Boden ist bis H\_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. 9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über die Schichten, die der Bruch erfasst.

**Überlagerung auf Höhe der Sohle, Grundwasser tiefer** *(Kap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed} = 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.2\,\mathrm{m} + 0\,\mathrm{kPa} = 25.2\,\mathrm{kPa}
$$

**Abstand des Grundwassers unter der Sohle** *(Kap. 9.2.8)*

$$
T = t_1 - t = 5\,\mathrm{m} - 1.2\,\mathrm{m} = 3.8\,\mathrm{m}
$$

**Lage 3: Grundwasser tiefer als der Gleitkörper**

$$
T = 3.8\,\mathrm{m} \quad \ge \quad H_{Gl} = 2.92\,\mathrm{m}
$$

**Raumlast im Gleitkörper, über dem Wasser** *(Kap. 9.2.8)*

$$
\gamma_G = \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Form, Tiefe, Gelände und Sohle

**Formfaktor der Kohäsion** *(Kap. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \frac{13.95}{24.86} = 1.45
$$

**Formfaktor der seitlichen Auflast** *(Kap. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff} = 1 + \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} \cdot \tan 27.51{}^{\circ} = 1.42
$$

**Formfaktor des Gleitkörpergewichts** *(Kap. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L} = 1 - 0.4 \cdot \frac{2\,\mathrm{m}}{2.5\,\mathrm{m}} = 0.68
$$

**Winkel der Einbindetiefe, in Grad** *(Kap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1.2\,\mathrm{m}}{2\,\mathrm{m}} = 31{}^{\circ}
$$

**Tiefenfaktor der Kohäsion** *(Kap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 31 = 1.22 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Tiefenfaktor der seitlichen Auflast** *(Kap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 27.51{}^{\circ} \cdot \left(1 - \sin 27.51{}^{\circ}\right)^{2} \cdot 31 \\
  &= 1.16 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Tiefenfaktor des Gleitkörpergewichts** *(Kap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Geländeneigungsfaktor der Kohäsion** *(Kap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Geländeneigungsfaktor der Auflast und des Gleitkörpers** *(Kap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Für das Gleitkörpergewicht gilt derselbe Faktor: g\_γ = g\_q.

**Sohlneigungsfaktor der Kohäsion** *(Kap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Sohlneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Sohlneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 27.51{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Annahme:** b\_γ mit tan φ wie in Tabelle 9.2.18 – im Text des Kapitels steht tan α; die Tabelle und die Formel für b\_q rechnen mit tan φ.

#### Grundbruch – Tragsicherheit

**Neigung der Last** *(Kap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{150\,\mathrm{kN}}{1500\,\mathrm{kN}} = 5.7{}^{\circ}
$$

**Lastneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.77
\end{aligned}
$$

**Lastneigungsfaktor der Kohäsion** *(Kap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.77 - \frac{1 - 0.77}{13.95 - 1} = 0.76
$$

**Lastneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 150\,\mathrm{kN}}{1500\,\mathrm{kN} + 2\,\mathrm{m} \cdot 2.5\,\mathrm{m} \cdot 0\,\mathrm{kPa} \cdot \cot 27.51{}^{\circ}}\right]^{5} \\
  &= 0.7
\end{aligned}
$$

**Bruchspannung in der Sohle** *(Kap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 0\,\mathrm{kPa} \cdot 24.86 \cdot 1.45 \cdot 1.22 \cdot 0.76 \cdot 1 \cdot 1 + 25.2\,\mathrm{kPa} \cdot 13.95 \cdot 1.42 \cdot 1.16 \cdot 0.77 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 21\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2\,\mathrm{m} \cdot 12.14 \cdot 0.68 \cdot 1 \cdot 0.7 \cdot 1 \cdot 1 \\
  &= 568.8\,\mathrm{kPa}
\end{aligned}
$$

**Grundbruchwiderstand** *(Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R} = \frac{\max\left[0;\ 568.8\,\mathrm{kPa}\right] \cdot 2\,\mathrm{m} \cdot 2.5\,\mathrm{m}}{1.2} = 2369.8\,\mathrm{kN}
$$

**Einwirkung gegen Widerstand**

$$
N_{Ed} = 1500\,\mathrm{kN} \quad \le \quad N_{Rd} = 2369.8\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GB,\text{Tragsicherheit}} = \frac{N_{Rd}}{N_{Ed}} = \frac{2369.8\,\mathrm{kN}}{1500\,\mathrm{kN}} = 1.58 \quad \Rightarrow \quad \text{erfüllt}
$$

**Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Gleiten

**Sohlreibungswinkel, charakteristisch** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 32{}^{\circ};\ 35^\circ\right] = 32{}^{\circ}
$$

**Sohlreibungswinkel, Bemessungswert** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 32{}^{\circ}}{1.2}\right) = 27.51{}^{\circ}
$$

#### Gleiten – Tragsicherheit

**Gleitwiderstand** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{1500\,\mathrm{kN} \cdot \tan 27.51{}^{\circ}}{1.2} = 650.9\,\mathrm{kN}
$$

**Einwirkung gegen Widerstand**

$$
T_{Ed} = 150\,\mathrm{kN} \quad \le \quad T_{Rd} = 650.9\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GL,\text{Tragsicherheit}} = \frac{T_{Rd}}{T_{Ed}} = \frac{650.9\,\mathrm{kN}}{150\,\mathrm{kN}} = 4.34 \quad \Rightarrow \quad \text{erfüllt}
$$

### Kippen des Fundaments

> **Annahme:** Die Kombination gilt für Grundbruch, Gleiten und Kippen zugleich. Fürs Kippen gehört sie nach Typ 1 gebildet (SIA 260:2013, Tabelle 1): mit Werten nach Typ 2, etwa N mit 1.35·G, wäre die haltende Normalkraft zu gross.

#### Kippen – Tragsicherheit

Ohne Moment steht die Last mittig → kein Nachweis.

### Setzung: Fundament Stütze

**Breite des Fundaments**

$$
B = 2\,\mathrm{m}
$$

**Länge des Fundaments**

$$
L = 2.5\,\mathrm{m}
$$

**Pressung aus Wiederbelastung** *(Kap. 8.5)*

$$
q_W = 24\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressung aus Erstbelastung** *(Kap. 8.5)*

$$
q_E = 196\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Zulässige Setzung, je Bauwerk festzulegen** *(SIA 267:2013, 8.5.4.1; Kap. 8.12)*

$$
s_{zul} = 25\,\mathrm{mm}
$$

**Grösste Dicke einer Teilschicht** *(Kap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Dicke der Schicht 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**M\_E-Wert der Schicht 1, Erstbelastung, «Kies, sandig»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E-Wert der Schicht 1, Wiederbelastung, «Kies, sandig»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 180\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Dicke der Schicht 2**

$$
d_{2} = 3\,\mathrm{m}
$$

**M\_E-Wert der Schicht 2, Erstbelastung, «Silt, tonig»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,2} = 15\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E-Wert der Schicht 2, Wiederbelastung, «Silt, tonig»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,2} = 45\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Dicke der Schicht 3**

$$
d_{3} = 4\,\mathrm{m}
$$

**M\_E-Wert der Schicht 3, Erstbelastung, «Moräne»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,3} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E-Wert der Schicht 3, Wiederbelastung, «Moräne»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,3} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Setzung

**Setzung einer Teilschicht** *(Kap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Einflussfaktor unter dem Punkt K

Starres Fundament: gerechnet wird im kennzeichnenden Punkt K – dort setzt sich die schlaffe Last so stark, wie sich das starre Fundament im Mittel setzt.

**Abstand des Punktes K von der Ecke, längs L** *(Kap. 8.10, Bild 8.15)*

$$
x_K = 0.13 \cdot L = 0.13 \cdot 2.5\,\mathrm{m} = 0.33\,\mathrm{m}
$$

**Abstand des Punktes K von der Ecke, längs B** *(Kap. 8.10, Bild 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Einflussfaktor nach Boussinesq in der Tiefe z: die vier Rechtecke, die sich im Punkt treffen** *(Kap. 3.7, Bild 3.15; Anhang, Tabelle A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

#### Teilschichten

Jede Schicht in gleich dicke Teilschichten von höchstens Δz\_max = 0.5 m; J an Ober- und Unterkante, gemittelt (Kap. 8.3, Tabelle 8.4). z ab der Sohle.

**Setzung je Teilschicht**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $0.00$ | $0.50$ | $1.000$ | $0.654$ | $0.827$ | $0.06$ | $1.35$ |
| Kies, sandig | $0.50$ | $1.00$ | $0.654$ | $0.438$ | $0.546$ | $0.04$ | $0.89$ |
| Kies, sandig | $1.00$ | $1.50$ | $0.438$ | $0.332$ | $0.385$ | $0.03$ | $0.63$ |
| Kies, sandig | $1.50$ | $2.00$ | $0.332$ | $0.260$ | $0.296$ | $0.02$ | $0.48$ |
| Silt, tonig | $2.00$ | $2.50$ | $0.260$ | $0.206$ | $0.233$ | $0.06$ | $1.52$ |
| Silt, tonig | $2.50$ | $3.00$ | $0.206$ | $0.166$ | $0.186$ | $0.05$ | $1.22$ |
| Silt, tonig | $3.00$ | $3.50$ | $0.166$ | $0.135$ | $0.150$ | $0.04$ | $0.98$ |
| Silt, tonig | $3.50$ | $4.00$ | $0.135$ | $0.111$ | $0.123$ | $0.03$ | $0.80$ |
| Silt, tonig | $4.00$ | $4.50$ | $0.111$ | $0.093$ | $0.102$ | $0.03$ | $0.67$ |
| Silt, tonig | $4.50$ | $5.00$ | $0.093$ | $0.078$ | $0.085$ | $0.02$ | $0.56$ |
| Moräne | $5.00$ | $5.50$ | $0.078$ | $0.067$ | $0.072$ | $0.00$ | $0.07$ |
| Moräne | $5.50$ | $6.00$ | $0.067$ | $0.057$ | $0.062$ | $0.00$ | $0.06$ |
| Moräne | $6.00$ | $6.50$ | $0.057$ | $0.050$ | $0.054$ | $0.00$ | $0.05$ |
| Moräne | $6.50$ | $7.00$ | $0.050$ | $0.044$ | $0.047$ | $0.00$ | $0.05$ |
| Moräne | $7.00$ | $7.50$ | $0.044$ | $0.039$ | $0.041$ | $0.00$ | $0.04$ |
| Moräne | $7.50$ | $8.00$ | $0.039$ | $0.034$ | $0.036$ | $0.00$ | $0.04$ |
| Moräne | $8.00$ | $8.50$ | $0.034$ | $0.031$ | $0.032$ | $0.00$ | $0.03$ |
| Moräne | $8.50$ | $9.00$ | $0.031$ | $0.028$ | $0.029$ | $0.00$ | $0.03$ |

**Setzung je Schicht**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $0.00$ | $2.00$ | $180.0$ | $60.0$ | $0.14$ | $3.36$ | $3.49$ |
| Silt, tonig | $2.00$ | $5.00$ | $45.0$ | $15.0$ | $0.23$ | $5.75$ | $5.98$ |
| Moräne | $5.00$ | $9.00$ | $250.0$ | $100.0$ | $0.02$ | $0.37$ | $0.38$ |

Am Fuss der untersten Schicht, z = 9.00 m unter der Sohle, kommt noch J = 0.028 der Pressung an; darunter gilt der Baugrund als unzusammendrückbar (Kap. 8.4).

#### Setzung gegen zulässige Setzung

**Setzung aus Wiederbelastung** *(Kap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.4\,\mathrm{mm}
$$

**Setzung aus Erstbelastung** *(Kap. 8.5)*

$$
s_E = \sum \Delta s_E = 9.5\,\mathrm{mm}
$$

**Setzung** *(Kap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.4\,\mathrm{mm} + 9.5\,\mathrm{mm} = 9.9\,\mathrm{mm}
$$

**Setzung gegen zulässige Setzung**

$$
s = 9.9\,\mathrm{mm} \quad \le \quad s_{zul} = 25\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{25\,\mathrm{mm}}{9.9\,\mathrm{mm}} = 2.54 \quad \Rightarrow \quad \text{erfüllt}
$$

### Pfahl: Pfahl Stütze

**Durchmesser des Pfahls** *(SIA 267:2013, 9.5.2.4.7)*

$$
D = 900\,\mathrm{mm}
$$

**Länge des Pfahls**

$$
L = 12\,\mathrm{m}
$$

**Tiefe des Pfahlkopfs unter Terrain**

$$
t_K = 1.5\,\mathrm{m}
$$

**Tiefe des höchsten Grundwasserspiegels unter Terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_w = 3\,\mathrm{m}
$$

**Umrechnungsfaktor des äusseren Widerstands** *(SIA 267:2013, 9.5.2.2.5, (48))*

$$
\eta_a = 0.7
$$

**Dicke der Schicht 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Raumlast der Schicht 1 über dem Grundwasser, «Auffüllung»**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 1 unter dem Grundwasser, «Auffüllung»**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 1, charakteristisch, «Auffüllung»**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Kohäsion der Schicht 1, charakteristisch, «Auffüllung»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Steifemodul der Schicht 1, charakteristisch, «Auffüllung»**

$$
E_{s,k,1} = 10\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Mantelreibung in der Schicht 1, charakteristisch**

$$
q_{s,k,1} = 0\,\mathrm{kPa}
$$

**Dicke der Schicht 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Raumlast der Schicht 2 über dem Grundwasser, «Kies, sandig»**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 2 unter dem Grundwasser, «Kies, sandig»**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 2, charakteristisch, «Kies, sandig»**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Kohäsion der Schicht 2, charakteristisch, «Kies, sandig»**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Steifemodul der Schicht 2, charakteristisch, «Kies, sandig»**

$$
E_{s,k,2} = 60\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Erddruckbeiwert am Mantel in der Schicht 2** *(Kap. 12.5)*

$$
K_{2} = 0.44
$$

**Reibungswinkel Pfahl–Boden in der Schicht 2, als Teil von φ'\_k** *(Kap. 12.5)*

$$
k_{\delta,2} = 1
$$

**Dicke der Schicht 3**

$$
d_{3} = 15\,\mathrm{m}
$$

**Raumlast der Schicht 3 über dem Grundwasser, «Moräne»**

$$
\gamma_{3} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 3 unter dem Grundwasser, «Moräne»**

$$
\gamma_{g,3} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 3, charakteristisch, «Moräne»**

$$
\varphi'_{k,3} = 36{}^{\circ}
$$

**Kohäsion der Schicht 3, charakteristisch, «Moräne»**

$$
c'_{k,3} = 5\,\mathrm{kPa}
$$

**Steifemodul der Schicht 3, charakteristisch, «Moräne»**

$$
E_{s,k,3} = 120\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Erddruckbeiwert am Mantel in der Schicht 3** *(Kap. 12.5)*

$$
K_{3} = 0.41
$$

**Reibungswinkel Pfahl–Boden in der Schicht 3, als Teil von φ'\_k** *(Kap. 12.5)*

$$
k_{\delta,3} = 1
$$

**Raumlast des Grundwassers, «Wasser»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

### Äusserer Widerstand

#### Mantel

**Umfang des Pfahls**

$$
U = \pi \cdot D = \pi \cdot 900\,\mathrm{mm} = 2.827\,\mathrm{m}
$$

**Wirksame Spannung aus dem Gewicht des Bodens darüber, je Schicht über dem Grundwasser mit γ, darunter mit γ\_g** *(Kap. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Mantelreibung drainiert, σ'\_v in der Mitte des Stücks** *(Kap. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

Der Mantel reicht vom Kopf in 1.50 m bis zum Fuss in 13.50 m unter Terrain; je Schicht ein Stück, am Grundwasserspiegel geteilt. Über dem Kopf trägt der Boden nur als Auflast.

**Mantelreibung je Stück**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $h\ [\mathrm{m}]$ | $\sigma'_v\ [\mathrm{kPa}]$ | $q_{s,k}\ [\mathrm{kPa}]$ | $h \cdot q_{s,k}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $0.50$ | – | $0.0$ | $0.0$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $1.00$ | $48.5$ | $13.3$ | $13.3$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $5.00$ | $89.0$ | $24.5$ | $122.3$ |
| 3: Moräne | $8.00$ | $13.50$ | $5.50$ | $154.8$ | $46.1$ | $253.5$ |

**Mantelwiderstand** *(Kap. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k} = 2.827\,\mathrm{m} \cdot 389.2\,\mathrm{kN}/\mathrm{m} = 1100\,\mathrm{kN}
$$

#### Fuss

**Fläche des Fusses**

$$
A_b = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 0.636\,\mathrm{m}^{2}
$$

Der Fuss steht in 13.50 m unter Terrain in Schicht 3, Moräne; sie reicht noch 9.50 m tiefer.

> **Annahme:** Die Schicht unter dem Fuss ist mächtig genug, dass der Fuss sie nicht durchstanzt – die Voraussetzung des Spitzendrucks (Kap. 12.5).

Örtliches Abscheren: bis der Boden am Fuss ganz bricht, müsste sich der Pfahl stark setzen. Darum zählen nur 2/3 von φ'\_k und c'\_k (Kap. 9.2.7, 12.5).

> **Annahme:** Das Buch sieht danach keine weitere Sicherheit am Spitzendruck vor; hier gelten η\_a und γ\_M,a der Norm trotzdem. X wird mit φ'\_k abgelesen, nicht mit 2/3 davon – beides nach Vorgabe, nicht nachgeschlagen.

**Reibungswinkel für örtliches Abscheren** *(Kap. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3} = \tfrac{2}{3} \cdot 36{}^{\circ} = 24{}^{\circ}
$$

**Kohäsion für örtliches Abscheren** *(Kap. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3} = \tfrac{2}{3} \cdot 5\,\mathrm{kPa} = 3.3\,\mathrm{kPa}
$$

**Tragfähigkeitsfaktor der seitlichen Auflast** *(Kap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi^{*}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi^{*}}{2}\right) = e^{\pi \tan 24{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{24{}^{\circ}}{2}\right) = 9.6
$$

**Tragfähigkeitsfaktor der Kohäsion** *(Kap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi^{*}} = \frac{9.6 - 1}{\tan 24{}^{\circ}} = 19.32
$$

**Einbindung in die Schicht am Fuss** *(Kap. 12.4, Bild 12.3)*

$$
h = z_F - z_{o,3} = 13.5\,\mathrm{m} - 8\,\mathrm{m} = 5.5\,\mathrm{m}
$$

**Form- und Tiefenfaktor, abgelesen nach φ'\_k und h/D** *(Kap. 12.5, Bild 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right) = X\left(36{}^{\circ}, \tfrac{5.5\,\mathrm{m}}{900\,\mathrm{mm}}\right) = 2.63
$$

**Wirksame Spannung am Fuss** *(Kap. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u = 190.5\,\mathrm{kPa}
$$

**Spitzendruck, drainiert** *(Kap. 12.5, Bild 12.4)*

$$
\begin{aligned}
  q_{b,k} &= \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X \\
  &= \left(3.3\,\mathrm{kPa} \cdot 19.32 + 190.5\,\mathrm{kPa} \cdot 9.6\right) \cdot 2.63 \\
  &= 4979\,\mathrm{kPa}
\end{aligned}
$$

**Spitzenwiderstand** *(Kap. 12.5, Bild 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k} = 0.636\,\mathrm{m}^{2} \cdot 4979\,\mathrm{kPa} = 3168\,\mathrm{kN}
$$

#### Charakteristischer äusserer Widerstand

**Äusserer Widerstand auf Druck, charakteristisch** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k} = 3168\,\mathrm{kN} + 1100\,\mathrm{kN} = 4268\,\mathrm{kN}
$$

**Äusserer Widerstand auf Zug, charakteristisch: nur der Mantel** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k} = 1100\,\mathrm{kN}
$$

> **Annahme:** Auf Zug trägt nur der Mantel, mit derselben Mantelreibung wie auf Druck – nach Vorgabe, nicht nachgeschlagen. Ein Zugpfahl muss die Zugkraft über seine ganze Länge tragen (SIA 267:2013, 9.5.3.4.2).

#### Bemessungswert auf Druck

> **Annahme:** η\_a ist der Grenzwert für «Berechnung». Der Grenzwert gilt, wenn R\_a,k sehr zuverlässig bestimmt ist; sonst ist η\_a kleiner (SIA 267:2013, 9.5.2.2.6).

**Widerstandsbeiwert auf Druck** *(SIA 267:2013, 9.5.2.2.4, (43))*

$$
\gamma_{M,a} = 1.3
$$

**Äusserer Widerstand auf Druck, Bemessungswert** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 4268\,\mathrm{kN}}{1.3} = 2298\,\mathrm{kN}
$$

#### Bemessungswert auf Zug

**Widerstandsbeiwert auf Zug** *(SIA 267:2013, 9.5.2.2.4, (44))*

$$
\gamma_{M,a} = 1.6
$$

**Äusserer Widerstand auf Zug, Bemessungswert** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d,Z} = \frac{\eta_a \cdot R_{a,k,Z}}{\gamma_{M,a}} = \frac{0.7 \cdot 1100\,\mathrm{kN}}{1.6} = 481\,\mathrm{kN}
$$

#### Äusserer Widerstand – Tragsicherheit

**Einwirkung gegen Widerstand auf Druck**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{a,d} = 2298\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,a,\text{Tragsicherheit}} = \frac{R_{a,d}}{N_{Ed}} = \frac{2298\,\mathrm{kN}}{2000\,\mathrm{kN}} = 1.15 \quad \Rightarrow \quad \text{erfüllt}
$$

**Zahl der Längsstäbe**

$$
n = 12
$$

**Durchmesser der Längsstäbe**

$$
\varnothing_l = 20\,\mathrm{mm}
$$

**Überdeckung der Wendel**

$$
c = 75\,\mathrm{mm}
$$

**Durchmesser der Wendel**

$$
\varnothing_w = 10\,\mathrm{mm}
$$

**Ganghöhe der Wendel** *(SIA 267:2013, 9.6.3.2.4)*

$$
s_w = 150\,\mathrm{mm}
$$

**Umrechnungsfaktor des inneren Widerstands** *(SIA 267:2013, 9.5.2.4.4, (51); 9.5.2.4.9)*

$$
\eta_i = 0.8
$$

### Innerer Widerstand

Einzugeben ist der kleinste Querschnitt längs des Pfahls (SIA 267:2013, 9.5.2.4.5).

#### Querschnitt

**Fläche des Pfahlquerschnitts** *(SIA 267:2013, 9.5.2.4.7)*

$$
A_c = \frac{\pi \cdot D^{2}}{4} = \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 636173\,\mathrm{mm}^{2}
$$

**Fläche der Längsbewehrung**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4} = 12 \cdot \frac{\pi \cdot \left(20\,\mathrm{mm}\right)^{2}}{4} = 3770\,\mathrm{mm}^{2}
$$

**Radius des Kreises, auf dem die Längsstäbe liegen**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2} = \frac{900\,\mathrm{mm}}{2} - 75\,\mathrm{mm} - 10\,\mathrm{mm} - \frac{20\,\mathrm{mm}}{2} = 355\,\mathrm{mm}
$$

Die 12 Stäbe liegen gleichmässig auf diesem Kreis; sie verdrängen den Beton, in dem sie liegen.

**Werkstoffgesetz C30/37, Bemessungswerte: Beiwert der Parabel** *(SIA 262:2025, 4.2.1.6, (27); Untergrenze 1 nach Vorgabe)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right) = \max\left(1;\ \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{400 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 4.2
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Beton, Parabel-Rechteck** *(SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{jenseits der Bruchstauchung}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{Zug, gerissen}) \end{cases}
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Werte des Betons**

$$
f_{cd} = 20\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{c1d} = 2\,\text{‰} \quad \varepsilon_{c2d} = 3.5\,\text{‰}
$$

**Werkstoffgesetz B500B, Bemessungswerte: Stahl, bilinear** *(SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{jenseits der Bruchdehnung}) \end{cases}
$$

**Werkstoffgesetz B500B, Bemessungswerte: Werte des Stahls**

$$
f_{yd} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad f_{yd}^{-} = 435\,\mathrm{N}/\mathrm{mm}^{2} \quad E_s = 200000\,\mathrm{N}/\mathrm{mm}^{2} \quad \varepsilon_{ud} = 4.5\,\%
$$

#### Materialwiderstand auf Druck

**Dehnung im Bruchzustand auf Druck, über den Querschnitt gleich**

$$
\varepsilon = -2\,\text{‰}
$$

**Spannung im Stahl auf Druck, als Betrag**

$$
\sigma_s = 400\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Spannung im Beton auf Druck, als Betrag**

$$
\sigma_c = 20\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Materialwiderstand auf Druck: Beton ohne die Stäbe, dazu die Stäbe** *(SIA 267:2013, 9.5.2.4.2)*

$$
\begin{aligned}
  R_{mat,d} &= \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s \\
  &= \left(636173\,\mathrm{mm}^{2} - 3770\,\mathrm{mm}^{2}\right) \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} + 3770\,\mathrm{mm}^{2} \cdot 400\,\mathrm{N}/\mathrm{mm}^{2} \\
  &= 14156\,\mathrm{kN}
\end{aligned}
$$

#### Materialwiderstand auf Zug

**Dehnung im Bruchzustand auf Zug, über den Querschnitt gleich**

$$
\varepsilon = 45\,\text{‰}
$$

**Spannung im Stahl auf Zug, als Betrag**

$$
\sigma_s = 435\,\mathrm{N}/\mathrm{mm}^{2}
$$

Auf Zug trägt der Beton nichts.

**Materialwiderstand auf Zug: nur der Stahl** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s = 3770\,\mathrm{mm}^{2} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 1639\,\mathrm{kN}
$$

#### Bemessungswert

**Innerer Widerstand auf Druck, Bemessungswert** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d} = 0.8 \cdot 14156\,\mathrm{kN} = 11325\,\mathrm{kN}
$$

**Innerer Widerstand auf Zug, Bemessungswert** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d,Z} = \eta_i \cdot R_{mat,d,Z} = 0.8 \cdot 1639\,\mathrm{kN} = 1311\,\mathrm{kN}
$$

> **Hinweis:** Knicken ist nicht nachgewiesen. Ein schlanker Pfahl, der seitlich nicht oder nur schwach gebettet ist – in sehr weichem Boden, frei über dem Terrain –, kann knicken (SIA 267:2013, 9.5.1.1).

#### Innerer Widerstand – Tragsicherheit

**Einwirkung gegen Widerstand auf Druck**

$$
N_{Ed} = 2000\,\mathrm{kN} \quad \le \quad R_{i,d} = 11325\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,i,\text{Tragsicherheit}} = \frac{R_{i,d}}{N_{Ed}} = \frac{11325\,\mathrm{kN}}{2000\,\mathrm{kN}} = 5.66 \quad \Rightarrow \quad \text{erfüllt}
$$

**Umrechnungsfaktor des äusseren Widerstands quer** *(SIA 267:2013, 9.5.2.3.2; 9.5.2.2.5, (48))*

$$
\eta_{a,tr} = 0.7
$$

**Tiefe unter Terrain, bis zu der die Bettung quer von null an wächst** *(SIA 267:2013, 9.5.4.5)*

$$
t_{red} = 2\,\mathrm{m}
$$

### Steifigkeit

#### Querschnitt

> **Annahme:** Der Beton ungerissen und ohne die Bewehrung, mit E\_cm – nach Vorgabe, nicht nachgeschlagen. Gerissen ist der Pfahl weicher: die Verschiebungen werden grösser, die Momente etwas kleiner.

**Dehnsteifigkeit des Pfahls**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{2}}{4} = 21388\,\mathrm{MN}
$$

**Biegesteifigkeit des Pfahls**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64} = 33620\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\pi \cdot \left(900\,\mathrm{mm}\right)^{4}}{64} = 1082.8\,\mathrm{MNm}^{2}
$$

#### Bettung

**Feder am Mantel je Meter Pfahl, für Bohrpfähle** *(Kap. 12.8, Bild 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Bettung quer, je Meter Pfahl** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Bettung quer nahe dem Terrain abgemindert, z ab Terrain** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

> **Annahme:** Wie die Bettung nahe dem Terrain abnimmt, sagt die Norm nicht; hier linear von null am Terrain bis zum vollen Wert in t\_red – nach Vorgabe, nicht nachgeschlagen. An der Oberfläche stützt der Boden nicht (Kap. 12.10, Bild 12.14).

**Federn je Schicht, charakteristisch, ohne Abminderung**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $E_{s,k}\ [\mathrm{MN/m^2}]$ | $k_l\ [\mathrm{MN/m^2}]$ | $k_s\ [\mathrm{MN/m^3}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $10$ | $0.0$ | $11.1$ |
| 2: Kies, sandig | $2.00$ | $8.00$ | $60$ | $71.3$ | $66.7$ |
| 3: Moräne | $8.00$ | $13.50$ | $120$ | $142.5$ | $133.3$ |

Schicht 1: die Mantelreibung ist null eingegeben, der Mantel trägt dort nicht – auch längs keine Feder. Cassan zählt nur die Schicht, in der der Pfahl trägt (Kap. 12.8, Bild 12.9).

**Feder am Fuss, in Schicht 3: A\_b · R / D mit R = 4.5 · E\_s,k** *(Kap. 12.8, Bild 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4} = \frac{\pi \cdot 900\,\mathrm{mm} \cdot 4.5 \cdot 120\,\mathrm{MN}/\mathrm{m}^{2}}{4} = 381.7\,\mathrm{MN}/\mathrm{m}
$$

Der Fuss drückt nur: auf Zug hat er keine Feder.

#### Federn am Kopf

**Gebetteter Stab: längs die Setzung w, quer die Verschiebung y** *(Kap. 12.8, Bild 12.9; Kap. 12.10, Bild 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

Gelöst mit finiten Elementen: Knoten an jeder Grenze einer Schicht und bei t\_red, dazwischen gleich weit, längs mit linearem, quer mit kubischem Ansatz; die abgeminderte Bettung wächst in jedem Element linear. Mit dem charakteristischen Steifemodul (SIA 267:2013, 5.3.2.8), unter einer Probelast von 1 MN am Kopf – das System ist linear, jede Last gibt dieselbe Feder.

**Länge der Elemente, höchstens**

$$
\Delta z = 0.1\,\mathrm{m}
$$

**Setzung des Kopfs unter 1 MN Druck**

$$
w_0 = 0.913\,\mathrm{mm}
$$

**Längsfeder auf Druck** *(Kap. 12.8, Bild 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0} = \frac{1\,\mathrm{MN}}{0.913\,\mathrm{mm}} = 1095\,\mathrm{MN}/\mathrm{m}
$$

**Setzung des Kopfs unter 1 MN Zug**

$$
w_{0,Z} = 1.069\,\mathrm{mm}
$$

**Längsfeder auf Zug** *(Kap. 12.8, Bild 12.9)*

$$
k_{v,Z} = \frac{1\,\mathrm{MN}}{w_{0,Z}} = \frac{1\,\mathrm{MN}}{1.069\,\mathrm{mm}} = 936\,\mathrm{MN}/\mathrm{m}
$$

**Verschiebung des frei drehbaren Kopfs unter H = 1 MN**

$$
y_0 = 15.092\,\mathrm{mm}
$$

**Querfeder, Kopf frei drehbar** *(Kap. 12.10, Bild 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0} = \frac{1\,\mathrm{MN}}{15.092\,\mathrm{mm}} = 66.26\,\mathrm{MN}/\mathrm{m}
$$

**Verschiebung des eingespannten Kopfs unter H = 1 MN**

$$
y_{0,E} = 6.67\,\mathrm{mm}
$$

**Moment am eingespannten Kopf unter H = 1 MN**

$$
M_{0,E} = -1.663\,\mathrm{MNm}
$$

**Querfeder, Kopf eingespannt** *(Kap. 12.10, Bild 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}} = \frac{1\,\mathrm{MN}}{6.67\,\mathrm{mm}} = 149.93\,\mathrm{MN}/\mathrm{m}
$$

**Kopplung: das Moment am eingespannten Kopf je Verschiebung** *(Kap. 12.10, Bild 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}} = \frac{-1.663\,\mathrm{MNm}}{6.67\,\mathrm{mm}} = -249.35\,\mathrm{MN}
$$

**Drehfeder, Kopf nicht verschoben: aus k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h} = \frac{\left(-249.35\,\mathrm{MN}\right)^{2}}{149.93\,\mathrm{MN}/\mathrm{m} - 66.26\,\mathrm{MN}/\mathrm{m}} = 743.14\,\mathrm{MNm}/\mathrm{rad}
$$

K\_HH, K\_HM und K\_MM bilden die Steifigkeitsmatrix des Kopfs: H = K\_HH · y + K\_HM · θ, M = K\_HM · y + K\_MM · θ. Das Moment dreht wie H, wenn es über dem Kopf angreift; K\_HM ist darum negativ.

#### Verformungen und Schnittkräfte je Kombination

**Steifemodul der Tragsicherheit: hier führt zu wenig Steifigkeit zum Versagen** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

> **Annahme:** γ\_E = 1.5 ist der kleinste Wert, den die Norm zulässt; sie verlangt ihn objektbezogen – nach Vorgabe, nicht nachgeschlagen.

> **Annahme:** Längs und quer getrennt: die Normalkraft verstärkt die Biegung nicht. Wächst die Wirkung nicht im Mass der Last, etwa durch Effekte zweiter Ordnung, verlangt die Norm eine eigene Untersuchung (SIA 267:2013, 9.5.3.4.3) – hier nach Vorgabe, nicht nachgeschlagen, ohne sie.

**Längs: Setzung des Kopfs und Kraft am Fuss**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ | $w_0\ [\mathrm{mm}]$ | $N_b\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| Tragsicherheit | $2000$ | $2.46$ | $436$ |

**Quer: am Kopf und die grössten Werte über die Tiefe, z ab Terrain**

| Kombination | $H_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | $y_0\ [\mathrm{mm}]$ | $\theta_0\ [\mathrm{mrad}]$ | $M_{max}\ [\mathrm{kNm}]$ | $z\ [\mathrm{m}]$ | $\vert V\vert _{max}\ [\mathrm{kN}]$ | $\vert p\vert _{max}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tragsicherheit | $100.0$ | $0.0$ | $1.99$ | $0.60$ | $132.6$ | $4.10$ | $100.0$ | $75$ |

### Äusserer Widerstand quer

#### Erdwiderstand

**Erddruck drainiert, vorne passiv und hinten aktiv: wirksame Spannungen, ohne Reibung am Pfahl** *(Kap. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Erdwiderstand je Meter Pfahl: vor dem schmalen Pfahl auf der dreifachen Breite** *(Kap. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

> **Annahme:** Hinten drückt der Boden aktiv nach, wo e\_a positiv ist, sonst klafft ein Spalt; beide Drücke wirken auf 3 · D – nach Vorgabe, nicht nachgeschlagen. Das Buch nennt diese Breite für den passiven Druck vor einem schmalen Träger. So hebt sich undrainiert σ\_v vorne und hinten auf, und p\_E,k wächst nicht ohne Grenze mit der Tiefe.

**Erdwiderstand am Pfahl, charakteristisch, z ab Terrain – geteilt an den Schichten, am Wasser und wo e\_a null wird**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $p_{E,k,o}\ [\mathrm{kN/m}]$ | $p_{E,k,u}\ [\mathrm{kN/m}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1: Auffüllung | $1.50$ | $2.00$ | $205$ | $274$ |
| 2: Kies, sandig | $2.00$ | $3.00$ | $302$ | $470$ |
| 2: Kies, sandig | $3.00$ | $8.00$ | $470$ | $947$ |
| 3: Moräne | $8.00$ | $13.50$ | $1221$ | $1914$ |

#### Brüche

**Frei drehbarer Kopf: der ganze Pfahl um s\_r gedreht, oder ein Gelenk in s\_h; s ab Kopf, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**Der ganze Pfahl verschoben** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

Je Mechanismus leistet die Last dieselbe Arbeit, die Boden und Gelenke verzehren. s\_r und s\_h liegen dort, wo H am kleinsten wird, gesucht auf Knoten höchstens 1 cm auseinander; unter einem Gelenk steht der Pfahl still. Der kleinste Bruch ist R\_tr,k.

> **Annahme:** Die Mechanismen, wie für kurze und lange Pfähle üblich, sind nach Vorgabe gewählt, nicht nachgeschlagen: die Norm verlangt nur, R\_tr,k aus dem Erdwiderstand und dem inneren Widerstand zu bestimmen. Der Biegewiderstand zählt dabei charakteristisch, mal η\_i.

> **Annahme:** γ\_M,a = 1.4 ist quer in der Regel der kleinste Wert; die Norm will den Bemessungswert je Objekt bestimmt haben. Die Bettungskraft steht mit denselben Beiwerten gegen den Erdwiderstand – beides nach Vorgabe, nicht nachgeschlagen.

#### Äusserer Widerstand quer – Tragsicherheit

**Biegewiderstand des Pfahls im Bruch, mit f\_ck und f\_yk**

| Stelle | $N\ [\mathrm{kN}]$ | $\eta_i \cdot M_{R,k}(N / \eta_i)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: |
| Kopf | $2000$ | $1100.4$ |
| Fuss | $436$ | $687.5$ |

**Biegewiderstand im Bruch, der kleinere: dazwischen ist er nicht kleiner, die Fläche der Widerstände ist konvex** *(SIA 267:2013, 9.4.4.2.2; 9.5.2.4.1, (50))*

$$
M_R = 687.5\,\mathrm{kNm}
$$

**Die Brüche an ihrer ungünstigsten Lage, s ab Kopf**

| Bruch | $s\ [\mathrm{m}]$ | $H\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| Drehung des ganzen Pfahls | $9.42$ | $3638.0$ |
| Gelenk im Pfahl | $1.82$ | $659.9$ |
| Verschiebung des ganzen Pfahls | – | $12669.0$ |

**Der kleinste Bruch: Gelenk im Pfahl** *(SIA 267:2013, 9.4.4.2.2)*

$$
R_{tr,k} = 659.9\,\mathrm{kN}
$$

**Äusserer Widerstand quer, Bemessungswert** *(SIA 267:2013, 9.5.2.2.1, (42); 9.5.2.3.1, (49))*

$$
R_{tr,d} = \frac{\eta_{a,tr} \cdot R_{tr,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 659.9\,\mathrm{kN}}{1.4} = 330\,\mathrm{kN}
$$

**Querkraft gegen Widerstand quer**

$$
H_{Ed} = 100\,\mathrm{kN} \quad \le \quad R_{tr,d} = 330\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,tr,\text{Tragsicherheit}} = \frac{R_{tr,d}}{H_{Ed}} = \frac{330\,\mathrm{kN}}{100\,\mathrm{kN}} = 3.30 \quad \Rightarrow \quad \text{erfüllt}
$$

**Tiefe unter Terrain, wo die Bettungskraft dem Erdwiderstand am nächsten kommt**

$$
z = 2\,\mathrm{m}
$$

**Erdwiderstand dort, charakteristisch** *(Kap. 10.8)*

$$
p_{E,k} = 274\,\mathrm{kN}/\mathrm{m}
$$

**Erdwiderstand dort, Bemessungswert** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}} = \frac{0.7 \cdot 274\,\mathrm{kN}/\mathrm{m}}{1.4} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Bettungskraft dort, aus den Verläufen mit E\_s,d** *(SIA 267:2013, 9.5.4.5)*

$$
q_d = 68\,\mathrm{kN}/\mathrm{m}
$$

**Bettungskraft gegen Erdwiderstand**

$$
q_d = 68\,\mathrm{kN}/\mathrm{m} \quad \le \quad p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,E,\text{Tragsicherheit}} = \frac{p_{E,d}}{q_d} = \frac{137\,\mathrm{kN}/\mathrm{m}}{68\,\mathrm{kN}/\mathrm{m}} = 2.02 \quad \Rightarrow \quad \text{erfüllt}
$$

### Innerer Widerstand quer

#### Querkraftwiderstand

Der Pfahl trägt die Querkraft wie der Steg eines Balkens: schräge Druckdiagonalen im Beton, die Wendel als Zugglied, die Längsstäbe als Gurt.

**Radius des Kreises, auf dem die Längsstäbe liegen – aus dem inneren Widerstand**

$$
r_s = 355\,\mathrm{mm}
$$

**Statische Höhe: bis zum Schwerpunkt der Stäbe in der gezogenen Hälfte** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi} = \frac{900\,\mathrm{mm}}{2} + \frac{2 \cdot 355\,\mathrm{mm}}{\pi} = 676\,\mathrm{mm}
$$

**Hebelarm der inneren Kräfte** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d = 0.9 \cdot 676\,\mathrm{mm} = 608.4\,\mathrm{mm}
$$

**Breite des Stegs: die Sehne des Kreises auf der Höhe des Druckgurts, die kleinste zwischen den Gurten**

$$
\begin{aligned}
  b_w &= 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}} \\
  &= 2 \cdot \sqrt{\left(\frac{900\,\mathrm{mm}}{2}\right)^{2} - \left(\frac{900\,\mathrm{mm}}{2} - 676\,\mathrm{mm} + 608.4\,\mathrm{mm}\right)^{2}} \\
  &= 474.4\,\mathrm{mm}
\end{aligned}
$$

**Querschnitt der Wendel: sie kreuzt den Schnitt zweimal**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4} = 2 \cdot \frac{\pi \cdot \left(10\,\mathrm{mm}\right)^{2}}{4} = 157\,\mathrm{mm}^{2}
$$

**Abminderung der Betondruckfestigkeit in der Druckdiagonalen** *(SIA 262:2025, 4.2.1.7)*

$$
k_c = 0.55
$$

> **Annahme:** Nach Vorgabe, nicht nachgeschlagen: gezogen ist die halbe Bewehrung, die Stäbe gleichmässig auf dem Kreis; b\_w ist die Sehne auf der Höhe des Druckgurts; die Wendel ist aus dem Stahl der Längsbewehrung; α\_min = 30° auch unter Druck. Die Querkraft zählt in jeder Tiefe, auch dort, wo SIA 262:2025, 4.3.3.4.1, nahe dem Kopf die im Abstand z · cot α gelten liesse.

**Neigung der Druckdiagonalen: ganzgradig zwischen 30° und 45° die mit dem grössten Widerstand** *(SIA 262:2025, 4.3.3.3.2, (42); SIA 262:2025, 4.3.3.3.3)*

$$
\alpha = 30{}^{\circ}
$$

**Widerstand der Wendel: 70 % senkrechter Bügel** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
\begin{aligned}
  V_{Rd,s} &= 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha \\
  &= 0.7 \cdot \frac{157\,\mathrm{mm}^{2}}{150\,\mathrm{mm}} \cdot 608.4\,\mathrm{mm} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} \cdot \cot 30{}^{\circ} \\
  &= 335.9\,\mathrm{kN}
\end{aligned}
$$

**Widerstand der Druckdiagonalen** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
\begin{aligned}
  V_{Rd,c} &= b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha \\
  &= 474.4\,\mathrm{mm} \cdot 608.4\,\mathrm{mm} \cdot 0.55 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} \cdot \sin 30{}^{\circ} \cdot \cos 30{}^{\circ} \\
  &= 1374.8\,\mathrm{kN}
\end{aligned}
$$

**Querkraftwiderstand** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right] = 0.8 \cdot \min\left[335.9\,\mathrm{kN};\ 1374.8\,\mathrm{kN}\right] = 268.7\,\mathrm{kN}
$$

#### Innerer Widerstand quer – Tragsicherheit

**Biegewiderstand an Stützstellen der Normalkraft, dazwischen linear: er ist in N konkav, die Gerade liegt darunter**

| $N_V\ [\mathrm{kN}]$ | $\eta_i \cdot M_{Rd}(N_V / \eta_i)\ [\mathrm{kNm}]$ |
| ---: | ---: |
| $436$ | $595.6$ |
| $670$ | $658.0$ |
| $903$ | $717.9$ |
| $1136$ | $775.3$ |
| $1370$ | $828.0$ |
| $1603$ | $876.9$ |
| $1836$ | $923.4$ |

**Tiefe unter Terrain, wo das Moment dem Biegewiderstand am nächsten kommt**

$$
z = 4.3\,\mathrm{m}
$$

**Normalkraft dort, Druck positiv**

$$
N = 1747.1\,\mathrm{kN}
$$

**Querkraft dort, als Betrag**

$$
\left|V\right| = 4.6\,\mathrm{kN}
$$

**Längszugkraft aus der Querkraft, je zur Hälfte an beiden Gurten: ein Zug in der Achse** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha = 4.6\,\mathrm{kN} \cdot \cot 30{}^{\circ} = 8\,\mathrm{kN}
$$

**Normalkraft, mit der der Querschnitt biegt**

$$
N_V = N - F_{tVd} = 1747.1\,\mathrm{kN} - 8\,\mathrm{kN} = 1739.1\,\mathrm{kN}
$$

**Moment dort, als Betrag**

$$
\left|M\right| = 132.2\,\mathrm{kNm}
$$

**Biegewiderstand dort, η\_i · M\_Rd(N\_V / η\_i), zwischen den Stützstellen gelesen** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
M_{Rd} = 904\,\mathrm{kNm}
$$

**Moment gegen Biegewiderstand**

$$
\left|M\right| = 132.2\,\mathrm{kNm} \quad \le \quad M_{Rd} = 904\,\mathrm{kNm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,M,\text{Tragsicherheit}} = \frac{M_{Rd}}{\left|M\right|} = \frac{904\,\mathrm{kNm}}{132.2\,\mathrm{kNm}} = 6.84 \quad \Rightarrow \quad \text{erfüllt}
$$

**Tiefe unter Terrain, wo die Querkraft dem Widerstand am nächsten kommt**

$$
z = 1.5\,\mathrm{m}
$$

**Querkraft dort, als Betrag**

$$
\left|V\right| = 100\,\mathrm{kN}
$$

**Querkraft gegen Querkraftwiderstand**

$$
\left|V\right| = 100\,\mathrm{kN} \quad \le \quad V_{Rd} = 268.7\,\mathrm{kN}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,V,\text{Tragsicherheit}} = \frac{V_{Rd}}{\left|V\right|} = \frac{268.7\,\mathrm{kN}}{100\,\mathrm{kN}} = 2.69 \quad \Rightarrow \quad \text{erfüllt}
$$

### Erddruck: Kellerwand

**Höhe der Wand**

$$
H = 3\,\mathrm{m}
$$

**Neigung der Wand gegen die Lotrechte** *(Kap. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Neigung des Geländes hinter der Wand** *(Kap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Ständige Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Veränderliche Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Tiefe des Grundwasserspiegels hinter der Wand**

$$
t_w = 1.8\,\mathrm{m}
$$

**Lastbeiwert des Erddrucks aus Boden und Auflast** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Lastbeiwert des Wasserdrucks** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_W = 1.2
$$

**Dicke der Schicht 1**

$$
d_{1} = 1\,\mathrm{m}
$$

**Raumlast der Schicht 1 über dem Grundwasser, «Auffüllung»**

$$
\gamma_{1} = 19\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 1 unter dem Grundwasser, «Auffüllung»**

$$
\gamma_{g,1} = 20\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 1, charakteristisch, «Auffüllung»**

$$
\varphi'_{k,1} = 30{}^{\circ}
$$

**Kohäsion der Schicht 1, charakteristisch, «Auffüllung»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Dicke der Schicht 2**

$$
d_{2} = 2.5\,\mathrm{m}
$$

**Raumlast der Schicht 2 über dem Grundwasser, «Kies, sandig»**

$$
\gamma_{2} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 2 unter dem Grundwasser, «Kies, sandig»**

$$
\gamma_{g,2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 2, charakteristisch, «Kies, sandig»**

$$
\varphi'_{k,2} = 32{}^{\circ}
$$

**Kohäsion der Schicht 2, charakteristisch, «Kies, sandig»**

$$
c'_{k,2} = 0\,\mathrm{kPa}
$$

**Raumlast des Grundwassers, «Wasser»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Wand und Boden

> **Annahme:** Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände, je Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch.

> **Annahme:** α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand weg steigt, δ, wo der Boden an der Wand absinkt (Kap. 9.3.13, Bild 9.3.12 und 9.3.13). e\_h drückt gegen die Wand, e\_v ist positiv, wo der Boden die Wand nach unten zieht.

> **Annahme:** Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den charakteristischen Werten des Bodens (SIA 261:2020, 4.3.2.1, Gl. (2)), bemessen mit dem Lastbeiwert der SIA 260 (SIA 267:2013, 5.3.3.1). Die Partialfaktoren γ\_φ und γ\_c (SIA 267:2013, Tabelle 1) gehen darum nicht ein.

**Wand**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | $1.80$ | $10.0$ |

Gerechnet wird der Ruhedruck. Die Wand ist rau: δ = 2/3 · φ'\_k beim aktiven Erddruck, δ = β beim Ruhedruck, δ = −φ'\_k / 2 beim Erdwiderstand (SIA 267:2013, 12.4.2.2, Gl. (74) bis (76)).

**Schichten**

| Schicht | Verhalten | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Auffüllung | drainiert | $0.00$ | $1.00$ | $19.0$ | $20.0$ | $30.0$ | $0.0$ | – |
| Kies, sandig | drainiert | $1.00$ | $3.50$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |

#### Beiwerte

**Ruhedruckbeiwert für normal konsolidierten Boden** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Waagrecht und lotrecht** *(Kap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Ruhedruck**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Auffüllung | $30.0$ | $0.0$ | $0.500$ | $0.500$ | $0.000$ |
| Kies, sandig | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |

#### Verlauf über die Tiefe

**Spannungen im Boden** *(Kap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Ruhedruck** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

Der Ruhedruck rechnet ohne Kohäsion.

Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie.

**Verlauf, charakteristisch**

| $z\ [\mathrm{m}]$ | Schicht | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Auffüllung | $0.00$ | $0.00$ | $5.00$ | $0.00$ | $0.00$ |
| $1.00$ | Auffüllung | $19.00$ | $0.00$ | $14.50$ | $0.00$ | $0.00$ |
| $1.00$ | Kies, sandig | $19.00$ | $0.00$ | $13.63$ | $0.00$ | $0.00$ |
| $1.80$ | Kies, sandig | $35.80$ | $0.00$ | $21.53$ | $0.00$ | $0.00$ |
| $3.00$ | Kies, sandig | $62.20$ | $12.00$ | $28.30$ | $0.00$ | $12.00$ |

#### Resultierende

**Kraft und Angriffspunkt je Meter Wand**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Charakteristisch**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $39.3$ | $0.0$ | $1.96$ | – |
| Veränderliche Auflast | $14.4$ | $0.0$ | $1.48$ | – |
| Wasser | $7.2$ | $0.0$ | $2.60$ | – |
| Zusammen | $60.9$ | $0.0$ | $1.92$ | – |

#### Bemessungswerte

> **Annahme:** Jede Kraft mit allen ihren Komponenten mit demselben Beiwert (SIA 267:2013, 5.4.1.2).

**Erddruck waagrecht** *(SIA 260:2013, Tabelle 1)*

$$
\begin{aligned}
  E_{h,d} &= \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k}) \\
  &= 1.35 \cdot (39.3\,\mathrm{kN}/\mathrm{m} + 14.4\,\mathrm{kN}/\mathrm{m}) \\
  &= 72.5\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Erddruck lotrecht** *(SIA 260:2013, Tabelle 1)*

$$
E_{v,d} = \gamma_{G,Q} \cdot (E_{v,G,k} + E_{v,Q,k}) = 1.35 \cdot (0\,\mathrm{kN}/\mathrm{m} + 0\,\mathrm{kN}/\mathrm{m}) = 0\,\mathrm{kN}/\mathrm{m}
$$

**Wasserdruck waagrecht** *(SIA 260:2013, Tabelle 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k} = 1.2 \cdot 7.2\,\mathrm{kN}/\mathrm{m} = 8.6\,\mathrm{kN}/\mathrm{m}
$$

**Bemessungswerte**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $53.1$ | $0.0$ | $1.96$ | – |
| Veränderliche Auflast | $19.4$ | $0.0$ | $1.48$ | – |
| Wasser | $8.6$ | $0.0$ | $2.60$ | – |
| Zusammen | $81.2$ | $0.0$ | $1.91$ | – |

#### Nicht gerechnet

> **Hinweis:** Wird hinter der Wand verdichtet, ist auch der Verdichtungsdruck zu bedenken; stark verdichtet kann er über dem Ruhedruck liegen (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Hinweis:** Der Verlauf ist nicht umgelagert; wie die Stützung der Wand ihn umlagert, sagt SIA 261:2020, 4.3.3.1, Tabelle 2.

> **Hinweis:** Steckt die Wand unten im Boden, gilt der Lastbeiwert nur über der Aushubkote; darunter zählt der aktive Erddruck charakteristisch (SIA 267:2013, 12.5.2.1, Gl. (77), (78), Figur 9).

### Erddruck: Stützmauer

**Höhe der Wand**

$$
H = 1.5\,\mathrm{m}
$$

**Neigung der Wand gegen die Lotrechte** *(Kap. 9.3.13)*

$$
\alpha = 0{}^{\circ}
$$

**Neigung des Geländes hinter der Wand** *(Kap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Ständige Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Veränderliche Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_Q = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Widerstandsbeiwert des Erdwiderstands** *(SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14))*

$$
\gamma_M = 1.4
$$

**Dicke der Schicht 1**

$$
d_{1} = 2\,\mathrm{m}
$$

**Raumlast der Schicht 1 über dem Grundwasser, «Moräne»**

$$
\gamma_{1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 1 unter dem Grundwasser, «Moräne»**

$$
\gamma_{g,1} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 1, charakteristisch, «Moräne»**

$$
\varphi'_{k,1} = 36{}^{\circ}
$$

**Kohäsion der Schicht 1, charakteristisch, «Moräne»**

$$
c'_{k,1} = 5\,\mathrm{kPa}
$$

#### Wand und Boden

> **Annahme:** Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände, je Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch.

> **Annahme:** α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand weg steigt, δ, wo der Boden an der Wand absinkt (Kap. 9.3.13, Bild 9.3.12 und 9.3.13). e\_h drückt gegen die Wand, e\_v ist positiv, wo der Boden die Wand nach unten zieht.

> **Annahme:** Der Erdwiderstand ist ein Widerstand des Baugrunds: gerechnet mit den charakteristischen Werten des Bodens (SIA 261:2020, 4.3.2.1, Gl. (2)), bemessen mit γ\_M (SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)). Die Partialfaktoren γ\_φ und γ\_c (SIA 267:2013, Tabelle 1) gehen darum nicht ein.

**Wand**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $1.50$ | $0.0$ | $0.0$ | $0.0$ | $0.0$ | kein Grundwasser | – |

Gerechnet wird der Erdwiderstand. Die Wand ist rau: δ = 2/3 · φ'\_k beim aktiven Erddruck, δ = β beim Ruhedruck, δ = −φ'\_k / 2 beim Erdwiderstand (SIA 267:2013, 12.4.2.2, Gl. (74) bis (76)).

**Schichten**

| Schicht | Verhalten | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | drainiert | $0.00$ | $2.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Beiwerte

**Erdwiderstand nach Coulomb** *(Kap. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Waagrecht und lotrecht** *(Kap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Erdwiderstand**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | $36.0$ | $-18.0$ | $8.022$ | $7.630$ | $-2.479$ |

**Vergleich mit gekrümmter Gleitfläche**

| Schicht | $\varphi\ [^\circ]$ | $K_{ph}$ | $K_{ph,CK}$ | $K_{ph} / K_{ph,CK} - 1\ [\%]$ |
| ---: | ---: | ---: | ---: | ---: |
| Moräne | $36.0$ | $7.63$ | $7.13$ | $7.1$ |

K\_ph,CK ist der Erdwiderstand nach Caquot-Kérisel mit gekrümmter Gleitfläche (Kap. 10.3, Tabelle 10.6, abgelesen, für φ' von 15° bis 45°). Mit ebener Gleitfläche gibt Coulomb mehr; bis \|δ\| ≤ φ'/2 bleibt der Unterschied klein, und es gilt Coulomb (Kap. 9.3.8, 10.3).

#### Gleitfläche

**Keil mit ebener Gleitfläche** *(Kap. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Erdwiderstand des Keils** *(Kap. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

> **Hinweis:** Im Buch steht im Nenner von l cos α statt cos ϑ (Kap. 14.5) – ein Druckfehler: für α = β = 0 gäbe das H / tan ϑ, die Gleitfläche ist aber H / sin ϑ lang. Hier steht cos ϑ.

Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den kleinsten Erdwiderstand gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für sich.

**Neigung der Gleitfläche**

| Schicht | $\vartheta\ [^\circ]$ |
| ---: | ---: |
| Moräne | $16.75$ |

Ecken des Gleitkeils, x waagrecht ab dem Kopf der Wand in den Boden, z ab dem Kopf nach unten, in m: (0.00; 0.00), (0.00; 1.50) und (4.98; 0.00).

#### Verlauf über die Tiefe

**Spannungen im Boden** *(Kap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Erdwiderstand** *(SIA 261:2020, 4.3.2.5, Gl. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Verlauf, charakteristisch**

| $z\ [\mathrm{m}]$ | Schicht | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Moräne | $0.00$ | $0.00$ | $27.62$ | $-8.97$ | $0.00$ |
| $1.50$ | Moräne | $33.00$ | $0.00$ | $279.40$ | $-90.78$ | $0.00$ |

#### Resultierende

**Kraft und Angriffspunkt je Meter Wand**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Charakteristisch**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |
| Veränderliche Auflast | $0.0$ | $0.0$ | – | – |
| Wasser | $0.0$ | $0.0$ | – | – |
| Zusammen | $230.3$ | $-74.8$ | $0.96$ | $0.96$ |

#### Bemessungswerte

> **Annahme:** Jede Kraft mit allen ihren Komponenten mit demselben Beiwert (SIA 267:2013, 5.4.1.2).

**Erdwiderstand waagrecht** *(SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M} = \frac{230.3\,\mathrm{kN}/\mathrm{m}}{1.4} = 164.5\,\mathrm{kN}/\mathrm{m}
$$

**Erdwiderstand lotrecht** *(SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14))*

$$
R_{v,d} = \frac{E_{pv,G,k}}{\gamma_M} = \frac{-74.8\,\mathrm{kN}/\mathrm{m}}{1.4} = -53.4\,\mathrm{kN}/\mathrm{m}
$$

Die veränderliche Auflast zählt im Erdwiderstand nicht: sie wirkt günstig und liegt nicht immer – nach Vorgabe, nicht nachgeschlagen.

**Bemessungswerte**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $164.5$ | $-53.4$ | $0.96$ | $0.96$ |
| Veränderliche Auflast | zählt nicht | – | – | – |
| Wasser | $0.0$ | $0.0$ | – | – |

#### Nicht gerechnet

> **Hinweis:** Wird hinter der Wand verdichtet, ist auch der Verdichtungsdruck zu bedenken; stark verdichtet kann er über dem Ruhedruck liegen (SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6).

> **Hinweis:** Der Verlauf ist nicht umgelagert; wie die Stützung der Wand ihn umlagert, sagt SIA 261:2020, 4.3.3.1, Tabelle 2.

> **Hinweis:** Der Erdwiderstand setzt eine Verschiebung der Wand gegen den Boden voraus, die zum Tragwerk passen muss; passt sie nicht, zählt weniger, oder der Boden wird als Teil des Tragwerks gerechnet (SIA 261:2020, 4.3.1.5).

> **Hinweis:** Mit δ \< 0 schiebt der Erdwiderstand die Wand nach oben: die lotrechten Kräfte an der Wand, ihr Gewicht mitgezählt, müssen nach unten zeigen, sonst ist die Wandreibung überschätzt (Kap. 10.3; SIA 267:2013, 12.4.2.2).

> **Hinweis:** Hängt die Standfestigkeit am Erdwiderstand, liegt die Sohle vor der Wand um Δa tiefer: frei stehend 10 % der Wandhöhe, gestützt 10 % der Höhe zwischen der untersten Stütze und der Sohle, je höchstens 0.50 m (SIA 267:2013, 12.4.2.1).

### Stützmauer: Winkelstützmauer

**Höhe der Mauer von der Sohle bis zur Oberkante**

$$
H = 4\,\mathrm{m}
$$

**Dicke der Wand oben**

$$
d_o = 0.3\,\mathrm{m}
$$

**Dicke der Wand unten, an der Fussplatte**

$$
d_u = 0.3\,\mathrm{m}
$$

**Dicke der Fussplatte**

$$
h_F = 0.4\,\mathrm{m}
$$

**Länge der Fussplatte vor der Wand**

$$
l_V = 0.7\,\mathrm{m}
$$

**Länge der Fussplatte hinter der Wand**

$$
l_H = 2.1\,\mathrm{m}
$$

**Neigung des Geländes hinter der Mauer** *(Kap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Ständige Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Veränderliche Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Tiefe der Sohle unter dem Gelände vorn**

$$
t = 1\,\mathrm{m}
$$

**Ständige Normalkraft am Kopf der Mauer**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Ständige waagrechte Kraft am Kopf der Mauer**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Ständiges Moment am Kopf der Mauer**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Veränderliche Normalkraft am Kopf der Mauer**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Veränderliche waagrechte Kraft am Kopf der Mauer**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Veränderliches Moment am Kopf der Mauer**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Anteil des Ruhedrucks am erhöhten aktiven Erddruck**

$$
\mu = 0.5
$$

**Überdeckung der Wand, vorn und hinten**

$$
c_W = 40\,\mathrm{mm}
$$

**Überdeckung der Fussplatte oben**

$$
c_o = 40\,\mathrm{mm}
$$

**Überdeckung der Fussplatte unten**

$$
c_u = 50\,\mathrm{mm}
$$

**Durchmesser der Bewehrung in der Wand hinten**

$$
\varnothing_{W,h} = 18\,\mathrm{mm}
$$

**Teilung der Bewehrung in der Wand hinten**

$$
s_{W,h} = 150\,\mathrm{mm}
$$

**Durchmesser der Bewehrung in der Wand vorn**

$$
\varnothing_{W,v} = 14\,\mathrm{mm}
$$

**Teilung der Bewehrung in der Wand vorn**

$$
s_{W,v} = 150\,\mathrm{mm}
$$

**Durchmesser der Bewehrung in der Fussplatte oben**

$$
\varnothing_{F,o} = 18\,\mathrm{mm}
$$

**Teilung der Bewehrung in der Fussplatte oben**

$$
s_{F,o} = 150\,\mathrm{mm}
$$

**Durchmesser der Bewehrung in der Fussplatte unten**

$$
\varnothing_{F,u} = 14\,\mathrm{mm}
$$

**Teilung der Bewehrung in der Fussplatte unten**

$$
s_{F,u} = 150\,\mathrm{mm}
$$

**Durchmesser der Längseisen**

$$
\varnothing_l = 14\,\mathrm{mm}
$$

**Teilung der Längseisen**

$$
s_l = 150\,\mathrm{mm}
$$

**Lastbeiwert des Gewichts, ungünstig** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Lastbeiwert des Gewichts, günstig, für das Kippen** *(SIA 260:2013, 4.4.3.2, Tabelle 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Lastbeiwert der veränderlichen Lasten ausser dem Erddruck** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_Q = 1.5
$$

**Lastbeiwert des Erddrucks aus Boden und Auflast** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Anteil der veränderlichen Lasten im Gebrauch**

$$
\psi = 1
$$

**Grösstkorn**

$$
D_{max} = 32\,\mathrm{mm}
$$

**Dicke der Schicht 1**

$$
d_{1} = 3.4\,\mathrm{m}
$$

**Raumlast der Schicht 1 über dem Grundwasser, «Kies, sandig»**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 1 unter dem Grundwasser, «Kies, sandig»**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 1, charakteristisch, «Kies, sandig»**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Kohäsion der Schicht 1, charakteristisch, «Kies, sandig»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Dicke der Schicht 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Raumlast der Schicht 2 über dem Grundwasser, «Moräne»**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 2 unter dem Grundwasser, «Moräne»**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 2, charakteristisch, «Moräne»**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Kohäsion der Schicht 2, charakteristisch, «Moräne»**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Zusammendrückungsmodul des Baugrunds, «Moräne»** *(Kap. 11.3)*

$$
M_E = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Form

> **Annahme:** Die Mauer im Schnitt, je Meter Länge. x zählt ab der Vorderkante der Sohle nach hinten, die Tiefe ab der Oberkante der Mauer nach unten; die Schichten liegen waagrecht, vorn wie hinten.

**Breite der Sohle**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

#### Gewichte

**Raumlast des Stahlbetons**

$$
\gamma_c = \rho_{sb} \cdot g = 2500\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 25\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Gewicht der Wand**

$$
\begin{aligned}
  G_W &= \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right) \\
  &= 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.3\,\mathrm{m} + 0.3\,\mathrm{m}}{2} \cdot \left(4\,\mathrm{m} - 0.4\,\mathrm{m}\right) \\
  &= 27\,\mathrm{kN}/\mathrm{m}
\end{aligned}
$$

**Gewicht der Fussplatte**

$$
G_F = \gamma_c \cdot B \cdot h_F = 25\,\mathrm{kN}/\mathrm{m}^{3} \cdot 3.1\,\mathrm{m} \cdot 0.4\,\mathrm{m} = 31\,\mathrm{kN}/\mathrm{m}
$$

Der Boden auf der Fussplatte zählt als Gewicht, über dem Grundwasser mit γ, darunter mit γ\_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit G · (B/2 − x) um die Mitte der Sohle.

**Gewichte und ihre Lage**

| Körper | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Wand | $G_W$ | $27.0$ | $0.850$ |
| Fussplatte | $G_F$ | $31.0$ | $1.550$ |
| Boden auf der Fussplatte hinten | $G_B$ | $159.2$ | $2.050$ |
| Boden auf der Fussplatte vorn | $G_V$ | $9.0$ | $0.350$ |

### Erddruck für die Standsicherheit

> **Annahme:** Der Erddruck wirkt auf eine gedachte lotrechte Ebene am hinteren Ende der Fussplatte, von der Sohle bis zum Gelände darüber, parallel zum Gelände; der Boden davor zählt als Gewicht (nach Vorgabe, nicht nachgeschlagen). Das Buch nimmt dafür eine schräge Ebene (Kap. 9.3.17): bei langer Fussplatte geben beide dasselbe, bei kurzer liegt die lotrechte auf der sicheren Seite.

> **Annahme:** Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände, je Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch.

> **Annahme:** α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand weg steigt, δ, wo der Boden an der Wand absinkt (Kap. 9.3.13, Bild 9.3.12 und 9.3.13). e\_h drückt gegen die Wand, e\_v ist positiv, wo der Boden die Wand nach unten zieht.

> **Annahme:** Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den charakteristischen Werten des Bodens (SIA 261:2020, 4.3.2.1, Gl. (2)), bemessen mit dem Lastbeiwert der SIA 260 (SIA 267:2013, 5.3.3.1). Die Partialfaktoren γ\_φ und γ\_c (SIA 267:2013, Tabelle 1) gehen darum nicht ein.

#### Wand und Boden

**Wand**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | kein Grundwasser | – |

Gerechnet wird der aktive Erddruck. Die «Wand» ist eine gedachte Ebene im Boden: dort reibt Boden auf Boden, und der Erddruck wirkt parallel zum Gelände, δ = β (Kap. 9.3.17).

**Schichten**

| Schicht | Verhalten | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | drainiert | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moräne | drainiert | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Beiwerte

**Aktiver Erddruck nach Coulomb** *(Kap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Waagrecht und lotrecht** *(Kap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Aktiver Erddruck**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Moräne | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

#### Verlauf über die Tiefe

**Spannungen im Boden** *(Kap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Aktiver Erddruck** *(SIA 261:2020, 4.3.2.3, Gl. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² (SIA 261:2020, 4.3.2.2). Bis wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² erreicht – so springt der Verlauf nicht.

Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie; wo sie die Zugzone verschiebt, kann das stellenweise negativ sein.

**Verlauf, charakteristisch**

| $z\ [\mathrm{m}]$ | Schicht | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Kies, sandig | $0.00$ | $0.00$ | $3.07$ | $0.00$ | $0.00$ |
| $3.40$ | Kies, sandig | $71.40$ | $0.00$ | $25.01$ | $0.00$ | $0.00$ |
| $3.40$ | Moräne | $71.40$ | $0.00$ | $16.04$ | $0.00$ | $0.00$ |
| $4.00$ | Moräne | $84.60$ | $0.00$ | $19.46$ | $0.00$ | $0.00$ |

#### Resultierende

**Kraft und Angriffspunkt je Meter Wand**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Charakteristisch**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $46.4$ | $0.0$ | $2.55$ | – |
| Veränderliche Auflast | $12.0$ | $0.0$ | $1.96$ | – |
| Wasser | $0.0$ | $0.0$ | – | – |
| Zusammen | $58.4$ | $0.0$ | $2.43$ | – |

### Erddruck für Beton und Gebrauch

Im Gebrauch verschiebt sich die Mauer weniger, und hinter ihr wird verdichtet: dort gilt in der Regel mindestens der erhöhte aktive Erddruck (SIA 267:2013, 12.4.3.2, 12.4.3.3). Mit ihm rechnet auch der Beton.

#### Wand und Boden

**Wand**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $4.00$ | $0.0$ | $0.0$ | $0.0$ | $10.0$ | kein Grundwasser | – |

Gerechnet wird der erhöhte aktive Erddruck, mit μ = 0.5 zwischen aktivem Erddruck und Ruhedruck. Die «Wand» ist eine gedachte Ebene im Boden: dort reibt Boden auf Boden, und der Erddruck wirkt parallel zum Gelände, δ = β (Kap. 9.3.17).

**Schichten**

| Schicht | Verhalten | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | drainiert | $0.00$ | $3.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moräne | drainiert | $3.40$ | $4.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Beiwerte

**Aktiver Erddruck nach Coulomb** *(Kap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Ruhedruckbeiwert für normal konsolidierten Boden** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Waagrecht und lotrecht** *(Kap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Aktiver Erddruck**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $32.0$ | $0.0$ | $0.307$ | $0.307$ | $0.000$ |
| Moräne | $36.0$ | $0.0$ | $0.260$ | $0.260$ | $0.000$ |

**Ruhedruck**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $32.0$ | $0.0$ | $0.470$ | $0.470$ | $0.000$ |
| Moräne | $36.0$ | $0.0$ | $0.412$ | $0.412$ | $0.000$ |

#### Verlauf über die Tiefe

**Spannungen im Boden** *(Kap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Aktiver Erddruck** *(SIA 261:2020, 4.3.2.3, Gl. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Ruhedruck** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Erhöht aktiv, je Komponente** *(nach Vorgabe, nicht nachgeschlagen)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Annahme:** Der Anteil μ ist nach Vorgabe, nicht nachgeschlagen; vorgegeben ist μ = 0.5, das Mittel aus aktivem Erddruck und Ruhedruck.

Der Ruhedruck rechnet ohne Kohäsion.

Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² (SIA 261:2020, 4.3.2.2). Bis wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² erreicht – so springt der Verlauf nicht.

Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie; wo sie die Zugzone verschiebt, kann das stellenweise negativ sein.

**Verlauf, charakteristisch**

| $z\ [\mathrm{m}]$ | Schicht | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Kies, sandig | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Kies, sandig | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Moräne | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $4.00$ | Moräne | $84.60$ | $0.00$ | $29.23$ | $0.00$ | $0.00$ |

#### Resultierende

**Kraft und Angriffspunkt je Meter Wand**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Charakteristisch**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $61.4$ | $0.0$ | $2.60$ | – |
| Veränderliche Auflast | $15.2$ | $0.0$ | $1.96$ | – |
| Wasser | $0.0$ | $0.0$ | – | – |
| Zusammen | $76.6$ | $0.0$ | $2.47$ | – |

> **Annahme:** Ohne Grundwasser: eine Drainage hält das Wasser hinter der Mauer unter der Sohle. Der Grundbruch rechnet mit einem Spiegel auf ihrer Höhe.

### Kräfte an der Sohle

N drückt nach unten, T schiebt nach vorn, M dreht um die Mitte der Sohle und ist positiv, wo es die Pressung an der Vorderkante hebt. Alle Kräfte je Meter Mauer.

**Summe an der Sohle**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Gewicht ungünstig, γ\_G,sup

Für Grundbruch und Gleiten: das Gewicht ungünstig, mit den veränderlichen lotrechten Lasten.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wand | $27.0$ | $0.0$ | $18.9$ | $1.35$ |
| Fussplatte | $31.0$ | $0.0$ | $0.0$ | $1.35$ |
| Boden auf der Fussplatte hinten | $159.2$ | $0.0$ | $-79.6$ | $1.35$ |
| Boden auf der Fussplatte vorn | $9.0$ | $0.0$ | $10.8$ | $1.35$ |
| Veränderliche Auflast auf der Fussplatte | $21.0$ | $0.0$ | $-10.5$ | $1.50$ |
| Erddruck aus Boden und ständiger Auflast | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Normalkraft an der Sohle**

$$
N_S = 336.8\,\mathrm{kN}/\mathrm{m}
$$

**Schub in der Sohle**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 134.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{336.8\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|40.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 83.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Gewicht günstig, γ\_G,inf

Für Grundbruch und Gleiten: das Gewicht günstig, ohne die veränderlichen lotrechten Lasten.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wand | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Fussplatte | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Boden auf der Fussplatte hinten | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Boden auf der Fussplatte vorn | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Veränderliche Auflast auf der Fussplatte | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Erddruck aus Boden und ständiger Auflast | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Normalkraft an der Sohle**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Schub in der Sohle**

$$
T_S = 78.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 119.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|73.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 26.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Kippen, Typ 1

Für das Kippen, Grenzzustand Typ 1: das Gewicht günstig; eine veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wand | $27.0$ | $0.0$ | $18.9$ | $0.90$ |
| Fussplatte | $31.0$ | $0.0$ | $0.0$ | $0.90$ |
| Boden auf der Fussplatte hinten | $159.2$ | $0.0$ | $-79.6$ | $0.90$ |
| Boden auf der Fussplatte vorn | $9.0$ | $0.0$ | $10.8$ | $0.90$ |
| Veränderliche Auflast auf der Fussplatte | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Erddruck aus Boden und ständiger Auflast | $0.0$ | $46.4$ | $67.3$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $0.0$ | $12.0$ | $24.5$ | $1.35$ |

**Normalkraft an der Sohle**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.9\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{203.5\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|78.9\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 16.4\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Gebrauch, für den Kern

Im Gebrauch, für den Kern: alles einfach, die veränderlichen Lasten mal ψ; eine veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wand | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Fussplatte | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Boden auf der Fussplatte hinten | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Boden auf der Fussplatte vorn | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Veränderliche Auflast auf der Fussplatte | $21.0$ | $0.0$ | $-10.5$ | $0.00$ |
| Erddruck aus Boden und ständiger Auflast | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Erddruck aus veränderlicher Auflast | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Normalkraft an der Sohle**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 114.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{226.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|67\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 31.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Gebrauch, für die Setzung

Im Gebrauch, für die Setzung: alles einfach, die veränderlichen Lasten mal ψ.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Wand | $27.0$ | $0.0$ | $18.9$ | $1.00$ |
| Fussplatte | $31.0$ | $0.0$ | $0.0$ | $1.00$ |
| Boden auf der Fussplatte hinten | $159.2$ | $0.0$ | $-79.6$ | $1.00$ |
| Boden auf der Fussplatte vorn | $9.0$ | $0.0$ | $10.8$ | $1.00$ |
| Veränderliche Auflast auf der Fussplatte | $21.0$ | $0.0$ | $-10.5$ | $1.00$ |
| Erddruck aus Boden und ständiger Auflast | $0.0$ | $61.4$ | $85.9$ | $1.00$ |
| Erddruck aus veränderlicher Auflast | $0.0$ | $15.2$ | $31.0$ | $1.00$ |

**Normalkraft an der Sohle**

$$
N_S = 247.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 56.5\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} + \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 115\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{247.1\,\mathrm{kN}/\mathrm{m}}{3.1\,\mathrm{m}} - \frac{6 \cdot \left|56.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(3.1\,\mathrm{m}\right)^{2}} = 44.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Kräfte in Wand und Fussplatte

> **Annahme:** Die Wand kragt aus der Fussplatte aus. Auf ihre Rückseite wirkt der Erddruck für Beton und Gebrauch, von der Oberkante der Mauer an und parallel zum Gelände, dazu das Wasser hinten und was am Kopf wirkt. Boden und Wasser vor der Wand und ihre Normalkraft helfen und zählen nicht – nach Vorgabe, nicht nachgeschlagen.

> **Annahme:** Die Fussplatte kragt vor und hinter der Wand aus. Von oben drücken ihr Gewicht, der Boden, die Auflast und am hinteren Ende der Erddruck lotrecht, von unten die Pressung und der Auftrieb. Gerechnet wird mit γ\_G,sup = 1.35 und γ\_G,inf = 1.00, je mit und ohne jede veränderliche lotrechte Last mit γ\_Q = 1.50. Waagrechte Kräfte in der Platte zählen nicht – nach Vorgabe, nicht nachgeschlagen.

**Erddruck auf die Rückseite der Wand, charakteristisch, z ab der Oberkante**

| $z\ [\mathrm{m}]$ | Schicht | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Kies, sandig | $0.00$ | $0.00$ | $3.89$ | $0.00$ | $0.00$ |
| $3.40$ | Kies, sandig | $71.40$ | $0.00$ | $31.64$ | $0.00$ | $0.00$ |
| $3.40$ | Moräne | $71.40$ | $0.00$ | $24.80$ | $0.00$ | $0.00$ |
| $3.60$ | Moräne | $75.80$ | $0.00$ | $26.27$ | $0.00$ | $0.00$ |

**Die Fälle der Fussplatte: Kräfte an der Sohle und ihre Pressung**

| Fall | $N\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Gewicht ungünstig, γ\_G,sup, ohne veränderliche lotrechte Last | $305.3$ | $90.4$ | $154.9$ | $42.0$ |
| Gewicht ungünstig, γ\_G,sup, mit: Veränderliche Auflast auf der Fussplatte | $336.8$ | $74.6$ | $155.2$ | $62.0$ |
| Gewicht günstig, γ\_G,inf, ohne veränderliche lotrechte Last | $226.1$ | $107.9$ | $140.3$ | $5.6$ |
| Gewicht günstig, γ\_G,inf, mit: Veränderliche Auflast auf der Fussplatte | $257.6$ | $92.1$ | $140.6$ | $25.6$ |

#### Steifigkeit gegenüber dem Boden

**Relative Steifigkeit** *(Kap. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3} = \frac{1}{12} \cdot \frac{33620\,\mathrm{N}/\mathrm{mm}^{2}}{100\,\mathrm{MN}/\mathrm{m}^{2}} \cdot \left(\frac{0.4\,\mathrm{m}}{3.1\,\mathrm{m}}\right)^{3} = 0.0602
$$

#### Nicht gerechnet

> **Hinweis:** Die Fussplatte ist gegenüber dem Boden nicht starr, K \< 0.1 (Kap. 11.3): die Pressung ist nicht eben, und die Setzung rechnet schlaff, unter der Mitte.

> **Hinweis:** Nicht gerechnet sind der Druck, den das Verdichten hinter der Wand gibt (SIA 267:2013, 12.4.3.6), und die Ecke: wie die Stäbe der Wand in der Fussplatte verankert sind.

> **Hinweis:** Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das rechnet die App «Böschung».

### Kippen

An der Sohle, aus der Rechnung der Mauer – Kippen, Typ 1.

**Normalkraft an der Sohle**

$$
N_S = 203.5\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 78.9\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e = \frac{M_S}{N_S} = \frac{78.9\,\mathrm{kNm}/\mathrm{m}}{203.5\,\mathrm{kN}/\mathrm{m}} = 0.388\,\mathrm{m}
$$

**Breite der Sohle**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Grenzausmitte: die doppelte Kernweite** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{3.1\,\mathrm{m}}{3} = 1.033\,\mathrm{m}
$$

**Die Fuge klafft höchstens bis zur Achse**

$$
\left|e\right| = 0.388\,\mathrm{m} \quad \le \quad e_{gr} = 1.033\,\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{1.033\,\mathrm{m}}{0.388\,\mathrm{m}} = 2.66 \quad \Rightarrow \quad \text{erfüllt}
$$

### Resultierende im Kern

An der Sohle, aus der Rechnung der Mauer – Gebrauch, für den Kern.

**Normalkraft an der Sohle**

$$
N_S = 226.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 67\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e = \frac{M_S}{N_S} = \frac{67\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.296\,\mathrm{m}
$$

**Breite der Sohle**

$$
B = l_V + d_u + l_H = 0.7\,\mathrm{m} + 0.3\,\mathrm{m} + 2.1\,\mathrm{m} = 3.1\,\mathrm{m}
$$

**Kernweite** *(Kap. 11.4)*

$$
e_K = \frac{B}{6} = \frac{3.1\,\mathrm{m}}{6} = 0.517\,\mathrm{m}
$$

**Die Resultierende liegt im Kern**

$$
\left|e\right| = 0.296\,\mathrm{m} \quad \le \quad e_K = 0.517\,\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.517\,\mathrm{m}}{0.296\,\mathrm{m}} = 1.74 \quad \Rightarrow \quad \text{erfüllt}
$$

### Biegung

#### Biegung – Wand

Geschnitten am Anschnitt und an 8 Stellen bis zum freien Ende; hier die massgebende.

**Schnitt durch die Wand, über der Oberseite der Fussplatte**

$$
s = 0\,\mathrm{m}
$$

**Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «Wand hinten» zieht**

| Einwirkung | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Erddruck aus Boden und ständiger Auflast | $51.6$ | $63.3$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $13.9$ | $25.2$ | $1.35$ |

**Moment am Schnitt, mit den Beiwerten**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}
$$

**Statische Höhe**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Bewehrung je Meter**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zugkraft der fliessenden Bewehrung**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Tiefe des Spannungsblocks, je Meter** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Druckzonenhöhe** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Innerer Hebelarm**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Biegewiderstand** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Moment gegen Biegewiderstand**

$$
M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{M,\text{Wand}} = \frac{M_{Rd}}{M_{Ed}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{119.5\,\mathrm{kNm}/\mathrm{m}} = 1.44 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Biegung – Fussplatte vorn

Geschnitten am Anschnitt und an 8 Stellen bis zum freien Ende; hier die massgebende.

Massgebend: Gewicht ungünstig, γ\_G,sup, mit: Veränderliche Auflast auf der Fussplatte. Die Pressung dazu steht bei «Kräfte in Wand und Fussplatte».

**Schnitt durch die Fussplatte, vor der Vorderseite der Wand**

$$
s = 0\,\mathrm{m}
$$

**Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «Fussplatte unten» zieht**

| Einwirkung | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Gewicht der Fussplatte | $-7.0$ | $-2.4$ | $1.35$ |
| Boden auf der Fussplatte vorn | $-9.0$ | $-3.1$ | $1.35$ |
| Pressung unter der Sohle, bemessen | $101.3$ | $36.3$ | $1.00$ |

**Moment am Schnitt, mit den Beiwerten**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m}
$$

**Statische Höhe**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Bewehrung je Meter**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zugkraft der fliessenden Bewehrung**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Tiefe des Spannungsblocks, je Meter** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Druckzonenhöhe** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Innerer Hebelarm**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Biegewiderstand** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Moment gegen Biegewiderstand**

$$
M_{Ed} = 28.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{M,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{Ed}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{28.8\,\mathrm{kNm}/\mathrm{m}} = 5.15 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Biegung – Fussplatte hinten

Geschnitten am Anschnitt und an 8 Stellen bis zum freien Ende; hier die massgebende.

Massgebend: Gewicht günstig, γ\_G,inf, ohne veränderliche lotrechte Last. Die Pressung dazu steht bei «Kräfte in Wand und Fussplatte».

**Schnitt durch die Fussplatte, hinter der Rückseite der Wand**

$$
s = 0\,\mathrm{m}
$$

**Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «Fussplatte oben» zieht**

| Einwirkung | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Gewicht der Fussplatte | $21.0$ | $22.1$ | $1.00$ |
| Boden auf der Fussplatte hinten | $159.2$ | $167.1$ | $1.00$ |
| Pressung unter der Sohle, bemessen | $-107.6$ | $-79.4$ | $1.00$ |

**Moment am Schnitt, mit den Beiwerten**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m}
$$

**Statische Höhe**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Bewehrung je Meter**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zugkraft der fliessenden Bewehrung**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Tiefe des Spannungsblocks, je Meter** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Druckzonenhöhe** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Innerer Hebelarm**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Biegewiderstand** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Moment gegen Biegewiderstand**

$$
M_{Ed} = 109.8\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{M,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{Ed}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{109.8\,\mathrm{kNm}/\mathrm{m}} = 2.23 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Wand (kleinster Erfüllungsgrad).

### Querkraft

**Beiwert der Gesteinskörnung** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
\begin{aligned}
  k_g &= \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \\
  &= \max\left[1.20;\ \frac{48}{16 + 32 \cdot \min\left[1.0;\ \left(\frac{60}{30}\right)^{2}\right]}\right] \\
  &= 1.2 \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
\end{aligned}
$$

#### Querkraft – Wand

Geschnitten d\_v/2 vom Anschnitt und an 8 Stellen weiter aussen; hier die massgebende.

**Schnitt durch die Wand, über der Oberseite der Fussplatte** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.126\,\mathrm{m}
$$

**Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «Wand hinten» zieht**

| Einwirkung | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Erddruck aus Boden und ständiger Auflast | $48.8$ | $57.0$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $13.5$ | $23.5$ | $1.35$ |

**Querkraft am Schnitt, mit den Beiwerten**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}
$$

**Statische Höhe**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Moment am Schnitt**

$$
m_{Ed} = 108.7\,\mathrm{kNm}/\mathrm{m}
$$

**Biegewiderstand am Schnitt, je Meter Breite** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
m_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Dehnung der Bewehrung** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{108.7\,\mathrm{kNm}/\mathrm{m}}{171.5\,\mathrm{kNm}/\mathrm{m}} = 1.38\,\text{‰}
$$

**Beiwert für den Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 1.38\,\text{‰} \cdot 251 \cdot 1.2} = 0.7068 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7068 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 251\,\mathrm{mm} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Querkraft gegen Widerstand**

$$
V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{Wand}} = \frac{v_{Rd}}{V_{Ed}} = \frac{194.3\,\mathrm{kN}/\mathrm{m}}{84.1\,\mathrm{kN}/\mathrm{m}} = 2.31 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Querkraft – Fussplatte vorn

Geschnitten d\_v/2 vom Anschnitt und an 8 Stellen weiter aussen; hier die massgebende.

Massgebend: Gewicht ungünstig, γ\_G,sup, mit: Veränderliche Auflast auf der Fussplatte. Die Pressung dazu steht bei «Kräfte in Wand und Fussplatte».

**Schnitt durch die Fussplatte, vor der Vorderseite der Wand** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0.172\,\mathrm{m}
$$

**Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «Fussplatte unten» zieht**

| Einwirkung | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Gewicht der Fussplatte | $-5.3$ | $-1.4$ | $1.35$ |
| Boden auf der Fussplatte vorn | $-6.8$ | $-1.8$ | $1.35$ |
| Pressung unter der Sohle, bemessen | $77.8$ | $20.9$ | $1.00$ |

**Querkraft am Schnitt, mit den Beiwerten**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m}
$$

**Statische Höhe**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Moment am Schnitt**

$$
m_{Ed} = 16.6\,\mathrm{kNm}/\mathrm{m}
$$

**Biegewiderstand am Schnitt, je Meter Breite** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
m_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Dehnung der Bewehrung** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{16.6\,\mathrm{kNm}/\mathrm{m}}{148.1\,\mathrm{kNm}/\mathrm{m}} = 0.24\,\text{‰}
$$

**Beiwert für den Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.24\,\text{‰} \cdot 343 \cdot 1.2} = 0.9086 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.9086 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 343\,\mathrm{mm} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Querkraft gegen Widerstand**

$$
V_{Ed} = 61.6\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 341.4\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{Fussplatte vorn}} = \frac{v_{Rd}}{V_{Ed}} = \frac{341.4\,\mathrm{kN}/\mathrm{m}}{61.6\,\mathrm{kN}/\mathrm{m}} = 5.54 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Querkraft – Fussplatte hinten

> **Annahme:** Die Fussplatte hinten hängt an der Wand, statt auf ihr zu lagern: geschnitten wird darum schon am Anschnitt und nicht erst d\_v/2 davor (nach Vorgabe, nicht nachgeschlagen), dazu an 8 Stellen weiter aussen; hier die massgebende.

Massgebend: Gewicht ungünstig, γ\_G,sup, mit: Veränderliche Auflast auf der Fussplatte. Die Pressung dazu steht bei «Kräfte in Wand und Fussplatte».

**Schnitt durch die Fussplatte, hinter der Rückseite der Wand** *(SIA 262:2025, 4.3.3.2.1)*

$$
s = 0\,\mathrm{m}
$$

**Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «Fussplatte oben» zieht**

| Einwirkung | $V_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: |
| Gewicht der Fussplatte | $21.0$ | $22.1$ | $1.35$ |
| Boden auf der Fussplatte hinten | $159.2$ | $167.1$ | $1.35$ |
| Veränderliche Auflast auf der Fussplatte | $21.0$ | $22.1$ | $1.50$ |
| Pressung unter der Sohle, bemessen | $-196.6$ | $-183.2$ | $1.00$ |

**Querkraft am Schnitt, mit den Beiwerten**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m}
$$

**Statische Höhe**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Moment am Schnitt**

$$
m_{Ed} = 105.3\,\mathrm{kNm}/\mathrm{m}
$$

**Biegewiderstand am Schnitt, je Meter Breite** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
m_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Dehnung der Bewehrung** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}} = \frac{435\,\mathrm{N}/\mathrm{mm}^{2}}{200000\,\mathrm{N}/\mathrm{mm}^{2}} \cdot \frac{105.3\,\mathrm{kNm}/\mathrm{m}}{245.3\,\mathrm{kNm}/\mathrm{m}} = 0.93\,\text{‰}
$$

**Beiwert für den Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d = \frac{1}{1 + \varepsilon_v \cdot d \cdot k_g} = \frac{1}{1 + 0.93\,\text{‰} \cdot 351 \cdot 1.2} = 0.7179 \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d = 0.7179 \cdot 1.0954\,\mathrm{N}/\mathrm{mm}^{2} \cdot 351\,\mathrm{mm} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Querkraft gegen Widerstand**

$$
V_{Ed} = 78.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad v_{Rd} = 276\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{V,\text{Fussplatte hinten}} = \frac{v_{Rd}}{V_{Ed}} = \frac{276\,\mathrm{kN}/\mathrm{m}}{78.2\,\mathrm{kN}/\mathrm{m}} = 3.53 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Wand (kleinster Erfüllungsgrad).

### Druckzonenhöhe

#### Druckzonenhöhe – Wand

**Statische Höhe**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Bezogene Druckzonenhöhe**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{251\,\mathrm{mm}} = 0.173
$$

**Grenze der bezogenen Druckzonenhöhe** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Druckzonenhöhe gegen ihre Grenze**

$$
\left(x/d\right) = 0.173 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Erfüllungsgrad**

$$
\alpha_{x/d,\text{Wand}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.173} = 2.03 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Druckzonenhöhe – Fussplatte vorn

**Statische Höhe**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = 26.2\,\mathrm{mm}
$$

**Bezogene Druckzonenhöhe**

$$
\left(x/d\right) = \frac{x}{d} = \frac{26.2\,\mathrm{mm}}{343\,\mathrm{mm}} = 0.077
$$

**Grenze der bezogenen Druckzonenhöhe** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Druckzonenhöhe gegen ihre Grenze**

$$
\left(x/d\right) = 0.077 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Erfüllungsgrad**

$$
\alpha_{x/d,\text{Fussplatte vorn}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.077} = 4.58 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Druckzonenhöhe – Fussplatte hinten

**Statische Höhe**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Druckzonenhöhe am Anschnitt, aus dem Spannungsblock der Biegung** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = 43.4\,\mathrm{mm}
$$

**Bezogene Druckzonenhöhe**

$$
\left(x/d\right) = \frac{x}{d} = \frac{43.4\,\mathrm{mm}}{351\,\mathrm{mm}} = 0.124
$$

**Grenze der bezogenen Druckzonenhöhe** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}} = 0.35 \cdot \frac{435\,\mathrm{N/mm^2}}{435\,\mathrm{N}/\mathrm{mm}^{2}} = 0.35
$$

**Druckzonenhöhe gegen ihre Grenze**

$$
\left(x/d\right) = 0.124 \quad \le \quad \left(x/d\right)_{max} = 0.35
$$

**Erfüllungsgrad**

$$
\alpha_{x/d,\text{Fussplatte hinten}} = \frac{\left(x/d\right)_{max}}{\left(x/d\right)} = \frac{0.35}{0.124} = 2.83 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Wand (kleinster Erfüllungsgrad).

### Sprödes Versagen

#### Sprödes Versagen – Wand

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} = \frac{1}{1 + 0.5 \cdot 0.3/3} = 0.952 \quad \left(d_u\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.952 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.76\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Rissmoment, je Meter** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6} = 2.76\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.3\,\mathrm{m}\right)^{2}}{6} = 41.4\,\mathrm{kNm}/\mathrm{m}
$$

**Statische Höhe**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2} = 0.3\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 251\,\mathrm{mm}
$$

**Bewehrung je Meter**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zugkraft der fliessenden Bewehrung**

$$
F_s = a_{s,W,h} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Tiefe des Spannungsblocks, je Meter** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Druckzonenhöhe** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Innerer Hebelarm**

$$
z = d - \frac{a}{2} = 251\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 232.6\,\mathrm{mm}
$$

**Biegewiderstand** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 232.6\,\mathrm{mm} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Biegewiderstand mindestens das Rissmoment**

$$
M_{r} = 41.4\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{SV,\text{Wand}} = \frac{M_{Rd}}{M_{r}} = \frac{171.5\,\mathrm{kNm}/\mathrm{m}}{41.4\,\mathrm{kNm}/\mathrm{m}} = 4.14 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Sprödes Versagen – Fussplatte vorn

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Rissmoment, je Meter** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Statische Höhe**

$$
d = h_F - c_u - \frac{\varnothing_{F,u}}{2} = 0.4\,\mathrm{m} - 50\,\mathrm{mm} - \frac{14\,\mathrm{mm}}{2} = 343\,\mathrm{mm}
$$

**Bewehrung je Meter**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zugkraft der fliessenden Bewehrung**

$$
F_s = a_{s,F,u} \cdot f_{yd} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 446.2\,\mathrm{kN}/\mathrm{m}
$$

**Tiefe des Spannungsblocks, je Meter** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{446.2\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 22.3\,\mathrm{mm}
$$

**Druckzonenhöhe** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = \frac{a}{0.85} = \frac{22.3\,\mathrm{mm}}{0.85} = 26.2\,\mathrm{mm}
$$

**Innerer Hebelarm**

$$
z = d - \frac{a}{2} = 343\,\mathrm{mm} - \frac{22.3\,\mathrm{mm}}{2} = 331.8\,\mathrm{mm}
$$

**Biegewiderstand** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
M_{Rd} = F_s \cdot z = 446.2\,\mathrm{kN}/\mathrm{m} \cdot 331.8\,\mathrm{mm} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Biegewiderstand mindestens das Rissmoment**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{SV,\text{Fussplatte vorn}} = \frac{M_{Rd}}{M_{r}} = \frac{148.1\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 2.04 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Sprödes Versagen – Fussplatte hinten

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_F/3} = \frac{1}{1 + 0.5 \cdot 0.4/3} = 0.938 \quad \left(h_F\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.938 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.72\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Rissmoment, je Meter** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{h_F^{2}}{6} = 2.72\,\mathrm{N}/\mathrm{mm}^{2} \cdot \frac{\left(0.4\,\mathrm{m}\right)^{2}}{6} = 72.5\,\mathrm{kNm}/\mathrm{m}
$$

**Statische Höhe**

$$
d = h_F - c_o - \frac{\varnothing_{F,o}}{2} = 0.4\,\mathrm{m} - 40\,\mathrm{mm} - \frac{18\,\mathrm{mm}}{2} = 351\,\mathrm{mm}
$$

**Bewehrung je Meter**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zugkraft der fliessenden Bewehrung**

$$
F_s = a_{s,F,o} \cdot f_{yd} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 435\,\mathrm{N}/\mathrm{mm}^{2} = 737.6\,\mathrm{kN}/\mathrm{m}
$$

**Tiefe des Spannungsblocks, je Meter** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
a = \frac{F_s}{f_{cd}} = \frac{737.6\,\mathrm{kN}/\mathrm{m}}{20\,\mathrm{N}/\mathrm{mm}^{2}} = 36.9\,\mathrm{mm}
$$

**Druckzonenhöhe** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = \frac{a}{0.85} = \frac{36.9\,\mathrm{mm}}{0.85} = 43.4\,\mathrm{mm}
$$

**Innerer Hebelarm**

$$
z = d - \frac{a}{2} = 351\,\mathrm{mm} - \frac{36.9\,\mathrm{mm}}{2} = 332.6\,\mathrm{mm}
$$

**Biegewiderstand** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
M_{Rd} = F_s \cdot z = 737.6\,\mathrm{kN}/\mathrm{m} \cdot 332.6\,\mathrm{mm} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Biegewiderstand mindestens das Rissmoment**

$$
M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m} \quad \le \quad M_{Rd} = 245.3\,\mathrm{kNm}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{SV,\text{Fussplatte hinten}} = \frac{M_{Rd}}{M_{r}} = \frac{245.3\,\mathrm{kNm}/\mathrm{m}}{72.5\,\mathrm{kNm}/\mathrm{m}} = 3.38 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Fussplatte vorn (kleinster Erfüllungsgrad).

### Mindestbewehrung gegen Risse

#### Mindestbewehrung gegen Risse – Wand hinten

**Rissaktive Dicke, höchstens 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Risskraft der gezogenen Hälfte, je Meter** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung je Meter**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Bewehrung unter der zulässigen Spannung trägt**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung gegen Risskraft**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{MB,\text{Wand hinten}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 2.24 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Mindestbewehrung gegen Risse – Wand vorn

**Rissaktive Dicke, höchstens 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Risskraft der gezogenen Hälfte, je Meter** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung je Meter**

$$
a_{s,W,v} = \frac{\pi \cdot \varnothing_{W,v}^{2}}{4 \cdot s_{W,v}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Bewehrung unter der zulässigen Spannung trägt**

$$
n_s = a_{s,W,v} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung gegen Risskraft**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{MB,\text{Wand vorn}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Mindestbewehrung gegen Risse – Fussplatte oben

**Rissaktive Dicke, höchstens 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Risskraft der gezogenen Hälfte, je Meter** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung je Meter**

$$
a_{s,F,o} = \frac{\pi \cdot \varnothing_{F,o}^{2}}{4 \cdot s_{F,o}} = \frac{\pi \cdot \left(18\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1696\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Bewehrung unter der zulässigen Spannung trägt**

$$
n_s = a_{s,F,o} \cdot \sigma_{s,adm} = 1696\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung gegen Risskraft**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 848.2\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{MB,\text{Fussplatte oben}} = \frac{n_s}{n_r} = \frac{848.2\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.75 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Mindestbewehrung gegen Risse – Fussplatte unten

**Rissaktive Dicke, höchstens 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Risskraft der gezogenen Hälfte, je Meter** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung je Meter**

$$
a_{s,F,u} = \frac{\pi \cdot \varnothing_{F,u}^{2}}{4 \cdot s_{F,u}} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Bewehrung unter der zulässigen Spannung trägt**

$$
n_s = a_{s,F,u} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung gegen Risskraft**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{MB,\text{Fussplatte unten}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Mindestbewehrung gegen Risse – Wand längs

**Rissaktive Dicke, höchstens 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right] = \min\left[0.3\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.3\,\mathrm{m}
$$

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.3} = 0.87 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.87 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.52\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Risskraft der gezogenen Hälfte, je Meter** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.3\,\mathrm{m}}{2} \cdot 2.52\,\mathrm{N}/\mathrm{mm}^{2} = 378.3\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung je Meter**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Bewehrung unter der zulässigen Spannung trägt**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung gegen Risskraft**

$$
n_r = 378.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{MB,\text{Wand längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{378.3\,\mathrm{kN}/\mathrm{m}} = 1.36 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Mindestbewehrung gegen Risse – Fussplatte längs

**Rissaktive Dicke, höchstens 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[h_F;\ 0.5\,\mathrm{m}\right] = \min\left[0.4\,\mathrm{m};\ 0.5\,\mathrm{m}\right] = 0.4\,\mathrm{m}
$$

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} = \frac{1}{1 + 0.5 \cdot 0.4} = 0.833 \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm} = 0.833 \cdot 2.9\,\mathrm{N}/\mathrm{mm}^{2} = 2.42\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Risskraft der gezogenen Hälfte, je Meter** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff} = \frac{0.4\,\mathrm{m}}{2} \cdot 2.42\,\mathrm{N}/\mathrm{mm}^{2} = 483.3\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung je Meter**

$$
a_{s,l} = \frac{\pi \cdot \varnothing_l^{2}}{4 \cdot s_l} = \frac{\pi \cdot \left(14\,\mathrm{mm}\right)^{2}}{4 \cdot 150\,\mathrm{mm}} = 1026\,\mathrm{mm}^{2}/\mathrm{m}
$$

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk} = 500\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Was die Bewehrung unter der zulässigen Spannung trägt**

$$
n_s = a_{s,l} \cdot \sigma_{s,adm} = 1026\,\mathrm{mm}^{2}/\mathrm{m} \cdot 500\,\mathrm{N}/\mathrm{mm}^{2} = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Bewehrung gegen Risskraft**

$$
n_r = 483.3\,\mathrm{kN}/\mathrm{m} \quad \le \quad n_s = 513.1\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{MB,\text{Fussplatte längs}} = \frac{n_s}{n_r} = \frac{513.1\,\mathrm{kN}/\mathrm{m}}{483.3\,\mathrm{kN}/\mathrm{m}} = 1.06 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Fussplatte unten (kleinster Erfüllungsgrad).

### Grundbruch: Winkelstützmauer

### Aus der Stützmauer «Winkelstützmauer»

Gehört zur Stützmauer «Winkelstützmauer»: entsteht bei jeder Rechnung neu aus ihr und lässt sich nur dort ändern. Zwei Kombinationen der Mauer: ihr Gewicht einmal mit γ\_G,sup = 1.35 und mit den veränderlichen lotrechten Lasten, einmal mit γ\_G,inf = 1.00 und ohne sie (SIA 267:2013, 12.5.2.4, (82)); massgebend ist die ungünstigere. Der Erddruck trägt in beiden γ\_G,Q. Die Tiefe t zählt ab dem Gelände vorn. Wie gross die Kräfte sind, steht in der Herleitung der Mauer. Die seitliche Auflast rechnet der Grundbruch mit dem Boden unter der Sohle, «Moräne», auch wo darüber «Kies, sandig» liegt (nach Vorgabe, nicht nachgeschlagen).

> **Hinweis:** Das Kippen prüft die Mauer selbst, nach Typ 1 mit γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, Tabelle 1); die Tabelle zeigt es mit.

**Reibungswinkel, charakteristisch, «Moräne»**

$$
\varphi'_k = 36{}^{\circ}
$$

**Partialfaktor des Reibungswinkels** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Reibungswinkel, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Kohäsion, charakteristisch, «Moräne»**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Partialfaktor der Kohäsion** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_c = 1.5
$$

**Kohäsion, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Raumlast des Bodens, ohne Partialfaktor, «Moräne»** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Bodens unter dem Grundwasser, gesättigt, «Moräne»** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Grundwassers, «Wasser»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Bodens unter Auftrieb**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Dauernde Auflast neben dem Fundament** *(Kap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Breite des Fundaments**

$$
b = 3.1\,\mathrm{m}
$$

**Tiefe des höchsten Grundwasserspiegels unter Terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Tiefe der Sohle unter Terrain**

$$
t = 1\,\mathrm{m}
$$

**Neigung der Sohle**

$$
\alpha = 0{}^{\circ}
$$

**Neigung des Geländes**

$$
\beta = 0{}^{\circ}
$$

**Widerstandsbeiwert des Grundbruchs und des Gleitens** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Grundbruch

**Erweiterte Tragfähigkeitsformel** *(Kap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Hinweis:** Allgemeines Abscheren. Unter Einzel- und Streifenfundamenten, schlaffen Platten und Bauwerken ohne genügende Steifigkeit rät das Buch, örtliches Abscheren anzunehmen oder mit einer Breite von etwa b/2 zu rechnen: der Boden kann dort auf beiden Seiten zugleich brechen (Kap. 9.2.7).

> **Annahme:** Steht die Last ausmittig, gilt im Tiefenfaktor und für den Gleitkörper weiter das ganze b: das Buch sagt nicht, welches. Mit b ist der Tiefenfaktor kleiner und der Gleitkörper grösser, so dass das Grundwasser eher in ihn reicht – beides auf der sicheren Seite (nach Vorgabe, nicht nachgeschlagen).

#### Tragfähigkeitsfaktoren

**Tragfähigkeitsfaktor der seitlichen Auflast** *(Kap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Tragfähigkeitsfaktor der Kohäsion** *(Kap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Tragfähigkeitsfaktor des Gleitkörpergewichts** *(Kap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Gleitkörper und Grundwasser

**Reichweite des Gleitkörpers** *(Kap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 14.24\,\mathrm{m}
\end{aligned}
$$

**Tiefe des Gleitkörpers** *(Kap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 3.1\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 5.12\,\mathrm{m}
\end{aligned}
$$

> **Annahme:** Der Boden ist bis H\_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. 9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über die Schichten, die der Bruch erfasst.

**Überlagerung auf Höhe der Sohle, Lage 2: Grundwasser auf Höhe der Sohle** *(Kap. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Raumlast im Gleitkörper, unter Wasser** *(Kap. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Form, Tiefe, Gelände und Sohle

Streifen: L geht gegen unendlich und b/L gegen null – die Formfaktoren sind 1.

**Formfaktor der Kohäsion** *(Kap. 9.2.12, Tabelle 9.2.13)*

$$
s_c = 1
$$

**Formfaktor der seitlichen Auflast** *(Kap. 9.2.12, Tabelle 9.2.13)*

$$
s_q = 1
$$

**Formfaktor des Gleitkörpergewichts** *(Kap. 9.2.12, Tabelle 9.2.13)*

$$
s_{\gamma} = 1
$$

**Winkel der Einbindetiefe, in Grad** *(Kap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{3.1\,\mathrm{m}} = 17.9{}^{\circ}
$$

**Tiefenfaktor der Kohäsion** *(Kap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 17.9 = 1.13 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Tiefenfaktor der seitlichen Auflast** *(Kap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 17.9 \\
  &= 1.09 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Tiefenfaktor des Gleitkörpergewichts** *(Kap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Geländeneigungsfaktor der Kohäsion** *(Kap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Geländeneigungsfaktor der Auflast und des Gleitkörpers** *(Kap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Für das Gleitkörpergewicht gilt derselbe Faktor: g\_γ = g\_q.

**Sohlneigungsfaktor der Kohäsion** *(Kap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Sohlneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Sohlneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Annahme:** b\_γ mit tan φ wie in Tabelle 9.2.18 – im Text des Kapitels steht tan α; die Tabelle und die Formel für b\_q rechnen mit tan φ.

#### Grundbruch – Gewicht ungünstig, γ\_G,sup

Die Last steht ausmittig: gerechnet wird auf der wirksamen Fläche, auf der sie mittig steht (SIA 267:2013, Figur 4; Kap. 9.2.11).

**Moment um die Längsachse, es schiebt die Last quer**

$$
M_b = 40.7\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{40.7\,\mathrm{kNm}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 0.121\,\mathrm{m}
$$

**Wirksame Breite** *(SIA 267:2013, Figur 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.121\,\mathrm{m}\right| = 2.86\,\mathrm{m}
$$

**Neigung der Last** *(Kap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 13.2{}^{\circ}
$$

**Lastneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.55
\end{aligned}
$$

**Lastneigungsfaktor der Kohäsion** *(Kap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.55 - \frac{1 - 0.55}{21.1 - 1} = 0.53
$$

**Lastneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m} + 2.86\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.43
\end{aligned}
$$

**Bruchspannung in der Sohle** *(Kap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.53 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.55 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.86\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.43 \cdot 1 \cdot 1 \\
  &= 518.9\,\mathrm{kPa}
\end{aligned}
$$

**Grundbruchwiderstand** *(Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 518.9\,\mathrm{kPa}\right] \cdot 2.86\,\mathrm{m}}{1.2} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
N_{Ed} = 336.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 1235.9\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{1235.9\,\mathrm{kN}/\mathrm{m}}{336.8\,\mathrm{kN}/\mathrm{m}} = 3.67 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Grundbruch – Gewicht günstig, γ\_G,inf

Die Last steht ausmittig: gerechnet wird auf der wirksamen Fläche, auf der sie mittig steht (SIA 267:2013, Figur 4; Kap. 9.2.11).

**Moment um die Längsachse, es schiebt die Last quer**

$$
M_b = 73.9\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{73.9\,\mathrm{kNm}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 0.327\,\mathrm{m}
$$

**Wirksame Breite** *(SIA 267:2013, Figur 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 3.1\,\mathrm{m} - 2 \cdot \left|0.327\,\mathrm{m}\right| = 2.45\,\mathrm{m}
$$

**Neigung der Last** *(Kap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 19.2{}^{\circ}
$$

**Lastneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.41
\end{aligned}
$$

**Lastneigungsfaktor der Kohäsion** *(Kap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.41 - \frac{1 - 0.41}{21.1 - 1} = 0.38
$$

**Lastneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 78.8\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m} + 2.45\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.27
\end{aligned}
$$

**Bruchspannung in der Sohle** *(Kap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.13 \cdot 0.38 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.09 \cdot 0.41 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 2.45\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.27 \cdot 1 \cdot 1 \\
  &= 346.7\,\mathrm{kPa}
\end{aligned}
$$

**Grundbruchwiderstand** *(Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 346.7\,\mathrm{kPa}\right] \cdot 2.45\,\mathrm{m}}{1.2} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{706.6\,\mathrm{kN}/\mathrm{m}}{226.1\,\mathrm{kN}/\mathrm{m}} = 3.12 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Gewicht günstig, γ\_G,inf (kleinster Erfüllungsgrad).

**Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Gleiten

**Sohlreibungswinkel, charakteristisch** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Sohlreibungswinkel, Bemessungswert** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

Die Kohäsion zählt in der Sohlfuge nicht: SIA 267:2013, 8.4.1.2, lässt sie nur zu, wo sicher ist, dass sie dauerhaft bleibt.

#### Gleiten – Gewicht ungünstig, γ\_G,sup

**Gleitwiderstand** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{336.8\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 163.8\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{163.8\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 2.08 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Gleiten – Gewicht günstig, γ\_G,inf

**Gleitwiderstand** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{226.1\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 110\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{110\,\mathrm{kN}/\mathrm{m}}{78.8\,\mathrm{kN}/\mathrm{m}} = 1.39 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Gewicht günstig, γ\_G,inf (kleinster Erfüllungsgrad).

### Setzung: Winkelstützmauer

### Aus der Stützmauer «Winkelstützmauer»

Gehört zur Stützmauer «Winkelstützmauer»: entsteht bei jeder Rechnung neu aus ihr und lässt sich nur dort ändern. Aus der Mauer im Gebrauch: die mittlere Pressung in der Sohle, σ = 79.7 kN/m². Bis zur wirksamen Spannung, die der Boden dort vor dem Aushub trug, gerechnet ab dem Gelände vorn, σ'\_v = 21.6 kN/m², belastet sie ihn wieder, q\_W = 21.6 kN/m²; der Rest zum ersten Mal, q\_E = 58.1 kN/m². Die Hinterfüllung belastet den Baugrund auch; ihre Setzung rechnet die App nicht.

> **Hinweis:** Die Fussplatte ist nicht starr, K \< 0.1 (Kap. 11.3): die Setzung rechnet schlaff, unter der Mitte.

> **Annahme:** Die Ausmitte der Last verkantet das Fundament; die Setzung rechnet mit der mittleren Pressung (nach Vorgabe, nicht nachgeschlagen).

**Breite des Fundaments**

$$
B = 3.1\,\mathrm{m}
$$

**Pressung aus Wiederbelastung** *(Kap. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressung aus Erstbelastung** *(Kap. 8.5)*

$$
q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Zulässige Setzung, je Bauwerk festzulegen** *(SIA 267:2013, 8.5.4.1; Kap. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Grösste Dicke einer Teilschicht** *(Kap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Dicke der Schicht 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**M\_E-Wert der Schicht 1, Erstbelastung, «Moräne»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E-Wert der Schicht 1, Wiederbelastung, «Moräne»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Setzung

**Setzung einer Teilschicht** *(Kap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Einflussfaktor unter der Mitte

Schlaffer Streifen: gerechnet wird unter der Mitte, wo die Setzungsmulde am tiefsten ist.

**Abstand der Mitte vom Rand** *(Kap. 8.10)*

$$
y_M = \frac{B}{2} = \frac{3.1\,\mathrm{m}}{2} = 1.55\,\mathrm{m}
$$

**Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich geht – je Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs** *(Kap. 3.5; Anhang, Tabelle A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Teilschichten

Jede Schicht in gleich dicke Teilschichten von höchstens Δz\_max = 0.5 m; J an Ober- und Unterkante, gemittelt (Kap. 8.3, Tabelle 8.4). z ab der Sohle.

**Setzung je Teilschicht**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | $0.00$ | $0.49$ | $1.000$ | $0.988$ | $0.994$ | $0.04$ | $0.28$ |
| Moräne | $0.49$ | $0.98$ | $0.988$ | $0.928$ | $0.958$ | $0.04$ | $0.27$ |
| Moräne | $0.98$ | $1.47$ | $0.928$ | $0.834$ | $0.881$ | $0.04$ | $0.25$ |
| Moräne | $1.47$ | $1.96$ | $0.834$ | $0.735$ | $0.785$ | $0.03$ | $0.22$ |
| Moräne | $1.96$ | $2.45$ | $0.735$ | $0.646$ | $0.690$ | $0.03$ | $0.20$ |
| Moräne | $2.45$ | $2.95$ | $0.646$ | $0.571$ | $0.608$ | $0.03$ | $0.17$ |
| Moräne | $2.95$ | $3.44$ | $0.571$ | $0.508$ | $0.540$ | $0.02$ | $0.15$ |
| Moräne | $3.44$ | $3.93$ | $0.508$ | $0.457$ | $0.483$ | $0.02$ | $0.14$ |
| Moräne | $3.93$ | $4.42$ | $0.457$ | $0.414$ | $0.435$ | $0.02$ | $0.12$ |
| Moräne | $4.42$ | $4.91$ | $0.414$ | $0.377$ | $0.396$ | $0.02$ | $0.11$ |
| Moräne | $4.91$ | $5.40$ | $0.377$ | $0.347$ | $0.362$ | $0.02$ | $0.10$ |

**Setzung je Schicht**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.30$ | $2.03$ | $2.34$ |

Am Fuss der untersten Schicht, z = 5.40 m unter der Sohle, kommt noch J = 0.347 der Pressung an; darunter gilt der Baugrund als unzusammendrückbar (Kap. 8.4).

#### Setzung gegen zulässige Setzung

**Setzung aus Wiederbelastung** *(Kap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.3\,\mathrm{mm}
$$

**Setzung aus Erstbelastung** *(Kap. 8.5)*

$$
s_E = \sum \Delta s_E = 2\,\mathrm{mm}
$$

**Setzung** *(Kap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.3\,\mathrm{mm} + 2\,\mathrm{mm} = 2.3\,\mathrm{mm}
$$

**Setzung gegen zulässige Setzung**

$$
s = 2.3\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{2.3\,\mathrm{mm}} = 8.56 \quad \Rightarrow \quad \text{erfüllt}
$$

### Stützmauer: Schwergewichtsmauer

**Höhe der Mauer von der Sohle bis zur Oberkante**

$$
H = 3\,\mathrm{m}
$$

**Breite der Mauer oben**

$$
d_o = 0.5\,\mathrm{m}
$$

**Ausladung der Vorderseite nach unten**

$$
a_V = 1.1\,\mathrm{m}
$$

**Ausladung der Rückseite nach unten**

$$
a_H = 0.4\,\mathrm{m}
$$

**Neigung des Geländes hinter der Mauer** *(Kap. 9.3.13)*

$$
\beta = 0{}^{\circ}
$$

**Ständige Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_G = 0\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Veränderliche Auflast auf dem Gelände** *(Kap. 9.3.10)*

$$
q_Q = 10\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Tiefe der Sohle unter dem Gelände vorn**

$$
t = 1\,\mathrm{m}
$$

**Ständige Normalkraft am Kopf der Mauer**

$$
N_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Ständige waagrechte Kraft am Kopf der Mauer**

$$
H_G = 0\,\mathrm{kN}/\mathrm{m}
$$

**Ständiges Moment am Kopf der Mauer**

$$
M_G = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Veränderliche Normalkraft am Kopf der Mauer**

$$
N_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Veränderliche waagrechte Kraft am Kopf der Mauer**

$$
H_Q = 0\,\mathrm{kN}/\mathrm{m}
$$

**Veränderliches Moment am Kopf der Mauer**

$$
M_Q = 0\,\mathrm{kNm}/\mathrm{m}
$$

**Anteil des Ruhedrucks am erhöhten aktiven Erddruck**

$$
\mu = 0.5
$$

**Lastbeiwert des Gewichts, ungünstig** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_{G,sup} = 1.35
$$

**Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten** *(SIA 267:2013, 12.5.2.4, (82))*

$$
\gamma_{G,inf} = 1
$$

**Lastbeiwert des Gewichts, günstig, für das Kippen** *(SIA 260:2013, 4.4.3.2, Tabelle 1)*

$$
\gamma_{G,inf,1} = 0.9
$$

**Lastbeiwert der veränderlichen Lasten ausser dem Erddruck** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_Q = 1.5
$$

**Lastbeiwert des Erddrucks aus Boden und Auflast** *(SIA 260:2013, Tabelle 1)*

$$
\gamma_{G,Q} = 1.35
$$

**Anteil der veränderlichen Lasten im Gebrauch**

$$
\psi = 1
$$

**Dicke der Schicht 1**

$$
d_{1} = 2.4\,\mathrm{m}
$$

**Raumlast der Schicht 1 über dem Grundwasser, «Kies, sandig»**

$$
\gamma_{1} = 21\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 1 unter dem Grundwasser, «Kies, sandig»**

$$
\gamma_{g,1} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 1, charakteristisch, «Kies, sandig»**

$$
\varphi'_{k,1} = 32{}^{\circ}
$$

**Kohäsion der Schicht 1, charakteristisch, «Kies, sandig»**

$$
c'_{k,1} = 0\,\mathrm{kPa}
$$

**Dicke der Schicht 2**

$$
d_{2} = 6\,\mathrm{m}
$$

**Raumlast der Schicht 2 über dem Grundwasser, «Moräne»**

$$
\gamma_{2} = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast der Schicht 2 unter dem Grundwasser, «Moräne»**

$$
\gamma_{g,2} = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Reibungswinkel der Schicht 2, charakteristisch, «Moräne»**

$$
\varphi'_{k,2} = 36{}^{\circ}
$$

**Kohäsion der Schicht 2, charakteristisch, «Moräne»**

$$
c'_{k,2} = 5\,\mathrm{kPa}
$$

**Erdbeschleunigung für das Eigengewicht (nach Vorgabe des Benutzers)**

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Form

> **Annahme:** Die Mauer im Schnitt, je Meter Länge. x zählt ab der Vorderkante der Sohle nach hinten, die Tiefe ab der Oberkante der Mauer nach unten; die Schichten liegen waagrecht, vorn wie hinten.

**Breite der Sohle**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

#### Gewichte

**Raumlast des unbewehrten Betons**

$$
\gamma_c = \rho_c \cdot g = 2400\,\mathrm{kg}/\mathrm{m}^{3} \cdot 10\,\mathrm{m}/\mathrm{s}^{2} = 24\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Gewicht der Mauer**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H = 24\,\mathrm{kN}/\mathrm{m}^{3} \cdot \frac{0.5\,\mathrm{m} + 2\,\mathrm{m}}{2} \cdot 3\,\mathrm{m} = 90\,\mathrm{kN}/\mathrm{m}
$$

Der Boden auf einer geneigten Vorderseite zählt als Gewicht, über dem Grundwasser mit γ, darunter mit γ\_g. Ein Gewicht im Abstand x von der Vorderkante dreht mit G · (B/2 − x) um die Mitte der Sohle.

**Gewichte und ihre Lage**

| Körper | $G$ | $G\ [\mathrm{kN/m}]$ | $x\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: |
| Mauer | $G_M$ | $90.0$ | $1.140$ |
| Boden auf der Vorderseite | $G_V$ | $3.9$ | $0.121$ |

### Erddruck für die Standsicherheit

> **Annahme:** Der Erddruck wirkt direkt auf die Rückseite der Mauer, geneigt, wo sie es ist, mit der Reibung einer rauen Wand (SIA 267:2013, 12.4.2.2).

> **Annahme:** Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände, je Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch.

> **Annahme:** α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand weg steigt, δ, wo der Boden an der Wand absinkt (Kap. 9.3.13, Bild 9.3.12 und 9.3.13). e\_h drückt gegen die Wand, e\_v ist positiv, wo der Boden die Wand nach unten zieht.

> **Annahme:** Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den charakteristischen Werten des Bodens (SIA 261:2020, 4.3.2.1, Gl. (2)), bemessen mit dem Lastbeiwert der SIA 260 (SIA 267:2013, 5.3.3.1). Die Partialfaktoren γ\_φ und γ\_c (SIA 267:2013, Tabelle 1) gehen darum nicht ein.

#### Wand und Boden

**Wand**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | kein Grundwasser | – |

Gerechnet wird der aktive Erddruck. Die Wand ist rau: δ = 2/3 · φ'\_k beim aktiven Erddruck, δ = β beim Ruhedruck, δ = −φ'\_k / 2 beim Erdwiderstand (SIA 267:2013, 12.4.2.2, Gl. (74) bis (76)).

**Schichten**

| Schicht | Verhalten | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | drainiert | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moräne | drainiert | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Beiwerte

**Aktiver Erddruck nach Coulomb** *(Kap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Waagrecht und lotrecht** *(Kap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Aktiver Erddruck**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Moräne | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

#### Verlauf über die Tiefe

**Spannungen im Boden** *(Kap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Aktiver Erddruck** *(SIA 261:2020, 4.3.2.3, Gl. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² (SIA 261:2020, 4.3.2.2). Bis wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² erreicht – so springt der Verlauf nicht.

Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie; wo sie die Zugzone verschiebt, kann das stellenweise negativ sein.

**Verlauf, charakteristisch**

| $z\ [\mathrm{m}]$ | Schicht | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Kies, sandig | $0.00$ | $0.00$ | $2.92$ | $1.61$ | $0.00$ |
| $2.40$ | Kies, sandig | $50.40$ | $0.00$ | $17.64$ | $9.75$ | $0.00$ |
| $2.40$ | Moräne | $50.40$ | $0.00$ | $10.08$ | $6.20$ | $0.00$ |
| $3.00$ | Moräne | $63.60$ | $0.00$ | $13.37$ | $8.22$ | $0.00$ |

#### Resultierende

**Kraft und Angriffspunkt je Meter Wand**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Charakteristisch**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $23.2$ | $13.2$ | $1.87$ | $1.89$ |
| Veränderliche Auflast | $8.5$ | $4.8$ | $1.46$ | $1.49$ |
| Wasser | $0.0$ | $0.0$ | – | – |
| Zusammen | $31.7$ | $18.0$ | $1.76$ | $1.78$ |

### Erddruck für Beton und Gebrauch

Im Gebrauch verschiebt sich die Mauer weniger, und hinter ihr wird verdichtet: dort gilt in der Regel mindestens der erhöhte aktive Erddruck (SIA 267:2013, 12.4.3.2, 12.4.3.3). Mit ihm rechnet auch der Beton.

#### Wand und Boden

**Wand**

| $H\ [\mathrm{m}]$ | $\alpha\ [^\circ]$ | $\beta\ [^\circ]$ | $q_G\ [\mathrm{kN/m^2}]$ | $q_Q\ [\mathrm{kN/m^2}]$ | $t_w\ [\mathrm{m}]$ | $\gamma_w\ [\mathrm{kN/m^3}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.00$ | $-7.6$ | $0.0$ | $0.0$ | $10.0$ | kein Grundwasser | – |

Gerechnet wird der erhöhte aktive Erddruck, mit μ = 0.5 zwischen aktivem Erddruck und Ruhedruck. Die Wand ist rau: δ = 2/3 · φ'\_k beim aktiven Erddruck, δ = β beim Ruhedruck, δ = −φ'\_k / 2 beim Erdwiderstand (SIA 267:2013, 12.4.2.2, Gl. (74) bis (76)).

**Schichten**

| Schicht | Verhalten | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $\gamma\ [\mathrm{kN/m^3}]$ | $\gamma_g\ [\mathrm{kN/m^3}]$ | $\varphi'_k\ [^\circ]$ | $c'_k\ [\mathrm{kN/m^2}]$ | $s_{u,k}\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | drainiert | $0.00$ | $2.40$ | $21.0$ | $22.0$ | $32.0$ | $0.0$ | – |
| Moräne | drainiert | $2.40$ | $3.00$ | $22.0$ | $23.0$ | $36.0$ | $5.0$ | – |

#### Beiwerte

**Aktiver Erddruck nach Coulomb** *(Kap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Ruhedruckbeiwert für normal konsolidierten Boden** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Waagrecht und lotrecht** *(Kap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Aktiver Erddruck**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $32.0$ | $21.3$ | $0.334$ | $0.292$ | $0.161$ |
| Moräne | $36.0$ | $24.0$ | $0.293$ | $0.250$ | $0.153$ |

**Ruhedruck**

| Schicht | $\varphi\ [^\circ]$ | $\delta\ [^\circ]$ | $K$ | $K_h$ | $K_v$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $32.0$ | $0.0$ | $0.470$ | $0.466$ | $0.062$ |
| Moräne | $36.0$ | $0.0$ | $0.412$ | $0.409$ | $0.054$ |

#### Verlauf über die Tiefe

**Spannungen im Boden** *(Kap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Aktiver Erddruck** *(SIA 261:2020, 4.3.2.3, Gl. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Ruhedruck** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Erhöht aktiv, je Komponente** *(nach Vorgabe, nicht nachgeschlagen)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

> **Annahme:** Der Anteil μ ist nach Vorgabe, nicht nachgeschlagen; vorgegeben ist μ = 0.5, das Mittel aus aktivem Erddruck und Ruhedruck.

Der Ruhedruck rechnet ohne Kohäsion.

An der geneigten Wand gilt K\_0 wie an einer lotrechten, unter δ zur Normalen der Wand – nach Vorgabe, nicht nachgeschlagen.

Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² (SIA 261:2020, 4.3.2.2). Bis wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² erreicht – so springt der Verlauf nicht.

Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der ohne sie; wo sie die Zugzone verschiebt, kann das stellenweise negativ sein.

**Verlauf, charakteristisch**

| $z\ [\mathrm{m}]$ | Schicht | $\sigma_v\ [\mathrm{kN/m^2}]$ | $u\ [\mathrm{kN/m^2}]$ | $e_h\ [\mathrm{kN/m^2}]$ | $e_v\ [\mathrm{kN/m^2}]$ | $w\ [\mathrm{kN/m^2}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0.00$ | Kies, sandig | $0.00$ | $0.00$ | $3.79$ | $1.12$ | $0.00$ |
| $2.40$ | Kies, sandig | $50.40$ | $0.00$ | $22.89$ | $6.75$ | $0.00$ |
| $2.40$ | Moräne | $50.40$ | $0.00$ | $17.38$ | $4.74$ | $0.00$ |
| $3.00$ | Moräne | $63.60$ | $0.00$ | $21.72$ | $6.12$ | $0.00$ |

#### Resultierende

**Kraft und Angriffspunkt je Meter Wand**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Charakteristisch**

| Ursache | $E_h\ [\mathrm{kN/m}]$ | $E_v\ [\mathrm{kN/m}]$ | $z_h\ [\mathrm{m}]$ | $z_v\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: |
| Boden mit ständiger Auflast | $32.7$ | $9.4$ | $1.93$ | $1.91$ |
| Veränderliche Auflast | $11.1$ | $3.3$ | $1.47$ | $1.48$ |
| Wasser | $0.0$ | $0.0$ | – | – |
| Zusammen | $43.7$ | $12.7$ | $1.81$ | $1.80$ |

> **Annahme:** Ohne Grundwasser: eine Drainage hält das Wasser hinter der Mauer unter der Sohle. Der Grundbruch rechnet mit einem Spiegel auf ihrer Höhe.

### Kräfte an der Sohle

N drückt nach unten, T schiebt nach vorn, M dreht um die Mitte der Sohle und ist positiv, wo es die Pressung an der Vorderkante hebt. Alle Kräfte je Meter Mauer.

**Summe an der Sohle**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

#### Gewicht ungünstig, γ\_G,sup

Für Grundbruch und Gleiten: das Gewicht ungünstig, mit den veränderlichen lotrechten Lasten.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $1.35$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $1.35$ |
| Erddruck aus Boden und ständiger Auflast | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Normalkraft an der Sohle**

$$
N_S = 151\,\mathrm{kN}/\mathrm{m}
$$

**Schub in der Sohle**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 106.2\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{151\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|20.5\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 44.8\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Gewicht günstig, γ\_G,inf

Für Grundbruch und Gleiten: das Gewicht günstig, ohne die veränderlichen lotrechten Lasten.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Erddruck aus Boden und ständiger Auflast | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Normalkraft an der Sohle**

$$
N_S = 118.2\,\mathrm{kN}/\mathrm{m}
$$

**Schub in der Sohle**

$$
T_S = 42.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 94.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{118.2\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|23.7\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 23.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Kippen, Typ 1

Für das Kippen, Grenzzustand Typ 1: das Gewicht günstig; eine veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $0.90$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $0.90$ |
| Erddruck aus Boden und ständiger Auflast | $13.2$ | $23.2$ | $15.1$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $4.8$ | $8.5$ | $9.2$ | $1.35$ |

**Normalkraft an der Sohle**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 91.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{108.8\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|24.6\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 17.5\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Gebrauch, für den Kern

Im Gebrauch, für den Kern: alles einfach, die veränderlichen Lasten mal ψ; eine veränderliche lotrechte Last zählt nur, wo sie die Ausmitte vergrössert.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Erddruck aus Boden und ständiger Auflast | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Erddruck aus veränderlicher Auflast | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Normalkraft an der Sohle**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

#### Gebrauch, für die Setzung

Im Gebrauch, für die Setzung: alles einfach, die veränderlichen Lasten mal ψ.

**Einwirkungen, charakteristisch, und ihre Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Erddruck aus Boden und ständiger Auflast | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Erddruck aus veränderlicher Auflast | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Normalkraft an der Sohle**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} + \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 101.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}} = \frac{106.6\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m}} - \frac{6 \cdot \left|32\,\mathrm{kNm}/\mathrm{m}\right|}{\left(2\,\mathrm{m}\right)^{2}} = 5.3\,\mathrm{kN}/\mathrm{m}^{2}
$$

### Kräfte in der Mauer

> **Annahme:** Unbewehrter Beton passt für massive Teile, die vor allem Druck tragen, ohne wesentliches Erdbeben und ohne Zwang (SIA 262:2025, 5.5.1.1). Seine Zugfestigkeit zählt nicht.

> **Annahme:** Geschnitten wird in 10 waagrechten Fugen gleichen Abstands. Über jeder wirkt, was an der Sohle auf die ganze Mauer wirkt, mit dem Erddruck für Beton und Gebrauch; auch in die Fuge drückt das Wasser. Gerechnet wird mit γ\_G,sup = 1.35 und γ\_G,inf = 1.00, je mit und ohne die veränderliche Normalkraft am Kopf mit γ\_Q = 1.50 – nach Vorgabe, nicht nachgeschlagen.

**Die Fugen, z ab der Oberkante: Dicke, Kräfte im Fall mit der grössten Ausmitte und die Ausmitte im Gebrauch**

| $z\ [\mathrm{m}]$ | $d\ [\mathrm{m}]$ | $N_{Ed}\ [\mathrm{kN/m}]$ | $V_{Ed}\ [\mathrm{kN/m}]$ | $e_{Ed}\ [\mathrm{m}]$ | $e_{ser}\ [\mathrm{m}]$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $0.30$ | $0.65$ | $4.7$ | $2.0$ | $0.006$ | $0.000$ |
| $0.60$ | $0.80$ | $10.8$ | $5.0$ | $0.043$ | $0.026$ |
| $0.90$ | $0.95$ | $18.3$ | $9.0$ | $0.083$ | $0.053$ |
| $1.20$ | $1.10$ | $27.1$ | $13.9$ | $0.125$ | $0.082$ |
| $1.50$ | $1.25$ | $37.3$ | $19.8$ | $0.168$ | $0.112$ |
| $1.80$ | $1.40$ | $48.9$ | $26.6$ | $0.212$ | $0.143$ |
| $2.10$ | $1.55$ | $61.9$ | $34.4$ | $0.257$ | $0.176$ |
| $2.40$ | $1.70$ | $76.7$ | $43.2$ | $0.306$ | $0.213$ |
| $2.70$ | $1.85$ | $92.9$ | $50.7$ | $0.365$ | $0.258$ |
| $3.00$ | $2.00$ | $111.1$ | $59.1$ | $0.418$ | $0.300$ |

#### Nicht gerechnet

> **Hinweis:** Ohne Bewehrung verteilt nichts die Risse aus Schwinden und Temperatur: Dilatationsfugen quer zur Mauer helfen (SIA 262:2025, 5.4.1).

> **Hinweis:** Nicht gerechnet ist der Druck, den das Verdichten hinter der Mauer gibt (SIA 267:2013, 12.4.3.6).

> **Hinweis:** Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das rechnet die App «Böschung».

### Kippen

An der Sohle, aus der Rechnung der Mauer – Kippen, Typ 1.

**Normalkraft an der Sohle**

$$
N_S = 108.8\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 24.6\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e = \frac{M_S}{N_S} = \frac{24.6\,\mathrm{kNm}/\mathrm{m}}{108.8\,\mathrm{kN}/\mathrm{m}} = 0.226\,\mathrm{m}
$$

**Breite der Sohle**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Grenzausmitte: die doppelte Kernweite** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**Die Fuge klafft höchstens bis zur Achse**

$$
\left|e\right| = 0.226\,\mathrm{m} \quad \le \quad e_{gr} = 0.667\,\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KF} = \frac{e_{gr}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.226\,\mathrm{m}} = 2.95 \quad \Rightarrow \quad \text{erfüllt}
$$

### Resultierende im Kern

An der Sohle, aus der Rechnung der Mauer – Gebrauch, für den Kern.

**Normalkraft an der Sohle**

$$
N_S = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Sohle, positiv nach vorn**

$$
M_S = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e = \frac{M_S}{N_S} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

**Breite der Sohle**

$$
B = a_V + d_o + a_H = 1.1\,\mathrm{m} + 0.5\,\mathrm{m} + 0.4\,\mathrm{m} = 2\,\mathrm{m}
$$

**Kernweite** *(Kap. 11.4)*

$$
e_K = \frac{B}{6} = \frac{2\,\mathrm{m}}{6} = 0.333\,\mathrm{m}
$$

**Die Resultierende liegt im Kern**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_K = 0.333\,\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KW} = \frac{e_K}{\left|e\right|} = \frac{0.333\,\mathrm{m}}{0.3\,\mathrm{m}} = 1.11 \quad \Rightarrow \quad \text{erfüllt}
$$

### Exzentrischer Druck in der Mauer

Geschnitten in 10 waagrechten Fugen gleichen Abstands, die unterste an der Sohle; hier die massgebende.

Massgebend: Gewicht günstig, γ\_G,inf, ohne veränderliche lotrechte Last.

**Tiefe der Fuge unter der Oberkante der Mauer**

$$
z = 3\,\mathrm{m}
$$

**Was über der Fuge wirkt, charakteristisch, und die Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Erddruck aus Boden und ständiger Auflast | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Dicke der Mauer in der Fuge**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Normalkraft in der Fuge**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Fuge, positiv nach vorn**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte in der Fuge**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Druckfestigkeit des unbewehrten Betons** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd} = 0.8 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2} = 16\,\mathrm{N}/\mathrm{mm}^{2}
$$

Der Beton zieht nicht: die Druckzone liegt mitten um die Resultierende und ist d − 2·\|e\| breit. Mit ihrer vollen Festigkeit folgt daraus die grösste Ausmitte.

**Grösste Ausmitte, die der Beton trägt** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right) = \frac{2\,\mathrm{m}}{2} \cdot \left(1 - \frac{111.1\,\mathrm{kN}/\mathrm{m}}{2\,\mathrm{m} \cdot 16\,\mathrm{N}/\mathrm{mm}^{2}}\right) = 0.997\,\mathrm{m}
$$

**Die Ausmitte höchstens so gross, wie der Beton trägt**

$$
\left|e\right| = 0.418\,\mathrm{m} \quad \le \quad e_{Rd} = 0.997\,\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,M-N} = \frac{e_{Rd}}{\left|e\right|} = \frac{0.997\,\mathrm{m}}{0.418\,\mathrm{m}} = 2.38 \quad \Rightarrow \quad \text{erfüllt}
$$

### Klaffende Fuge in der Mauer

Geschnitten in 10 waagrechten Fugen gleichen Abstands, die unterste an der Sohle; hier die massgebende.

**Tiefe der Fuge unter der Oberkante der Mauer**

$$
z = 3\,\mathrm{m}
$$

**Was über der Fuge wirkt, charakteristisch, und die Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Erddruck aus Boden und ständiger Auflast | $9.4$ | $32.7$ | $26.9$ | $1.00$ |
| Erddruck aus veränderlicher Auflast | $3.3$ | $11.1$ | $14.3$ | $1.00$ |

**Dicke der Mauer in der Fuge**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Normalkraft in der Fuge**

$$
N_{ser} = 106.6\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Fuge, positiv nach vorn**

$$
M_{ser} = 32\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte in der Fuge**

$$
e = \frac{M_{ser}}{N_{ser}} = \frac{32\,\mathrm{kNm}/\mathrm{m}}{106.6\,\mathrm{kN}/\mathrm{m}} = 0.3\,\mathrm{m}
$$

> **Annahme:** Im Gebrauch darf eine Fuge in der Mauer höchstens bis zur Mitte klaffen – nach Vorgabe, nicht nachgeschlagen: beim unbewehrten Beton (SIA 262:2025, 5.5.1) steht keine Grenze.

**Grenze der Ausmitte im Gebrauch**

$$
e_{max} = \frac{d}{3} = \frac{2\,\mathrm{m}}{3} = 0.667\,\mathrm{m}
$$

**Die Fuge klafft höchstens bis zur Mitte**

$$
\left|e\right| = 0.3\,\mathrm{m} \quad \le \quad e_{max} = 0.667\,\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,KL} = \frac{e_{max}}{\left|e\right|} = \frac{0.667\,\mathrm{m}}{0.3\,\mathrm{m}} = 2.22 \quad \Rightarrow \quad \text{erfüllt}
$$

### Abscheren in der Mauer

Geschnitten in 10 waagrechten Fugen gleichen Abstands, die unterste an der Sohle; hier die massgebende.

Massgebend: Gewicht günstig, γ\_G,inf, ohne veränderliche lotrechte Last.

**Tiefe der Fuge unter der Oberkante der Mauer**

$$
z = 3\,\mathrm{m}
$$

**Was über der Fuge wirkt, charakteristisch, und die Beiwerte**

| Einwirkung | $N_k\ [\mathrm{kN/m}]$ | $T_k\ [\mathrm{kN/m}]$ | $M_k\ [\mathrm{kNm/m}]$ | $\gamma$ |
| ---: | ---: | ---: | ---: | ---: |
| Mauer | $90.0$ | $0.0$ | $-12.6$ | $1.00$ |
| Boden auf der Vorderseite | $3.9$ | $0.0$ | $3.4$ | $1.00$ |
| Erddruck aus Boden und ständiger Auflast | $9.4$ | $32.7$ | $26.9$ | $1.35$ |
| Erddruck aus veränderlicher Auflast | $3.3$ | $11.1$ | $14.3$ | $1.35$ |

**Dicke der Mauer in der Fuge**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H} = 0.5\,\mathrm{m} + \left(1.1\,\mathrm{m} + 0.4\,\mathrm{m}\right) \cdot \frac{3\,\mathrm{m}}{3\,\mathrm{m}} = 2\,\mathrm{m}
$$

**Schub in der Fuge**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}
$$

**Normalkraft in der Fuge**

$$
N_{Ed} = 111.1\,\mathrm{kN}/\mathrm{m}
$$

**Moment um die Mitte der Fuge, positiv nach vorn**

$$
M_{Ed} = 46.4\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte in der Fuge**

$$
e = \frac{M_{Ed}}{N_{Ed}} = \frac{46.4\,\mathrm{kNm}/\mathrm{m}}{111.1\,\mathrm{kN}/\mathrm{m}} = 0.418\,\mathrm{m}
$$

**Gedrückte Breite der Fuge** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right| = 2\,\mathrm{m} - 2 \cdot 0.418\,\mathrm{m} = 1.164\,\mathrm{m}
$$

**Druck in der Fuge, hier positiv**

$$
\sigma_d = \frac{N_{Ed}}{d_c} = \frac{111.1\,\mathrm{kN}/\mathrm{m}}{1.164\,\mathrm{m}} = 0.1\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Beiwert der Haftung, Betonierfuge glatt** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
k_{c\tau} = 0.27
$$

**Beiwert der Reibung, Betonierfuge glatt** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
k_{c\sigma} = 0.6
$$

**Schubfestigkeit der Fuge** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
\begin{aligned}
  \tau_{cd,red} &= \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right) \\
  &= \min\left(0.27 \cdot 1.1\,\mathrm{N}/\mathrm{mm}^{2} + 0.6 \cdot 0.1\,\mathrm{N}/\mathrm{mm}^{2};\; 0.30 \cdot 0.5 \cdot 20\,\mathrm{N}/\mathrm{mm}^{2}\right) \\
  &= 0.35\,\mathrm{N}/\mathrm{mm}^{2}
\end{aligned}
$$

**Widerstand gegen Abscheren**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c = 0.35\,\mathrm{N}/\mathrm{mm}^{2} \cdot 1.164\,\mathrm{m} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Schub gegen Widerstand der Fuge**

$$
V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m} \quad \le \quad V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,V} = \frac{V_{Rd}}{V_{Ed}} = \frac{410.8\,\mathrm{kN}/\mathrm{m}}{59.1\,\mathrm{kN}/\mathrm{m}} = 6.96 \quad \Rightarrow \quad \text{erfüllt}
$$

### Grundbruch: Schwergewichtsmauer

### Aus der Stützmauer «Schwergewichtsmauer»

Gehört zur Stützmauer «Schwergewichtsmauer»: entsteht bei jeder Rechnung neu aus ihr und lässt sich nur dort ändern. Zwei Kombinationen der Mauer: ihr Gewicht einmal mit γ\_G,sup = 1.35 und mit den veränderlichen lotrechten Lasten, einmal mit γ\_G,inf = 1.00 und ohne sie (SIA 267:2013, 12.5.2.4, (82)); massgebend ist die ungünstigere. Der Erddruck trägt in beiden γ\_G,Q. Die Tiefe t zählt ab dem Gelände vorn. Wie gross die Kräfte sind, steht in der Herleitung der Mauer. Die seitliche Auflast rechnet der Grundbruch mit dem Boden unter der Sohle, «Moräne», auch wo darüber «Kies, sandig» liegt (nach Vorgabe, nicht nachgeschlagen).

> **Hinweis:** Das Kippen prüft die Mauer selbst, nach Typ 1 mit γ\_G,inf = 0.90 (SIA 260:2013, 4.4.3.2, Tabelle 1); die Tabelle zeigt es mit.

**Reibungswinkel, charakteristisch, «Moräne»**

$$
\varphi'_k = 36{}^{\circ}
$$

**Partialfaktor des Reibungswinkels** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_{\varphi} = 1.2
$$

**Reibungswinkel, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 36{}^{\circ}}{1.2}\right) = 31.19{}^{\circ}
$$

**Kohäsion, charakteristisch, «Moräne»**

$$
c'_k = 5\,\mathrm{kPa}
$$

**Partialfaktor der Kohäsion** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_c = 1.5
$$

**Kohäsion, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c} = \frac{5\,\mathrm{kPa}}{1.5} = 3.3\,\mathrm{kPa}
$$

**Raumlast des Bodens, ohne Partialfaktor, «Moräne»** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma = 22\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Bodens unter dem Grundwasser, gesättigt, «Moräne»** *(SIA 267:2013, 5.3.2.2, Tabelle 1)*

$$
\gamma_g = 23\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Grundwassers, «Wasser»**

$$
\gamma_w = \gamma_{fl} = 10\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Raumlast des Bodens unter Auftrieb**

$$
\gamma' = \gamma_g - \gamma_w = 23\,\mathrm{kN}/\mathrm{m}^{3} - 10\,\mathrm{kN}/\mathrm{m}^{3} = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

**Dauernde Auflast neben dem Fundament** *(Kap. 9.2.5)*

$$
q_{Ed} = 0\,\mathrm{kPa}
$$

**Breite des Fundaments**

$$
b = 2\,\mathrm{m}
$$

**Tiefe des höchsten Grundwasserspiegels unter Terrain** *(SIA 267:2013, 4.2.2.3)*

$$
t_1 = 1\,\mathrm{m}
$$

**Tiefe der Sohle unter Terrain**

$$
t = 1\,\mathrm{m}
$$

**Neigung der Sohle**

$$
\alpha = 0{}^{\circ}
$$

**Neigung des Geländes**

$$
\beta = 0{}^{\circ}
$$

**Widerstandsbeiwert des Grundbruchs und des Gleitens** *(SIA 267:2013, 8.5.2.1, (29), (30))*

$$
\gamma_R = 1.2
$$

### Grundbruch

**Erweiterte Tragfähigkeitsformel** *(Kap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

> **Hinweis:** Allgemeines Abscheren. Unter Einzel- und Streifenfundamenten, schlaffen Platten und Bauwerken ohne genügende Steifigkeit rät das Buch, örtliches Abscheren anzunehmen oder mit einer Breite von etwa b/2 zu rechnen: der Boden kann dort auf beiden Seiten zugleich brechen (Kap. 9.2.7).

> **Annahme:** Steht die Last ausmittig, gilt im Tiefenfaktor und für den Gleitkörper weiter das ganze b: das Buch sagt nicht, welches. Mit b ist der Tiefenfaktor kleiner und der Gleitkörper grösser, so dass das Grundwasser eher in ihn reicht – beides auf der sicheren Seite (nach Vorgabe, nicht nachgeschlagen).

#### Tragfähigkeitsfaktoren

**Tragfähigkeitsfaktor der seitlichen Auflast** *(Kap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) = e^{\pi \tan 31.19{}^{\circ}} \cdot \tan^{2}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) = 21.1
$$

**Tragfähigkeitsfaktor der Kohäsion** *(Kap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}} = \frac{21.1 - 1}{\tan 31.19{}^{\circ}} = 33.19
$$

**Tragfähigkeitsfaktor des Gleitkörpergewichts** *(Kap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff} = 1.8 \cdot \left(21.1 - 1\right) \cdot \tan 31.19{}^{\circ} = 21.9
$$

#### Gleitkörper und Grundwasser

**Reichweite des Gleitkörpers** *(Kap. 9.2.10)*

$$
\begin{aligned}
  L_{Gl} &= b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \tan\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \cdot e^{\frac{\pi}{2} \tan 31.19{}^{\circ}} \\
  &= 9.19\,\mathrm{m}
\end{aligned}
$$

**Tiefe des Gleitkörpers** *(Kap. 9.2.10)*

$$
\begin{aligned}
  H_{Gl} &= b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}} \\
  &= 2\,\mathrm{m} \cdot \frac{\cos 31.19{}^{\circ}}{2 \cos\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{31.19{}^{\circ}}{2}\right) \tan 31.19{}^{\circ}} \\
  &= 3.31\,\mathrm{m}
\end{aligned}
$$

> **Annahme:** Der Boden ist bis H\_Gl unter der Sohle einheitlich, wie das Buch es voraussetzt (Kap. 9.2.10). Bei Schichten erlaubt SIA 267:2013, 8.4.4.1, vorsichtig gemittelte Werte über die Schichten, die der Bruch erfasst.

**Überlagerung auf Höhe der Sohle, Lage 2: Grundwasser auf Höhe der Sohle** *(Kap. 9.2.8)*

$$
\begin{aligned}
  \sigma_{v,0} &= \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed} \\
  &= 22\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1\,\mathrm{m} + 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot \left(1\,\mathrm{m} - 1\,\mathrm{m}\right) + 0\,\mathrm{kPa} \\
  &= 22\,\mathrm{kPa}
\end{aligned}
$$

**Raumlast im Gleitkörper, unter Wasser** *(Kap. 9.2.8)*

$$
\gamma_G = \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3}
$$

#### Form, Tiefe, Gelände und Sohle

Streifen: L geht gegen unendlich und b/L gegen null – die Formfaktoren sind 1.

**Formfaktor der Kohäsion** *(Kap. 9.2.12, Tabelle 9.2.13)*

$$
s_c = 1
$$

**Formfaktor der seitlichen Auflast** *(Kap. 9.2.12, Tabelle 9.2.13)*

$$
s_q = 1
$$

**Formfaktor des Gleitkörpergewichts** *(Kap. 9.2.12, Tabelle 9.2.13)*

$$
s_{\gamma} = 1
$$

**Winkel der Einbindetiefe, in Grad** *(Kap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b} = \arctan\frac{1\,\mathrm{m}}{2\,\mathrm{m}} = 26.6{}^{\circ}
$$

**Tiefenfaktor der Kohäsion** *(Kap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t = 1 + 0.007 \cdot 26.6 = 1.19 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Tiefenfaktor der seitlichen Auflast** *(Kap. 9.2.13)*

$$
\begin{aligned}
  d_q &= 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \\
  &= 1 + 0.035 \cdot \tan 31.19{}^{\circ} \cdot \left(1 - \sin 31.19{}^{\circ}\right)^{2} \cdot 26.6 \\
  &= 1.13 \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
\end{aligned}
$$

**Tiefenfaktor des Gleitkörpergewichts** *(Kap. 9.2.13)*

$$
d_{\gamma} = 1
$$

**Geländeneigungsfaktor der Kohäsion** *(Kap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Geländeneigungsfaktor der Auflast und des Gleitkörpers** *(Kap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5} = \left(1 - 0.5 \cdot \tan 0{}^{\circ}\right)^{5} = 1
$$

Für das Gleitkörpergewicht gilt derselbe Faktor: g\_γ = g\_q.

**Sohlneigungsfaktor der Kohäsion** *(Kap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ} = 1 - \frac{0{}^{\circ}}{147^\circ} = 1
$$

**Sohlneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.035 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Sohlneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} = e^{-0.047 \cdot 0 \cdot \tan 31.19{}^{\circ}} = 1 \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

> **Annahme:** b\_γ mit tan φ wie in Tabelle 9.2.18 – im Text des Kapitels steht tan α; die Tabelle und die Formel für b\_q rechnen mit tan φ.

#### Grundbruch – Gewicht ungünstig, γ\_G,sup

Die Last steht ausmittig: gerechnet wird auf der wirksamen Fläche, auf der sie mittig steht (SIA 267:2013, Figur 4; Kap. 9.2.11).

**Moment um die Längsachse, es schiebt die Last quer**

$$
M_b = 20.5\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{20.5\,\mathrm{kNm}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 0.135\,\mathrm{m}
$$

**Wirksame Breite** *(SIA 267:2013, Figur 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.135\,\mathrm{m}\right| = 1.73\,\mathrm{m}
$$

**Neigung der Last** *(Kap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 15.8{}^{\circ}
$$

**Lastneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.49
\end{aligned}
$$

**Lastneigungsfaktor der Kohäsion** *(Kap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.49 - \frac{1 - 0.49}{21.1 - 1} = 0.46
$$

**Lastneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m} + 1.73\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.36
\end{aligned}
$$

**Bruchspannung in der Sohle** *(Kap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.46 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.49 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.73\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.36 \cdot 1 \cdot 1 \\
  &= 405.1\,\mathrm{kPa}
\end{aligned}
$$

**Grundbruchwiderstand** *(Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 405.1\,\mathrm{kPa}\right] \cdot 1.73\,\mathrm{m}}{1.2} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
N_{Ed} = 151\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 583.8\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{N_{Rd}}{N_{Ed}} = \frac{583.8\,\mathrm{kN}/\mathrm{m}}{151\,\mathrm{kN}/\mathrm{m}} = 3.87 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Grundbruch – Gewicht günstig, γ\_G,inf

Die Last steht ausmittig: gerechnet wird auf der wirksamen Fläche, auf der sie mittig steht (SIA 267:2013, Figur 4; Kap. 9.2.11).

**Moment um die Längsachse, es schiebt die Last quer**

$$
M_b = 23.7\,\mathrm{kNm}/\mathrm{m}
$$

**Ausmitte**

$$
e_b = \frac{M_b}{N_{Ed}} = \frac{23.7\,\mathrm{kNm}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 0.2\,\mathrm{m}
$$

**Wirksame Breite** *(SIA 267:2013, Figur 4)*

$$
b' = b - 2 \cdot \left|e_b\right| = 2\,\mathrm{m} - 2 \cdot \left|0.2\,\mathrm{m}\right| = 1.6\,\mathrm{m}
$$

**Neigung der Last** *(Kap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}} = \arctan\frac{42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 19.9{}^{\circ}
$$

**Lastneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_q &= \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{0.5 \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.4
\end{aligned}
$$

**Lastneigungsfaktor der Kohäsion** *(Kap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1} = 0.4 - \frac{1 - 0.4}{21.1 - 1} = 0.37
$$

**Lastneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.14)*

$$
\begin{aligned}
  i_{\gamma} &= \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5} \\
  &= \left[1 - \frac{\left(0.7 - \frac{0{}^{\circ}}{450^\circ}\right) \cdot 42.8\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m} + 1.6\,\mathrm{m} \cdot 3.3\,\mathrm{kPa} \cdot \cot 31.19{}^{\circ}}\right]^{5} \\
  &= 0.26
\end{aligned}
$$

**Bruchspannung in der Sohle** *(Kap. 9.2.10)*

$$
\begin{aligned}
  \sigma_f &= c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b' \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma} \\
  &= 3.3\,\mathrm{kPa} \cdot 33.19 \cdot 1 \cdot 1.19 \cdot 0.37 \cdot 1 \cdot 1 + 22\,\mathrm{kPa} \cdot 21.1 \cdot 1 \cdot 1.13 \cdot 0.4 \cdot 1 \cdot 1 + \tfrac{1}{2} \cdot 13\,\mathrm{kN}/\mathrm{m}^{3} \cdot 1.6\,\mathrm{m} \cdot 21.9 \cdot 1 \cdot 1 \cdot 0.26 \cdot 1 \cdot 1 \\
  &= 316\,\mathrm{kPa}
\end{aligned}
$$

**Grundbruchwiderstand** *(Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R} = \frac{\max\left[0;\ 316\,\mathrm{kPa}\right] \cdot 1.6\,\mathrm{m}}{1.2} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m} \quad \le \quad N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}} = \frac{N_{Rd}}{N_{Ed}} = \frac{421.2\,\mathrm{kN}/\mathrm{m}}{118.2\,\mathrm{kN}/\mathrm{m}} = 3.56 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Gewicht günstig, γ\_G,inf (kleinster Erfüllungsgrad).

**Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ\_k/φ'\_k** *(SIA 267:2013, 8.4.1.1)*

$$
k_{\delta} = 1
$$

### Gleiten

**Sohlreibungswinkel, charakteristisch** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right] = \min\left[1 \cdot 36{}^{\circ};\ 35^\circ\right] = 35{}^{\circ}
$$

**Sohlreibungswinkel, Bemessungswert** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right) = \arctan\left(\frac{\tan 35{}^{\circ}}{1.2}\right) = 30.26{}^{\circ}
$$

Die Kohäsion zählt in der Sohlfuge nicht: SIA 267:2013, 8.4.1.2, lässt sie nur zu, wo sicher ist, dass sie dauerhaft bleibt.

#### Gleiten – Gewicht ungünstig, γ\_G,sup

**Gleitwiderstand** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{151\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 73.4\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \frac{73.4\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.72 \quad \Rightarrow \quad \text{erfüllt}
$$

#### Gleiten – Gewicht günstig, γ\_G,inf

**Gleitwiderstand** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R} = \frac{118.2\,\mathrm{kN}/\mathrm{m} \cdot \tan 30.26{}^{\circ}}{1.2} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Einwirkung gegen Widerstand**

$$
T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m} \quad \le \quad T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}} = \frac{T_{Rd}}{T_{Ed}} = \frac{57.5\,\mathrm{kN}/\mathrm{m}}{42.8\,\mathrm{kN}/\mathrm{m}} = 1.34 \quad \Rightarrow \quad \text{erfüllt}
$$

Massgebend: Gewicht günstig, γ\_G,inf (kleinster Erfüllungsgrad).

### Setzung: Schwergewichtsmauer

### Aus der Stützmauer «Schwergewichtsmauer»

Gehört zur Stützmauer «Schwergewichtsmauer»: entsteht bei jeder Rechnung neu aus ihr und lässt sich nur dort ändern. Aus der Mauer im Gebrauch: die mittlere Pressung in der Sohle, σ = 53.3 kN/m². Bis zur wirksamen Spannung, die der Boden dort vor dem Aushub trug, gerechnet ab dem Gelände vorn, σ'\_v = 21.6 kN/m², belastet sie ihn wieder, q\_W = 21.6 kN/m²; der Rest zum ersten Mal, q\_E = 31.7 kN/m². Die Hinterfüllung belastet den Baugrund auch; ihre Setzung rechnet die App nicht.

> **Annahme:** Die Ausmitte der Last verkantet das Fundament; die Setzung rechnet mit der mittleren Pressung (nach Vorgabe, nicht nachgeschlagen).

**Breite des Fundaments**

$$
B = 2\,\mathrm{m}
$$

**Pressung aus Wiederbelastung** *(Kap. 8.5)*

$$
q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Pressung aus Erstbelastung** *(Kap. 8.5)*

$$
q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2}
$$

**Zulässige Setzung, je Bauwerk festzulegen** *(SIA 267:2013, 8.5.4.1; Kap. 8.12)*

$$
s_{zul} = 20\,\mathrm{mm}
$$

**Grösste Dicke einer Teilschicht** *(Kap. 8.3)*

$$
\Delta z_{max} = 0.5\,\mathrm{m}
$$

**Dicke der Schicht 1**

$$
d_{1} = 5.4\,\mathrm{m}
$$

**M\_E-Wert der Schicht 1, Erstbelastung, «Moräne»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M_{E,1} = 100\,\mathrm{MN}/\mathrm{m}^{2}
$$

**M\_E-Wert der Schicht 1, Wiederbelastung, «Moräne»** *(Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8)*

$$
M'_{E,1} = 250\,\mathrm{MN}/\mathrm{m}^{2}
$$

### Setzung

**Setzung einer Teilschicht** *(Kap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

#### Einflussfaktor unter dem Punkt K

Starrer Streifen: gerechnet wird im kennzeichnenden Punkt K, 0.13 B vom Rand, wie am Rechteck, dessen Länge gegen unendlich geht.

**Abstand des Punktes K vom Rand** *(Kap. 8.10, Bild 8.15)*

$$
y_K = 0.13 \cdot B = 0.13 \cdot 2\,\mathrm{m} = 0.26\,\mathrm{m}
$$

**Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich geht – je Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs** *(Kap. 3.5; Anhang, Tabelle A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

#### Teilschichten

Jede Schicht in gleich dicke Teilschichten von höchstens Δz\_max = 0.5 m; J an Ober- und Unterkante, gemittelt (Kap. 8.3, Tabelle 8.4). z ab der Sohle.

**Setzung je Teilschicht**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $J_o$ | $J_u$ | $\bar{J}$ | $\Delta s_W\ [\mathrm{mm}]$ | $\Delta s_E\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | $0.00$ | $0.49$ | $1.000$ | $0.782$ | $0.891$ | $0.04$ | $0.14$ |
| Moräne | $0.49$ | $0.98$ | $0.782$ | $0.634$ | $0.708$ | $0.03$ | $0.11$ |
| Moräne | $0.98$ | $1.47$ | $0.634$ | $0.544$ | $0.589$ | $0.02$ | $0.09$ |
| Moräne | $1.47$ | $1.96$ | $0.544$ | $0.472$ | $0.508$ | $0.02$ | $0.08$ |
| Moräne | $1.96$ | $2.45$ | $0.472$ | $0.413$ | $0.443$ | $0.02$ | $0.07$ |
| Moräne | $2.45$ | $2.95$ | $0.413$ | $0.365$ | $0.389$ | $0.02$ | $0.06$ |
| Moräne | $2.95$ | $3.44$ | $0.365$ | $0.325$ | $0.345$ | $0.01$ | $0.05$ |
| Moräne | $3.44$ | $3.93$ | $0.325$ | $0.293$ | $0.309$ | $0.01$ | $0.05$ |
| Moräne | $3.93$ | $4.42$ | $0.293$ | $0.265$ | $0.279$ | $0.01$ | $0.04$ |
| Moräne | $4.42$ | $4.91$ | $0.265$ | $0.242$ | $0.254$ | $0.01$ | $0.04$ |
| Moräne | $4.91$ | $5.40$ | $0.242$ | $0.223$ | $0.233$ | $0.01$ | $0.04$ |

**Setzung je Schicht**

| Schicht | $z_o\ [\mathrm{m}]$ | $z_u\ [\mathrm{m}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | $0.00$ | $5.40$ | $250.0$ | $100.0$ | $0.21$ | $0.77$ | $0.98$ |

Am Fuss der untersten Schicht, z = 5.40 m unter der Sohle, kommt noch J = 0.223 der Pressung an; darunter gilt der Baugrund als unzusammendrückbar (Kap. 8.4).

#### Setzung gegen zulässige Setzung

**Setzung aus Wiederbelastung** *(Kap. 8.5)*

$$
s_W = \sum \Delta s_W = 0.2\,\mathrm{mm}
$$

**Setzung aus Erstbelastung** *(Kap. 8.5)*

$$
s_E = \sum \Delta s_E = 0.8\,\mathrm{mm}
$$

**Setzung** *(Kap. 8.2, 8.5)*

$$
s = s_W + s_E = 0.2\,\mathrm{mm} + 0.8\,\mathrm{mm} = 1\,\mathrm{mm}
$$

**Setzung gegen zulässige Setzung**

$$
s = 1\,\mathrm{mm} \quad \le \quad s_{zul} = 20\,\mathrm{mm}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,s} = \frac{s_{zul}}{s} = \frac{20\,\mathrm{mm}}{1\,\mathrm{mm}} = 20.41 \quad \Rightarrow \quad \text{erfüllt}
$$

### Erdbeben: Wohnhaus

**Verhaltensbeiwert in x** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_x = 1.5
$$

**Verhaltensbeiwert in y** *(SIA 262:2025, 4.3.9; SIA 263:2013, 4.9.1)*

$$
q_y = 1.5
$$

**Höhe des Geschosses**

$$
h_{1} = 3\,\mathrm{m}
$$

**Ständige Last des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,1} = 2500\,\mathrm{kN}
$$

**Nutzlast des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,1} = 800\,\mathrm{kN}
$$

**Beiwert der Nutzlast, quasi-ständig** *(SIA 260:2013, Anhang A, Tabelle 2)*

$$
\psi_{2,1} = 0.3
$$

**Anteil der ungerissenen Biegesteifigkeit** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,1} = 0.5
$$

**Höhe des Geschosses**

$$
h_{2} = 3\,\mathrm{m}
$$

**Ständige Last des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,2} = 2500\,\mathrm{kN}
$$

**Nutzlast des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,2} = 800\,\mathrm{kN}
$$

**Beiwert der Nutzlast, quasi-ständig** *(SIA 260:2013, Anhang A, Tabelle 2)*

$$
\psi_{2,2} = 0.3
$$

**Anteil der ungerissenen Biegesteifigkeit** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,2} = 0.5
$$

**Höhe des Geschosses**

$$
h_{3} = 3\,\mathrm{m}
$$

**Ständige Last des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,3} = 2500\,\mathrm{kN}
$$

**Nutzlast des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,3} = 800\,\mathrm{kN}
$$

**Beiwert der Nutzlast, quasi-ständig** *(SIA 260:2013, Anhang A, Tabelle 2)*

$$
\psi_{2,3} = 0.3
$$

**Anteil der ungerissenen Biegesteifigkeit** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,3} = 0.5
$$

**Höhe des Geschosses**

$$
h_{4} = 3\,\mathrm{m}
$$

**Ständige Last des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
G_{k,4} = 2000\,\mathrm{kN}
$$

**Nutzlast des Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
Q_{k,4} = 0\,\mathrm{kN}
$$

**Beiwert der Nutzlast, quasi-ständig** *(SIA 260:2013, Anhang A, Tabelle 2)*

$$
\psi_{2,4} = 0.3
$$

**Anteil der ungerissenen Biegesteifigkeit** *(SIA 261:2020, 16.5.5.2)*

$$
\eta_{EI,4} = 0.5
$$

#### Kern «Kern aus vier Wänden»

4 getrennte Teile – Polygone, die keine Kante teilen: jeder zählt um seinen eigenen Schwerpunkt.

**Trägheitsmomente des Kerns, je Teil um seinen Schwerpunkt** *(nach Vorgabe, nicht nachgeschlagen)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Teile des Kerns – Fläche und Schwerpunkt in der Zeichnung, die Trägheitsmomente um den eigenen Schwerpunkt**

| Teil | Polygone | $A\ [\mathrm{m}^2]$ | $y_S\ [\mathrm{m}]$ | $z_S\ [\mathrm{m}]$ | $I_y\ [\mathrm{m}^4]$ | $I_z\ [\mathrm{m}^4]$ | $I_{yz}\ [\mathrm{m}^4]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Polygon 1 | $1.250$ | $6.000$ | $0.125$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 2 | Polygon 2 | $1.250$ | $6.000$ | $9.875$ | $0.0065$ | $2.6042$ | $0.0000$ |
| 3 | Polygon 3 | $1.250$ | $0.125$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |
| 4 | Polygon 4 | $1.250$ | $11.875$ | $5.000$ | $2.6042$ | $0.0065$ | $0.0000$ |

**Trägheitsmoment um y des Kerns «Kern aus vier Wänden»**

$$
I_y = 5.2214\,\mathrm{m}^{4}
$$

**Trägheitsmoment um z des Kerns «Kern aus vier Wänden»**

$$
I_z = 5.2214\,\mathrm{m}^{4}
$$

**Deviationsmoment des Kerns «Kern aus vier Wänden»**

$$
I_{yz} = 0\,\mathrm{m}^{4}
$$

### Ersatzkraftverfahren

#### Standort und Bauwerk

**Erdbebenzone Z1b** *(SIA 261:2020, 16.2.1.2)*

$$
a_{gd} = 0.8\,\mathrm{m}/\mathrm{s}^{2}
$$

**Baugrundklasse C** *(SIA 261:2020, 16.2.2, Tabelle 24)*

$$
S = 1.45
$$

**Bauwerksklasse I** *(SIA 261:2020, 16.3, Tabelle 25)*

$$
\gamma_f = 1
$$

**Baugrundklasse C** *(SIA 261:2020, 16.2.2, Tabelle 24)*

$$
T_B = 0.1\,\mathrm{s}
$$

**Baugrundklasse C** *(SIA 261:2020, 16.2.2, Tabelle 24)*

$$
T_C = 0.4\,\mathrm{s}
$$

**Baugrundklasse C** *(SIA 261:2020, 16.2.2, Tabelle 24)*

$$
T_D = 2\,\mathrm{s}
$$

**Erdbeschleunigung, wie beim Eigengewicht** *(nach Vorgabe, nicht nachgeschlagen)*

$$
g = 10\,\mathrm{m}/\mathrm{s}^{2}
$$

#### Gewichte der Geschosse

**Gewicht und Höhe eines Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Geschosse, von unten**

| Geschoss | $h\ [\mathrm{m}]$ | $z\ [\mathrm{m}]$ | $G_k\ [\mathrm{kN}]$ | $Q_k\ [\mathrm{kN}]$ | $\psi_2$ | $W\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $3.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 2: 1. OG | $3.00$ | $6.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 3: 2. OG | $3.00$ | $9.00$ | $2500$ | $800$ | $0.3$ | $2740$ |
| 4: Dach | $3.00$ | $12.00$ | $2000$ | $0$ | $0.3$ | $2000$ |

**Gewicht des Gebäudes** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i = 10220\,\mathrm{kN}
$$

> **Hinweis:** Nicht gerechnet: die Torsion (16.5.2.7), die vertikale Komponente (16.5.4) und sekundäre Bauteile (16.7).

#### Richtung x

**Biegesteifigkeit des Kerns in einem Geschoss** *(SIA 261:2020, 16.5.5.2; nach Vorgabe, nicht nachgeschlagen)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Biegesteifigkeit des Kerns in x, von unten – eine Kraft in x biegt ihn um z, mit I\_z**

| Geschoss | Kern | $I_z\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Auslenkung des Dachs aus einem Geschoss – nach dem Arbeitssatz, M aus den Gewichten, a aus einer Kraft 1 am Dach** *(SIA 261:2020, 16.5.2.3, (40); nach Vorgabe, nicht nachgeschlagen)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Auslenkung je Geschoss in x, von unten – u: an der Decke darunter, o: an seiner**

| Geschoss | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Auslenkung des Dachs, die Gewichte waagrecht in x auf den Kern** *(SIA 261:2020, 16.5.2.3, (40); nach Vorgabe, nicht nachgeschlagen)*

$$
u_x = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Grundschwingzeit in x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_x\ \text{in}\ \mathrm{m}\right)
$$

**Bemessungsspektrum bei T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Ersatzkraft in x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Verteilung auf die Geschosse** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Kräfte je Geschoss in x – V und M: Querkraft und Moment unter dem Geschoss, auf der Höhe der Decke darunter**

| Geschoss | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Kippmoment am Fuss in x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Je Teil des Kerns am Fuss in x – nach seinem Anteil an der Biegesteifigkeit; E\_cm und η\_EI gelten für alle gleich (nach Vorgabe, nicht nachgeschlagen)**

| Teil | $I_z\ [\mathrm{m}^4]$ | $I_z / \sum I_z$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 2 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 3 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 4 | $0.0065$ | $0.001$ | $2.5$ | $21$ |

##### Abheben und Kippen in x, mit q = 1.0

**Bemessungsspektrum bei T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Ersatzkraft für Abheben und Kippen** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,x}(q = 1) = S_{d,x}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Kippmoment für Abheben und Kippen** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,x}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### Richtung y

**Biegesteifigkeit des Kerns in einem Geschoss** *(SIA 261:2020, 16.5.5.2; nach Vorgabe, nicht nachgeschlagen)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Biegesteifigkeit des Kerns in y, von unten – eine Kraft in y biegt ihn um y, mit I\_y**

| Geschoss | Kern | $I_y\ [\mathrm{m}^4]$ | $E_{cm}\ [\mathrm{N/mm^2}]$ | $\eta_{EI}$ | $EI\ [\mathrm{MNm^2}]$ |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 1: EG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 2: 1. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 3: 2. OG | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |
| 4: Dach | Kern aus vier Wänden | $5.2214$ | $33620$ | $0.50$ | $87770$ |

**Auslenkung des Dachs aus einem Geschoss – nach dem Arbeitssatz, M aus den Gewichten, a aus einer Kraft 1 am Dach** *(SIA 261:2020, 16.5.2.3, (40); nach Vorgabe, nicht nachgeschlagen)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Auslenkung je Geschoss in y, von unten – u: an der Decke darunter, o: an seiner**

| Geschoss | $h\ [\mathrm{m}]$ | $EI\ [\mathrm{MNm^2}]$ | $M_u\ [\mathrm{kNm}]$ | $M_o\ [\mathrm{kNm}]$ | $a_u\ [\mathrm{m}]$ | $a_o\ [\mathrm{m}]$ | $\Delta u\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $87770$ | $73320$ | $42660$ | $12.00$ | $9.00$ | $21.07$ |
| 2: 1. OG | $3.00$ | $87770$ | $42660$ | $20220$ | $9.00$ | $6.00$ | $8.25$ |
| 3: 2. OG | $3.00$ | $87770$ | $20220$ | $6000$ | $6.00$ | $3.00$ | $2.14$ |
| 4: Dach | $3.00$ | $87770$ | $6000$ | $0$ | $3.00$ | $0.00$ | $0.21$ |

**Auslenkung des Dachs, die Gewichte waagrecht in y auf den Kern** *(SIA 261:2020, 16.5.2.3, (40); nach Vorgabe, nicht nachgeschlagen)*

$$
u_y = \sum_i \Delta u_i = 31.7\,\mathrm{mm}
$$

**Grundschwingzeit in y** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,y} = 2 \cdot \sqrt{u_y} = 2 \cdot \sqrt{0.0317} = 0.356\,\mathrm{s} \quad \left(u_y\ \text{in}\ \mathrm{m}\right)
$$

**Bemessungsspektrum bei T₁ in y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_y} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1.5} = 0.193
$$

**Ersatzkraft in y** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,y} = S_{d,y} \cdot \sum W = 0.193 \cdot 10220\,\mathrm{kN} = 1976\,\mathrm{kN}
$$

**Verteilung auf die Geschosse** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Kräfte je Geschoss in y – V und M: Querkraft und Moment unter dem Geschoss, auf der Höhe der Decke darunter**

| Geschoss | $z\ [\mathrm{m}]$ | $W\ [\mathrm{kN}]$ | $z \cdot W\ [\mathrm{kNm}]$ | $F_{d,i}\ [\mathrm{kN}]$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1: EG | $3.00$ | $2740$ | $8220$ | $221.5$ | $1975.9$ | $17065$ |
| 2: 1. OG | $6.00$ | $2740$ | $16440$ | $443.0$ | $1754.3$ | $11137$ |
| 3: 2. OG | $9.00$ | $2740$ | $24660$ | $664.6$ | $1311.3$ | $5874$ |
| 4: Dach | $12.00$ | $2000$ | $24000$ | $646.8$ | $646.8$ | $1940$ |

**Kippmoment am Fuss in y**

$$
M_{0,y} = \sum_i F_{d,i} \cdot z_i = 17065\,\mathrm{kNm}
$$

**Je Teil des Kerns am Fuss in y – nach seinem Anteil an der Biegesteifigkeit; E\_cm und η\_EI gelten für alle gleich (nach Vorgabe, nicht nachgeschlagen)**

| Teil | $I_y\ [\mathrm{m}^4]$ | $I_y / \sum I_y$ | $V\ [\mathrm{kN}]$ | $M\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: |
| 1 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 2 | $0.0065$ | $0.001$ | $2.5$ | $21$ |
| 3 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |
| 4 | $2.6042$ | $0.499$ | $985.5$ | $8511$ |

##### Abheben und Kippen in y, mit q = 1.0

**Bemessungsspektrum bei T₁ in y** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,y}(q = 1) = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q} = 2.5 \cdot 1 \cdot \frac{0.8\,\mathrm{m}/\mathrm{s}^{2}}{10\,\mathrm{m}/\mathrm{s}^{2}} \cdot \frac{1.45}{1} = 0.29
$$

**Ersatzkraft für Abheben und Kippen** *(SIA 261:2020, 16.5.1.9)*

$$
F_{d,y}(q = 1) = S_{d,y}(q = 1) \cdot \sum W = 0.29 \cdot 10220\,\mathrm{kN} = 2964\,\mathrm{kN}
$$

**Kippmoment für Abheben und Kippen** *(SIA 261:2020, 16.5.1.9)*

$$
M_{0,y}(q = 1) = \sum_i F_{d,i} \cdot z_i = 25597\,\mathrm{kNm}
$$

#### Gilt das Verfahren?

**Grenze der Grundschwingzeit** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C = 4 \cdot 0.4\,\mathrm{s} = 1.6\,\mathrm{s}
$$

**Grundschwingzeit in x**

$$
T_{1,x} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,x} = \frac{T_{1,max}}{T_{1,x}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{erfüllt}
$$

**Grundschwingzeit in y**

$$
T_{1,y} = 0.356\,\mathrm{s} \quad \le \quad T_{1,max} = 1.6\,\mathrm{s}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,y} = \frac{T_{1,max}}{T_{1,y}} = \frac{1.6\,\mathrm{s}}{0.356\,\mathrm{s}} = 4.50 \quad \Rightarrow \quad \text{erfüllt}
$$

Grund- und Aufriss sind regelmässig, wie angegeben, und das Gewicht nimmt nach oben nicht zu (16.5.1.3, 16.5.1.4).

## Verwendete Formeln

### Querschnitt

**Bewehrungsquerschnitt über die Breite b** *(SIA 262:2025, 4.2.2.4)*

$$
A_s = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Bewehrungsmass je Kubikmeter Beton**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{b \cdot h}
$$

**Höhe der Distanzhalter**

$$
h_{Dist} = \text{OK innere untere Lage} - \text{UK innere obere Lage}
$$

### Beton

**Beiwert zur Berücksichtigung der Festigkeitsminderung** *(SIA 262:2025, 4.2.1.2, (26))*

$$
\eta_{fc} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck}}\right)^{1/3};\ 1.0\right]
$$

**Bemessungswert der Betondruckfestigkeit** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd} = \frac{\eta_{fc} \cdot \eta_t \cdot f_{ck}}{\gamma_c}
$$

**Mittelwert der Zylinderdruckfestigkeit** *(SIA 262:2025, 3.1.2.2.2, (6))*

$$
f_{cm} = f_{ck} + 8\,\mathrm{N}/\mathrm{mm}^{2}
$$

**Mittelwert des Elastizitätsmoduls** *(SIA 262:2025, 3.1.2.3.3, (10))*

$$
E_{cm} = k_E \cdot \sqrt[3]{f_{cm}} \quad \left(f_{cm}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Bemessungswert der Schubspannungsgrenze** *(SIA 262:2025, 2.4.2.4, (3))*

$$
\tau_{cd} = \frac{0.3 \cdot \sqrt{f_{ck}}}{\gamma_c} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Bemessungswert des Elastizitätsmoduls** *(SIA 262:2025, 4.2.1.15, (33))*

$$
E_{cd} = \frac{E_{cm}}{\gamma_{cE}}
$$

### Betonstahl

**Bemessungswert der Fliessgrenze** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd} = \frac{f_{yk}}{\gamma_s}
$$

**Bemessungswert der Fliessgrenze auf Druck** *(SIA 262:2025, 2.4.2.5, (4))*

$$
f_{yd}^{-} = \frac{f_{yk}^{-}}{\gamma_s}
$$

### Biegung und Normalkraft

Druckzone als Spannungsblock der Höhe 0.85·x mit durchgehend f\_cd; gedrückter Stahl bleibt unberücksichtigt. Die Bewehrung ist je Seite zu einer Lage zusammengefasst, das Moment bezieht sich auf die halbe Querschnittshöhe.

**Schwerpunkt der zusammengefassten Lage – 2. Lage Grundbewehrung + 2. Lage Zulage**

$$
z_{2,x} = \frac{A_{s,2,x,g} \cdot z_{2,x,g} + A_{s,2,x,z} \cdot z_{2,x,z}}{A_{s,2,x,g} + A_{s,2,x,z}}
$$

**Bewehrungsquerschnitt der zusammengefassten Lage**

$$
A_{s,2,x} = A_{s,2,x,g} + A_{s,2,x,z}
$$

**Gleichmässiger Druck, ohne Bewehrung** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
N_{Rd}^{-} = -b \cdot h \cdot f_{cd}
$$

**Beide Lagen fliessen auf Zug** *(SIA 262:2025, 4.2.2.2, Figur 16)*

$$
N_{Rd}^{+} = A_{s,2,x} \cdot f_{yd} + A_{s,3,x} \cdot f_{yd}
$$

**Kräfte mal Hebelarm um die halbe Höhe**

$$
M_{Rd}(N_{Rd}^{+}) = A_{s,2,x} \cdot f_{yd} \cdot \left(z_{2,x} - \tfrac{h}{2}\right) + A_{s,3,x} \cdot f_{yd} \cdot \left(z_{3,x} - \tfrac{h}{2}\right)
$$

**Statische Höhe der Lage unten, ab dem gedrückten Rand oben**

$$
d_{2,x} = z_{2,x}
$$

**Druckzonenhöhe aus dem Kräftegleichgewicht** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x^{+} = \frac{A_{s,2,x} \cdot f_{yd}}{0.85 \cdot b \cdot f_{cd}}
$$

**Momentenwiderstand bei reiner Biegung**

$$
M_{Rd}(N_{Ed}=0)^{+} = A_{s,2,x} \cdot f_{yd} \cdot \left(d_{2,x} - \frac{0.85 \cdot x^{+}}{2}\right)
$$

**Nulllinie auf halber Höhe**

$$
x^{+} = \frac{h}{2}
$$

**Dehnung der Zugbewehrung** *(SIA 262:2025, 4.3.2.3; 4.2.1.4, Tabelle 8)*

$$
\varepsilon_s^{+} = \left(d_{2,x} - x^{+}\right) \cdot \frac{\varepsilon_{c2d}}{x^{+}}
$$

**Stahlspannung, höchstens die Fliessgrenze** *(SIA 262:2025, 4.2.2.2, Figur 16)*

$$
\sigma_{sd} = \min\left[E_s \cdot \varepsilon_s^{+};\ f_{yd}\right]
$$

**Kräftegleichgewicht**

$$
N_{Rd}^{+} = -f_{cd} \cdot b \cdot 0.85 \cdot x^{+} + A_{s,2,x} \cdot \sigma_{sd}
$$

**Momentengleichgewicht um die halbe Höhe**

$$
M_{Rd}^{+} = \left[f_{cd} \cdot b \cdot 0.85 \cdot x^{+} \cdot \left(\tfrac{h}{2} - \tfrac{0.85 \cdot x^{+}}{2}\right) + A_{s,2,x} \cdot \sigma_{sd} \cdot \left(d_{2,x} - \tfrac{h}{2}\right)\right]
$$

**Statische Höhe der Lage oben, ab dem gedrückten Rand unten**

$$
d_{3,x} = h - z_{3,x}
$$

**Widerstand bei N\_Ed – ein Eckpunkt liegt genau dort**

$$
M_{Rd} = M_{Rd}(N_{Ed}=0)^{+}
$$

**Erfüllungsgrad**

$$
\alpha_{eff,x} = \frac{M_{Rd}}{M_{Ed}}
$$

**Widerstand bei festgehaltenem N\_Ed**

$$
M_{Rd} = M_1 + \frac{N_{Ed} - N_1}{N_2 - N_1} \cdot \left(M_2 - M_1\right)
$$

### Verformung

Eine Durchbiegung, mit der Steifigkeit E\_cm ermittelt, gilt für die ungerissene Platte. Die gerissene ist weicher, und unter Dauerlast kriecht der Beton; um wie viel beides die Durchbiegung vergrössert, schätzt der Faktor ω\_w. Er hängt nur an der Platte und an der Seite, die gezogen wird: ω\_w für Zug unten, ω\_w′ für Zug oben.

Ungerissen vergrössert nur das Kriechen die Durchbiegung: ω\_I = 1 + φ. Für die weitgehend gerissene Platte gilt ω\_II. Wie stark sie reisst, weiss man nicht genau; die wahre Durchbiegung liegt zwischen beiden, und gerechnet wird mit dem grösseren Faktor.

Gerechnet in x, je Seite mit x-Bewehrung – einmal je Platte, nicht je Fall. ρ ist der Gehalt der gezogenen Seite, ρ′ der der Gegenseite; beide beziehen sich auf die statische Höhe d der gezogenen Seite. Die x-Bewehrung einer Seite zählt zusammen, in ihrem Schwerpunkt. Die Kriechzahl ist nach 3.1.2.6 zu wählen; die Vorgabe ist 2.

Die Durchbiegung w ist mit der Steifigkeit E\_cm ermittelt: elastisch, am ungerissenen Querschnitt. Der Faktor ω\_w der gezogenen Seite rechnet Risse und Kriechen unter Dauerlast dazu; die so vergrösserte Durchbiegung hält der Nachweis gegen L/350.

**Vergrösserungsfaktor, gerissen – allgemein** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3} \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}
$$

**Vergrösserungsfaktor, ungerissen** *(SIA 262:2025, 4.4.3.2.4, (103))*

$$
\omega_{I} = 1 + \varphi
$$

**Bewehrungsgehalt unten** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho_{u} = \frac{A_{s,2,x}}{b \cdot d_{2,x}}
$$

**Bewehrungsgehalt der Gegenseite, Zug unten** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\rho'_{u} = \frac{A_{s,3,x,g}}{b \cdot d_{2,x}}
$$

**Vergrösserungsfaktor, gerissen, Zug unten** *(SIA 262:2025, 4.4.3.2.5, (104))*

$$
\omega_{II} = \frac{1 - 20 \cdot \rho'_{u}}{10 \cdot \rho_{u}^{0.7}} \cdot \left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d_{2,x}}\right)^{3}
$$

**Vergrösserungsfaktor, Zug unten** *(SIA 262:2025, 4.4.3.2.6)*

$$
\omega_w = \max\left(\omega_{I};\ \omega_{II}\right)
$$

**Wirksame Durchbiegung, Zug unten** *(SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104))*

$$
w_{eff} = \omega_w \cdot w
$$

**Grenzwert der Durchbiegung** *(SIA 260:2013, Anhang A, Tabelle 3)*

$$
w_{max} = \frac{L}{350}
$$

### Konstruktive Regeln

Drei Regeln der Norm hält die Bewehrung einer Platte ein, gleich wie sie belastet ist: die Stäbe der Hauptbewehrung liegen nicht zu weit auseinander, keine zwei Stäbe einer Lage liegen zu nah beieinander, und wo Bügel liegen, sind es nicht zu wenige. Die Teilung gilt im Bereich der grössten Beanspruchung; als dieser Bereich gilt der Querschnitt der Platte – wo er es nicht ist, schaltet man die Regeln aus.

**Grösste Teilung der Hauptbewehrung** *(SIA 262:2025, 5.5.3.1)*

$$
s_{max} = \min\left(1.2 \cdot h;\ 300\ \mathrm{mm}\right)
$$

**Grösster Achsabstand – 2. Lage**

$$
s_{2,x} = \frac{s_{2,x,g}}{2}
$$

**Lichter Abstand – 1. Lage**

$$
a_{1,y} = s_{1,y,g} - \varnothing_{1,y,g}
$$

**Kleinster lichter Abstand – 1. Lage** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,1,y} = \max\left(D_{max};\ \varnothing_{1,y,g};\ 20\ \mathrm{mm}\right)
$$

**Lichter Abstand – 2. Lage**

$$
a_{2,x} = \frac{s_{2,x,g}}{2} - \frac{\varnothing_{2,x,g} + \varnothing_{2,x,z}}{2}
$$

**Kleinster lichter Abstand – 2. Lage** *(SIA 262:2025, 5.2.3.2)*

$$
a_{min,2,x} = \max\left(D_{max};\ \varnothing_{2,x,g};\ \varnothing_{2,x,z};\ 20\ \mathrm{mm}\right)
$$

### Kennzahlen

Was die Platte in x aufnimmt, ohne Bezug auf eine Einwirkung: die Eckwerte der Handrechnung mit Bemessungswerten und der Querkraftwiderstand ohne Normalkraft. Wo eine Seite massgebend ist, gilt das Kleinere beider Seiten.

Ohne Bügel hängt der Widerstand am Moment: am grössten bei M\_Ed = 0, wo die Dehnung null ist. Solange die Bewehrung elastisch bleibt, ist er am kleinsten bei M\_Ed = M\_Rd, wo sie zu fliessen beginnt und die Dehnung f\_yd/E\_s erreicht; darf sie plastisch werden, gilt 1.5·f\_yd/E\_s, und er liegt tiefer. Je Seite gilt ihre statische Höhe.

Was der Querschnitt aufnimmt, ohne Bezug auf einen Lastfall: das Bewehrungsmass, die Widerstände bei N = 0 und bei reiner Normalkraft, die bezogene Druckzonenhöhe und, mit Schubwänden, der Widerstand gegen Querkraft und Torsion je allein. Gerechnet wird mit der Rechenart der Tragsicherheit und mit Bemessungswerten.

Jede Last allein, ohne Normalkraft, auf die Schubwände verteilt wie im Nachweis. Die Verteilung ist linear: eine Wand mit dem Widerstand V\_Rd, auf die je Einheitslast die Kraft V₁ fällt, trägt V\_Rd/V₁. Massgebend ist die Wand, die zuerst ihren Widerstand erreicht.

**Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten**

$$
\left(x/d\right)^{+} = \frac{x^{+}}{d_{2,x}}
$$

**Zugwiderstand bei M\_Ed = 0**

$$
N_{Rd}^{+}(M_{Ed} = 0) = N_1 + \frac{M_{Ed} - M_1}{M_2 - M_1} \cdot \left(N_2 - N_1\right)
$$

**Druckwiderstand bei M\_Ed = 0**

$$
N_{Rd}^{-}(M_{Ed} = 0) = N_{Rd}^{-}
$$

**Beiwert der Gesteinskörnung** *(SIA 262:2025, 4.3.3.2.1, (37))*

$$
k_g = \max\left[1.20;\ \frac{48}{16 + D_{max} \cdot \min\left[1.0;\ \left(\frac{60}{f_{ck}}\right)^{2}\right]}\right] \quad \left(D_{max}\ \text{in}\ \mathrm{mm},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2}\right)
$$

**Wirksame Höhe (Einlage nicht massgebend)** *(SIA 262:2025, 4.3.3.2.9)*

$$
d_v^{+} = d^{+}
$$

**Zug unten, M\_Ed = 0: ε\_v = 0, k\_d = 1** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd}^{+}(M_{Ed} = 0) = \tau_{cd} \cdot d_v^{+}
$$

**Zug unten, M\_Ed = M\_Rd: Dehnung beim Fliessbeginn** *(SIA 262:2025, 4.3.3.2.2, (38))*

$$
\varepsilon_v^{+} = \frac{f_{yd}}{E_s}
$$

**Beiwert für den Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (36))*

$$
k_d^{+} = \frac{1}{1 + \varepsilon_v^{+} \cdot d^{+} \cdot k_g} \quad \left(d^{+}\ \text{in}\ \mathrm{mm}\right)
$$

**Zug unten, M\_Ed = M\_Rd** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
V_{Rd}^{+}(M_{Ed} = M_{Rd}^{+}) = k_d^{+} \cdot \tau_{cd} \cdot d_v^{+}
$$

**Querkraftwiderstand ohne Bügel bei M\_Ed = 0, das Kleinere beider Seiten** *(SIA 262:2025, 4.3.3.2.1, (35), (36))*

$$
V_{Rd,max} = \min\left[V_{Rd}^{+}(M_{Ed} = 0);\ V_{Rd}^{-}(M_{Ed} = 0)\right]
$$

**Bewehrungsmass je Kubikmeter Beton, ohne Bügel**

$$
\mu_s = \frac{A_{s,tot} \cdot 7850\,\mathrm{kg}/\mathrm{m}^{3}}{A}
$$

### Querschnittsanalyse

Der Querschnitt ist gezeichnet: Polygone, jedes mit seinem Material. Liegt ein Polygon ganz in einem anderen, ersetzt es dieses dort – eine Aussparung nimmt die Fläche weg. y zeigt nach rechts, z nach oben; alle Masse in Millimetern.

**Fläche und Schwerpunkt eines Polygons (Satz von Gauss)**

$$
A = \frac{1}{2} \sum_i c_i \qquad y_S = \frac{1}{6A} \sum_i (y_i + y_{i+1})\, c_i \qquad z_S = \frac{1}{6A} \sum_i (z_i + z_{i+1})\, c_i \qquad c_i = y_i\, z_{i+1} - y_{i+1}\, z_i
$$

**Trägheitsmomente eines Polygons, bezogen auf den Schwerpunkt**

$$
I_y = \frac{1}{12} \sum_i (z_i^2 + z_i z_{i+1} + z_{i+1}^2)\, c_i - A\, z_S^2\qquad I_z = \frac{1}{12} \sum_i (y_i^2 + y_i y_{i+1} + y_{i+1}^2)\, c_i - A\, y_S^2
$$

**Teilung einer Stablinie: gleiche Felder, auf die Länge gerundet**

$$
s = \frac{L}{m} \qquad m = \mathrm{runde}\left(\frac{L}{s_{gewählt}}\right)
$$

**Bügelquerschnitt je Länge einer Schubwand (n Schnitte)**

$$
\frac{A_{sw}}{s} = \frac{n \cdot \pi\, \varnothing^2 / 4}{s}
$$

### Querkraft und Torsion

Jede Schubwand trägt eine Kraft entlang ihrer Achse; ihre Länge ist der Hebelarm des Fachwerks. Verteilt wird elastisch: der Querschnitt verschiebt sich, und jede Wand wehrt sich wie eine Feder mit der Steifigkeit b\_w·l. Das Moment dieser Querkraftanteile um den Schwerpunkt ist der Versatz ΔT; den Rest der Torsion tragen die geschlossenen Zellen als Umlauf-Schubfluss nach Bredt, mehrzellig mit gleicher Verdrillung aller Zellen. Ohne Zelle trägt die Torsion über dieselben Federn mit Drehung. Die Wandkräfte ergeben so immer V\_y, V\_z und um den Schwerpunkt T. Eine gezeichnete Wand ist dort geteilt, wo eine andere auf ihr endet oder sie kreuzt (Wand 1.1, Wand 1.2 …): jede trägt so überall denselben Fluss und wird für sich nachgewiesen, mit ihrer ganzen Kraft, nicht je Meter – bei einer Zelle die Kraft aus der Querkraft und die aus der Torsion zusammen. In der Zusammenfassung steht die massgebende Wand.

**Querkraft über die Federn der Wände**

$$
k_i = b_{w,i} \cdot l_i \qquad \sum_i k_i\, e_i e_i^T\, u = V \qquad V_i = k_i\, e_i \cdot u \qquad \Delta T = \sum_i V_i\, r_i
$$

**Torsion in den Zellen (Bredt, mehrzellig)** *(SIA 262:2025, 4.3.5.2, (55), Figur 20)*

$$
T - \Delta T = \sum_k 2 A_k\, q_k \qquad \oint_k \frac{q}{b_w}\, \mathrm{d}s = 2 A_k\, \theta
$$

**Kraft einer Wand: ihr Schubfluss über ihre Länge** *(SIA 262:2025, 4.3.5.2, (55); 4.3.5.5)*

$$
V_{Ed} = |q| \cdot l
$$

**Widerstand einer Wand (Fachwerk, ihre Länge l als Hebelarm)** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.6, (47))*

$$
V_{Rd,s} = \frac{A_{sw}}{s}\, l\, f_{yd} \cot\alpha \qquad V_{Rd,c} = b_w\, l\, k_c\, f_{cd} \sin\alpha \cos\alpha \qquad V_{Rd} = \max_\alpha \min(V_{Rd,s};\ V_{Rd,c})
$$

**Versatz: Moment der Querkraftanteile um den Schwerpunkt**

$$
\Delta T = \sum_i V_i \cdot r_i
$$

**Was die Zellen tragen**

$$
T_{Zellen} = T_{Ed} - \Delta T
$$

### Schiefe Biegung

Der Querschnitt bleibt eben (Bernoulli). Die Dehnung hängt nur vom Abstand v in Zugrichtung n ab, gemessen ab dem Schwerpunkt; die Nulllinie steht senkrecht zu n und darf schräg liegen. Zu jeder Dehnungsebene ergeben sich N, M\_y und M\_z durch Integration über die Fläche – als Summe über Streifen quer zu n, deren Grenzen auf jede Polygonecke fallen, und Stab für Stab.

Der Bruchzustand: jede Dehnungsebene, bei der ein Werkstoff an seiner Grenze steht und keiner darüber. Der Beton wird an seinem gedrücktesten Punkt bis -ε\_c2d gestaucht, ganz gedrückt am C-Punkt bis -ε\_c1d; die Bewehrung bis ±ε\_ud. Gesucht wird die Ebene mit N = N\_Ed, deren Moment in die Richtung der Einwirkung zeigt. Nachgewiesen wird nicht die Suche, sondern ihre Probe: die Kräfte jedes Teils und ihre Summen.

**Dehnungsebene und innere Kräfte** *(SIA 262:2025, 4.3.2.3)*

$$
\varepsilon(y, z) = \varepsilon_0 + \kappa \cdot v \qquad v = n_y (y - y_S) + n_z (z - z_S) \qquad N = \int_A \sigma\,\mathrm{d}A \qquad M_y = -\int_A \sigma\,(z - z_S)\,\mathrm{d}A \qquad M_z = -\int_A \sigma\,(y - y_S)\,\mathrm{d}A
$$

**Erfüllungsgrad bei fester Normalkraft und fester Richtung**

$$
\alpha_{eff} = \frac{M_{Rd}}{M_{Ed}} \qquad M = \sqrt{M_y^2 + M_z^2}
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Beiwert der Parabel** *(SIA 262:2025, 4.2.1.6, (27); Untergrenze 1 nach Vorgabe)*

$$
k_{\sigma} = \max\left(1;\ \frac{E_{cm}}{400 \cdot f_{cd}}\right)
$$

**Werkstoffgesetz C30/37, Bemessungswerte: Beton, Parabel-Rechteck** *(SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{cd} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{cd} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{jenseits der Bruchstauchung}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{Zug, gerissen}) \end{cases}
$$

**Werkstoffgesetz B500B, Bemessungswerte: Stahl, bilinear** *(SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yd}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yd}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{jenseits der Bruchdehnung}) \end{cases}
$$

**Probe: Normalkraft**

$$
N_{Rd} = \sum F_i
$$

**Probe: Moment um y**

$$
M_{y,Rd} = -\sum F_i \cdot (z_i - z_S)
$$

**Probe: Moment um z**

$$
M_{z,Rd} = -\sum F_i \cdot (y_i - y_S)
$$

**Widerstand in der Richtung der Einwirkung**

$$
M_{Rd} = \sqrt{M_{y,Rd}^{2} + M_{z,Rd}^{2}}
$$

### Stahlspannung aus Rissbreite

Unter quasi-ständiger Einwirkung begrenzt die Stahlspannung die Rissbreite – dieselbe Grenze wie bei der Zwängung, nur dass die Spannung hier aus den Lasten kommt und nicht aus einer aufgezwungenen Verformung. Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA 262:2025, 4.1.4.1.4), die Bewehrung wirkt auf Zug und auf Druck. Jeder gezogene Stab hält gegen seine Grenze; massgebend ist der mit dem kleinsten Erfüllungsgrad.

Drei Festlegungen stecken in jeder Zahl unten, und alle drei sind Auslegung der Norm und nicht Rechnung. Erstens das Kriechen: angesetzt wird das φ dieses Kapitels. Ein grösseres φ weicht den Beton auf, die Druckzone wächst, der Hebelarm wird kleiner und die Stahlspannung damit grösser; mit φ = 0 gehen die Spannungen zurück, und der Nachweis geht leichter auf. Mit dem Spannungsblock hängt kein Gesetz am Modul – dort wirkt φ nicht.

Zweitens die Werkstoffgesetze: sie rechnen ohne Teilsicherheitsbeiwerte. Der Stahl ist linear bis f\_yk und fliesst dann, der Beton trägt höchstens f\_ck. Die Norm verlangt im Gebrauch Mittelwerte (SIA 262:2025, 4.4.1.2). Einen Mittelwert der Fliessgrenze nennt sie nicht, darum f\_yk. Beim Beton wäre es f\_cm, das höher liegt: mit f\_ck kommt der Beton früher an seine Grenze, und die Stahlspannung wird eher grösser – das liegt auf der sicheren Seite. Läge das Plateau des Stahls bei f\_yd, bliebe jede Stahlspannung darunter, und eine Grenze darüber könnte nie überschritten werden.

Drittens die Grenze: dieselbe wie bei der Zwängung, mit f\_yk und bei erhöhter und hoher Anforderung zusätzlich begrenzt durch die Rissbreite. Jeder gezogene Stab hält gegen seine eigene Grenze, mit seinem Durchmesser und dem f\_ctm des Betons, in dem er liegt; massgebend ist der Stab mit dem kleinsten Erfüllungsgrad.

Fliesst die Bewehrung, bleibt ihre Spannung am Plateau stehen, während die Dehnung weiterwächst. Verglichen wird dann die Dehnung: ε\_s gegen ε\_s,adm = σ\_s,adm / E\_s. Solange der Stahl elastisch bleibt, ist das genau der Spannungsvergleich; fliesst er, fällt der Nachweis durch, und zwar um so deutlicher, je weiter er gedehnt ist.

Gesucht wird die Ebene, die N, M\_y und M\_z zugleich trägt. Zu einer festen Zugrichtung n ist es dieselbe Aufgabe wie bei der Platte: zwei geschachtelte Suchen finden ε\_0 und κ, mit denen N und das Moment um die Nulllinie stimmen, beide mit dem Illinois-Verfahren, einer Sekante, die abwechselnd von beiden Seiten herankommt; beide beginnen bei der Ebene, die zuletzt gefunden wurde, und grenzen die Stelle von dort mit wachsenden Schritten ein. Übrig bleibt das Moment entlang der Nulllinie; die Zugrichtung wird gedreht, bis auch es stimmt – bei einem symmetrischen Querschnitt steht sie senkrecht zum Moment, bei einem unsymmetrischen nicht. Nachgewiesen wird das Ergebnis: die Probe, dass die Ebene die Einwirkung erzeugt.

Erzeugt die gefundene Ebene die Einwirkung nicht, gibt es zu ihr keine Ebene, und der Nachweis sagt das, statt die Probe abzuhaken. Das kommt vor, wo ein Gesetz springt wie der Spannungsblock: bei viel Druck und wenig Moment liegt der Block immer ganz an einem Rand und gibt mehr Moment, als einwirkt.

**Zulässige Stahlspannung (normale Anforderung)** *(SIA 262:2025, Tabelle 17)*

$$
\sigma_{s,adm} = f_{yk}
$$

**Wirksamer Elastizitätsmodul C30/37** *(SIA 262:2025, 3.1.2.6.1, (12))*

$$
E_{c,eff} = \frac{E_{cm}}{1 + \varphi}
$$

**Werkstoffgesetze im Gebrauchszustand, C30/37: Beton, Parabel-Rechteck** *(SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27))*

$$
\sigma_c(\varepsilon_c) = \begin{cases} -f_{ck} \cdot \dfrac{k_\sigma\,\eta - \eta^2}{1 + (k_\sigma - 2)\,\eta} & 0 \le |\varepsilon_c| \le \varepsilon_{c1d},\ \eta = \dfrac{|\varepsilon_c|}{\varepsilon_{c1d}} \\[2ex] -f_{ck} & \varepsilon_{c1d} < |\varepsilon_c| \le \varepsilon_{c2d} \\[1ex] 0 & |\varepsilon_c| > \varepsilon_{c2d} \quad (\text{jenseits der Bruchstauchung}) \\[1ex] 0 & \varepsilon_c > 0 \quad (\text{Zug, gerissen}) \end{cases}
$$

**Werkstoffgesetze im Gebrauchszustand, B500B: Stahl, bilinear** *(SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5)*

$$
\sigma_s(\varepsilon_s) = \begin{cases} \min(E_s\,\varepsilon_s;\ f_{yk}) & 0 \le \varepsilon_s \le \varepsilon_{ud} \\[1ex] \max(E_s\,\varepsilon_s;\ -f_{yk}^{-}) & -\varepsilon_{ud} \le \varepsilon_s < 0 \\[1ex] 0 & |\varepsilon_s| > \varepsilon_{ud} \quad (\text{jenseits der Bruchdehnung}) \end{cases}
$$

### Schnee und Wind

**Bezugshöhe** *(SIA 261:2020, Anhang D)*

$$
h_0 = H_M + \Delta h_0
$$

**Schneelast auf waagrechtem Gelände** *(SIA 261:2020, 5.2.6, Gl. (10))*

$$
s_k = \max\left\{\left[1 + \left(\frac{h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\} \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Dachformbeiwert: Dach links** *(SIA 261:2020, 5.2.3, Figur 2)*

$$
\mu_{1,1} = 0.8 \cdot \min\left[\max\left(\frac{60 - \alpha_1}{30};\ 0\right);\ 1\right] \quad \left(\alpha_1\ \text{in}\ {}^{\circ}\right)
$$

**Schneelast: Dach links** *(SIA 261:2020, 5.2.2, Gl. (9))*

$$
q_{k,1} = \mu_{1,1} \cdot C_e \cdot C_T \cdot s_k
$$

**Reduktionsbeiwert, selten** *(SIA 260:2013, Tabelle 2)*

$$
\psi_0 = \max\left(1 - \frac{60}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduktionsbeiwert, häufig** *(SIA 260:2013, Tabelle 2)*

$$
\psi_1 = \max\left(1 - \frac{250}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Reduktionsbeiwert, quasi-ständig** *(SIA 260:2013, Tabelle 2)*

$$
\psi_2 = \max\left(1 - \frac{1000}{h_0};\ 0\right) \quad \left(h_0\ \text{in}\ \mathrm{m}\right)
$$

**Profilbeiwert in der Geländekategorie III** *(SIA 261:2020, 6.2.1.2, Gl. (12), Tabelle 4)*

$$
c_h = 1.6 \cdot \left[\left(\frac{z}{z_g}\right)^{\alpha_r} + 0.375\right]^2
$$

**Staudruck am höchsten Punkt** *(SIA 261:2020, 6.2.1.1, Gl. (11))*

$$
q_p = c_h \cdot q_{p0}
$$

**Zum Beispiel: Wand links, Wind 0°, von links** *(SIA 261:2020, 6.2.2.1, Gl. (13))*

$$
q_{ek,\mathrm{A}} = c_{pe,\mathrm{A}} \cdot q_p
$$

**Windkraft quer zum First, Wind 0°, von links** *(SIA 261:2020, 6.2.3.2, Gl. (15))*

$$
Q_{k,1} = c_{red,1} \cdot c_d \cdot c_{f1} \cdot q_p \cdot A_{ref,1}
$$

### Stabquerschnitte

**Querschnittsfläche, «Stütze 300×300» (Rechteck)**

$$
A_{\text{Q1}} = b_{\text{Q1}} \cdot h_{\text{Q1}}
$$

**Flächenträgheitsmoment um y, «Stütze 300×300» (Rechteck)**

$$
I_{y} = \frac{b_{\text{Q1}} \cdot \left(h_{\text{Q1}}\right)^{3}}{12}
$$

**Dehnsteifigkeit, «Stütze 300×300» aus C30/37**

$$
EA_{\text{Q1}} = E_{cm} \cdot A_{\text{Q1}}
$$

**Biegesteifigkeit, «Stütze 300×300» aus C30/37**

$$
EI_{\text{Q1}} = E_{cm} \cdot I_{y}
$$

**Eigengewicht, «Stütze 300×300» aus C30/37**

$$
g_{k} = \rho_{sb} \cdot g \cdot A_{\text{Q1}}
$$

**Querschnittsfläche, «HEA 300» (HEA 300, um y, die starke Achse)**

$$
A = 2 \cdot b \cdot t_f + \left(h - 2 \cdot t_f\right) \cdot t_w + 4 \cdot 0.2146 \cdot \left(r\right)^{2}
$$

**Flächenträgheitsmoment um y, «HEA 300» (HEA 300, um y, die starke Achse)**

$$
I_y = \frac{t_w \cdot \left(h - 2 \cdot t_f\right)^{3}}{12} + \frac{b \cdot \left(t_f\right)^{3}}{6} + \frac{b \cdot t_f \cdot \left(h - t_f\right)^{2}}{2} + 4 \cdot \left(0.00755 \cdot \left(r\right)^{4} + 0.2146 \cdot \left(r\right)^{2} \cdot \left(\frac{h}{2} - t_f - 0.2234 \cdot r\right)^{2}\right)
$$

### Steifigkeitsmethode

**Steifigkeitsmatrix eines Stabs, in seinen Achsen**

$$
\mathbf{k} = \begin{bmatrix} \frac{EA}{L} & 0 & 0 & -\frac{EA}{L} & 0 & 0 \\ 0 & \frac{12EI}{L^3} & \frac{6EI}{L^2} & 0 & -\frac{12EI}{L^3} & \frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{4EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{2EI}{L} \\ -\frac{EA}{L} & 0 & 0 & \frac{EA}{L} & 0 & 0 \\ 0 & -\frac{12EI}{L^3} & -\frac{6EI}{L^2} & 0 & \frac{12EI}{L^3} & -\frac{6EI}{L^2} \\ 0 & \frac{6EI}{L^2} & \frac{2EI}{L} & 0 & -\frac{6EI}{L^2} & \frac{4EI}{L} \end{bmatrix}
$$

**Von den Achsen des Systems in die des Stabs**

$$
\mathbf{d} = \mathbf{T} \cdot \mathbf{d}_{glob} \qquad \mathbf{T} = \begin{bmatrix} \mathbf{R} & \mathbf{0} \\ \mathbf{0} & \mathbf{R} \end{bmatrix} \qquad \mathbf{R} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

**Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab**

$$
f_i = \int_0^L N_i(x) \cdot p(x)\,\mathrm{d}x + \int_0^L N_i'(x) \cdot m(x)\,\mathrm{d}x + \sum_j N_i(a_j) \cdot P_j + \sum_j N_i'(a_j) \cdot M_j
$$

**Gesamtsteifigkeitsmatrix und Gleichungssystem**

$$
\mathbf{K} = \sum_{\text{Stäbe}} \mathbf{T}^{\mathsf{T}} \cdot \mathbf{k} \cdot \mathbf{T} \qquad \mathbf{K} \cdot \mathbf{x} = \mathbf{F}
$$

**Schnittgrössen aus den Kräften an den Stabenden**

$$
N(0) = -s_{u,a} \qquad V(0) = s_{v,a} \qquad M(0) = -s_{\theta,a} \qquad \frac{\mathrm{d}N}{\mathrm{d}x} = -p_x \qquad \frac{\mathrm{d}V}{\mathrm{d}x} = p_y \qquad \frac{\mathrm{d}M}{\mathrm{d}x} = V - m
$$

**Biegelinie und Längsverschiebung**

$$
v'' = \frac{M}{EI} \qquad u' = \frac{N}{EA}
$$

### Baustahl

**Bemessungswert der Streckgrenze** *(SIA 263:2013, 4.1.1, (1); 4.1.3)*

$$
f_{yd} = \frac{f_y}{\gamma_{M1}}
$$

### Verbindungen

**Höhe des Blechs**

$$
h_p = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

**Hebelarm von der Naht zu den Schrauben** *(SIA 263:2013, 6.6.3.1)*

$$
z = g + e_T
$$

**Dicke des Seitenholzes**

$$
t_1 = \frac{b - m \cdot s}{2 \cdot m}
$$

**Hebelarm vom Gelenk zu den Stiften** *(SIA 265:2012, 6.1.1.10)*

$$
z = u + a_3 + \frac{\left(n_2 - 1\right) \cdot a_1}{2}
$$

**Verschiebungsmodul je Stift und Fuge, längs der Faser** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser,1} = 6 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Des ganzen Anschlusses, mit der Holzfeuchte – für eine Feder im Balkensystem** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser} = \eta_{w} \cdot n \cdot p \cdot K_{ser,1}
$$

**Seite der Verteilfläche** *(SIA 262:2025, 4.2.1.11, Figur 15)*

$$
a_1 = \min\left[L;\ H\right]
$$

**Beiwert der örtlichen Pressung** *(SIA 262:2025, 4.2.1.11, (32))*

$$
k_c = \min\left[3.0;\ \max\left[1;\ \sqrt{\frac{A_{c1}}{A_{c0}}}\right]\right]
$$

**Druckfestigkeit des Mörtels, gerechnet wie Beton** *(SIA 262:2025, 2.4.2.3, (2))*

$$
f_{cd,m} = \min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{f_{ck,m}}\right)^{1/3};\ 1.0\right] \cdot \frac{\eta_t \cdot f_{ck,m}}{\gamma_c}
$$

**Was unter der Platte drücken darf: Beton oder Mörtel** *(SIA 262:2025, 4.3.4.3.2)*

$$
f_{Rd} = \min\left[k_c \cdot f_{cd};\ 0.6 \cdot f_{cd,m}\right]
$$

**So weit neben Flansch und Steg drückt die Platte, elastisch** *(nach Vorgabe)*

$$
c = t \cdot \sqrt{\frac{f_{yd}}{3 \cdot f_{Rd}}}
$$

**Streifen unter einem Flansch, Länge** *(nach Vorgabe)*

$$
b_f = \min\left[b_p;\ b + 2 \cdot c\right]
$$

**Streifen unter einem Flansch, Tiefe** *(nach Vorgabe)*

$$
d_f = t_f + \min\left[c;\ \frac{h_p - h}{2}\right] + \min\left[c;\ \frac{h}{2} - t_f\right]
$$

**Streifen unter dem Steg, Breite** *(nach Vorgabe)*

$$
b_s = \min\left[b_f;\ t_w + 2 \cdot c\right]
$$

**Streifen unter dem Steg, Länge zwischen den Flanschstreifen** *(nach Vorgabe)*

$$
l_s = h - 2 \cdot t_f - 2 \cdot \min\left[c;\ \frac{h}{2} - t_f\right]
$$

**Wirksame Fläche** *(nach Vorgabe)*

$$
A_{eff} = 2 \cdot b_f \cdot d_f + b_s \cdot l_s
$$

**Naht rings um die Stütze**

$$
U_w = 4 \cdot b + 2 \cdot h - 2 \cdot t_w - \left(8 - 2 \cdot \pi\right) \cdot r
$$

**Naht in der Richtung von V: beidseits des Stegs**

$$
l_V = 2 \cdot \left(h - 2 \cdot t_f - 2 \cdot r\right)
$$

**Abstand der Schrauben von der Schwerachse**

$$
e_r = \left|w - e_s\right|
$$

**Breite, die im Knotenblech an der hintersten Schraube trägt** *(nach Vorgabe)*

$$
b_{eff} = 2 \cdot \min\left(\left(n - 1\right) \cdot p_1 \cdot \tan 30^{\circ};\ c\right)
$$

**Breite der Platte**

$$
b_p = w + 2 \cdot e_2
$$

**Vom Steg zu den Schrauben einer Seite**

$$
b_a = \frac{w - t_w}{2}
$$

**Länge der Winkel**

$$
h_W = \left(n_1 - 1\right) \cdot p_1 + 2 \cdot e_1
$$

**Randabstand im Trägersteg, bis zu seinem Ende**

$$
e_T = w_1 - g
$$

**Randabstand im Schenkel am Trägersteg**

$$
e_S = b_1 - w_1
$$

**Verschiebungsmodul je Stift und Fuge, längs der Faser** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser,1} = 3 \cdot \sqrt{\rho_k} \cdot \left(d\right)^{1.7} \quad \left(\rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Im zweiten Holz liegt die Kraft schräg oder quer** *(SIA 265:2012, 6.2.1.4, Tabelle 21)*

$$
K_{ser,1,\gamma} = K_{ser,1} \cdot \left(1 - 0.5 \cdot \frac{\gamma}{90^{\circ}}\right)
$$

**Von der Achse der Stütze zur Mitte des Drucks** *(nach Vorgabe)*

$$
z_c = \frac{h}{2} + \min\left[c;\ \frac{h_p - h}{2}\right] - \frac{d_f}{2}
$$

**Von der Achse der Stütze zu den Ankern**

$$
z_t = \frac{h_p}{2} - e_A
$$

**Vom Flansch zu den Ankern: so weit kragt die Platte aus**

$$
m = z_t - \frac{h}{2}
$$

**Breite der Platte, die den Zug zum Flansch trägt: je Anker unter 45°** *(nach Vorgabe)*

$$
b_t = \min\left[b;\ \left(n_A - 1\right) \cdot \min\left[p_A;\ d + 2 \cdot m\right] + 2 \cdot \min\left[\frac{d}{2} + m;\ \frac{b_p - \left(n_A - 1\right) \cdot p_A}{2}\right]\right]
$$

**Stirn der Stütze**

$$
A_H = b \cdot h
$$

**Fläche, die unter der Platte drückt** *(nach Vorgabe)*

$$
A_{eff} = \min\left[b + 2 \cdot c;\ b_p\right] \cdot \min\left[h + 2 \cdot c;\ h_p\right]
$$

**Zwischen den Achsen der Flansche des Trägers**

$$
z = h_T - t_{f,T}
$$

**Was der Steg des Trägers vom Moment trägt** *(SIA 263:2013, 6.6.2.3)*

$$
M_{w,Rd} = \frac{t_{w,T} \cdot \left(z\right)^{2}}{6} \cdot f_{yd}
$$

**Breite, auf der der Steg der Stütze mitträgt** *(SIA 263:2013, 4.6.2.1, Figur 10)*

$$
b_{w} = t_{f,T} + 10 \cdot t_{f,S}
$$

**Der Steg der Stütze, bis er fliesst** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{w,Rd} = b_{w} \cdot t_{w,S} \cdot f_{yd}
$$

**Breite, auf der der Flansch des Trägers mitträgt** *(SIA 263:2013, 4.6.2.1, Figur 10)*

$$
b_{f} = \min\left[t_{w,S} + 10 \cdot t_{f,S};\ b_T;\ b_{St}\right]
$$

**Der Flansch des Trägers, bis er fliesst** *(SIA 263:2013, 4.6.2.1, (14))*

$$
F_{f,Rd} = b_{f} \cdot t_{f,T} \cdot f_{yd}
$$

**Beiwert für die Schlankheit des Flanschs** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_1 = \min\left[\sqrt[4]{\frac{b_{St} / 2}{5 \cdot t_{f,S}}};\ 1.25\right]
$$

**Beiwert für die Schlankheit des Stegs** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_2 = \max\left[\sqrt{\frac{60 \cdot t_{w,S}}{h_{St} - t_{f,S}}};\ 1\right]
$$

**Beiwert für die Länge, auf der die Kraft angreift** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_3 = \min\left[1 + \frac{t_{f,T}}{h_{St} - t_{f,S}};\ 1.5\right]
$$

**Beiwert für die Druckspannung in der Stütze** *(SIA 263:2013, 4.6.3.1)*

$$
\beta_4 = \min\left[1.5 - \eta_S;\ 1\right]
$$

**Der Steg der Stütze, bis er ausweicht** *(SIA 263:2013, 4.6.3.1, (15))*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_{w,S}\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_{f,S}}{t_{w,S}}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot \beta_4
$$

**Auf Zug überträgt der Flansch** *(SIA 263:2013, 6.6.2.4)*

$$
H_{Z,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd}\right]
$$

**Auf Druck überträgt der Flansch** *(SIA 263:2013, 6.6.2.4)*

$$
H_{D,Rd} = \min\left[F_{w,Rd};\ F_{f,Rd};\ F_{D,Rd}\right]
$$

**Was der Steg der Stütze im Schubfeld trägt** *(SIA 263:2013, 6.6.3.3, (89))*

$$
V_{S,Rd} = \frac{\tau_S \cdot A_v}{\gamma_{M1}}
$$

**Länge der Laschen am Flansch**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1 + g
$$

**Höhe der Laschen am Steg**

$$
h_S = \left(n_w - 1\right) \cdot p_z + 2 \cdot e_1
$$

**Zwischen den Achsen der Flansche**

$$
z = h - t_f
$$

**Teil des Moments, der durch den Steg geht** *(nach Vorgabe)*

$$
\kappa_M = \frac{t_w \cdot \left(h_w\right)^{3} / 12}{t_w \cdot \left(h_w\right)^{3} / 12 + b \cdot t_f \cdot \left(z\right)^{2} / 2}
$$

**Teil der Normalkraft, der durch den Steg geht** *(nach Vorgabe)*

$$
\kappa_N = \frac{t_w \cdot h_w}{t_w \cdot h_w + 2 \cdot b \cdot t_f}
$$

**Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg**

$$
e_S = \frac{g}{2} + e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

**Länge der Laschen am Flansch**

$$
L_f = 2 \cdot \left(n_f - 1\right) \cdot p_1 + 4 \cdot e_1
$$

**Von der Mitte des Stosses zum Schwerpunkt der Schrauben am Steg**

$$
e_S = e_1 + \frac{\left(m_w - 1\right) \cdot p_1}{2}
$$

**Verschiebungsmodul je Nagel und Fuge, längs der Faser** *(SIA 265:2012, 6.4.2.1.5, Tabelle 25)*

$$
K_{ser,1} = 120 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Verschiebungsmodul je Nagel und Fuge, längs der Faser** *(SIA 265:2012, 6.4.2.1.5, Tabelle 25)*

$$
K_{ser,1} = 60 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Tiefe des Betons, in dessen Mitte die Platte liegt** *(nach Vorgabe)*

$$
d_c = l_p + 2 \cdot \min\left[a_R;\ d - a_R - l_p\right]
$$

**So weit neben dem Steg drücken Flansch und Platte zusammen, elastisch** *(nach Vorgabe)*

$$
c_w = \sqrt{\frac{\left(t_f\right)^{2} \cdot f_{yd} + \left(t\right)^{2} \cdot f_{yd}}{3 \cdot f_{Rd}}}
$$

**Breite, auf der die Platte drückt** *(nach Vorgabe)*

$$
b_{eff} = \min\left[b_p;\ t_w + 2 \cdot c_w;\ b + 2 \cdot c_p\right]
$$

**Länge, auf der sie drückt: der Träger verdreht sich und drückt vorn mehr** *(nach Vorgabe)*

$$
l_{eff} = \frac{2}{3} \cdot l_p
$$

**Breite, auf der der Steg mitträgt, bis zum Ende des Trägers** *(SIA 263:2013, 4.6.2.1, Figur 10)*

$$
b_w = l_{eff} + 5 \cdot t_f + \min\left[5 \cdot t_f;\ l_p - l_{eff} + ü\right]
$$

**Der Steg, bis er ausweicht** *(SIA 263:2013, 4.6.3.1, (15))*

$$
F_{D,Rd} = \frac{0.5 \cdot \left(t_w\right)^{2} \cdot f_y}{\gamma_{M1}} \cdot \sqrt{\frac{E_a}{f_y} \cdot \frac{t_f}{t_w}} \cdot \beta_1 \cdot \beta_2 \cdot \beta_3 \cdot k_E
$$

**Höhe vom Zugband bis unten**

$$
d = h - c - \frac{\varnothing}{2}
$$

**Von der Ausklinkung bis zur Mitte der Aufhängung**

$$
e_h = e_1 + \frac{\left(n_h - 1\right) \cdot s_h}{2}
$$

**Breite des Streifens, der drückt** *(nach Vorgabe)*

$$
b_c = \min\left[b_P;\ t_B + 2 \cdot c\right]
$$

**Von der Mitte der Platte bis zum äusseren Ende des Drucks** *(nach Vorgabe)*

$$
r_c = \min\left[\frac{h_P}{2};\ \frac{h_B}{2} + c\right]
$$

**Breite, auf der die Platte den Zug der Bolzen zum Blech trägt** *(nach Vorgabe)*

$$
b_t = \min\left[m_1;\ \frac{p}{2}\right] + \min\left[m_1;\ \frac{h_B - p}{2}\right]
$$

### Abscheren der Schrauben

**Anteil längs des Stabs, aus N und M** *(SIA 263:2013, 6.6.3.1)*

$$
F_{x,Ed} = \frac{N_{Ed}}{n} + \frac{M_{Ed} \cdot r_z}{\Sigma r^{2}}
$$

**Kraft der am stärksten belasteten Schraube**

$$
F_{v,Ed} = \sqrt{\left(F_{x,Ed}\right)^{2} + \left(F_{z,Ed}\right)^{2}}
$$

**Scherwiderstand einer Schraube, je Fuge** *(SIA 263:2013, Tabelle 16, (73))*

$$
F_{v,Rd} = 0.6 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

**Kraft je Scherfuge**

$$
F_{v,Ed,1} = \frac{F_{v,Ed}}{m}
$$

### Lochleibung

**Steg des Trägers: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,w,x} = 0.85 \cdot \frac{e_{1,w,x}}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

**Steg des Trägers: Lochleibung quer zum Stab** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,w,z} = 0.85 \cdot \frac{p_{1,w,z} - d_0 / 2}{d_0} \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_w
$$

**Steg des Trägers: beide Richtungen zusammen**

$$
\eta_w = \sqrt{\left(\frac{F_{x,Ed}}{F_{b,Rd,w,x}}\right)^{2} + \left(\frac{F_{z,Ed}}{F_{b,Rd,w,z}}\right)^{2}}
$$

**Schlitzblech: Lochleibung längs des Stabs** *(SIA 263:2013, Tabelle 16, (76))*

$$
F_{b,Rd,p,x} = 2.4 \cdot \frac{f_u}{\gamma_{M2}} \cdot d \cdot t_p
$$

### Riss durch die Löcher

**Steg des Trägers: Schub durch die Lochreihe**

$$
A_{v,w,v} = \left(l_{v,w,v} - n_{v,w,v} \cdot d_0\right) \cdot t_w
$$

**Steg des Trägers: Schub durch die Lochreihe** *(SIA 263:2013, 6.2.4.3, (82))*

$$
V_{Rd,w,v} = \frac{0.9 \cdot f_u \cdot A_{v,w,v}}{\sqrt{3} \cdot \gamma_{M2}}
$$

**Steg des Trägers: Scherfläche, ohne Abzug der Löcher**

$$
A_{v,w,b} = l_{v,w,b} \cdot t_w
$$

**Steg des Trägers: ein Block reisst aus, unter V** *(SIA 263:2013, 6.2.4.3, (83))*

$$
R_{Rd,w,b} = \frac{0.9 \cdot f_u \cdot A_{t,w,b} + \frac{f_y}{\sqrt{3}} \cdot A_{v,w,b}}{\gamma_{M2}}
$$

**Fahnenblech: Biegung in der Lochreihe** *(nach Vorgabe)*

$$
M_{Rd,net} = \frac{0.9 \cdot f_u \cdot W_{net}}{\gamma_{M2}}
$$

**Schlitzblech: Zug in der Lochreihe** *(SIA 263:2013, 5.1.2.1, (39))*

$$
N_{Rd,net} = \frac{0.9 \cdot f_u \cdot A_{net}}{\gamma_{M2}}
$$

**Winkel: der volle Querschnitt fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{Rd,s,pl} = \frac{A_{s} \cdot f_y}{\gamma_{M1}}
$$

### Spannung im Blech

**Grösste Normalspannung im Blech**

$$
\sigma_{Ed} = \frac{N_{Ed}}{t \cdot h_p} + \frac{6 \cdot M_{Ed}}{t \cdot \left(h_p\right)^{2}}
$$

**Schubspannung im Blech, gleichmässig verteilt**

$$
\tau_{Ed} = \frac{V_{Ed}}{t \cdot h_p}
$$

**Vergleichsspannung** *(SIA 263:2013, 4.3.5.4, (6))*

$$
\sigma_{v,Ed} = \sqrt{\left(\sigma_{Ed}\right)^{2} + 3 \cdot \left(\tau_{Ed}\right)^{2}}
$$

**Ein Lochblech trägt nur zwischen den Löchern** *(nach Vorgabe)*

$$
t_{ef} = t \cdot \left(1 - \frac{d_0}{a_L}\right)
$$

### Kehlnaht

**Je Naht am äussersten Punkt, aus N und M**

$$
q_{x,Ed} = \frac{N_{Ed}}{2 \cdot l_w} + \frac{6 \cdot M_{Ed}}{2 \cdot \left(l_w\right)^{2}}
$$

**Je Naht aus V**

$$
q_{z,Ed} = \frac{V_{Ed}}{2 \cdot l_w}
$$

**Resultierende je Länge** *(SIA 263:2013, 6.3.2.1)*

$$
F_{Ed} = \sqrt{\left(q_{x,Ed}\right)^{2} + \left(q_{z,Ed}\right)^{2}}
$$

**Widerstand einer Kehlnaht je Länge, Wurzelschnitt** *(SIA 263:2013, 6.3.2.2, (87))*

$$
F_{w,Rd} = a \cdot \frac{0.6 \cdot f_{uE}}{\gamma_{M2}}
$$

**Widerstand einer Kehlnaht je Länge, Schenkelschnitt** *(SIA 263:2013, 6.3.2.2, (88))*

$$
F_{s,Rd} = a \cdot \sqrt{2} \cdot \frac{0.8 \cdot f_y}{\gamma_{M2}}
$$

### Stabdübel im Holz

**Lochleibungsfestigkeit längs der Faser, vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
f_{h,0,k} = 0.082 \cdot \left(1 - 0.01 \cdot d\right) \cdot \rho_k \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**Fliessmoment des Stifts** *(SIA 265:2012, 6.1.4.4, (87))*

$$
M_{u,k} = 0.3 \cdot f_{u,k} \cdot \left(d\right)^{2.6} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Ab dieser Dicke trägt das Seitenholz voll** *(SIA 265:2012, Tabelle 42, (129))*

$$
t_{1,2} = 2.52 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Zwei Scherfugen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
\Sigma k_\beta = 2 \cdot k_{\beta,1}
$$

**Mehrere hintereinander tragen je weniger** *(SIA 265:2012, 6.1.4.2, (86))*

$$
k_{red} = \min\left(1;\ n^{-0.1} \cdot \sqrt[4]{\frac{a_1}{10 \cdot d}} \cdot \frac{90^{\circ} - \alpha}{90^{\circ}} + \frac{\alpha}{90^{\circ}}\right)
$$

**Widerstand eines Stifts, alle Fugen zusammen** *(SIA 265:2012, 6.2.1.1, (88))*

$$
R_d = 0.73 \cdot \eta_w \cdot k_{red} \cdot \Sigma k_\beta \cdot \sqrt{M_{u,k} \cdot f_{h,0,k} \cdot d}
$$

### Holz im Anschluss

**Restquerschnitt, ohne Schlitze und Löcher** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = \Sigma t \cdot \left(h - n_1 \cdot d\right)
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.1.1, (6))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot A_{net}
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot \Sigma t \cdot \left(n_1 - 1\right) \cdot \left(a_2 - d\right)
$$

**Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = \eta_w \cdot 2 \cdot 0.8 \cdot f_{v,d} \cdot \Sigma t \cdot l
$$

**Die Kraft greift an der Fuge an: das biegt das Holz quer** *(SIA 265:2012, 6.1.1.10)*

$$
M_{q,Ed} = N_{Ed} \cdot \frac{b}{2}
$$

**Biegewiderstand des Restquerschnitts quer** *(SIA 265:2012, 6.1.1.8)*

$$
M_{q,Rd} = \eta_w \cdot f_{m,d} \cdot \frac{b \cdot A_{net}}{6}
$$

**Beide zusammen, linear**

$$
\eta_{net} = \frac{N_{Ed}}{N_{Rd}} + \frac{M_{q,Ed}}{M_{q,Rd}}
$$

**Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht** *(SIA 265:2012, 6.1.1.8)*

$$
A_{net} = b \cdot h
$$

**Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
f_{h,k} = 0.082 \cdot \left(d\right)^{-0.3} \cdot \rho_k \quad \left(d\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**So tief reicht der Block, der auf jeder Seite ausreisst** *(nach Vorgabe)*

$$
t_{ef} = \min\left(0.4 \cdot s;\ 1.16 \cdot \sqrt{\frac{M_{u,k}}{f_{h,k} \cdot d}}\right)
$$

**Seine Breite, neben den Nägeln**

$$
b_n = \left(n_1 - 1\right) \cdot \left(a_2 - d\right)
$$

**Beide Blöcke halten hinten auf Zug** *(nach Vorgabe)*

$$
R_{t,d} = 2 \cdot \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

**Seine Länge bis zum Hirnholz, neben den Nägeln**

$$
l_n = a_3 + \left(n_2 - 1\right) \cdot a_1 - \left(n_2 - 0.5\right) \cdot d
$$

**Oder auf Abscheren, am Boden und an beiden Flanken** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = 2 \cdot \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

**Der Block hält hinten auf Zug, zwischen den Reihen** *(nach Vorgabe)*

$$
R_{t,d} = \eta_w \cdot f_{t,0,d} \cdot b_n \cdot t_{ef}
$$

**Oder auf Abscheren, am Boden und an beiden Flanken** *(SIA 265:2012, 4.2.6, (27))*

$$
R_{v,d} = \eta_w \cdot 0.8 \cdot f_{v,d} \cdot l_n \cdot \left(b_n + 2 \cdot t_{ef}\right)
$$

### Querzug im Holz

**Anteil an der Höhe**

$$
a/h = \frac{a}{h_2}
$$

**Davon reisst das Holz auf** *(SIA 265:2012, Anhang D.2, (140))*

$$
F_{t,90,Ed} = \left(1 - 3 \cdot \left(a/h\right)^{2} + 2 \cdot \left(a/h\right)^{3}\right) \cdot F_{90,Ed}
$$

### Druck unter der Fussplatte

**Was die wirksame Fläche trägt** *(nach Vorgabe)*

$$
N_{Rd} = A_{eff} \cdot f_{Rd}
$$

### Querkraft am Fuss

**Reibung unter der Fussplatte, mit dem Druck dieser Kombination** *(nach Vorgabe)*

$$
V_{Rd} = \mu \cdot N_{Ed}
$$

### Kehlnähte am Fuss

**Normalkraft je Länge, auf die Naht ringsum** *(nach Vorgabe)*

$$
q_{N,Ed} = \frac{N_{Ed}}{U_w}
$$

**Querkraft je Länge, auf die Nähte in ihrer Richtung** *(nach Vorgabe)*

$$
q_{V,Ed} = \frac{V_{Ed}}{l_V}
$$

**Kraft je Länge an einem Flansch, aus dem Moment** *(nach Vorgabe)*

$$
q_{M,Ed} = \frac{M_{Ed}}{\left(h - t_f\right) \cdot l_f}
$$

**Am stärker belasteten Flansch zusammen** *(nach Vorgabe)*

$$
F_{f,Ed} = q_{N,Ed} + q_{M,Ed}
$$

### Bolzen im Holz

**Ab dieser Dicke trägt das Holz voll** *(SIA 265:2012, Tabelle 42, (128))*

$$
t_{2,2} = 1.78 \cdot \sqrt{\frac{f_{u,k}}{f_{h,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Hilfswert je Scherfuge** *(SIA 265:2012, Tabelle 42, (128))*

$$
k_\beta = \sqrt{2} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

**Mittelholz zu Seitenholz** *(SIA 265:2012, Tabelle 41, (120))*

$$
\beta_f = \frac{f_{h,2,0,k}}{f_{h,1,0,k}}
$$

**Hilfswert, wenn beide Hölzer dick genug sind** *(SIA 265:2012, Tabelle 41, (120))*

$$
k_{\beta,0} = \sqrt{\frac{4 \cdot \beta_f}{1 + \beta_f}}
$$

**Ab dieser Dicke trägt das Seitenholz voll** *(SIA 265:2012, Tabelle 41, (120))*

$$
t_{1,2} = 1.26 \cdot \left(\sqrt{\frac{\beta_f}{1 + \beta_f}} + 1\right) \cdot \sqrt{\frac{f_{u,k}}{f_{h,1,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,1,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Ab dieser Dicke trägt das Mittelholz voll** *(SIA 265:2012, Tabelle 41, (121))*

$$
t_{2,2} = \frac{2.52}{\sqrt{1 + \beta_f}} \cdot \sqrt{\frac{f_{u,k}}{f_{h,2,0,k}}} \cdot \left(d\right)^{0.8} \quad \left(f_{u,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Hilfswert je Fuge am Mittelholz** *(SIA 265:2012, Tabelle 41, (121))*

$$
k_{\beta,2} = k_{\beta,0} \cdot \min\left(1;\ \frac{t_2}{t_{2,2}}\right)
$$

**Zwei Scherfugen, je mit dem kleineren Hilfswert** *(SIA 265:2012, Anhang A.1, (118))*

$$
\Sigma k_\beta = 2 \cdot \min\left(k_{\beta,1};\ k_{\beta,2}\right)
$$

**Ihr Winkel zur Faser des zweiten Holzes**

$$
\alpha_2 = \min\left(\left|\gamma - \varphi\right|;\ 180^{\circ} - \left|\gamma - \varphi\right|\right)
$$

**Quer zur Faser** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
f_{h,2,90,k} = \frac{f_{h,2,0,k}}{1.35 + 0.015 \cdot d} \quad \left(f_{h,2,0,k}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ d\ \text{in}\ \mathrm{mm}\right)
$$

**Schräg zur Faser, geradlinig dazwischen** *(SIA 265:2012, 6.1.4.3, Tabelle 18)*

$$
f_{h,2,\alpha,k} = f_{h,2,0,k} + \left(f_{h,2,90,k} - f_{h,2,0,k}\right) \cdot \frac{\alpha_2}{90^{\circ}}
$$

### Druck zwischen den Hölzern

**Was die Kontaktfläche trägt, quer zur Faser gedrückt** *(SIA 265:2012, 4.2.2.2, (11))*

$$
R_{c,90,d} = \eta_w \cdot f_{c,90,d} \cdot b_K \cdot l_K
$$

**Was die Stirn trägt, längs der Faser gedrückt** *(SIA 265:2012, 6.9.1.1)*

$$
R_{c,0,d} = 0.8 \cdot \eta_w \cdot f_{c,0,d} \cdot b_K \cdot l_K
$$

### Querkraft an der Ausklinkung

**Höhe, die über dem Auflager bleibt**

$$
h_{ef} = h - \Delta h
$$

**Von der Auflagerkraft bis zur Ecke der Ausklinkung**

$$
c = \frac{l}{2} + s
$$

**Minderung, weil die Ecke das Holz quer zur Faser aufreisst** *(SIA 265:2012, Tabelle 12, (58))*

$$
k_{red} = \min\left[1;\ \frac{\sqrt{\frac{\Delta h_0}{h}}}{\sqrt{\frac{h_{ef}}{h} - \left(\frac{h_{ef}}{h}\right)^{2}} + 0.8 \cdot \frac{c}{h} \cdot \sqrt{\frac{h}{h_{ef}} - \left(\frac{h_{ef}}{h}\right)^{2}}}\right]
$$

**Querkraft, die der Rest des Trägers trägt** *(SIA 265:2012, 5.2.2.1, (57))*

$$
V_{Rd} = \frac{\eta_w \cdot k_{red} \cdot f_{v,d} \cdot b \cdot h_{ef}}{1.5}
$$

### Druck am Versatz

**Winkel zwischen der Kraft und der Faser an der Stirn** *(SIA 265:2012, 6.9.2.1, (115))*

$$
\alpha = \frac{\beta}{2}
$$

**Druckfestigkeit schräg zur Faser, Holz auf Holz** *(SIA 265:2012, 6.9.1.2, (113))*

$$
f_{c,\alpha,d} = \frac{0.8 \cdot f_{c,0,d} \cdot f_{c,90,d}}{0.8 \cdot f_{c,0,d} \cdot \sin^{2} \alpha + f_{c,90,d} \cdot \cos^{2} \alpha}
$$

**Was die Stirn des Einschnitts trägt** *(SIA 265:2012, 6.9.2.1, (115))*

$$
R_{S,d} = \frac{\eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot t_v}{\cos \beta}
$$

**Was der Gurt unter der ganzen Strebe trägt** *(SIA 265:2012, 6.9.2.1, (116))*

$$
R_{\beta,d} = \eta_w \cdot f_{c,\alpha,d} \cdot b_K \cdot d
$$

### Gurt am Versatz

**Länge, auf der das Vorholz abschert**

$$
a = a_v + t_v \cdot \tan \frac{\beta}{2}
$$

**Kraft in der Strebe, bei der das Vorholz abschert** *(SIA 265:2012, 6.9.2.1, (114))*

$$
R_{a,d} = \frac{\eta_w \cdot 0.8 \cdot f_{v,d} \cdot b_K \cdot a}{\cos \beta}
$$

**Zug, den die Strebe in den Gurt bringt**

$$
N_{x,Ed} = F_{Ed} \cdot \cos \beta
$$

**Höhe, die unter dem Einschnitt bleibt** *(SIA 265:2012, 6.1.1.8)*

$$
h_{net} = h - t_v
$$

**Moment, weil der Zug in der Achse des ganzen Gurts angreift**

$$
M_{x,Ed} = N_{x,Ed} \cdot \frac{t_v}{2}
$$

**Zugwiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.4.1, (21))*

$$
N_{Rd} = \eta_w \cdot f_{t,0,d} \cdot b_2 \cdot h_{net}
$$

**Widerstandsmoment des Restquerschnitts**

$$
W_{net} = \frac{b_2 \cdot \left(h_{net}\right)^{2}}{6}
$$

**Biegewiderstand des Restquerschnitts** *(SIA 265:2012, 4.2.4.1, (21))*

$$
M_{Rd} = \eta_w \cdot f_{m,d} \cdot W_{net}
$$

### Druck unter dem Flansch

**Zug der Anker auf einer Seite: was der Druck der Stütze nicht hält** *(nach Vorgabe)*

$$
T_{Ed} = \frac{M_{Ed} - N_{Ed} \cdot z_c}{z_t + z_c}
$$

**Druck unter dem Flansch, im Gleichgewicht mit den Ankern** *(nach Vorgabe)*

$$
C_{Ed} = T_{Ed} + N_{Ed}
$$

**Was der Streifen unter einem Flansch trägt** *(nach Vorgabe)*

$$
C_{Rd} = b_f \cdot d_f \cdot f_{Rd}
$$

### Anker auf Zug

**Zug je Anker**

$$
F_{t,Ed} = \frac{T_{Ed}}{n_A}
$$

**Zugfestigkeit des Betonstahls, mindestens** *(SIA 262:2025, 3.2.2.3, Tabelle 5)*

$$
f_{ub} = 1.05 \cdot f_{yk}
$$

**Was das Gewinde eines Ankers trägt** *(SIA 263:2013, Tabelle 16, (77); 6.2.1.4; 6.2.2.7)*

$$
F_{t,Rd} = 0.85 \cdot 0.75 \cdot 0.9 \cdot \frac{f_{ub} \cdot A_s}{\gamma_{M2}}
$$

**Lichter Abstand der Stösse, beide Stäbe gleich dick** *(SIA 262:2025, 5.2.6.4, Figur 39)*

$$
c_s = p_A - 2 \cdot \varnothing_A
$$

**Rechnerische Überdeckung** *(SIA 262:2025, 5.2.5.3, (105))*

$$
c_d = \min\left[0.5 \cdot c_s;\ c_x;\ c_y;\ 3.75 \cdot \varnothing_A\right]
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
l_{bd} = \max\left[50 \cdot 1.0 \cdot \varnothing_A \cdot \left(\frac{f_{yd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing_A}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing_A}{c_d}\right)^{1/2};\ 10 \cdot \varnothing_A\right] \quad \left(\varnothing_A\ \text{in}\ \mathrm{mm},\ f_{yd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
$$

**Stosslänge mit der Bewehrung des Fundaments** *(SIA 262:2025, 5.2.6.6)*

$$
l_{sd} = \max\left[1.2 \cdot l_{bd};\ 15 \cdot \varnothing_A\right]
$$

### Biegung der Fussplatte

**Moment in der Platte am Flansch** *(nach Vorgabe)*

$$
M_{p,Ed} = T_{Ed} \cdot m
$$

**Moment, das die Platte plastisch trägt** *(SIA 263:2013, 5.1.1.2; 5.1.3.1)*

$$
M_{p,Rd} = \frac{b_t \cdot t^{2}}{4} \cdot f_{yd}
$$

### Normalkraft und Moment in der Fuge

**Druckfestigkeit in der Fuge, mit dem schwächeren Beton** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{c,F} = 0.5 \cdot f_{cd}
$$

**Zugfestigkeit der Stäbe in der Fuge** *(SIA 262:2025, 4.3.4.3.1)*

$$
f_{s,F} = 0.8 \cdot f_{yd}
$$

**Druck in der Fuge, hier positiv**

$$
P_{Ed} = -N_{Ed}
$$

**Stäbe einer Lage im Streifen**

$$
A_{s,1} = \frac{\pi \cdot \varnothing^{2}}{4} \cdot \frac{b}{s}
$$

**Zug einer Lage: die gedrückte Zone reicht höchstens bis d\_s/2** *(nach Vorgabe)*

$$
Z_{Rd} = \min\left[A_{s,1} \cdot f_{s,F};\ \max\left[0;\ 0.5 \cdot d_s \cdot b \cdot f_{c,F} - P_{Ed}\right]\right]
$$

**Tiefe der gedrückten Zone, wenn alles ausgenützt ist** *(nach Vorgabe)*

$$
x_R = \frac{Z_{Rd} + P_{Ed}}{b \cdot f_{c,F}}
$$

**Moment, das die Fuge mit dieser Normalkraft trägt, um ihre Mitte** *(nach Vorgabe)*

$$
M_{Rd} = \left(Z_{Rd} + P_{Ed}\right) \cdot \frac{d - x_R}{2} + Z_{Rd} \cdot z_s
$$

### Schub in der Fuge

**Stäbe beider Lagen**

$$
A_s = 2 \cdot A_{s,1}
$$

**Was die Stäbe für Moment und Normalkraft schon brauchen** *(nach Vorgabe)*

$$
Z_{Ed} = b \cdot f_{c,F} \cdot \left[d_s - \sqrt{d_s^{2} - \frac{2 \cdot \left(M_{Ed} + P_{Ed} \cdot z_s\right)}{b \cdot f_{c,F}}}\right] - P_{Ed}
$$

**Was die Fuge zusammendrückt: der Druck, und was die Stäbe noch übrig haben** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
F_c = \max\left[0;\ P_{Ed}\right] + A_s \cdot f_{s,F} - Z_{Ed}
$$

**Haftung und Reibung zusammen, höchstens was der Beton neben der Fuge trägt** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
V_{Rd} = \min\left[k_{c\tau} \cdot \tau_{cd} \cdot b \cdot x + k_{c\sigma} \cdot F_c;\ 0.30 \cdot f_{c,F} \cdot b \cdot d_v\right]
$$

### Länge der Stäbe

**Lichter Abstand der Stäbe**

$$
c_s = s - \varnothing
$$

**Mit Haken am Ende: 15 Durchmesser kürzer** *(SIA 262:2025, 5.2.5.8)*

$$
l_{b,h} = \max\left[l_{bd} - 15 \cdot \varnothing;\ 10 \cdot \varnothing\right]
$$

**Der Stahl könnte hier fliessen: der Stoss hält mehr als seine Fliessgrenze** *(SIA 262:2025, 5.2.6.6)*

$$
\sigma_{sd} = 1.2 \cdot f_{yd}
$$

### Druck im Holz

**Was die Stirn auf Stahl trägt, längs der Faser gedrückt** *(SIA 265:2012, 6.9.1.3)*

$$
R_{H,d} = \eta_w \cdot f_{c,0,d} \cdot A_H
$$

### Druck auf Mörtel und Beton

**Was Mörtel und Beton unter dieser Fläche tragen** *(nach Vorgabe)*

$$
R_{B,d} = f_{Rd} \cdot A_{eff}
$$

### Querkraft und Abheben am Holz

**Wie viel vom Widerstand des Produkts Querkraft und Zug zusammen brauchen** *(nach Vorgabe)*

$$
n = \frac{V_{Ed}}{V_{Rd}} + \frac{Z_{Ed}}{Z_{Rd}}
$$

### Biegung im Knoten

**Der schwächere der beiden Flansche**

$$
H_{Rd} = \min\left[H_{Z,Rd};\ H_{D,Rd}\right]
$$

**Biegewiderstand des Knotens** *(SIA 263:2013, 6.6.2.3)*

$$
M_{Rd} = H_{Rd} \cdot z + M_{w,Rd}
$$

### Schubfeld in der Stütze

**Schub im Schubfeld, ohne die Querkraft der Stütze** *(nach Vorgabe)*

$$
V_{Kn,Ed} = \frac{M_{Ed}}{z} + \frac{N_{Ed}}{2}
$$

### Kehlnaht am Flansch

**Kraft im stärker belasteten Flansch** *(SIA 263:2013, 6.6.2.5)*

$$
H_{Ed} = \frac{M_{Ed} - M_{w,Ed}}{z} + \frac{N_{Ed}}{2}
$$

**Länge der beiden Nähte, aussen und innen am Flansch** *(SIA 263:2013, 6.3.4)*

$$
l_f = 2 \cdot b_f - t_w - 2 \cdot r
$$

**Kraft je Länge in den Nähten**

$$
q_{f,Ed} = \frac{H_{Ed}}{n \cdot l_f}
$$

### Zug im Flansch am Stoss

**Moment am äussersten Loch, höchstens**

$$
M_{a,Ed} = M_{Ed} + V_{Ed} \cdot x_a
$$

**Kraft im gezogenen Flansch** *(nach Vorgabe)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z}
$$

**Der volle Flansch fliesst** *(SIA 263:2013, 5.1.2.1, (38))*

$$
N_{f,Rd} = \frac{b \cdot t_f \cdot f_y}{\gamma_{M1}}
$$

**Flansch ohne die Löcher**

$$
A_{f,net} = \left(b - n_L \cdot d_0\right) \cdot t_f
$$

**Kraft im gezogenen Flansch** *(nach Vorgabe)*

$$
F_{f,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{a,Ed}}{z} + \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

### Druck in den Laschen

**Druckspannung in der Lasche**

$$
\sigma_{L,Ed} = \frac{F_{D,Ed}}{t_{L} \cdot b_{L}}
$$

**Bezogene Schlankheit zwischen den Schrauben** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\bar\lambda_{L} = \frac{\sqrt{12} \cdot L_K}{\pi \cdot t_{L}} \cdot \sqrt{\frac{f_y}{E_a}}
$$

**Druckspannung, bei der sie knickt** *(SIA 263:2013, 4.5.1.3, (7))*

$$
\sigma_{L,Rd} = \chi_{L} \cdot f_{yd}
$$

**Grösste Druckspannung in den beiden Laschen**

$$
\sigma_{S,Ed} = \frac{N_{w,Ed}}{n_S \cdot t_{S} \cdot h_{S}} + \frac{6 \cdot M_{w,Ed}}{n_S \cdot t_{S} \cdot \left(h_{S}\right)^{2}}
$$

**Kraft im gedrückten Flansch** *(nach Vorgabe)*

$$
F_{D,Ed} = \frac{\left(1 - \kappa_M\right) \cdot M_{Ed}}{z} - \frac{\left(1 - \kappa_N\right) \cdot N_{Ed}}{2}
$$

### Kontakt in der Fuge

**Die Stücke liegen mit dem ganzen Querschnitt auf** *(SIA 263:2013, 6.5.2.1)*

$$
N_{K,Rd} = A \cdot f_{yd}
$$

**So viel halten die Laschen quer mindestens, in jeder Richtung** *(SIA 263:2013, 6.5.2.2)*

$$
V_{Q} = 0.025 \cdot N_{Ed}
$$

### Gewinde im Holz

**Kraft in der am stärksten belasteten Schraube**

$$
F_{ax,Ed} = \frac{V_{Ed}}{2 \cdot n_1 \cdot \sin \alpha} + \frac{N_{Ed}}{2 \cdot n_1 \cdot \cos \alpha}
$$

**Ausziehfestigkeit rechtwinklig zur Faser** *(SIA 265:2012, 6.5.3.7, (106))*

$$
f_{ax,k} = 0.52 \cdot \left(d\right)^{-0.5} \cdot \left(l_1\right)^{-0.1} \cdot \left(\rho_k\right)^{0.8} \cdot \min\left(\frac{d}{8};\ 1\right) \quad \left(d\ \text{in}\ \mathrm{mm},\ l_1\ \text{in}\ \mathrm{mm},\ \rho_k\ \text{in}\ \mathrm{kg}/\mathrm{m}^{3}\right)
$$

**Scherfestigkeit am Gewinde, unter diesem Winkel** *(SIA 265:2012, 6.5.3.6, (104))*

$$
f_{v,\alpha,d} = \frac{0.62 \cdot f_{ax,k}}{\pi \cdot \left(\sin^{2} \alpha_F + 1.2 \cdot \cos^{2} \alpha_F\right)}
$$

**Was das Gewinde einer Schraube hält, auf Ausziehen und Eindrücken** *(SIA 265:2012, 6.5.3.5, (103))*

$$
R_{ax,1,d} = \eta_w \cdot \left(n_{tot}\right)^{-0.1} \cdot \pi \cdot d \cdot l_1 \cdot f_{v,\alpha,d}
$$

### Nägel im Holz

**So tief steckt ein Nagel im Holz**

$$
s = l - t
$$

**Längs der Faser: ab 12 Durchmessern Tiefe, mit dickem Blech** *(SIA 265:2012, 6.4.2.1.1, Tabelle 22)*

$$
R_{0,d} = 161 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

**Widerstand einer Stelle: zwei Nägel, von jeder Seite einer** *(SIA 265:2012, 6.4.1.2, (98))*

$$
R_d = 2 \cdot \eta_w \cdot k_{red} \cdot R_{0,d}
$$

**In jeder Richtung zur Faser gleich** *(SIA 265:2012, 6.4.2.1.1, Tabelle 22)*

$$
R_{0,d} = 92 \cdot \left(d\right)^{1.7} \quad \left(d\ \text{in}\ \mathrm{mm}\right)
$$

### Formteil nach Datenblatt

**Was der Schuh nach unten trägt** *(SIA 265:2012, 2.2.1, (1); Tabelle 1)*

$$
R_{ab,d} = \frac{\eta_w \cdot R_{ab,k}}{1.7}
$$

**Alle Teile zusammen** *(nach Vorgabe)*

$$
R_{auf,d,ges} = 2 \cdot R_{auf,d}
$$

### Druck unter der Lagerplatte

**Was die Fläche trägt, die unter der Platte drückt** *(nach Vorgabe)*

$$
R_{P,Rd} = l_{eff} \cdot b_{eff} \cdot f_{Rd}
$$

### Kraft längs des Trägers

**Reibung unter der Lagerplatte, mit der Auflagerkraft dieser Kombination** *(nach Vorgabe)*

$$
H_{Rd} = \mu \cdot A_{Ed}
$$

### Druck an der Lagerplatte

**Festigkeit an der Lagerplatte: das Zugband quert den Druck rechtwinklig** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,L} = 0.8 \cdot f_{cd}
$$

**Was der Beton an der Lagerplatte trägt**

$$
F_{Rd} = l_P \cdot b_P \cdot f_{c,L}
$$

### Schräge Strebe

**Festigkeit der Strebe: Bewehrung quert sie schief** *(SIA 262:2025, 4.2.1.7)*

$$
f_{c,S} = 0.55 \cdot f_{cd}
$$

**So breit drückt die Strebe unten in die Stütze** *(nach Vorgabe)*

$$
a_1 = \frac{F_{Ed}}{b \cdot f_{c,S}}
$$

**Hebelarm der Last bis zur Mitte dieses Drucks** *(nach Vorgabe)*

$$
a = a_c + \frac{a_1}{2} + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}}
$$

**So hoch drückt sie am anderen Ende waagrecht** *(nach Vorgabe)*

$$
y = d - \sqrt{\left(d\right)^{2} - \frac{2 \cdot F_{Ed} \cdot a}{b \cdot f_{c,S}}}
$$

**Hebelarm der inneren Kräfte** *(nach Vorgabe)*

$$
z = d - \frac{y}{2}
$$

**Winkel der Strebe gegen die Waagrechte**

$$
\theta = \arctan\left[\frac{z}{a}\right]
$$

**Druck in der Strebe**

$$
D_{Ed} = \frac{F_{Ed}}{\sin \theta}
$$

**Dicke der Strebe an der Lagerplatte, das Zugband in der Mitte des Knotens** *(nach Vorgabe)*

$$
w_S = l_P \cdot \sin \theta + 2 \cdot \left(h - d\right) \cdot \cos \theta
$$

**Ihre Breite: im Knoten breitet sie sich 1 : 2 aus** *(nach Vorgabe)*

$$
b_S = \min\left[b;\ b_P + 2 \cdot \left(h - d\right)\right]
$$

**Was die Strebe trägt** *(SIA 262:2025, 4.2.1.7)*

$$
D_{Rd} = w_S \cdot b_S \cdot f_{c,S}
$$

**Hebelarm der Auflagerkraft bis zur Mitte der Aufhängung** *(nach Vorgabe)*

$$
a = a_c + e_h + \left(h - d\right) \cdot \frac{H_{Ed}}{F_{Ed}}
$$

### Zugband

**Zug im Zugband, dazu die Kraft längs** *(nach Vorgabe)*

$$
T_{Ed} = F_{Ed} \cdot \max\left[\frac{a}{z};\ 0.4\right] + H_{Ed}
$$

**Querschnitt des Zugbands**

$$
A_s = n \cdot \frac{\pi \cdot \left(\varnothing\right)^{2}}{4}
$$

**Was die Stäbe halten**

$$
T_{Rd} = A_s \cdot f_{yd}
$$

### Verankerung des Zugbands

**Stahlspannung im Zugband**

$$
\sigma_{sd} = \frac{T_{Ed}}{A_s}
$$

**Lichter Abstand der Stäbe**

$$
c_s = \frac{b - 2 \cdot c - n \cdot \varnothing}{n - 1}
$$

**Verankerungslänge eines geraden Stabs** *(SIA 262:2025, 5.2.5.6, (108))*

$$
l_{bd} = \max\left[50 \cdot 1.2 \cdot \varnothing \cdot \left(\frac{\sigma_{sd}}{435}\right)^{3/2} \cdot \left(\frac{25}{f_{ck}}\right)^{1/2} \cdot \left(\frac{\varnothing}{20}\right)^{1/3} \cdot \left(\frac{1.5 \cdot \varnothing}{c_d}\right)^{1/2};\ 10 \cdot \varnothing\right] \quad \left(\varnothing\ \text{in}\ \mathrm{mm},\ \sigma_{sd}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ c_d\ \text{in}\ \mathrm{mm}\right)
$$

**Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe** *(nach Vorgabe)*

$$
l_{vorh} = l_K - a_c + \frac{l_P}{2} - c
$$

**Was hinter der Aufhängung bleibt** *(nach Vorgabe)*

$$
l_T = l_S - 2 \cdot e_h
$$

### Aufhängebewehrung

**Querschnitt der Bügel, je zwei Schenkel**

$$
A_{s,h} = 2 \cdot n_h \cdot \frac{\pi \cdot \left(\varnothing_h\right)^{2}}{4}
$$

**Was die Bügel aufhängen** *(SIA 262:2025, 4.3.3.4.5)*

$$
F_{h,Rd} = A_{s,h} \cdot f_{yd}
$$

### Stäbe unten im Träger

**Zug in den Stäben unten, die Strebe im Träger unter 45°** *(nach Vorgabe)*

$$
T_{u,Ed} = F_{Ed} \cdot \cot 45^{\circ}
$$

### Verankerung der Stäbe unten

**Von der Stirne bis hinter die Aufhängung** *(nach Vorgabe)*

$$
l_u = 2 \cdot e_h - c
$$

### Druck unter der Ankerplatte

**V greift neben der Platte an und dreht an ihr**

$$
M_{Ed} = V_{Ed} \cdot e
$$

**Von den gezogenen Bolzen bis zum äusseren Ende des Drucks** *(nach Vorgabe)*

$$
D = \frac{p}{2} + r_c
$$

**Wie hoch der gedrückte Streifen ist** *(nach Vorgabe)*

$$
y = D - \sqrt{\left(D\right)^{2} - \frac{2 \cdot \left(M_{Ed} - N_{Ed} \cdot p / 2\right)}{b_c \cdot f_{cd}}}
$$

**Der Druck in ihm** *(nach Vorgabe)*

$$
C_{Ed} = b_c \cdot y \cdot f_{cd}
$$

**Zug der einen Reihe** *(nach Vorgabe)*

$$
T_{Ed} = C_{Ed} + N_{Ed}
$$

**So hoch darf er höchstens sein: bis zur Mitte der Platte** *(nach Vorgabe)*

$$
y_{max} = r_c
$$

**Was der Beton dort trägt** *(nach Vorgabe)*

$$
C_{Rd} = b_c \cdot y_{max} \cdot f_{cd}
$$

### Biegung der Ankerplatte

**Zug je Bolzen**

$$
N_{Ed,1} = \frac{T_{Ed}}{n}
$$

**Moment in der Platte am Blech, aus den Bolzen einer Seite** *(nach Vorgabe)*

$$
M_{p,Ed} = N_{Ed,1} \cdot \Sigma m
$$

### Stahl der Kopfbolzen

**Querschnitt eines Bolzens**

$$
A_s = \frac{\pi \cdot \left(d\right)^{2}}{4}
$$

**Widerstandsbeiwert des Bolzens auf Zug** *(SN EN 1992-4, 7.2.1.3, aus zweiter Hand)*

$$
\gamma_{Ms} = \max\left[1.2 \cdot \frac{f_{u,B}}{f_{y,B}};\ 1.4\right]
$$

**Was der Schaft auf Zug trägt** *(SN EN 1992-4, 7.2.1.3, aus zweiter Hand)*

$$
N_{Rd,s} = \frac{A_s \cdot f_{u,B}}{\gamma_{Ms}}
$$

**Was der Schaft auf Schub trägt** *(SIA 264:2014, 6.1.2.1, (30) und (31))*

$$
V_{Rd,s} = \frac{0.8 \cdot f_{u} \cdot A_s}{1.25}
$$

**Schub je Bolzen, auf alle verteilt** *(nach Vorgabe)*

$$
V_{Ed,1} = \frac{V_{Ed}}{2 \cdot n}
$$

**Zug und Schub zusammen, quadratisch** *(SN EN 1992-4, 7.2.3, aus zweiter Hand)*

$$
\eta_{B} = \sqrt{\left(\frac{N_{Ed,1}}{N_{Rd,s}}\right)^{2} + \left(\frac{V_{Ed,1}}{V_{Rd,s}}\right)^{2}}
$$

### Beton auf Zug

**Womit der Kopf auf den Beton drückt** *(SN EN 1992-4, 7.2.1.5, aus zweiter Hand)*

$$
A_h = \frac{\pi}{4} \cdot \left(\left(d_K\right)^{2} - \left(d\right)^{2}\right)
$$

**Bis der Kopf durch den Beton zieht** *(SN EN 1992-4, 7.2.1.5, aus zweiter Hand)*

$$
N_{Rd,p} = \frac{k_2 \cdot A_h \cdot f_{ck}}{\gamma_c}
$$

**Tiefe der Bolzen, bis unter den Kopf** *(nach Vorgabe)*

$$
h_{ef} = h - k
$$

**Der Kegel eines Bolzens allein, in N und mm** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
N^{0}_{Rk,c} = k_1 \cdot \sqrt{f_{ck}} \cdot \left(h_{ef}\right)^{1.5} \quad \left(f_{ck}\ \text{in}\ \mathrm{N}/\mathrm{mm}^{2},\ h_{ef}\ \text{in}\ \mathrm{mm}\right)
$$

**Seine Fläche an der Oberfläche** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
A^{0}_{c,N} = \left(3 \cdot h_{ef}\right)^{2}
$$

**Die Fläche aller zusammen, bis zu den Rändern des Betons** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
A_{c,N} = h_A \cdot b_A
$$

**Beiwert für einen nahen Rand** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\psi_s = \min\left[0.7 + 0.3 \cdot \frac{c}{1.5 \cdot h_{ef}};\ 1\right]
$$

**Beiwert für kurze Bolzen in dichter Bewehrung** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
\psi_{re} = \min\left[0.5 + \frac{h_{ef}}{200\,\mathrm{mm}};\ 1\right]
$$

**Bis der Beton mit den Bolzen ausbricht** *(SN EN 1992-4, 7.2.1.4, aus zweiter Hand)*

$$
N_{Rd,c} = \frac{1}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re}
$$

### Beton auf Schub

**Was der Beton vor einem Bolzen auf Schub trägt** *(SIA 264:2014, 6.1.2.1, (30) und (31))*

$$
P_{Rd,c} = \frac{0.29 \cdot \left(d\right)^{2} \cdot \sqrt{f_{ck} \cdot E_{cm}}}{1.25}
$$

**Bis die Bolzen den Beton nach hinten ausbrechen** *(SN EN 1992-4, 7.2.2.4, aus zweiter Hand)*

$$
V_{Rd,cp} = \frac{k_8}{\gamma_c} \cdot N^{0}_{Rk,c} \cdot \frac{A_{c,N}}{A^{0}_{c,N}} \cdot \psi_s \cdot \psi_{re}
$$

### Beton auf Zug und Schub

**Zug im Beton, ausgenützt**

$$
\beta_N = \frac{N_{Ed,g}}{N_{Rd,c}}
$$

**Beide zusammen, als Teil der Last, die der Beton trägt** *(SN EN 1992-4, 7.2.3, aus zweiter Hand)*

$$
\eta_{c} = \left(\left(\beta_N\right)^{1.5} + \left(\beta_V\right)^{1.5}\right)^{2/3}
$$

### Fundament

**Reibungswinkel, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
\varphi_{eff} = \arctan\left(\frac{\tan \varphi'_k}{\gamma_{\varphi}}\right)
$$

**Kohäsion, Bemessungswert** *(SIA 267:2013, 5.3.2.1, (5))*

$$
c_{eff} = \frac{c'_k}{\gamma_c}
$$

**Raumlast des Grundwassers, «Wasser»**

$$
\gamma_w = \gamma_{fl}
$$

**Raumlast des Bodens unter Auftrieb**

$$
\gamma' = \gamma_g - \gamma_w
$$

### Flüssigkeit

**Raumlast der Flüssigkeit**

$$
\gamma_{fl} = \rho_{fl} \cdot g
$$

### Grundbruch

Unter der Sohle bildet sich beim Grundbruch ein Gleitkörper, der den Boden seitlich hinaus und nach oben drückt. Die erweiterte Tragfähigkeitsformel setzt seinen Widerstand aus drei Teilen zusammen: der Kohäsion, der seitlichen Auflast neben dem Fundament und dem Gewicht des Gleitkörpers – je mit einem Tragfähigkeitsfaktor und den Korrekturen für Form, Tiefe, Lastneigung, Geländeneigung und Sohlneigung.

**Erweiterte Tragfähigkeitsformel** *(Kap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b \cdot L}{\gamma_R}
$$

**Tragfähigkeitsfaktor der seitlichen Auflast** *(Kap. 9.2.6)*

$$
N_q = e^{\pi \tan \varphi_{eff}} \cdot \tan^{2}\left(45^\circ + \frac{\varphi_{eff}}{2}\right)
$$

**Tragfähigkeitsfaktor der Kohäsion** *(Kap. 9.2.6)*

$$
N_c = \frac{N_q - 1}{\tan \varphi_{eff}}
$$

**Tragfähigkeitsfaktor des Gleitkörpergewichts** *(Kap. 9.2.6)*

$$
N_{\gamma} = 1.8 \cdot \left(N_q - 1\right) \cdot \tan \varphi_{eff}
$$

**Reichweite des Gleitkörpers** *(Kap. 9.2.10)*

$$
L_{Gl} = b \cdot \tan\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \cdot e^{\frac{\pi}{2} \tan \varphi_{eff}}
$$

**Tiefe des Gleitkörpers** *(Kap. 9.2.10)*

$$
H_{Gl} = b \cdot \frac{\cos \varphi_{eff}}{2 \cos\left(45^\circ + \frac{\varphi_{eff}}{2}\right)} \cdot e^{\frac{\pi}{180^\circ}\left(45^\circ + \frac{\varphi_{eff}}{2}\right) \tan \varphi_{eff}}
$$

**Überlagerung auf Höhe der Sohle, Grundwasser tiefer** *(Kap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t + q_{Ed}
$$

**Abstand des Grundwassers unter der Sohle** *(Kap. 9.2.8)*

$$
T = t_1 - t
$$

**Raumlast im Gleitkörper, über dem Wasser** *(Kap. 9.2.8)*

$$
\gamma_G = \gamma
$$

**Formfaktor der Kohäsion** *(Kap. 9.2.12)*

$$
s_c = 1 + \frac{b}{L} \cdot \frac{N_q}{N_c}
$$

**Formfaktor der seitlichen Auflast** *(Kap. 9.2.12)*

$$
s_q = 1 + \frac{b}{L} \cdot \tan \varphi_{eff}
$$

**Formfaktor des Gleitkörpergewichts** *(Kap. 9.2.12)*

$$
s_{\gamma} = 1 - 0.4 \cdot \frac{b}{L}
$$

**Winkel der Einbindetiefe, in Grad** *(Kap. 9.2.13)*

$$
\vartheta_t = \arctan\frac{t}{b}
$$

**Tiefenfaktor der Kohäsion** *(Kap. 9.2.13)*

$$
d_c = 1 + 0.007 \cdot \vartheta_t \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Tiefenfaktor der seitlichen Auflast** *(Kap. 9.2.13)*

$$
d_q = 1 + 0.035 \cdot \tan \varphi_{eff} \cdot \left(1 - \sin \varphi_{eff}\right)^{2} \cdot \vartheta_t \quad \left(\vartheta_t\ \text{in}\ {}^{\circ}\right)
$$

**Geländeneigungsfaktor der Kohäsion** *(Kap. 9.2.15)*

$$
g_c = 1 - \frac{\beta}{147^\circ}
$$

**Geländeneigungsfaktor der Auflast und des Gleitkörpers** *(Kap. 9.2.15)*

$$
g_q = \left(1 - 0.5 \cdot \tan \beta\right)^{5}
$$

**Sohlneigungsfaktor der Kohäsion** *(Kap. 9.2.16)*

$$
b_c = 1 - \frac{\alpha}{147^\circ}
$$

**Sohlneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.16)*

$$
b_q = e^{-0.035 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Sohlneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.16)*

$$
b_{\gamma} = e^{-0.047 \cdot \alpha \cdot \tan \varphi_{eff}} \quad \left(\alpha\ \text{in}\ {}^{\circ}\right)
$$

**Neigung der Last** *(Kap. 9.2.14)*

$$
\delta_R = \arctan\frac{T_{Ed}}{N_{Ed}}
$$

**Lastneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Lastneigungsfaktor der Kohäsion** *(Kap. 9.2.14)*

$$
i_c = i_q - \frac{1 - i_q}{N_q - 1}
$$

**Lastneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b \cdot L \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Bruchspannung in der Sohle** *(Kap. 9.2.10)*

$$
\sigma_f = c_{eff} \cdot N_c \cdot s_c \cdot d_c \cdot i_c \cdot g_c \cdot b_c + \sigma_{v,0} \cdot N_q \cdot s_q \cdot d_q \cdot i_q \cdot g_q \cdot b_q + \tfrac{1}{2} \cdot \gamma_G \cdot b \cdot N_{\gamma} \cdot s_{\gamma} \cdot d_{\gamma} \cdot i_{\gamma} \cdot g_q \cdot b_{\gamma}
$$

**Grundbruchwiderstand** *(Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b \cdot L}{\gamma_R}
$$

**Erweiterte Tragfähigkeitsformel** *(Kap. 9.2.10)*

$$
\sigma_f = c \, N_c s_c d_c i_c g_c b_c + \sigma_{v,0} \, N_q s_q d_q i_q g_q b_q + \tfrac{1}{2} \gamma_G \, b' \, N_{\gamma} s_{\gamma} d_{\gamma} i_{\gamma} g_{\gamma} b_{\gamma} \qquad N_{Rd} = \frac{\sigma_f \cdot b'}{\gamma_R}
$$

**Überlagerung auf Höhe der Sohle, Lage 2: Grundwasser auf Höhe der Sohle** *(Kap. 9.2.8)*

$$
\sigma_{v,0} = \gamma \cdot t_1 + \gamma' \cdot \left(t - t_1\right) + q_{Ed}
$$

**Raumlast im Gleitkörper, unter Wasser** *(Kap. 9.2.8)*

$$
\gamma_G = \gamma'
$$

**Wirksame Breite** *(SIA 267:2013, Figur 4)*

$$
b' = b - 2 \cdot \left|e_b\right|
$$

**Lastneigungsfaktor der seitlichen Auflast** *(Kap. 9.2.14)*

$$
i_q = \left[1 - \frac{0.5 \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Lastneigungsfaktor des Gleitkörpergewichts** *(Kap. 9.2.14)*

$$
i_{\gamma} = \left[1 - \frac{\left(0.7 - \frac{\alpha}{450^\circ}\right) \cdot T_{Ed}}{N_{Ed} + b' \cdot c_{eff} \cdot \cot \varphi_{eff}}\right]^{5}
$$

**Grundbruchwiderstand** *(Kap. 9.2.11; SIA 267:2013, 8.5.2.1, (29); 8.5.3.5)*

$$
N_{Rd} = \frac{\max\left[0;\ \sigma_f\right] \cdot b'}{\gamma_R}
$$

### Gleiten

Die Kraft T in der Sohle muss die Sohlfuge aufnehmen: drainiert durch Reibung zwischen Fundament und Boden, undrainiert durch die Scherfestigkeit des Bodens. Ein Erdwiderstand vor dem Fundament wird nicht angesetzt.

**Sohlreibungswinkel, charakteristisch** *(SIA 267:2013, 8.4.1.1, (27), (28))*

$$
\delta_k = \min\left[k_{\delta} \cdot \varphi'_k;\ 35^\circ\right]
$$

**Sohlreibungswinkel, Bemessungswert** *(SIA 267:2013, 8.5.2.2)*

$$
\delta_d = \arctan\left(\frac{\tan \delta_k}{\gamma_{\varphi}}\right)
$$

**Gleitwiderstand** *(SIA 267:2013, 8.5.2.2, (31))*

$$
T_{Rd} = \frac{N_{Ed} \cdot \tan \delta_d}{\gamma_R}
$$

### Kippen

Kippen ist ein Grenzzustand Typ 1: die Last muss so nahe bei der Mitte der Sohle stehen, dass die Fuge höchstens bis zur Achse des Fundaments klafft. Ihre Ausmitte ist darum höchstens die Grenzausmitte, die doppelte Kernweite.

**Ausmitte**

$$
e = \frac{M_S}{N_S}
$$

**Grenzausmitte: die doppelte Kernweite** *(SIA 267:2013, 8.5.3.6, (38))*

$$
e_{gr} = \frac{B}{3}
$$

### Setzung

Unter der Last drückt sich das Korngerüst des Bodens zusammen. Je Teilschicht zählt die Zusatzspannung, die von der Pressung in der Sohle in ihrer Tiefe noch ankommt, und der M\_E-Wert ihrer Schicht: was den Boden nur wieder so stark belastet, wie er schon einmal belastet war, mit dem Modul der Wiederbelastung M'\_E, was darüber hinausgeht, mit dem der Erstbelastung M\_E. Unter der untersten Schicht gilt der Baugrund als unzusammendrückbar.

**Setzung einer Teilschicht** *(Kap. 8.5)*

$$
\Delta s = \frac{\bar{J} \, q_W \, \Delta z}{M'_E} + \frac{\bar{J} \, q_E \, \Delta z}{M_E} \qquad \bar{J} = \frac{J_o + J_u}{2} \qquad s = \sum \Delta s
$$

**Abstand des Punktes K von der Ecke, längs L** *(Kap. 8.10, Bild 8.15)*

$$
x_K = 0.13 \cdot L
$$

**Abstand des Punktes K von der Ecke, längs B** *(Kap. 8.10, Bild 8.15)*

$$
y_K = 0.13 \cdot B
$$

**Einflussfaktor nach Boussinesq in der Tiefe z: die vier Rechtecke, die sich im Punkt treffen** *(Kap. 3.7, Bild 3.15; Anhang, Tabelle A1)*

$$
\begin{aligned} J &= J_E(x, y) + J_E(L - x, y) + J_E(x, B - y) + J_E(L - x, B - y) \\ J_E(a, b) &= \frac{1}{2\pi} \left[\arctan\frac{a \, b}{z \, R} + \frac{a \, b \, z}{R} \left(\frac{1}{a^2 + z^2} + \frac{1}{b^2 + z^2}\right)\right] \qquad R = \sqrt{a^2 + b^2 + z^2} \end{aligned}
$$

**Setzung aus Wiederbelastung** *(Kap. 8.5)*

$$
s_W = \sum \Delta s_W
$$

**Setzung aus Erstbelastung** *(Kap. 8.5)*

$$
s_E = \sum \Delta s_E
$$

**Setzung** *(Kap. 8.2, 8.5)*

$$
s = s_W + s_E
$$

**Abstand der Mitte vom Rand** *(Kap. 8.10)*

$$
y_M = \frac{B}{2}
$$

**Einflussfaktor des Streifens: die Eckformel, wenn die Länge a gegen unendlich geht – je Seite des Punktes zwei Rechtecke, nach beiden Richtungen längs** *(Kap. 3.5; Anhang, Tabelle A1)*

$$
\begin{aligned} \lim_{a \to \infty} \frac{a \, b}{z \, R} &= \frac{b}{z} \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(a^2 + z^2\right)} = 0 \qquad \lim_{a \to \infty} \frac{a \, b \, z}{R \left(b^2 + z^2\right)} = \frac{b \, z}{b^2 + z^2} \\ J_{E,\infty}(b) &= \lim_{a \to \infty} J_E(a, b) = \frac{1}{2\pi} \left[\arctan\frac{b}{z} + \frac{b \, z}{b^2 + z^2}\right] \\ J &= 2 \left[J_{E,\infty}(y) + J_{E,\infty}(B - y)\right] \end{aligned}
$$

### Äusserer Pfahlwiderstand

Der Pfahl gibt seine Last über den Mantel und den Fuss an den Boden ab. Am Mantel reibt er an jeder Schicht, durch die er geht; am Fuss drückt er auf die Schicht, in der er steht. Die Summe ist der charakteristische äussere Widerstand. Auf Zug trägt nur der Mantel. Der Bemessungswert folgt mit zwei Faktoren der Norm: der Umrechnungsfaktor η\_a sagt, wie verlässlich der Widerstand bestimmt ist – aus einer Berechnung am wenigsten, aus einem statischen Versuch am meisten –, der Widerstandsbeiwert γ\_M,a deckt die Streuung des Bodens und der Ausführung.

**Umfang des Pfahls**

$$
U = \pi \cdot D
$$

**Wirksame Spannung aus dem Gewicht des Bodens darüber, je Schicht über dem Grundwasser mit γ, darunter mit γ\_g** *(Kap. 12.5)*

$$
\sigma'_v(z) = \sum \gamma_i \, t_i - u(z) \qquad u(z) = \gamma_w \cdot \max\left(0;\ z - t_w\right)
$$

**Mantelreibung drainiert, σ'\_v in der Mitte des Stücks** *(Kap. 12.5)*

$$
q_{s,k} = K \cdot \sigma'_v \cdot \tan\delta \qquad \delta = k_{\delta} \cdot \varphi'_k
$$

**Mantelwiderstand** *(Kap. 12.5; SIA 267:2013, 9.4.4.1.1)*

$$
R_{s,k} = U \cdot \sum h \, q_{s,k}
$$

**Fläche des Fusses**

$$
A_b = \frac{\pi \cdot D^{2}}{4}
$$

**Reibungswinkel für örtliches Abscheren** *(Kap. 9.2.7, 12.5)*

$$
\varphi^{*} = \tfrac{2}{3} \cdot \varphi'_{k,3}
$$

**Kohäsion für örtliches Abscheren** *(Kap. 9.2.7, 12.5)*

$$
c^{*} = \tfrac{2}{3} \cdot c'_{k,3}
$$

**Einbindung in die Schicht am Fuss** *(Kap. 12.4, Bild 12.3)*

$$
h = z_F - z_{o,3}
$$

**Form- und Tiefenfaktor, abgelesen nach φ'\_k und h/D** *(Kap. 12.5, Bild 12.4)*

$$
X = X\left(\varphi'_{k,3}, \tfrac{h}{D}\right)
$$

**Wirksame Spannung am Fuss** *(Kap. 12.5)*

$$
\sigma'_{v,F} = \sum \gamma_i \, t_i - u
$$

**Spitzendruck, drainiert** *(Kap. 12.5, Bild 12.4)*

$$
q_{b,k} = \left(c^{*} \cdot N_c + \sigma'_{v,F} \cdot N_q\right) \cdot X
$$

**Spitzenwiderstand** *(Kap. 12.5, Bild 12.4; SIA 267:2013, 9.4.4.1.1)*

$$
R_{b,k} = A_b \cdot q_{b,k}
$$

**Äusserer Widerstand auf Druck, charakteristisch** *(SIA 267:2013, 9.4.4.1.1, (41); 9.4.4.1.6)*

$$
R_{a,k} = R_{b,k} + R_{s,k}
$$

**Äusserer Widerstand auf Zug, charakteristisch: nur der Mantel** *(SIA 267:2013, 9.4.4.1.1)*

$$
R_{a,k,Z} = R_{s,k}
$$

**Äusserer Widerstand auf Druck, Bemessungswert** *(SIA 267:2013, 9.5.2.2.1, (42))*

$$
R_{a,d} = \frac{\eta_a \cdot R_{a,k}}{\gamma_{M,a}}
$$

### Innerer Pfahlwiderstand

Der Pfahl selbst muss die Kraft tragen, die er an den Boden abgibt. Sein Querschnitt trägt sie nach SIA 262: ganz gestaucht oder ganz gedehnt, jeder Werkstoff mit seinem Gesetz und bis zu seiner Grenze. Ganz gedrückt darf der Beton nur bis −ε\_c1d gestaucht werden, und der Stahl darin nicht weiter. Der Umrechnungsfaktor η\_i deckt, was die Herstellung im Boden dem Querschnitt antun kann, ohne dass man es sieht: Fehlstellen im Beton, verschobene Bewehrung.

**Fläche der Längsbewehrung**

$$
A_s = n \cdot \frac{\pi \cdot \varnothing_l^{2}}{4}
$$

**Radius des Kreises, auf dem die Längsstäbe liegen**

$$
r_s = \frac{D}{2} - c - \varnothing_w - \frac{\varnothing_l}{2}
$$

**Materialwiderstand auf Druck: Beton ohne die Stäbe, dazu die Stäbe** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d} = \left(A_c - A_s\right) \cdot \sigma_c + A_s \cdot \sigma_s
$$

**Materialwiderstand auf Zug: nur der Stahl** *(SIA 267:2013, 9.5.2.4.2)*

$$
R_{mat,d,Z} = A_s \cdot \sigma_s
$$

**Innerer Widerstand auf Druck, Bemessungswert** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
R_{i,d} = \eta_i \cdot R_{mat,d}
$$

### Pfahlsteifigkeit

Der Pfahl steht im Boden wie ein Stab auf Federn. Längs halten ihn die Reibung am Mantel und der Druck am Fuss, quer drückt er gegen den Boden neben sich. Wie stark die Federn sind, folgt aus dem Steifemodul der Schichten: am Mantel und am Fuss nach Cassan, quer nach der Norm. Die Federn am Kopf – wie weit er sich unter einer Last setzt, verschiebt und dreht – braucht das Modell des Tragwerks darüber; sie gelten mit dem charakteristischen Modul. Für die Schnittkräfte rechnet die Norm mit einem kleineren: in weicherem Boden weicht der Pfahl weiter aus und biegt sich stärker.

**Dehnsteifigkeit des Pfahls**

$$
EA = E_{cm} \cdot \frac{\pi \cdot D^{2}}{4}
$$

**Biegesteifigkeit des Pfahls**

$$
EI = E_{cm} \cdot \frac{\pi \cdot D^{4}}{64}
$$

**Feder am Mantel je Meter Pfahl, für Bohrpfähle** *(Kap. 12.8, Bild 12.9)*

$$
k_l = B \cdot \pi \cdot D \qquad B = 0.42 \cdot E_{s,k}
$$

**Bettung quer, je Meter Pfahl** *(SIA 267:2013, 9.5.4.5, (53))*

$$
k_s = \frac{E_{s,k}}{D} \qquad k_s \cdot D = E_{s,k}
$$

**Bettung quer nahe dem Terrain abgemindert, z ab Terrain** *(SIA 267:2013, 9.5.4.5)*

$$
k_s(z) = k_s \cdot \min\left(1;\ \frac{z}{t_{red}}\right)
$$

**Feder am Fuss, in Schicht 3: A\_b · R / D mit R E\_s,k** *(Kap. 12.8, Bild 12.9)*

$$
K_b = \frac{\pi \cdot D \cdot 4.5 \cdot E_{s,k,3}}{4}
$$

**Gebetteter Stab: längs die Setzung w, quer die Verschiebung y** *(Kap. 12.8, Bild 12.9; Kap. 12.10, Bild 12.14)*

$$
EA \cdot w'' = k_l \cdot w \qquad EI \cdot y'''' = -k_s \cdot D \cdot y
$$

**Längsfeder auf Druck** *(Kap. 12.8, Bild 12.9)*

$$
k_v = \frac{1\,\mathrm{MN}}{w_0}
$$

**Querfeder, Kopf frei drehbar** *(Kap. 12.10, Bild 12.14)*

$$
k_h = \frac{1\,\mathrm{MN}}{y_0}
$$

**Querfeder, Kopf eingespannt** *(Kap. 12.10, Bild 12.14)*

$$
K_{HH} = \frac{1\,\mathrm{MN}}{y_{0,E}}
$$

**Kopplung: das Moment am eingespannten Kopf je Verschiebung** *(Kap. 12.10, Bild 12.14)*

$$
K_{HM} = \frac{M_{0,E}}{y_{0,E}}
$$

**Drehfeder, Kopf nicht verschoben: aus k\_h = K\_HH − K\_HM² / K\_MM**

$$
K_{MM} = \frac{K_{HM}^{2}}{K_{HH} - k_h}
$$

**Steifemodul der Tragsicherheit: hier führt zu wenig Steifigkeit zum Versagen** *(SIA 267:2013, 5.3.2.5)*

$$
E_{s,d} = \frac{E_{s,k}}{\gamma_E} \qquad \gamma_E = 1.5
$$

### Äusserer Pfahlwiderstand quer

Quer zur Achse hält den Pfahl der Boden neben ihm. Gibt der Boden nach, dreht oder verschiebt sich der ganze Pfahl, oder er knickt in einem Gelenk, wo das Moment so gross wird, wie er tragen kann. Die Querkraft, bei der das zuerst geschieht, ist der charakteristische Widerstand quer; der Bemessungswert folgt wie längs mit η\_a und γ\_M,a. Dazu darf der Pfahl den Boden nirgends stärker drücken, als dieser hält: die Bettungskraft aus der Steifigkeit gegen den Erdwiderstand, in jeder Tiefe.

**Erddruck drainiert, vorne passiv und hinten aktiv: wirksame Spannungen, ohne Reibung am Pfahl** *(Kap. 9.3.5)*

$$
e_p = K_p \cdot \sigma'_v + 2 \cdot c' \cdot \sqrt{K_p} \qquad e_a = \frac{\sigma'_v}{K_p} - \frac{2 \cdot c'}{\sqrt{K_p}} \qquad K_p = \frac{1 + \sin\varphi'}{1 - \sin\varphi'}
$$

**Erdwiderstand je Meter Pfahl: vor dem schmalen Pfahl auf der dreifachen Breite** *(Kap. 10.8)*

$$
p_{E,k} = b' \cdot \left(e_p - \max\left(0;\ e_a\right)\right) \qquad b' = 3 \cdot D
$$

**Frei drehbarer Kopf: der ganze Pfahl um s\_r gedreht, oder ein Gelenk in s\_h; s ab Kopf, e = M\_Ed / H\_Ed** *(SIA 267:2013, 9.4.4.2.2)*

$$
H \cdot \left|s_r + e\right| = \int_0^L p_{E,k} \cdot \left|s - s_r\right| ds \qquad H \cdot \left|s_h + e\right| = M_R + \int_0^{s_h} p_{E,k} \cdot \left(s_h - s\right) ds
$$

**Der ganze Pfahl verschoben** *(SIA 267:2013, 9.4.4.2.2)*

$$
H = \int_0^L p_{E,k}\, ds
$$

**Erdwiderstand dort, Bemessungswert** *(SIA 267:2013, 9.5.2.3.1, (49))*

$$
p_{E,d} = \frac{\eta_{a,tr} \cdot p_{E,k}}{\gamma_{M,a}}
$$

### Innerer Pfahlwiderstand quer

Quer belastet biegt sich der Pfahl: in jeder Tiefe wirken ein Moment und eine Querkraft, so wie die Steifigkeit sie gerechnet hat. Der Querschnitt muss beide tragen – das Moment zusammen mit der Normalkraft in derselben Tiefe, die Querkraft im Beton mit der Wendel oder im Stahl des Tragglieds. Beide Widerstände mindert η\_i, wie längs.

**Statische Höhe: bis zum Schwerpunkt der Stäbe in der gezogenen Hälfte** *(SIA 262:2025, 4.3.3.4.2)*

$$
d = \frac{D}{2} + \frac{2 \cdot r_s}{\pi}
$$

**Hebelarm der inneren Kräfte** *(SIA 262:2025, 4.3.3.4.2)*

$$
z = 0.9 \cdot d
$$

**Breite des Stegs: die Sehne des Kreises auf der Höhe des Druckgurts, die kleinste zwischen den Gurten**

$$
b_w = 2 \cdot \sqrt{\left(\frac{D}{2}\right)^{2} - \left(\frac{D}{2} - d + z\right)^{2}}
$$

**Querschnitt der Wendel: sie kreuzt den Schnitt zweimal**

$$
A_{sw} = 2 \cdot \frac{\pi \cdot \varnothing_w^{2}}{4}
$$

**Widerstand der Wendel: 70 % senkrechter Bügel** *(SIA 262:2025, 4.3.3.4.3, (45); 4.3.3.4.4)*

$$
V_{Rd,s} = 0.7 \cdot \frac{A_{sw}}{s_w} \cdot z \cdot f_{yd} \cdot \cot \alpha
$$

**Widerstand der Druckdiagonalen** *(SIA 262:2025, 4.3.3.4.6, (47))*

$$
V_{Rd,c} = b_w \cdot z \cdot k_c \cdot f_{cd} \cdot \sin \alpha \cdot \cos \alpha
$$

**Querkraftwiderstand** *(SIA 267:2013, 9.5.2.4.1, (50))*

$$
V_{Rd} = \eta_i \cdot \min\left[V_{Rd,s};\ V_{Rd,c}\right]
$$

**Längszugkraft aus der Querkraft, je zur Hälfte an beiden Gurten: ein Zug in der Achse** *(SIA 262:2025, 4.3.3.4.11, (51))*

$$
F_{tVd} = \left|V\right| \cdot \cot \alpha
$$

**Normalkraft, mit der der Querschnitt biegt**

$$
N_V = N - F_{tVd}
$$

### Erddruck

**Ruhedruckbeiwert für normal konsolidierten Boden** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}
$$

**Waagrecht und lotrecht** *(Kap. 9.3.13)*

$$
K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)
$$

**Spannungen im Boden** *(Kap. 9.3.12, 9.3.16)*

$$
\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), \quad \sigma'_v = \sigma_v - u
$$

**Ruhedruck** *(SIA 261:2020, 4.3.2.4, Gl. (5))*

$$
e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot \tan(\delta - \alpha)
$$

**Kraft und Angriffspunkt je Meter Wand**

$$
E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z \,\mathrm{d}z
$$

**Erddruck waagrecht** *(SIA 260:2013, Tabelle 1)*

$$
E_{h,d} = \gamma_{G,Q} \cdot (E_{h,G,k} + E_{h,Q,k})
$$

**Wasserdruck waagrecht** *(SIA 260:2013, Tabelle 1)*

$$
W_{h,d} = \gamma_W \cdot W_{h,k}
$$

**Erdwiderstand nach Coulomb** *(Kap. 9.3.13)*

$$
K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Keil mit ebener Gleitfläche** *(Kap. 14.5)*

$$
d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, \quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot \tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}
$$

**Erdwiderstand des Keils** *(Kap. 14.5)*

$$
E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot \cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min
$$

**Erdwiderstand** *(SIA 261:2020, 4.3.2.5, Gl. (6), (7))*

$$
e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot \sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)
$$

**Erdwiderstand waagrecht** *(SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14))*

$$
R_{h,d} = \frac{E_{ph,G,k}}{\gamma_M}
$$

### Stützmauer

**Breite der Sohle**

$$
B = l_V + d_u + l_H
$$

**Raumlast des Stahlbetons**

$$
\gamma_c = \rho_{sb} \cdot g
$$

**Gewicht der Wand**

$$
G_W = \gamma_c \cdot \frac{d_o + d_u}{2} \cdot \left(H - h_F\right)
$$

**Gewicht der Fussplatte**

$$
G_F = \gamma_c \cdot B \cdot h_F
$$

**Aktiver Erddruck nach Coulomb** *(Kap. 9.3.13)*

$$
K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) \cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}
$$

**Aktiver Erddruck** *(SIA 261:2020, 4.3.2.3, Gl. (3), (4))*

$$
e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot \sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)
$$

**Erhöht aktiv, je Komponente** *(nach Vorgabe, nicht nachgeschlagen)*

$$
e = e_a + \mu \cdot (e_0 - e_a)
$$

**Summe an der Sohle**

$$
N = \sum \gamma \cdot N_k, \quad T = \sum \gamma \cdot T_k, \quad M = \sum \gamma \cdot M_k
$$

**Grösste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{max} = \frac{N_S}{B} + \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Kleinste Pressung** *(SIA 267:2013, 8.4.4.5; Kap. 11.4)*

$$
\sigma_{min} = \frac{N_S}{B} - \frac{6 \cdot \left|M_S\right|}{B^{2}}
$$

**Relative Steifigkeit** *(Kap. 11.3)*

$$
K = \frac{1}{12} \cdot \frac{E_{cm}}{M_E} \cdot \left(\frac{h_F}{B}\right)^{3}
$$

**Breite der Sohle**

$$
B = a_V + d_o + a_H
$$

**Raumlast des unbewehrten Betons**

$$
\gamma_c = \rho_c \cdot g
$$

**Gewicht der Mauer**

$$
G_M = \gamma_c \cdot \frac{d_o + B}{2} \cdot H
$$

### Resultierende im Kern

**Kernweite** *(Kap. 11.4)*

$$
e_K = \frac{B}{6}
$$

### Biegung

**Statische Höhe**

$$
d = d_u - c_W - \frac{\varnothing_{W,h}}{2}
$$

**Bewehrung je Meter**

$$
a_{s,W,h} = \frac{\pi \cdot \varnothing_{W,h}^{2}}{4 \cdot s_{W,h}}
$$

**Zugkraft der fliessenden Bewehrung**

$$
F_s = a_{s,W,h} \cdot f_{yd}
$$

**Tiefe des Spannungsblocks, je Meter** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
a = \frac{F_s}{f_{cd}}
$$

**Druckzonenhöhe** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
x = \frac{a}{0.85}
$$

**Innerer Hebelarm**

$$
z = d - \frac{a}{2}
$$

**Biegewiderstand** *(SIA 262:2025, 4.2.1.5, Figur 12)*

$$
M_{Rd} = F_s \cdot z
$$

### Querkraft

**Dehnung der Bewehrung** *(SIA 262:2025, 4.3.3.2.2, (39); 4.3.3.2.6)*

$$
\varepsilon_v = \frac{f_{yd}}{E_s} \cdot \frac{m_{Ed}}{m_{Rd}}
$$

**Querkraftwiderstand** *(SIA 262:2025, 4.3.3.2.1, (35))*

$$
v_{Rd} = k_d \cdot \tau_{cd} \cdot d
$$

### Druckzonenhöhe

**Grenze der bezogenen Druckzonenhöhe** *(SIA 262:2025, 4.1.4.2.5)*

$$
\left(x/d\right)_{max} = k \cdot \frac{435\,\mathrm{N/mm^2}}{f_{yd}}
$$

### Sprödes Versagen

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot d_u/3} \quad \left(d_u\ \text{in}\ \mathrm{m}\right)
$$

**Wirksame Zugfestigkeit** *(SIA 262:2025, 4.4.1.3, (99))*

$$
f_{ct,eff} = k_t \cdot f_{ctm}
$$

**Rissmoment, je Meter** *(SIA 262:2025, 4.3.1.2)*

$$
M_{r} = f_{ct,eff} \cdot \frac{d_u^{2}}{6}
$$

### Mindestbewehrung gegen Risse

**Rissaktive Dicke, höchstens 0.5 m** *(SIA 262:2025, 4.4.2.3.7)*

$$
h_{eff} = \min\left[d_u;\ 0.5\,\mathrm{m}\right]
$$

**Beiwert für die Plattendicke** *(SIA 262:2025, 4.4.1.3, (100))*

$$
k_t = \frac{1}{1 + 0.5 \cdot h_{eff}} \quad \left(h_{eff}\ \text{in}\ \mathrm{m}\right)
$$

**Risskraft der gezogenen Hälfte, je Meter** *(SIA 262:2025, 4.4.2.3.7)*

$$
n_r = \frac{h_{eff}}{2} \cdot f_{ct,eff}
$$

**Was die Bewehrung unter der zulässigen Spannung trägt**

$$
n_s = a_{s,W,h} \cdot \sigma_{s,adm}
$$

### Exzentrischer Druck in der Mauer

**Dicke der Mauer in der Fuge**

$$
d = d_o + \left(a_V + a_H\right) \cdot \frac{z}{H}
$$

**Ausmitte in der Fuge**

$$
e = \frac{M_{Ed}}{N_{Ed}}
$$

**Druckfestigkeit des unbewehrten Betons** *(SIA 262:2025, 5.5.1.2)*

$$
f_{cd,red} = 0.8 \cdot f_{cd}
$$

**Grösste Ausmitte, die der Beton trägt** *(SIA 262:2025, 5.5.1.3)*

$$
e_{Rd} = \frac{d}{2} \cdot \left(1 - \frac{N_{Ed}}{d \cdot f_{cd,red}}\right)
$$

### Klaffende Fuge in der Mauer

**Grenze der Ausmitte im Gebrauch**

$$
e_{max} = \frac{d}{3}
$$

### Abscheren in der Mauer

**Gedrückte Breite der Fuge** *(SIA 262:2025, 5.5.1.3)*

$$
d_c = d - 2 \cdot \left|e\right|
$$

**Druck in der Fuge, hier positiv**

$$
\sigma_d = \frac{N_{Ed}}{d_c}
$$

**Schubfestigkeit der Fuge** *(SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11)*

$$
\tau_{cd,red} = \min\left(k_{c\tau} \cdot \tau_{cd} + k_{c\sigma} \cdot \sigma_d;\; 0.30 \cdot 0.5 \cdot f_{cd}\right)
$$

**Widerstand gegen Abscheren**

$$
V_{Rd} = \tau_{cd,red} \cdot d_c
$$

### Erdbeben

Getrennte Teile des Kerns verbinden nur die Decken: jeder biegt sich um seinen eigenen Schwerpunkt, und ihre Trägheitsmomente werden addiert, ohne Steiner-Anteil zwischen ihnen. Innerhalb eines Teils bleibt er – seine Wände sind fest verbunden und biegen sich gemeinsam.

Das Beben wird durch waagrechte Kräfte ersetzt: je Hauptrichtung eine Ersatzkraft aus dem Bemessungsspektrum bei der Grundschwingzeit, verteilt auf die Geschosse nach Höhe und Gewicht. Der Kern trägt sie als Kragarm, eingespannt am Fuss, in jedem Geschoss mit dessen Biegesteifigkeit; getrennte Teile am Fuss je nach ihrem Anteil daran.

**Trägheitsmomente des Kerns, je Teil um seinen Schwerpunkt** *(nach Vorgabe, nicht nachgeschlagen)*

$$
I_y = \sum_k I_{y,k} \qquad I_z = \sum_k I_{z,k} \qquad I_{yz} = \sum_k I_{yz,k}
$$

**Gewicht und Höhe eines Geschosses** *(SIA 261:2020, 16.5.2.3)*

$$
W_i = G_{k,i} + \psi_{2,i} \cdot Q_{k,i} \qquad z_i = \sum_{j \le i} h_j
$$

**Gewicht des Gebäudes** *(SIA 261:2020, 16.5.2.4)*

$$
\sum W = \sum_i W_i
$$

**Biegesteifigkeit des Kerns in einem Geschoss** *(SIA 261:2020, 16.5.5.2; nach Vorgabe, nicht nachgeschlagen)*

$$
EI_i = \eta_{EI,i} \cdot E_{cm,i} \cdot I_i
$$

**Auslenkung des Dachs aus einem Geschoss – nach dem Arbeitssatz, M aus den Gewichten, a aus einer Kraft 1 am Dach** *(SIA 261:2020, 16.5.2.3, (40); nach Vorgabe, nicht nachgeschlagen)*

$$
\Delta u_i = \frac{h_i}{6 \cdot EI_i} \cdot \left(M_{u,i} \cdot (2 \cdot a_{u,i} + a_{o,i}) + M_{o,i} \cdot (a_{u,i} + 2 \cdot a_{o,i})\right) \qquad a = H - z
$$

**Auslenkung des Dachs, die Gewichte waagrecht in x auf den Kern** *(SIA 261:2020, 16.5.2.3, (40); nach Vorgabe, nicht nachgeschlagen)*

$$
u_x = \sum_i \Delta u_i
$$

**Grundschwingzeit in x** *(SIA 261:2020, 16.5.2.3, (40))*

$$
T_{1,x} = 2 \cdot \sqrt{u_x} \quad \left(u_x\ \text{in}\ \mathrm{m}\right)
$$

**Bemessungsspektrum bei T₁ in x** *(SIA 261:2020, 16.2.4.1, (32))*

$$
S_{d,x} = 2.5 \cdot \gamma_f \cdot \frac{a_{gd}}{g} \cdot \frac{S}{q_x}
$$

**Ersatzkraft in x** *(SIA 261:2020, 16.5.2.4, (41))*

$$
F_{d,x} = S_{d,x} \cdot \sum W
$$

**Verteilung auf die Geschosse** *(SIA 261:2020, 16.5.2.5, (42))*

$$
F_{d,i} = \frac{z_i \cdot W_i}{\sum_j z_j \cdot W_j} \cdot F_d
$$

**Kippmoment am Fuss in x**

$$
M_{0,x} = \sum_i F_{d,i} \cdot z_i
$$

**Grenze der Grundschwingzeit** *(SIA 261:2020, 16.5.2.1, (39))*

$$
T_{1,max} = 4 \cdot T_C
$$

## Nachweise

### Decke über EG

**Angaben zur Platte**

$$
\text{Beton C30/37} \qquad \text{Betonstahl B500B} \qquad h = 300\,\mathrm{mm} \qquad b_x = 1000\,\mathrm{mm}
$$

**Bewehrung von oben nach unten**

| Lage | Richtung | Bewehrung | $A_s\ [\mathrm{mm}^2]$ | Höhe ab UK [mm] |
| :--- | :--- | :--- | ---: | ---: |
| Überdeckung oben | – | $35\,\mathrm{mm}$ | – | – |
| 4. Lage | y | $\varnothing 12@150$ | $754$ | $259$ |
| 3. Lage | x | $\varnothing 12@150$ | $754$ | $247$ |
| 2. Lage | x | $\varnothing 18@150 + \varnothing 12@150$ | $2450$ | $56 / 59$ |
| 1. Lage | y | $\varnothing 12@150$ | $754$ | $41$ |
| Überdeckung unten | – | $35\,\mathrm{mm}$ | – | – |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Biegung und Normalkraft | Feld | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = 230.6\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.31$ |
| Biegung und Normalkraft | Feld mit Druck | $M_{Rd,x}(N_{Ed} = -300\,\mathrm{kN}) = 248.5\,\mathrm{kNm}$ | $M_{Ed,x} = 100.0\,\mathrm{kNm}$ | $2.48$ |
| Biegung und Normalkraft | Stütze | $M_{Rd,x}(N_{Ed} = 0\,\mathrm{kN}) = -78.3\,\mathrm{kNm}$ | $M_{Ed,x} = -50.0\,\mathrm{kNm}$ | $1.57$ |
| Verformung | Feld | $w_{max} = 17.1\,\mathrm{mm}$ | $w_{eff} = 14.6\,\mathrm{mm}$ | $1.17$ |
| Konstruktive Regeln | Lichter Abstand 2. Lage | $a_{2,x} = 60.0\,\mathrm{mm}$ | $a_{min,2,x} = 32.0\,\mathrm{mm}$ | $1.88$ |

> **Hinweis:** Risse: Zwängung Normalkraft – 3. Lage: nicht erfüllt (α\_eff = 0.996), ausgeschaltet. N\_s,adm = 754 mm² · 500 N/mm² = 377.0 kN \< N\_Riss = 378.3 kN.

> **Hinweis:** Sprödes Versagen unter Zug – 3. Lage: nicht erfüllt (α\_eff = 0.87), ausgeschaltet. N\_Rd = 754 mm² · 435 N/mm² = 327.8 kN \< N\_Riss = 378.3 kN.

**Kennzahlen**

| Kennzahl | Zeichen | Wert |
| :--- | :--- | ---: |
| Bewehrungsmass | $\mu_s$ | $123\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Höhe der Distanzhalter | $h_{Dist}$ | $176\,\mathrm{mm}$ |
| Vergrösserungsfaktor, Zug unten | $\omega_w$ | $4.18$ |
| Vergrösserungsfaktor, Zug oben | $\omega_w'$ | $7.86$ |
| Momentenwiderstand, Zug unten | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6\,\mathrm{kNm}$ |
| Momentenwiderstand, Zug oben | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3\,\mathrm{kNm}$ |
| Zugwiderstand | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8\,\mathrm{kN}$ |
| Druckwiderstand | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000\,\mathrm{kN}$ |
| Bezogene Druckzonenhöhe, Zug unten | $\left(x/d\right)^{+}$ | $0.258$ |
| Bezogene Druckzonenhöhe, Zug oben | $\left(x/d\right)^{-}$ | $0.078$ |
| Querkraftwiderstand ohne Bügel, grösster | $V_{Rd,max}$ | $266.3\,\mathrm{kN}/\mathrm{m}$ |
| Querkraftwiderstand ohne Bügel, kleinster bei elastischer Bewehrung | $V_{Rd,min}$ | $162.9\,\mathrm{kN}/\mathrm{m}$ |

### Unterzug

**Angaben zum Querschnitt**

$$
\text{C30/37} \qquad A = 180000\,\mathrm{mm}^2 \qquad y_S = 150.0\,\mathrm{mm} \qquad z_S = 300.0\,\mathrm{mm}
$$

**Bewehrung und Schubwände**

| Element | Bewehrung | Stahl |
| :--- | :--- | :--- |
| Linie 1 | $4 \varnothing 20$ | B500B |
| Linie 2 | $2 \varnothing 12$ | B500B |
| Wand 1 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Wand 2 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Wand 3 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |
| Wand 4 | $b_w = 100,\ 1 \times \varnothing 10\ @\ 150$ | B500B |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Querkraft und Torsion | Feld | $V_{Rd} = 197.2\,\mathrm{kN}$ | $V_{Ed} = 112.5\,\mathrm{kN}$ | $1.75$ |
| Querkraft und Torsion | GZT, L2 bei x = 6.00 m | $V_{Rd} = 197.2\,\mathrm{kN}$ | $V_{Ed} = 49.8\,\mathrm{kN}$ | $3.96$ |
| Biegung und Normalkraft | Feld | $M_{Rd} = 201.1\,\mathrm{kNm}$ | $M_{Ed} = 150.6\,\mathrm{kNm}$ | $1.34$ |
| Biegung und Normalkraft | GZT, L2 bei x = 2.99 m | $M_{Rd} = 277.7\,\mathrm{kNm}$ | $M_{Ed} = 150.1\,\mathrm{kNm}$ | $1.85$ |
| Risse: Quasi-ständige Lastfälle | Quasi-ständig, L2 bei x = 3.04 m | $\sigma_{s,adm} = 500\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_s = 169\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.96$ |

**Kennzahlen**

| Kennzahl | Zeichen | Wert |
| :--- | :--- | ---: |
| Bewehrungsmass | $\mu_s$ | $65\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Momentenwiderstand, Zug unten | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7\,\mathrm{kNm}$ |
| Momentenwiderstand, Zug oben | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2\,\mathrm{kNm}$ |
| Momentenwiderstand, Zug links | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4\,\mathrm{kNm}$ |
| Momentenwiderstand, Zug rechts | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4\,\mathrm{kNm}$ |
| Zugwiderstand | $N_{Rd}^{+}$ | $644.7\,\mathrm{kN}$ |
| Druckwiderstand | $N_{Rd}^{-}$ | $-4163.5\,\mathrm{kN}$ |
| Bezogene Druckzonenhöhe, Zug unten | $\left(x/d\right)_{y}^{+}$ | $0.167$ |
| Bezogene Druckzonenhöhe, Zug oben | $\left(x/d\right)_{y}^{-}$ | $0.079$ |
| Bezogene Druckzonenhöhe, Zug links | $\left(x/d\right)_{z}^{+}$ | $0.317$ |
| Bezogene Druckzonenhöhe, Zug rechts | $\left(x/d\right)_{z}^{-}$ | $0.317$ |
| Querkraftwiderstand in z | $V_{z,Rd}$ | $394.3\,\mathrm{kN}$ |
| Querkraftwiderstand in y | $V_{y,Rd}$ | $157.7\,\mathrm{kN}$ |
| Torsionswiderstand | $T_{Rd}$ | $78.9\,\mathrm{kNm}$ |

### Kern aus vier Wänden

Kein Nachweis geführt.

**Kennzahlen**

| Kennzahl | Zeichen | Wert |
| :--- | :--- | ---: |
| Bewehrungsmass | $\mu_s$ | $48\,\mathrm{kg}/\mathrm{m}^{3}$ |
| Momentenwiderstand, Zug unten | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6\,\mathrm{kNm}$ |
| Momentenwiderstand, Zug oben | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6\,\mathrm{kNm}$ |
| Momentenwiderstand, Zug links | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7\,\mathrm{kNm}$ |
| Momentenwiderstand, Zug rechts | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7\,\mathrm{kNm}$ |
| Zugwiderstand | $N_{Rd}^{+}$ | $13375\,\mathrm{kN}$ |
| Druckwiderstand | $N_{Rd}^{-}$ | $-111689.7\,\mathrm{kN}$ |
| Bezogene Druckzonenhöhe, Zug unten | $\left(x/d\right)_{y}^{+}$ | $0.023$ |
| Bezogene Druckzonenhöhe, Zug oben | $\left(x/d\right)_{y}^{-}$ | $0.023$ |
| Bezogene Druckzonenhöhe, Zug links | $\left(x/d\right)_{z}^{+}$ | $0.021$ |
| Bezogene Druckzonenhöhe, Zug rechts | $\left(x/d\right)_{z}^{-}$ | $0.021$ |

### Halle mit Satteldach

**Kennzahlen**

| Kennzahl | Zeichen | Wert |
| :--- | :--- | ---: |
| Schneelast auf dem Gelände | $s_k$ | $1.58\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Schnee: Dach links | $q_{k,1}$ | $1.26\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Schnee: Dach rechts | $q_{k,2}$ | $0.63\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Reduktionsbeiwert, selten | $\psi_0$ | $0.9$ |
| Reduktionsbeiwert, häufig | $\psi_1$ | $0.58$ |
| Reduktionsbeiwert, quasi-ständig | $\psi_2$ | $0$ |
| Staudruck des Winds | $q_p$ | $0.9\,\mathrm{kN}/\mathrm{m}^{2}$ |
| Wind quer | $Q_{k,1}$ | $194.9\,\mathrm{kN}$ |
| Wind längs | $Q_{k,2}$ | $83.7\,\mathrm{kN}$ |
| Wind lotrecht | $Q_{k,3}$ | $-174.6\,\mathrm{kN}$ |

### Träger an Stütze

**Angaben zur Verbindung**

$$
t = 10\,\mathrm{mm} \qquad a = 7\,\mathrm{mm} \qquad g = 10\,\mathrm{mm} \qquad e_T = 40\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Schrauben [kNm] | M an der Naht [kNm] |
| :--- | ---: | ---: | ---: | ---: |
| GZT | $100.0$ | $0.0$ | $5.00$ | $5.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Abscheren der Schrauben | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 53.4\,\mathrm{kN}$ | $1.76$ |
| Lochleibung | GZT | $1 = 1$ | $\eta_w = 0.556$ | $1.80$ |
| Riss durch die Löcher | GZT | $V_{Rd,p,v} = 284.1\,\mathrm{kN}$ | $V_{Ed} = 100.0\,\mathrm{kN}$ | $2.84$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 114.6\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.95$ |
| Kehlnaht | GZT | $F_{w,Rd} = 1714\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 451\,\mathrm{N}/\mathrm{mm}$ | $3.80$ |

### Zugstab am Schlitzblech

**Angaben zur Verbindung**

$$
b = 160\,\mathrm{mm} \qquad h = 240\,\mathrm{mm} \qquad n_1 = 3 \qquad n_2 = 4 \qquad a_1 = 85\,\mathrm{mm} \qquad a_2 = 50\,\mathrm{mm} \qquad a_3 = 85\,\mathrm{mm} \qquad t = 8\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Stiften [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $110.0$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Stabdübel im Holz | GZT | $R_d = 11.12\,\mathrm{kN}$ | $F_{Ed} = 9.17\,\mathrm{kN}$ | $1.21$ |
| Holz im Anschluss | GZT | $R_{v,d} = 146.9\,\mathrm{kN}$ | $N_{Ed} = 110.0\,\mathrm{kN}$ | $1.34$ |
| Querzug im Holz | GZT | – | – | – |
| Lochleibung | GZT | $F_{b,Rd,p,x} = 94.0\,\mathrm{kN}$ | $F_{x,Ed} = 9.2\,\mathrm{kN}$ | $10.25$ |
| Riss durch die Löcher | GZT | $N_{Rd,net} = 414.2\,\mathrm{kN}$ | $N_{Ed} = 110.0\,\mathrm{kN}$ | $3.77$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 76.4\,\mathrm{N}/\mathrm{mm}^{2}$ | $4.43$ |

> **Hinweis:** Querzug im Holz – GZT: Keine Einwirkung → kein Nachweis.

### Stützenfuss

**Angaben zur Verbindung**

$$
h_p = 300\,\mathrm{mm} \qquad b_p = 300\,\mathrm{mm} \qquad t = 25\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad t_m = 30\,\mathrm{mm} \qquad \mu = 0.2
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | M aus der Knagge [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $-1100.0$ | $40.0$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck unter der Fussplatte | GZT | $N_{Rd} = 1525.1\,\mathrm{kN}$ | $N_{Ed} = 1100.0\,\mathrm{kN}$ | $1.39$ |
| Querkraft am Fuss | GZT | $V_{Rd} = 220.0\,\mathrm{kN}$ | $V_{Ed} = 40.0\,\mathrm{kN}$ | $5.50$ |
| Kehlnähte am Fuss | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 967\,\mathrm{N}/\mathrm{mm}$ | $1.52$ |

### Träger im Stahlrahmen

**Angaben zur Verbindung**

$$
t = 10\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad g = 10\,\mathrm{mm} \qquad e_T = 40\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Schrauben [kNm] | M an der Naht [kNm] |
| :--- | ---: | ---: | ---: | ---: |
| GZT: Nutzlast, L2 am Anfang | $88.1$ | $0.0$ | $4.41$ | $4.41$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Abscheren der Schrauben | GZT: Nutzlast, L2 am Anfang | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 47.0\,\mathrm{kN}$ | $2.00$ |
| Lochleibung | GZT: Nutzlast, L2 am Anfang | $1 = 1$ | $\eta_w = 0.490$ | $2.04$ |
| Riss durch die Löcher | GZT: Nutzlast, L2 am Anfang | $V_{Rd,p,v} = 284.1\,\mathrm{kN}$ | $V_{Ed} = 88.1\,\mathrm{kN}$ | $3.22$ |
| Spannung im Blech | GZT: Nutzlast, L2 am Anfang | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 100.9\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.35$ |
| Kehlnaht | GZT: Nutzlast, L2 am Anfang | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 397\,\mathrm{N}/\mathrm{mm}$ | $3.70$ |

> **Hinweis:** Die Naht ist schwächer als das Blech: erst ab a = 6.9 mm fliesst das Blech vor ihr. Verdreht sich der Träger stark, reisst sie zuerst.

### Verband am Knotenblech

**Angaben zur Verbindung**

$$
n = 3 \qquad t = 10\,\mathrm{mm} \qquad a = 4\,\mathrm{mm} \qquad l_K = 260\,\mathrm{mm} \qquad \alpha = 45{}^{\circ} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ | M in den Schrauben [kNm] | Quer zur Naht [kN] | Längs der Naht [kN] | M an der Naht [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $130.0$ | $2.92$ | $91.9$ | $91.9$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Abscheren der Schrauben | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 49.7\,\mathrm{kN}$ | $1.89$ |
| Lochleibung | GZT | $1 = 1$ | $\eta_s = 0.510$ | $1.96$ |
| Riss durch die Löcher | GZT | $R_{Rd,s,b} = 280.4\,\mathrm{kN}$ | $N_{Ed} = 130.0\,\mathrm{kN}$ | $2.16$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 94.2\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.59$ |
| Kehlnaht | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 250\,\mathrm{N}/\mathrm{mm}$ | $3.92$ |

### Träger mit Stirnplatte

**Angaben zur Verbindung**

$$
t = 10\,\mathrm{mm} \qquad a = 4\,\mathrm{mm} \qquad w = 110\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad e_2 = 40\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in der Platte [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $150.0$ | $0.0$ | $3.86$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Abscheren der Schrauben | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 25.0\,\mathrm{kN}$ | $3.76$ |
| Lochleibung | GZT | $F_{b,Rd,p,z} = 126.1\,\mathrm{kN}$ | $F_{z,Ed} = 25.0\,\mathrm{kN}$ | $5.04$ |
| Riss durch die Löcher | GZT | $V_{Rd,p,v} = 568.2\,\mathrm{kN}$ | $V_{Ed} = 150.0\,\mathrm{kN}$ | $3.79$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 183.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $1.85$ |
| Kehlnaht | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 375\,\mathrm{N}/\mathrm{mm}$ | $2.61$ |

> **Hinweis:** Die Naht ist schwächer als der Steg: erst ab a = 4.9 mm fliesst der Steg vor ihr. Verdreht sich der Träger stark, reisst sie zuerst.

### Träger an zwei Winkeln

**Angaben zur Verbindung**

$$
n_1 = 3 \qquad p_1 = 60\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad w_1 = 55\,\mathrm{mm} \qquad w_2 = 55\,\mathrm{mm} \qquad g = 10\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Schrauben am Trägersteg [kNm] | V je Winkel [kN] | M in dessen Schrauben am tragenden Bauteil [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $150.0$ | $0.0$ | $8.25$ | $75.0$ | $4.12$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Abscheren der Schrauben | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed,1} = 42.5\,\mathrm{kN}$ | $2.21$ |
| Lochleibung | GZT | $1 = 1$ | $\eta_w = 0.821$ | $1.22$ |
| Riss durch die Löcher | GZT | $V_{Rd,w,v} = 320.0\,\mathrm{kN}$ | $V_{Ed} = 150.0\,\mathrm{kN}$ | $2.13$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 89.7\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.77$ |

### Zugstab zwischen zwei Blechen

**Angaben zur Verbindung**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 3 \qquad a_1 = 115\,\mathrm{mm} \qquad a_2 = 65\,\mathrm{mm} \qquad a_3 = 115\,\mathrm{mm} \qquad t = 8\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Stiften [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $80.0$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bolzen im Holz | GZT | $R_d = 14.04\,\mathrm{kN}$ | $F_{Ed} = 13.33\,\mathrm{kN}$ | $1.05$ |
| Holz im Anschluss | GZT | $R_{v,d} = 119.2\,\mathrm{kN}$ | $N_{Ed} = 80.0\,\mathrm{kN}$ | $1.49$ |
| Querzug im Holz | GZT | – | – | – |
| Lochleibung | GZT | $F_{b,Rd,p,x} = 104.4\,\mathrm{kN}$ | $F_{x,Ed} = 6.7\,\mathrm{kN}$ | $15.67$ |
| Riss durch die Löcher | GZT | $N_{Rd,net} = 326.1\,\mathrm{kN}$ | $N_{Ed} = 40.0\,\mathrm{kN}$ | $8.15$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 34.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $9.80$ |

> **Hinweis:** Querzug im Holz – GZT: Keine Einwirkung → kein Nachweis.

### Zugstab mit Laschen

**Angaben zur Verbindung**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 3 \qquad a_1 = 115\,\mathrm{mm} \qquad a_2 = 65\,\mathrm{mm} \qquad a_3 = 115\,\mathrm{mm} \qquad t_L = 80\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Stiften [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $60.0$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bolzen im Holz | GZT | $R_d = 14.04\,\mathrm{kN}$ | $F_{Ed} = 10.00\,\mathrm{kN}$ | $1.40$ |
| Holz im Anschluss | GZT | $1 = 1$ | $\eta_{net} = 0.612$ | $1.63$ |
| Querzug im Holz | GZT | – | – | – |

> **Hinweis:** Querzug im Holz – GZT: Keine Einwirkung → kein Nachweis.

### Zange an der Stütze

**Angaben zur Verbindung**

$$
b = 60\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 2 \qquad n_2 = 2 \qquad a_1 = 85\,\mathrm{mm} \qquad a_2 = 85\,\mathrm{mm} \qquad a_3 = 85\,\mathrm{mm} \qquad b_2 = 120\,\mathrm{mm} \qquad h_2 = 200\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Stiften [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $20.0$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Bolzen im Holz | GZT | $R_d = 7.90\,\mathrm{kN}$ | $F_{Ed} = 5.00\,\mathrm{kN}$ | $1.58$ |
| Holz im Anschluss | GZT | $1 = 1$ | $\eta_{net} = 0.259$ | $3.85$ |
| Querzug im Holz | GZT | – | – | – |

> **Hinweis:** Querzug im Holz – GZT: Keine Einwirkung → kein Nachweis.

### Stütze auf der Schwelle

**Angaben zur Verbindung**

$$
b = 140\,\mathrm{mm} \qquad h = 140\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 140\,\mathrm{mm} \qquad v_l = 200\,\mathrm{mm} \qquad v_r = 200\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $-40.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck zwischen den Hölzern | GZT | $R_{c,90,d} = 49.0\,\mathrm{kN}$ | $F_{Ed} = 40.0\,\mathrm{kN}$ | $1.23$ |

### Träger auf dem Unterzug

**Angaben zur Verbindung**

$$
b = 140\,\mathrm{mm} \qquad h = 240\,\mathrm{mm} \qquad l = 140\,\mathrm{mm} \qquad ü = 0\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 280\,\mathrm{mm} \qquad v_l = 400\,\mathrm{mm} \qquad v_r = 400\,\mathrm{mm} \qquad \Delta h = 40\,\mathrm{mm} \qquad s = 10\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $20.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck zwischen den Hölzern | GZT | $R_{c,90,d} = 49.0\,\mathrm{kN}$ | $F_{Ed} = 20.0\,\mathrm{kN}$ | $2.45$ |
| Querkraft an der Ausklinkung | GZT | $V_{Rd} = 25.9\,\mathrm{kN}$ | $V_{Ed} = 20.0\,\mathrm{kN}$ | $1.29$ |

### Strebe im Versatz

**Angaben zur Verbindung**

$$
b = 140\,\mathrm{mm} \qquad d = 160\,\mathrm{mm} \qquad \beta = 45{}^{\circ} \qquad b_2 = 140\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad a_v = 250\,\mathrm{mm} \qquad t_v = 40\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: |
| GZT | $-45.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck am Versatz | GZT | $R_{S,d} = 52.6\,\mathrm{kN}$ | $F_{Ed} = 45.0\,\mathrm{kN}$ | $1.17$ |
| Gurt am Versatz | GZT | $R_{a,d} = 76.0\,\mathrm{kN}$ | $F_{Ed} = 45.0\,\mathrm{kN}$ | $1.69$ |

### Eingespannte Stütze

**Angaben zur Verbindung**

$$
h_p = 400\,\mathrm{mm} \qquad b_p = 300\,\mathrm{mm} \qquad t = 30\,\mathrm{mm} \qquad a = 6\,\mathrm{mm} \qquad n_A = 2 \qquad e_A = 50\,\mathrm{mm} \qquad l_v = 900\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | M unter der Platte [kNm] | C am Flansch [kN] | T der Anker [kN] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $-300.0$ | $30.0$ | $40.00$ | $350.5$ | $50.5$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck unter dem Flansch | GZT | $C_{Rd} = 906.9\,\mathrm{kN}$ | $C_{Ed} = 350.5\,\mathrm{kN}$ | $2.59$ |
| Anker auf Zug | GZT | $l_v = 900\,\mathrm{mm}$ | $l_{sd} = 808\,\mathrm{mm}$ | $1.11$ |
| Biegung der Fussplatte | GZT | $M_{p,Rd} = 15.21\,\mathrm{kNm}$ | $M_{p,Ed} = 2.53\,\mathrm{kNm}$ | $6.02$ |
| Querkraft am Fuss | GZT | $V_{Rd} = 60.0\,\mathrm{kN}$ | $V_{Ed} = 30.0\,\mathrm{kN}$ | $2.00$ |
| Kehlnähte am Fuss | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $F_{f,Ed} = 870\,\mathrm{N}/\mathrm{mm}$ | $1.69$ |

### Wand auf Fundament

**Angaben zur Verbindung**

$$
b = 1000\,\mathrm{mm} \qquad d = 250\,\mathrm{mm} \qquad H = 500\,\mathrm{mm} \qquad \varnothing = 12\,\mathrm{mm} \qquad s = 150\,\mathrm{mm} \qquad l_u = 300\,\mathrm{mm} \qquad l_o = 650\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: |
| GZT | $-150.0$ | $60.0$ | $35.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Normalkraft und Moment in der Fuge | GZT | $M_{Rd} = 65.1\,\mathrm{kNm}$ | $M_{Ed} = 35.0\,\mathrm{kNm}$ | $1.86$ |
| Schub in der Fuge | GZT | $V_{Rd} = 356.8\,\mathrm{kN}$ | $V_{Ed} = 60.0\,\mathrm{kN}$ | $5.95$ |
| Länge der Stäbe | GZT | $l_o = 650\,\mathrm{mm}$ | $l_{sd} = 522\,\mathrm{mm}$ | $1.24$ |

### Holzstütze auf Beton

**Angaben zur Verbindung**

$$
b = 140\,\mathrm{mm} \qquad h = 140\,\mathrm{mm} \qquad b_p = 180\,\mathrm{mm} \qquad h_p = 180\,\mathrm{mm} \qquad t = 15\,\mathrm{mm} \qquad t_m = 20\,\mathrm{mm} \qquad V_{R,d} = 12\,\mathrm{kN} \qquad Z_{R,d} = 20\,\mathrm{kN}
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ | $V_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| GZT | $-120.0$ | $5.0$ |
| Wind hebt ab | $8.0$ | $6.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck im Holz | GZT | $R_{H,d} = 227.4\,\mathrm{kN}$ | $P_{Ed} = 120.0\,\mathrm{kN}$ | $1.89$ |
| Druck auf Mörtel und Beton | GZT | $R_{B,d} = 601.5\,\mathrm{kN}$ | $P_{Ed} = 120.0\,\mathrm{kN}$ | $5.01$ |
| Querkraft und Abheben am Holz | Wind hebt ab | $1 = 1$ | $n = 0.90$ | $1.11$ |

### Träger biegesteif an Stütze

**Angaben zur Verbindung**

$$
a_f = 6\,\mathrm{mm} \qquad a_w = 4\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | Kraft im Flansch [kN] | Schub im Schubfeld [kN] |
| :--- | ---: | ---: | ---: | ---: | ---: |
| GZT | $80.0$ | $0.0$ | $-60.0$ | $131.3$ | $207.4$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Biegung im Knoten | GZT | $M_{Rd} = 91.3\,\mathrm{kNm}$ | $M_{Ed} = 60.0\,\mathrm{kNm}$ | $1.52$ |
| Schubfeld in der Stütze | GZT | $V_{Rd} = 353.0\,\mathrm{kN}$ | $V_{Kn,Ed} = 207.4\,\mathrm{kN}$ | $1.70$ |
| Kehlnaht am Flansch | GZT | $F_{w,Rd} = 1469\,\mathrm{N}/\mathrm{mm}$ | $q_{f,Ed} = 747\,\mathrm{N}/\mathrm{mm}$ | $1.97$ |
| Kehlnaht am Steg | GZT | $F_{w,Rd} = 979\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 863\,\mathrm{N}/\mathrm{mm}$ | $1.14$ |

> **Hinweis:** Schubfeld und Steg der Stütze sind zugleich über die Hälfte ausgenützt. Wie sich beides am selben Ort beeinflusst, ist nicht gerechnet: Rippen oder ein Stegblech schaffen Abstand.

### Träger mit Laschen gestossen

**Angaben zur Verbindung**

$$
t_L = 12\,\mathrm{mm} \qquad b_L = 150\,\mathrm{mm} \qquad t_S = 8\,\mathrm{mm} \qquad w = 90\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad p_z = 70\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm} \qquad g = 10\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | $M_{Ed}\ [\mathrm{kNm}]$ | Zug im Flansch [kN] | Druck im Flansch [kN] | M in den Schrauben am Steg [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT | $60.0$ | $0.0$ | $70.0$ | $203.2$ | $203.2$ | $15.7$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Abscheren der Schrauben | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 33.9\,\mathrm{kN}$ | $2.78$ |
| Lochleibung | GZT | $1 = 1$ | $\eta_w = 0.537$ | $1.86$ |
| Riss durch die Löcher | GZT | $M_{Rd,net} = 35.74\,\mathrm{kNm}$ | $M_{Ed} = 15.70\,\mathrm{kNm}$ | $2.28$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 91.7\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.69$ |
| Zug im Flansch am Stoss | GZT | $N_{f,net,Rd} = 416.5\,\mathrm{kN}$ | $F_{f,Ed} = 232.0\,\mathrm{kN}$ | $1.80$ |
| Druck in den Laschen | GZT | $\sigma_{L,Rd} = 314.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{L,Ed} = 112.9\,\mathrm{N}/\mathrm{mm}^{2}$ | $2.78$ |

### Stütze mit Kontakt gestossen

**Angaben zur Verbindung**

$$
t_L = 12\,\mathrm{mm} \qquad b_L = 200\,\mathrm{mm} \qquad t_S = 8\,\mathrm{mm} \qquad w = 110\,\mathrm{mm} \qquad p_1 = 60\,\mathrm{mm} \qquad p_z = 50\,\mathrm{mm} \qquad e_1 = 40\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $N_{Ed}\ [\mathrm{kN}]$ | Druck durch Kontakt [kN] | V in den Laschen [kN] | $M_{Ed}\ [\mathrm{kNm}]$ | Zug im Flansch [kN] | Druck im Flansch [kN] | M in den Schrauben am Steg [kNm] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GZT | $-800.0$ | $800.0$ | $20.0$ | $25.0$ | $126.1$ | $126.1$ | $3.1$ |
| Wind hebt ab | $60.0$ | $0.0$ | $20.0$ | $15.0$ | $99.6$ | $51.7$ | $2.4$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Abscheren der Schrauben | GZT | $F_{v,Rd} = 94.1\,\mathrm{kN}$ | $F_{v,Ed} = 23.0\,\mathrm{kN}$ | $4.10$ |
| Lochleibung | GZT | $1 = 1$ | $\eta_w = 0.213$ | $4.69$ |
| Riss durch die Löcher | GZT | $M_{Rd,net} = 13.90\,\mathrm{kNm}$ | $M_{Ed} = 3.07\,\mathrm{kNm}$ | $4.52$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 53.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $6.38$ |
| Zug im Flansch am Stoss | GZT | $N_{f,net,Rd} = 859.2\,\mathrm{kN}$ | $F_{f,Ed} = 142.2\,\mathrm{kN}$ | $6.04$ |
| Druck in den Laschen | GZT | $\sigma_{L,Rd} = 320.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{L,Ed} = 52.5\,\mathrm{N}/\mathrm{mm}^{2}$ | $6.10$ |
| Kontakt in der Fuge | GZT | $N_{K,Rd} = 2639.9\,\mathrm{kN}$ | $N_{Ed} = 800.0\,\mathrm{kN}$ | $3.30$ |

### Nebenträger mit schrägen Schrauben

**Angaben zur Verbindung**

$$
b = 140\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 240\,\mathrm{mm} \qquad \alpha = 45{}^{\circ} \qquad l_1 = 120\,\mathrm{mm} \qquad l_2 = 120\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | Zug je Schraube [kN] | Druck je Schraube [kN] |
| :--- | ---: | ---: |
| GZT | $4.24$ | $4.24$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Querzug im Holz | GZT | – | – | – |
| Gewinde im Holz | GZT | $R_{ax,1,d} = 6.21\,\mathrm{kN}$ | $F_{ax,Ed} = 4.24\,\mathrm{kN}$ | $1.46$ |
| Zug und Knicken der Schrauben | GZT | $R_{k,d} = 7.0\,\mathrm{kN}$ | $F_{ax,c,Ed} = 4.24\,\mathrm{kN}$ | $1.65$ |

> **Hinweis:** Querzug im Holz – GZT: Der Anschluss reicht über 71 % der Höhe: ab 70 % braucht es keine Verstärkung.

### Zugstab mit Lochblechen

**Angaben zur Verbindung**

$$
b = 120\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 5 \qquad n_2 = 4 \qquad a_1 = 40\,\mathrm{mm} \qquad a_2 = 20\,\mathrm{mm} \qquad a_3 = 60\,\mathrm{mm} \qquad t = 2\,\mathrm{mm} \qquad l = 50\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Stiften [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $30.0$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Nägel im Holz | GZT | $R_d = 2.96\,\mathrm{kN}$ | $F_{Ed} = 1.50\,\mathrm{kN}$ | $1.97$ |
| Holz im Anschluss | GZT | $R_{v,d} = 40.5\,\mathrm{kN}$ | $N_{Ed} = 30.0\,\mathrm{kN}$ | $1.35$ |
| Querzug im Holz | GZT | – | – | – |
| Lochleibung | GZT | $F_{b,Rd,p,x} = 5.5\,\mathrm{kN}$ | $F_{x,Ed} = 0.75\,\mathrm{kN}$ | $7.40$ |
| Riss durch die Löcher | GZT | $N_{Rd,net} = 55.1\,\mathrm{kN}$ | $N_{Ed} = 15.0\,\mathrm{kN}$ | $3.67$ |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 100.0\,\mathrm{N}/\mathrm{mm}^{2}$ | $3.38$ |

> **Hinweis:** Querzug im Holz – GZT: Keine Einwirkung → kein Nachweis.

### Zugstab mit genagelten Laschen

**Angaben zur Verbindung**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad n_1 = 6 \qquad n_2 = 4 \qquad a_1 = 40\,\mathrm{mm} \qquad a_2 = 20\,\mathrm{mm} \qquad a_3 = 60\,\mathrm{mm} \qquad t_L = 40\,\mathrm{mm} \qquad l = 100\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | $N_{Ed}\ [\mathrm{kN}]$ | M in den Stiften [kNm] |
| :--- | ---: | ---: | ---: |
| GZT | $0.0$ | $30.0$ | $0.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Nägel im Holz | GZT | $R_d = 1.69\,\mathrm{kN}$ | $F_{Ed} = 1.25\,\mathrm{kN}$ | $1.35$ |
| Holz im Anschluss | GZT | $R_{v,d} = 24.1\,\mathrm{kN}$ | $N_{Ed} = 15.0\,\mathrm{kN}$ | $1.61$ |
| Querzug im Holz | GZT | – | – | – |

> **Hinweis:** Querzug im Holz – GZT: Keine Einwirkung → kein Nachweis.

### Nebenträger im Balkenschuh

**Angaben zur Verbindung**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 240\,\mathrm{mm} \qquad h_S = 150\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | Zug am Schuh [kN] |
| :--- | ---: | ---: |
| GZT | $8.0$ | $0.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Formteil nach Datenblatt | GZT | $R_{ab,d} = 11.76\,\mathrm{kN}$ | $V_{Ed} = 8.0\,\mathrm{kN}$ | $1.47$ |
| Querzug im Holz | GZT | – | – | – |
| Druck zwischen den Hölzern | GZT | – | – | – |

> **Hinweis:** Querzug im Holz – GZT: Der Anschluss reicht über 71 % der Höhe: ab 70 % braucht es keine Verstärkung.

> **Hinweis:** Druck zwischen den Hölzern – GZT: Keine Einwirkung → kein Nachweis.

### Balken mit zwei Winkeln

**Angaben zur Verbindung**

$$
b = 100\,\mathrm{mm} \qquad h = 200\,\mathrm{mm} \qquad b_2 = 140\,\mathrm{mm} \qquad h_2 = 200\,\mathrm{mm} \qquad z_o = 80\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $V_{Ed}\ [\mathrm{kN}]$ | Längs an den Winkeln [kN] |
| :--- | ---: | ---: |
| Volle Last | $12.0$ | $0.0$ |
| Wind hebt ab | $-4.0$ | $1.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Formteil nach Datenblatt | Wind hebt ab | $1 = 1$ | $n = 0.78$ | $1.28$ |
| Querzug im Holz | Wind hebt ab | $R_{90,d} = 5.0\,\mathrm{kN}$ | $F_{t,90,Ed} = 3.14\,\mathrm{kN}$ | $1.59$ |
| Druck zwischen den Hölzern | Volle Last | $R_{c,90,d} = 26.6\,\mathrm{kN}$ | $N_{K,Ed} = 12.0\,\mathrm{kN}$ | $2.22$ |

### Träger auf der Wand

**Angaben zur Verbindung**

$$
l_p = 150\,\mathrm{mm} \qquad b_p = 200\,\mathrm{mm} \qquad t = 20\,\mathrm{mm} \qquad t_m = 20\,\mathrm{mm} \qquad a_R = 40\,\mathrm{mm} \qquad \mu = 0.2
$$

**Was wo wirkt**

| Kombination | $A_{Ed}\ [\mathrm{kN}]$ | $H_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: |
| GZT | $100.0$ | $5.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck unter der Lagerplatte | GZT | $R_{P,Rd} = 220.7\,\mathrm{kN}$ | $A_{Ed} = 100.0\,\mathrm{kN}$ | $2.21$ |
| Steg über dem Auflager | GZT | $F_{D,Rd} = 376.7\,\mathrm{kN}$ | $A_{Ed} = 100.0\,\mathrm{kN}$ | $3.77$ |
| Kraft längs des Trägers | GZT | $H_{Rd} = 20.0\,\mathrm{kN}$ | $H_{Ed} = 5.0\,\mathrm{kN}$ | $4.00$ |

### Konsole an der Stütze

**Angaben zur Verbindung**

$$
l_K = 300\,\mathrm{mm} \qquad h = 400\,\mathrm{mm} \qquad b = 300\,\mathrm{mm} \qquad a_c = 150\,\mathrm{mm} \qquad n = 4 \qquad \varnothing = 14\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $F_{Ed}\ [\mathrm{kN}]$ | $H_{Ed}\ [\mathrm{kN}]$ | $T_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| GZT | $250.0$ | $50.0$ | $196.1$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck an der Lagerplatte | GZT | $F_{Rd} = 480.0\,\mathrm{kN}$ | $F_{Ed} = 250.0\,\mathrm{kN}$ | $1.92$ |
| Schräge Strebe | GZT | $D_{Rd} = 537.0\,\mathrm{kN}$ | $D_{Ed} = 289.6\,\mathrm{kN}$ | $1.85$ |
| Zugband | GZT | $T_{Rd} = 267.7\,\mathrm{kN}$ | $T_{Ed} = 196.1\,\mathrm{kN}$ | $1.37$ |
| Verankerung des Zugbands | GZT | $l_{vorh} = 190\,\mathrm{mm}$ | $l_{b,h} = 153\,\mathrm{mm}$ | $1.24$ |

### Ausgeklinkter Träger

**Angaben zur Verbindung**

$$
h_T = 650\,\mathrm{mm} \qquad h = 350\,\mathrm{mm} \qquad b = 300\,\mathrm{mm} \qquad a_c = 100\,\mathrm{mm} \qquad n = 4 \qquad \varnothing = 14\,\mathrm{mm} \qquad n_h = 4 \qquad \varnothing_h = 10\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $F_{Ed}\ [\mathrm{kN}]$ | $H_{Ed}\ [\mathrm{kN}]$ | $T_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| GZT | $200.0$ | $40.0$ | $197.2$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Druck an der Lagerplatte | GZT | $F_{Rd} = 320.0\,\mathrm{kN}$ | $F_{Ed} = 200.0\,\mathrm{kN}$ | $1.60$ |
| Schräge Strebe | GZT | $D_{Rd} = 407.8\,\mathrm{kN}$ | $D_{Ed} = 254.4\,\mathrm{kN}$ | $1.60$ |
| Zugband | GZT | $T_{Rd} = 267.7\,\mathrm{kN}$ | $T_{Ed} = 197.2\,\mathrm{kN}$ | $1.36$ |
| Verankerung des Zugbands | GZT | $l_{vorh} = 175\,\mathrm{mm}$ | $l_{b,h} = 156\,\mathrm{mm}$ | $1.12$ |
| Aufhängebewehrung | GZT | $F_{h,Rd} = 273.2\,\mathrm{kN}$ | $F_{Ed} = 200.0\,\mathrm{kN}$ | $1.37$ |
| Stäbe unten im Träger | GZT | $T_{u,Rd} = 262.3\,\mathrm{kN}$ | $T_{u,Ed} = 200.0\,\mathrm{kN}$ | $1.31$ |
| Verankerung der Stäbe unten | GZT | $l_u = 195\,\mathrm{mm}$ | $l_{b,h} = 160\,\mathrm{mm}$ | $1.22$ |

### Träger an der Wand

**Angaben zur Verbindung**

$$
h_P = 260\,\mathrm{mm} \qquad b_P = 200\,\mathrm{mm} \qquad t_P = 20\,\mathrm{mm} \qquad n = 2 \qquad d = 22\,\mathrm{mm} \qquad h = 150\,\mathrm{mm} \qquad e = 60\,\mathrm{mm}
$$

**Was wo wirkt**

| Kombination | $M_{Ed}\ [\mathrm{kNm}]$ | $T_{Ed}\ [\mathrm{kN}]$ | $C_{Ed}\ [\mathrm{kN}]$ |
| :--- | ---: | ---: | ---: |
| GZT | $4.80$ | $35.5$ | $15.5$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Spannung im Blech | GZT | $f_{yd} = 338\,\mathrm{N}/\mathrm{mm}^{2}$ | $\sigma_{v,Ed} = 77.6\,\mathrm{N}/\mathrm{mm}^{2}$ | $4.36$ |
| Kehlnaht | GZT | $F_{w,Rd} = 1224\,\mathrm{N}/\mathrm{mm}$ | $F_{Ed} = 388\,\mathrm{N}/\mathrm{mm}$ | $3.15$ |
| Druck unter der Ankerplatte | GZT | $C_{Rd} = 278.1\,\mathrm{kN}$ | $C_{Ed} = 15.5\,\mathrm{kN}$ | $17.93$ |
| Biegung der Ankerplatte | GZT | $M_{p,Rd} = 2.84\,\mathrm{kNm}$ | $M_{p,Ed} = 0.96\,\mathrm{kNm}$ | $2.96$ |
| Stahl der Kopfbolzen | GZT | $1 = 1$ | $\eta_{B} = 0.243$ | $4.12$ |
| Beton auf Zug | GZT | $N_{Rd,c} = 69.2\,\mathrm{kN}$ | $N_{Ed,g} = 35.5\,\mathrm{kN}$ | $1.95$ |
| Beton auf Schub | GZT | $V_{Rd,cp} = 191.2\,\mathrm{kN}$ | $V_{Ed} = 80.0\,\mathrm{kN}$ | $2.39$ |
| Beton auf Zug und Schub | GZT | $1 = 1$ | $\eta_{c} = 0.741$ | $1.35$ |

### Fundament Stütze

**Angaben zum Fundament**

$$
\begin{aligned} & \varphi_{eff} = 27.51{}^{\circ} \qquad c_{eff} = 0\,\mathrm{kPa} \qquad \gamma = 21\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 12\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad t = 1.2\,\mathrm{m} \qquad t_1 = 5\,\mathrm{m} \end{aligned}
$$

**Tragfähigkeitsfaktoren**

| Kohäsion |  | Seitliche Auflast |  | Gewicht Gleitkörper |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $24.86$ | $N_{q}$ | $13.95$ | $N_{\gamma}$ | $12.14$ |
| $s_{c}$ | $1.45$ | $s_{q}$ | $1.42$ | $s_{\gamma}$ | $0.68$ |
| $d_{c}$ | $1.22$ | $d_{q}$ | $1.16$ | $d_{\gamma}$ | $1.00$ |
| $i_{c}$ | $0.76$ | $i_{q}$ | $0.77$ | $i_{\gamma}$ | $0.70$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Grundbruch | Tragsicherheit | $N_{Rd} = 2369.8\,\mathrm{kN}$ | $N_{Ed} = 1500.0\,\mathrm{kN}$ | $1.58$ |
| Gleiten | Tragsicherheit | $T_{Rd} = 650.9\,\mathrm{kN}$ | $T_{Ed} = 150.0\,\mathrm{kN}$ | $4.34$ |
| Kippen des Fundaments | Tragsicherheit | – | – | – |

> **Hinweis:** Kippen des Fundaments – Tragsicherheit: Ohne Moment steht die Last mittig → kein Nachweis.

### Fundament Stütze

**Angaben zum Fundament**

$$
B = 2\,\mathrm{m} \qquad L = 2.5\,\mathrm{m} \qquad q_W = 24\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 196\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{starr, Punkt K}
$$

**Schichten**

| Schicht | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Kies, sandig | $0.00 – 2.00$ | $60.0$ | $180.0$ | $0.1$ | $3.4$ | $3.5$ |
| Silt, tonig | $2.00 – 5.00$ | $15.0$ | $45.0$ | $0.2$ | $5.7$ | $6.0$ |
| Moräne | $5.00 – 9.00$ | $100.0$ | $250.0$ | $0.0$ | $0.4$ | $0.4$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Setzung | starr, Punkt K | $s_{zul} = 25.0\,\mathrm{mm}$ | $s = 9.9\,\mathrm{mm}$ | $2.54$ |

### Pfahl Stütze

**Angaben zum Pfahl**

$$
\begin{aligned} & \text{Bohrpfahl} \qquad D = 900\,\mathrm{mm} \qquad L = 12\,\mathrm{m} \qquad t_K = 1.5\,\mathrm{m} \qquad t_w = 3\,\mathrm{m} \\ & n = 12 \qquad \varnothing_l = 20\,\mathrm{mm} \qquad c = 75\,\mathrm{mm} \qquad \varnothing_w = 10\,\mathrm{mm} \qquad s_w = 150\,\mathrm{mm} \qquad \eta_i = 0.8 \qquad \text{Berechnung} \qquad \eta_a = 0.7 \end{aligned}
$$

**Widerstände**

| Widerstand |  | $\text{Druck}\ [\mathrm{kN}]$ | $\text{Zug}\ [\mathrm{kN}]$ |
| :--- | :--- | ---: | ---: |
| Mantel | $R_{s,k}$ | $1100$ | $1100$ |
| Fuss | $R_{b,k}$ | $3168$ | – |
| Äusserer, charakteristisch | $R_{a,k}$ | $4268$ | $1100$ |
| Äusserer, Bemessungswert | $R_{a,d}$ | $2298$ | $481$ |
| Querschnitt | $R_{mat,d}$ | $14156$ | $1639$ |
| Innerer, Bemessungswert | $R_{i,d}$ | $11325$ | $1311$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Äusserer Pfahlwiderstand | Tragsicherheit | $R_{a,d} = 2298\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $1.15$ |
| Innerer Pfahlwiderstand | Tragsicherheit | $R_{i,d} = 11325\,\mathrm{kN}$ | $N_{Ed} = 2000.0\,\mathrm{kN}$ | $5.66$ |
| Äusserer Pfahlwiderstand quer | Tragsicherheit | $R_{tr,d} = 330.0\,\mathrm{kN}$ | $H_{Ed} = 100.0\,\mathrm{kN}$ | $3.30$ |
| Bettungskraft am Pfahl | Tragsicherheit | $p_{E,d} = 137\,\mathrm{kN}/\mathrm{m}$ | $q_d = 68\,\mathrm{kN}/\mathrm{m}$ | $2.02$ |
| Biegung im Pfahl | Tragsicherheit | $M_{Rd} = 904.0\,\mathrm{kNm}$ | $\left\vert M\right\vert  = 132.2\,\mathrm{kNm}$ | $6.84$ |
| Querkraft im Pfahl | Tragsicherheit | $V_{Rd} = 268.7\,\mathrm{kN}$ | $\left\vert V\right\vert  = 100.0\,\mathrm{kN}$ | $2.69$ |

**Kennzahlen**

| Kennzahl | Zeichen | Wert |
| :--- | :--- | ---: |
| Längsfeder auf Druck | $k_v$ | $1095\,\mathrm{MN}/\mathrm{m}$ |
| Längsfeder auf Zug | $k_{v,Z}$ | $936\,\mathrm{MN}/\mathrm{m}$ |
| Querfeder, Kopf frei drehbar | $k_h$ | $66.26\,\mathrm{MN}/\mathrm{m}$ |
| Querfeder, Kopf eingespannt | $K_{HH}$ | $149.93\,\mathrm{MN}/\mathrm{m}$ |
| Kopplung am Kopf | $K_{HM}$ | $-249.35\,\mathrm{MN}$ |
| Drehfeder, Kopf nicht verschoben | $K_{MM}$ | $743.14\,\mathrm{MNm}/\mathrm{rad}$ |

### Kellerwand

**Kennzahlen**

| Kennzahl | Zeichen | Wert |
| :--- | :--- | ---: |
| Erddruck waagrecht | $E_{h,d}$ | $72.5\,\mathrm{kN}/\mathrm{m}$ |
| Erddruck lotrecht | $E_{v,d}$ | $0\,\mathrm{kN}/\mathrm{m}$ |
| Wasserdruck waagrecht | $W_{h,d}$ | $8.6\,\mathrm{kN}/\mathrm{m}$ |

### Stützmauer

**Kennzahlen**

| Kennzahl | Zeichen | Wert |
| :--- | :--- | ---: |
| Erdwiderstand waagrecht | $R_{h,d}$ | $164.5\,\mathrm{kN}/\mathrm{m}$ |
| Erdwiderstand lotrecht | $R_{v,d}$ | $-53.4\,\mathrm{kN}/\mathrm{m}$ |

### Winkelstützmauer

**Angaben zur Stützmauer**

$$
H = 4\,\mathrm{m} \qquad l_V = 0.7\,\mathrm{m} \qquad d_u = 0.3\,\mathrm{m} \qquad l_H = 2.1\,\mathrm{m} \qquad h_F = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Kräfte und Pressung an der Sohle**

| Beiwerte | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gewicht ungünstig, γ\_G,sup | $337$ | $79$ | $41$ | $0.12$ | $134$ | $83$ |
| Gewicht günstig, γ\_G,inf | $226$ | $79$ | $74$ | $0.33$ | $119$ | $27$ |
| Kippen, Typ 1 | $204$ | $79$ | $79$ | $0.39$ | $115$ | $16$ |
| Gebrauch, für den Kern | $226$ | $77$ | $67$ | $0.30$ | $115$ | $31$ |
| Gebrauch, für die Setzung | $247$ | $77$ | $56$ | $0.23$ | $115$ | $44$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Kippen der Mauer | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |
| Resultierende im Kern | – | $e_K = 0.517\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.296\,\mathrm{m}$ | $1.74$ |
| Biegung | Wand | $M_{Rd} = 171.5\,\mathrm{kNm}/\mathrm{m}$ | $M_{Ed} = 119.5\,\mathrm{kNm}/\mathrm{m}$ | $1.44$ |
| Querkraft | Wand | $v_{Rd} = 194.3\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 84.1\,\mathrm{kN}/\mathrm{m}$ | $2.31$ |
| Druckzonenhöhe | Wand | $\left(x/d\right)_{max} = 0.350$ | $\left(x/d\right) = 0.173$ | $2.03$ |
| Sprödes Versagen | Fussplatte vorn | $M_{Rd} = 148.1\,\mathrm{kNm}/\mathrm{m}$ | $M_{r} = 72.5\,\mathrm{kNm}/\mathrm{m}$ | $2.04$ |
| Mindestbewehrung gegen Risse | Fussplatte unten | $n_s = 513.1\,\mathrm{kN}/\mathrm{m}$ | $n_r = 483.3\,\mathrm{kN}/\mathrm{m}$ | $1.06$ |
| Grundbruch | Gewicht günstig, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Gleiten | Gewicht günstig, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Setzung | schlaff, Mitte | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

> **Hinweis:** Die Fussplatte ist gegenüber dem Boden nicht starr, K \< 0.1 (Kap. 11.3): die Pressung ist nicht eben, und die Setzung rechnet schlaff, unter der Mitte.

> **Hinweis:** Nicht gerechnet sind der Druck, den das Verdichten hinter der Wand gibt (SIA 267:2013, 12.4.3.6), und die Ecke: wie die Stäbe der Wand in der Fussplatte verankert sind.

> **Hinweis:** Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das rechnet die App «Böschung».

### Winkelstützmauer

**Angaben zum Fundament**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 3.1\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Streifen, je Meter} \end{aligned}
$$

**Tragfähigkeitsfaktoren**

| Kohäsion |  | Seitliche Auflast |  | Gewicht Gleitkörper |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.13$ | $d_{q}$ | $1.09$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.53$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.55$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.43$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.38$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.41$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.27$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Grundbruch | Gewicht günstig, γ\_G,inf | $N_{Rd} = 706.6\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 226.1\,\mathrm{kN}/\mathrm{m}$ | $3.12$ |
| Gleiten | Gewicht günstig, γ\_G,inf | $T_{Rd} = 110.0\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 78.8\,\mathrm{kN}/\mathrm{m}$ | $1.39$ |
| Kippen der Mauer | – | $e_{gr} = 1.033\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.388\,\mathrm{m}$ | $2.66$ |

### Winkelstützmauer

**Angaben zum Fundament**

$$
B = 3.1\,\mathrm{m} \qquad \text{Streifen} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 58.1\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{schlaff, Mitte}
$$

**Schichten**

| Schicht | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.3$ | $2.0$ | $2.3$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Setzung | schlaff, Mitte | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 2.3\,\mathrm{mm}$ | $8.56$ |

### Schwergewichtsmauer

**Angaben zur Stützmauer**

$$
H = 3\,\mathrm{m} \qquad d_o = 0.5\,\mathrm{m} \qquad a_V = 1.1\,\mathrm{m} \qquad a_H = 0.4\,\mathrm{m} \qquad t = 1\,\mathrm{m}
$$

**Kräfte und Pressung an der Sohle**

| Beiwerte | $N\ [\mathrm{kN/m}]$ | $T\ [\mathrm{kN/m}]$ | $M\ [\mathrm{kNm/m}]$ | $e\ [\mathrm{m}]$ | $\sigma_{vorn}\ [\mathrm{kN/m^2}]$ | $\sigma_{hinten}\ [\mathrm{kN/m^2}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Gewicht ungünstig, γ\_G,sup | $151$ | $43$ | $20$ | $0.14$ | $106$ | $45$ |
| Gewicht günstig, γ\_G,inf | $118$ | $43$ | $24$ | $0.20$ | $95$ | $24$ |
| Kippen, Typ 1 | $109$ | $43$ | $25$ | $0.23$ | $91$ | $18$ |
| Gebrauch, für den Kern | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |
| Gebrauch, für die Setzung | $107$ | $44$ | $32$ | $0.30$ | $101$ | $5$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Kippen der Mauer | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |
| Resultierende im Kern | – | $e_K = 0.333\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $1.11$ |
| Exzentrischer Druck in der Mauer | – | $e_{Rd} = 0.997\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.418\,\mathrm{m}$ | $2.38$ |
| Klaffende Fuge in der Mauer | – | $e_{max} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.300\,\mathrm{m}$ | $2.22$ |
| Abscheren in der Mauer | – | $V_{Rd} = 410.8\,\mathrm{kN}/\mathrm{m}$ | $V_{Ed} = 59.1\,\mathrm{kN}/\mathrm{m}$ | $6.96$ |
| Grundbruch | Gewicht günstig, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Gleiten | Gewicht günstig, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Setzung | starr, Punkt K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

> **Hinweis:** Ohne Bewehrung verteilt nichts die Risse aus Schwinden und Temperatur: Dilatationsfugen quer zur Mauer helfen (SIA 262:2025, 5.4.1).

> **Hinweis:** Nicht gerechnet ist der Druck, den das Verdichten hinter der Mauer gibt (SIA 267:2013, 12.4.3.6).

> **Hinweis:** Ob der ganze Hang mit der Mauer abrutscht, prüft diese App nicht: das rechnet die App «Böschung».

### Schwergewichtsmauer

**Angaben zum Fundament**

$$
\begin{aligned} & \varphi_{eff} = 31.19{}^{\circ} \qquad c_{eff} = 3.3\,\mathrm{kPa} \qquad \gamma = 22\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma' = 13\,\mathrm{kN}/\mathrm{m}^{3} \qquad \gamma_R = 1.2 \\ & b = 2\,\mathrm{m} \qquad t = 1\,\mathrm{m} \qquad t_1 = 1\,\mathrm{m} \qquad \text{Streifen, je Meter} \end{aligned}
$$

**Tragfähigkeitsfaktoren**

| Kohäsion |  | Seitliche Auflast |  | Gewicht Gleitkörper |  |
| :--- | ---: | :--- | ---: | :--- | ---: |
| $N_{c}$ | $33.19$ | $N_{q}$ | $21.10$ | $N_{\gamma}$ | $21.90$ |
| $s_{c}$ | $1.00$ | $s_{q}$ | $1.00$ | $s_{\gamma}$ | $1.00$ |
| $d_{c}$ | $1.19$ | $d_{q}$ | $1.13$ | $d_{\gamma}$ | $1.00$ |
| $i_{c,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.46$ | $i_{q,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.49$ | $i_{\gamma,\ \text{Gewicht ungünstig, γ\_G,sup}}$ | $0.36$ |
| $i_{c,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.37$ | $i_{q,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.40$ | $i_{\gamma,\ \text{Gewicht günstig, γ\_G,inf}}$ | $0.26$ |
| $g_{c}$ | $1.00$ | $g_{q}$ | $1.00$ | $g_{\gamma}$ | $1.00$ |
| $b_{c}$ | $1.00$ | $b_{q}$ | $1.00$ | $b_{\gamma}$ | $1.00$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Grundbruch | Gewicht günstig, γ\_G,inf | $N_{Rd} = 421.2\,\mathrm{kN}/\mathrm{m}$ | $N_{Ed} = 118.2\,\mathrm{kN}/\mathrm{m}$ | $3.56$ |
| Gleiten | Gewicht günstig, γ\_G,inf | $T_{Rd} = 57.5\,\mathrm{kN}/\mathrm{m}$ | $T_{Ed} = 42.8\,\mathrm{kN}/\mathrm{m}$ | $1.34$ |
| Kippen der Mauer | – | $e_{gr} = 0.667\,\mathrm{m}$ | $\left\vert e\right\vert  = 0.226\,\mathrm{m}$ | $2.95$ |

### Schwergewichtsmauer

**Angaben zum Fundament**

$$
B = 2\,\mathrm{m} \qquad \text{Streifen} \qquad q_W = 21.6\,\mathrm{kN}/\mathrm{m}^{2} \qquad q_E = 31.7\,\mathrm{kN}/\mathrm{m}^{2} \qquad \text{starr, Punkt K}
$$

**Schichten**

| Schicht | $z\ [\mathrm{m}]$ | $M_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $M'_E\ [\mathrm{MN}/\mathrm{m}^{2}]$ | $s_W\ [\mathrm{mm}]$ | $s_E\ [\mathrm{mm}]$ | $s\ [\mathrm{mm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Moräne | $0.00 – 5.40$ | $100.0$ | $250.0$ | $0.2$ | $0.8$ | $1.0$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Setzung | starr, Punkt K | $s_{zul} = 20.0\,\mathrm{mm}$ | $s = 1.0\,\mathrm{mm}$ | $20.41$ |

### Wohnhaus

**Angaben zum Gebäude**

$$
\begin{aligned} & \text{Zone Z1b, Baugrund C, BWK I} \\ & a_{gd} = 0.8\ \mathrm{m/s^2} \qquad \gamma_f = 1.0 \qquad q_x = 1.5 \qquad q_y = 1.5 \end{aligned}
$$

**Ersatzkräfte**

| Richtung | $T_1\ [\mathrm{s}]$ | $S_d$ | $F_d\ [\mathrm{kN}]$ | $M_0\ [\mathrm{kNm}]$ | $F_d(q = 1)\ [\mathrm{kN}]$ | $M_0(q = 1)\ [\mathrm{kNm}]$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| x | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |
| y | $0.356$ | $0.193$ | $1976$ | $17065$ | $2964$ | $25597$ |

| Nachweis | Bezeichnung | Widerstand | Einwirkung | $\alpha_{eff}$ |
| :--- | :--- | ---: | ---: | ---: |
| Ersatzkraftverfahren | Richtung x | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,x} = 0.356\,\mathrm{s}$ | $4.50$ |
| Ersatzkraftverfahren | Richtung y | $T_{1,max} = 1.60\,\mathrm{s}$ | $T_{1,y} = 0.356\,\mathrm{s}$ | $4.50$ |

Alle geführten Nachweise sind erfüllt.

## Werte

| Bezeichnung | Symbol | Wert | Einheit | Herkunft |
| :--- | :--- | ---: | :--- | :--- |
| Querschnittsfläche, Stütze 300×300 | $A_{\text{Q1}}$ | $90000$ | mm² | berechnet |
| Flächenträgheitsmoment um y, Stütze 300×300 | $I_{y,\text{Q1}}$ | $675$ | ·10⁶ mm⁴ | berechnet |
| Dehnsteifigkeit, Stütze 300×300, C30/37 | $EA_{\text{Q1}}$ | $3026$ | MN | berechnet |
| Biegesteifigkeit, Stütze 300×300, C30/37 | $EI_{\text{Q1}}$ | $22693$ | kNm² | berechnet |
| Eigengewicht je Meter, Stütze 300×300, C30/37 | $g_{k,\text{Q1}}$ | $2.25$ | kN/m | berechnet |
| Breite, Stütze 300×300 | $b_{\text{Q1}}$ | $300$ | mm | Vorgabe |
| Höhe, Stütze 300×300 | $h_{\text{Q1}}$ | $300$ | mm | Vorgabe |
| Querschnittsfläche, Unterzug | $A_{\text{Q2}}$ | $180000$ | mm² | berechnet |
| Flächenträgheitsmoment, Unterzug | $I_{\text{Q2}}$ | $5400$ | ·10⁶ mm⁴ | berechnet |
| Dehnsteifigkeit, Unterzug, C30/37 | $EA_{\text{Q2}}$ | $6052$ | MN | berechnet |
| Biegesteifigkeit, Unterzug, C30/37 | $EI_{\text{Q2}}$ | $181547$ | kNm² | berechnet |
| Eigengewicht je Meter, Unterzug, C30/37 | $g_{k,\text{Q2}}$ | $4.5$ | kN/m | berechnet |
| Erdbeschleunigung | $g$ | $10$ | m/s² | Vorgabe |
| Querschnittsfläche, HEA 300 | $A$ | $112.53$ | cm² | berechnet |
| Flächenträgheitsmoment um y, HEA 300 | $I_y$ | $18263.48$ | cm⁴ | berechnet |
| Dehnsteifigkeit, HEA 300, S355 | $EA$ | $2363$ | MN | berechnet |
| Biegesteifigkeit, HEA 300, S355 | $EI$ | $38353$ | kNm² | berechnet |
| Eigengewicht je Meter, HEA 300, S355 | $g_k$ | $0.88$ | kN/m | berechnet |
| Breite, HEA 300 | $b$ | $300$ | mm | Vorgabe |
| Höhe, HEA 300 | $h$ | $290$ | mm | Vorgabe |
| Ausrundung, HEA 300 | $r$ | $27$ | mm | Vorgabe |
| Flanschdicke, HEA 300 | $t_f$ | $14$ | mm | Vorgabe |
| Stegdicke, HEA 300 | $t_w$ | $8.5$ | mm | Vorgabe |
| Erdbeschleunigung | $g$ | $10$ | m/s² | Vorgabe |
| Querschnittsfläche, HEA 200 | $A_{\text{Q1}}$ | $53.83$ | cm² | berechnet |
| Flächenträgheitsmoment um y, HEA 200 | $I_{y,\text{Q1}}$ | $3692.15$ | cm⁴ | berechnet |
| Dehnsteifigkeit, HEA 200, S355 | $EA_{\text{Q1}}$ | $1130$ | MN | berechnet |
| Biegesteifigkeit, HEA 200, S355 | $EI_{\text{Q1}}$ | $7754$ | kNm² | berechnet |
| Eigengewicht je Meter, HEA 200, S355 | $g_{k,\text{Q1}}$ | $0.42$ | kN/m | berechnet |
| Breite, HEA 200 | $b_{\text{Q1}}$ | $200$ | mm | Vorgabe |
| Höhe, HEA 200 | $h_{\text{Q1}}$ | $190$ | mm | Vorgabe |
| Ausrundung, HEA 200 | $r_{\text{Q1}}$ | $18$ | mm | Vorgabe |
| Flanschdicke, HEA 200 | $t_{f,\text{Q1}}$ | $10$ | mm | Vorgabe |
| Stegdicke, HEA 200 | $t_{w,\text{Q1}}$ | $6.5$ | mm | Vorgabe |
| Querschnittsfläche, IPE 300 | $A_{\text{Q2}}$ | $53.81$ | cm² | berechnet |
| Flächenträgheitsmoment um y, IPE 300 | $I_{y,\text{Q2}}$ | $8356.1$ | cm⁴ | berechnet |
| Dehnsteifigkeit, IPE 300, S355 | $EA_{\text{Q2}}$ | $1130$ | MN | berechnet |
| Biegesteifigkeit, IPE 300, S355 | $EI_{\text{Q2}}$ | $17548$ | kNm² | berechnet |
| Eigengewicht je Meter, IPE 300, S355 | $g_{k,\text{Q2}}$ | $0.42$ | kN/m | berechnet |
| Breite, IPE 300 | $b_{\text{Q2}}$ | $150$ | mm | Vorgabe |
| Höhe, IPE 300 | $h_{\text{Q2}}$ | $300$ | mm | Vorgabe |
| Ausrundung, IPE 300 | $r_{\text{Q2}}$ | $15$ | mm | Vorgabe |
| Flanschdicke, IPE 300 | $t_{f,\text{Q2}}$ | $10.7$ | mm | Vorgabe |
| Stegdicke, IPE 300 | $t_{w,\text{Q2}}$ | $7.1$ | mm | Vorgabe |
| Erdbeschleunigung | $g$ | $10$ | m/s² | Vorgabe |
| Elastizitätsmodul des Baustahls | $E_a$ | $210000$ | N/mm² | Vorgabe |
| Zugfestigkeit | $f_u$ | $510$ | N/mm² | Vorgabe |
| Streckgrenze | $f_y$ | $355$ | N/mm² | Vorgabe |
| Bemessungswert der Streckgrenze | $f_{yd}$ | $338$ | N/mm² | berechnet |
| Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise | $\gamma_{M1}$ | $1.05$ |  | Vorgabe |
| Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt | $\gamma_{M2}$ | $1.25$ |  | Vorgabe |
| Dichte des Baustahls | $\rho_a$ | $7850$ | kg/m³ | Vorgabe |
| Fliessschubspannung | $\tau_y$ | $205$ | N/mm² | Vorgabe |
| Bemessungswert des Elastizitätsmoduls | $E_{cd}$ | $28016$ | N/mm² | berechnet |
| Mittelwert des Elastizitätsmoduls | $E_{cm}$ | $33620$ | N/mm² | berechnet |
| Dehnung am Ende des ansteigenden Astes | $\varepsilon_{c1d}$ | $2$ | ‰ | Vorgabe |
| Bruchdehnung des Betons | $\varepsilon_{c2d}$ | $3.5$ | ‰ | Vorgabe |
| Beiwert zur Berücksichtigung der Festigkeitsminderung | $\eta_{fc}$ | $1$ |  | berechnet |
| Beiwert für die Dauer der Einwirkung | $\eta_t$ | $1$ |  | Vorgabe |
| Bemessungswert der Betondruckfestigkeit | $f_{cd}$ | $20$ | N/mm² | berechnet |
| Charakteristische Zylinderdruckfestigkeit | $f_{ck}$ | $30$ | N/mm² | Vorgabe |
| Mittelwert der Zylinderdruckfestigkeit | $f_{cm}$ | $38$ | N/mm² | berechnet |
| Mittelwert der Zugfestigkeit | $f_{ctm}$ | $2.9$ | N/mm² | Vorgabe |
| Teilsicherheitsbeiwert für Beton | $\gamma_c$ | $1.5$ |  | Vorgabe |
| Teilsicherheitsbeiwert für den Elastizitätsmodul, Druckglieder mit Einflüssen 2. Ordnung | $\gamma_{cE}$ | $1.2$ |  | Vorgabe |
| Beiwert des Elastizitätsmoduls je nach Gestein | $k_E$ | $10000$ |  | Vorgabe |
| Dichte des Betons, unbewehrt | $\rho_c$ | $2400$ | kg/m³ | Vorgabe |
| Dichte des Stahlbetons | $\rho_{sb}$ | $2500$ | kg/m³ | Vorgabe |
| Bemessungswert der Schubspannungsgrenze | $\tau_{cd}$ | $1.1$ | N/mm² | berechnet |
| Elastizitätsmodul des Betonstahls | $E_s$ | $200000$ | N/mm² | Vorgabe |
| Bemessungswert der Dehnung bei Höchstlast | $\varepsilon_{ud}$ | $4.5$ | % | Vorgabe |
| Bemessungswert der Fliessgrenze | $f_{yd}$ | $435$ | N/mm² | berechnet |
| Bemessungswert der Fliessgrenze auf Druck | $f_{yd}^{-}$ | $435$ | N/mm² | berechnet |
| Charakteristische Fliessgrenze | $f_{yk}$ | $500$ | N/mm² | Vorgabe |
| Charakteristische Fliessgrenze auf Druck | $f_{yk}^{-}$ | $500$ | N/mm² | Vorgabe |
| Teilsicherheitsbeiwert für Betonstahl | $\gamma_s$ | $1.15$ |  | Vorgabe |
| Steifemodul, charakteristisch | $E_{s,k,\text{Auffüllung}}$ | $10$ | MN/m² | Vorgabe |
| Kohäsion, charakteristisch | $c'_{k,\text{Auffüllung}}$ | $0$ | kPa | Vorgabe |
| Raumlast über dem Grundwasser, feucht | $\gamma_{\text{Auffüllung}}$ | $19$ | kN/m³ | Vorgabe |
| Raumlast unter dem Grundwasser, gesättigt | $\gamma_{g,\text{Auffüllung}}$ | $20$ | kN/m³ | Vorgabe |
| Reibungswinkel, charakteristisch | $\varphi'_{k,\text{Auffüllung}}$ | $30$ | ° | Vorgabe |
| Steifemodul, charakteristisch | $E_{s,k,\text{Kies, sandig}}$ | $60$ | MN/m² | Vorgabe |
| Zusammendrückungsmodul, Erstbelastung | $M_{E,\text{Kies, sandig}}$ | $60$ | MN/m² | Vorgabe |
| Zusammendrückungsmodul, Wiederbelastung | $M'_{E,\text{Kies, sandig}}$ | $180$ | MN/m² | Vorgabe |
| Kohäsion, charakteristisch | $c'_{k,\text{Kies, sandig}}$ | $0$ | kPa | Vorgabe |
| Raumlast über dem Grundwasser, feucht | $\gamma_{\text{Kies, sandig}}$ | $21$ | kN/m³ | Vorgabe |
| Raumlast unter dem Grundwasser, gesättigt | $\gamma_{g,\text{Kies, sandig}}$ | $22$ | kN/m³ | Vorgabe |
| Reibungswinkel, charakteristisch | $\varphi'_{k,\text{Kies, sandig}}$ | $32$ | ° | Vorgabe |
| Zusammendrückungsmodul, Erstbelastung | $M_{E,\text{Silt, tonig}}$ | $15$ | MN/m² | Vorgabe |
| Zusammendrückungsmodul, Wiederbelastung | $M'_{E,\text{Silt, tonig}}$ | $45$ | MN/m² | Vorgabe |
| Steifemodul, charakteristisch | $E_{s,k,\text{Moräne}}$ | $120$ | MN/m² | Vorgabe |
| Zusammendrückungsmodul, Erstbelastung | $M_{E,\text{Moräne}}$ | $100$ | MN/m² | Vorgabe |
| Zusammendrückungsmodul, Wiederbelastung | $M'_{E,\text{Moräne}}$ | $250$ | MN/m² | Vorgabe |
| Kohäsion, charakteristisch | $c'_{k,\text{Moräne}}$ | $5$ | kPa | Vorgabe |
| Raumlast über dem Grundwasser, feucht | $\gamma_{\text{Moräne}}$ | $22$ | kN/m³ | Vorgabe |
| Raumlast unter dem Grundwasser, gesättigt | $\gamma_{g,\text{Moräne}}$ | $23$ | kN/m³ | Vorgabe |
| Reibungswinkel, charakteristisch | $\varphi'_{k,\text{Moräne}}$ | $36$ | ° | Vorgabe |
| Ständige Last des Geschosses | $G_{k,1}$ | $2500$ | kN | Vorgabe |
| Ständige Last des Geschosses | $G_{k,2}$ | $2500$ | kN | Vorgabe |
| Ständige Last des Geschosses | $G_{k,3}$ | $2500$ | kN | Vorgabe |
| Ständige Last des Geschosses | $G_{k,4}$ | $2000$ | kN | Vorgabe |
| Nutzlast des Geschosses | $Q_{k,1}$ | $800$ | kN | Vorgabe |
| Nutzlast des Geschosses | $Q_{k,2}$ | $800$ | kN | Vorgabe |
| Nutzlast des Geschosses | $Q_{k,3}$ | $800$ | kN | Vorgabe |
| Nutzlast des Geschosses | $Q_{k,4}$ | $0$ | kN | Vorgabe |
| Anteil der ungerissenen Biegesteifigkeit | $\eta_{EI,1}$ | $0.5$ |  | Vorgabe |
| Anteil der ungerissenen Biegesteifigkeit | $\eta_{EI,2}$ | $0.5$ |  | Vorgabe |
| Anteil der ungerissenen Biegesteifigkeit | $\eta_{EI,3}$ | $0.5$ |  | Vorgabe |
| Anteil der ungerissenen Biegesteifigkeit | $\eta_{EI,4}$ | $0.5$ |  | Vorgabe |
| Höhe des Geschosses | $h_{1}$ | $3$ | m | Vorgabe |
| Höhe des Geschosses | $h_{2}$ | $3$ | m | Vorgabe |
| Höhe des Geschosses | $h_{3}$ | $3$ | m | Vorgabe |
| Höhe des Geschosses | $h_{4}$ | $3$ | m | Vorgabe |
| Trägheitsmoment um y des Kerns «Kern aus vier Wänden» | $I_y$ | $5.2214$ | m⁴ | berechnet |
| Trägheitsmoment um y von Teil 1 des Kerns «Kern aus vier Wänden» | $I_{y,1}$ | $0.0065$ | m⁴ | berechnet |
| Trägheitsmoment um y von Teil 2 des Kerns «Kern aus vier Wänden» | $I_{y,2}$ | $0.0065$ | m⁴ | berechnet |
| Trägheitsmoment um y von Teil 3 des Kerns «Kern aus vier Wänden» | $I_{y,3}$ | $2.6042$ | m⁴ | berechnet |
| Trägheitsmoment um y von Teil 4 des Kerns «Kern aus vier Wänden» | $I_{y,4}$ | $2.6042$ | m⁴ | berechnet |
| Deviationsmoment des Kerns «Kern aus vier Wänden» | $I_{yz}$ | $0$ | m⁴ | berechnet |
| Trägheitsmoment um z des Kerns «Kern aus vier Wänden» | $I_z$ | $5.2214$ | m⁴ | berechnet |
| Trägheitsmoment um z von Teil 1 des Kerns «Kern aus vier Wänden» | $I_{z,1}$ | $2.6042$ | m⁴ | berechnet |
| Trägheitsmoment um z von Teil 2 des Kerns «Kern aus vier Wänden» | $I_{z,2}$ | $2.6042$ | m⁴ | berechnet |
| Trägheitsmoment um z von Teil 3 des Kerns «Kern aus vier Wänden» | $I_{z,3}$ | $0.0065$ | m⁴ | berechnet |
| Trägheitsmoment um z von Teil 4 des Kerns «Kern aus vier Wänden» | $I_{z,4}$ | $0.0065$ | m⁴ | berechnet |
| Erfüllungsgrad Ersatzkraftverfahren in x | $\alpha_{eff,x}$ | $4.50$ |  | berechnet |
| Erfüllungsgrad Ersatzkraftverfahren in y | $\alpha_{eff,y}$ | $4.50$ |  | berechnet |
| Beiwert der Nutzlast, quasi-ständig | $\psi_{2,1}$ | $0.3$ |  | Vorgabe |
| Beiwert der Nutzlast, quasi-ständig | $\psi_{2,2}$ | $0.3$ |  | Vorgabe |
| Beiwert der Nutzlast, quasi-ständig | $\psi_{2,3}$ | $0.3$ |  | Vorgabe |
| Beiwert der Nutzlast, quasi-ständig | $\psi_{2,4}$ | $0.3$ |  | Vorgabe |
| Verhaltensbeiwert in x | $q_x$ | $1.5$ |  | Vorgabe |
| Verhaltensbeiwert in y | $q_y$ | $1.5$ |  | Vorgabe |
| Höhe der Wand | $H$ | $3$ | m | Vorgabe |
| Neigung der Wand gegen die Lotrechte | $\alpha$ | $0$ | ° | Vorgabe |
| Neigung des Geländes hinter der Wand | $\beta$ | $0$ | ° | Vorgabe |
| Kohäsion der Schicht 1, charakteristisch | $c'_{k,1}$ | $0$ | kPa | berechnet |
| Kohäsion der Schicht 2, charakteristisch | $c'_{k,2}$ | $0$ | kPa | berechnet |
| Dicke der Schicht 1 | $d_{1}$ | $1$ | m | Vorgabe |
| Dicke der Schicht 2 | $d_{2}$ | $2.5$ | m | Vorgabe |
| Erddruck waagrecht, Bemessungswert | $E_{h,d}$ | $72.5$ | kN/m | berechnet |
| Erddruck lotrecht, Bemessungswert | $E_{v,d}$ | $0$ | kN/m | berechnet |
| Wasserdruck waagrecht, Bemessungswert | $W_{h,d}$ | $8.6$ | kN/m | berechnet |
| Raumlast der Schicht 1 über dem Grundwasser | $\gamma_{1}$ | $19$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 über dem Grundwasser | $\gamma_{2}$ | $21$ | kN/m³ | berechnet |
| Lastbeiwert des Erddrucks aus Boden und Auflast | $\gamma_{G,Q}$ | $1.35$ |  | Vorgabe |
| Lastbeiwert des Wasserdrucks | $\gamma_W$ | $1.2$ |  | Vorgabe |
| Raumlast der Schicht 1 unter dem Grundwasser | $\gamma_{g,1}$ | $20$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 unter dem Grundwasser | $\gamma_{g,2}$ | $22$ | kN/m³ | berechnet |
| Raumlast des Grundwassers | $\gamma_w$ | $10$ | kN/m³ | berechnet |
| Reibungswinkel der Schicht 1, charakteristisch | $\varphi'_{k,1}$ | $30$ | ° | berechnet |
| Reibungswinkel der Schicht 2, charakteristisch | $\varphi'_{k,2}$ | $32$ | ° | berechnet |
| Ständige Auflast auf dem Gelände | $q_G$ | $0$ | kN/m² | Vorgabe |
| Veränderliche Auflast auf dem Gelände | $q_Q$ | $10$ | kN/m² | Vorgabe |
| Tiefe des Grundwasserspiegels hinter der Wand | $t_w$ | $1.8$ | m | Vorgabe |
| Höhe der Wand | $H$ | $1.5$ | m | Vorgabe |
| Neigung der Wand gegen die Lotrechte | $\alpha$ | $0$ | ° | Vorgabe |
| Neigung des Geländes hinter der Wand | $\beta$ | $0$ | ° | Vorgabe |
| Kohäsion der Schicht 1, charakteristisch | $c'_{k,1}$ | $5$ | kPa | berechnet |
| Dicke der Schicht 1 | $d_{1}$ | $2$ | m | Vorgabe |
| Erdwiderstand waagrecht, Bemessungswert | $R_{h,d}$ | $164.5$ | kN/m | berechnet |
| Erdwiderstand lotrecht, Bemessungswert | $R_{v,d}$ | $-53.4$ | kN/m | berechnet |
| Raumlast der Schicht 1 über dem Grundwasser | $\gamma_{1}$ | $22$ | kN/m³ | berechnet |
| Widerstandsbeiwert des Erdwiderstands | $\gamma_M$ | $1.4$ |  | Vorgabe |
| Raumlast der Schicht 1 unter dem Grundwasser | $\gamma_{g,1}$ | $23$ | kN/m³ | berechnet |
| Reibungswinkel der Schicht 1, charakteristisch | $\varphi'_{k,1}$ | $36$ | ° | berechnet |
| Ständige Auflast auf dem Gelände | $q_G$ | $0$ | kN/m² | Vorgabe |
| Veränderliche Auflast auf dem Gelände | $q_Q$ | $0$ | kN/m² | Vorgabe |
| Erdbeschleunigung | $g$ | $10$ | m/s² | Vorgabe |
| Raumlast der Flüssigkeit | $\gamma_{fl}$ | $10$ | kN/m³ | berechnet |
| Dichte der Flüssigkeit | $\rho_{fl}$ | $1000$ | kg/m³ | Vorgabe |
| Länge des Fundaments | $L$ | $2.5$ | m | Vorgabe |
| Neigung der Sohle | $\alpha$ | $0$ | ° | Vorgabe |
| Breite des Fundaments | $b$ | $2$ | m | Vorgabe |
| Neigung des Geländes | $\beta$ | $0$ | ° | Vorgabe |
| Kohäsion, Bemessungswert | $c_{eff}$ | $0$ | kPa | berechnet |
| Kohäsion, charakteristisch | $c'_k$ | $0$ | kPa | berechnet |
| Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Vorgabe |
| Raumlast des Bodens, ohne Partialfaktor | $\gamma$ | $21$ | kN/m³ | berechnet |
| Widerstandsbeiwert des Grundbruchs und des Gleitens | $\gamma_R$ | $1.2$ |  | Vorgabe |
| Raumlast des Bodens unter Auftrieb | $\gamma'$ | $12$ | kN/m³ | berechnet |
| Partialfaktor der Kohäsion | $\gamma_c$ | $1.5$ |  | Vorgabe |
| Raumlast des Bodens unter dem Grundwasser, gesättigt | $\gamma_g$ | $22$ | kN/m³ | berechnet |
| Partialfaktor des Reibungswinkels | $\gamma_{\varphi}$ | $1.2$ |  | Vorgabe |
| Raumlast des Grundwassers | $\gamma_w$ | $10$ | kN/m³ | berechnet |
| Erfüllungsgrad Gleiten – Tragsicherheit | $\alpha_{eff,GL,\text{Tragsicherheit}}$ | $4.34$ |  | berechnet |
| Erfüllungsgrad Grundbruch – Tragsicherheit | $\alpha_{eff,GB,\text{Tragsicherheit}}$ | $1.58$ |  | berechnet |
| Reibungswinkel, Bemessungswert | $\varphi_{eff}$ | $27.51$ | ° | berechnet |
| Reibungswinkel, charakteristisch | $\varphi'_k$ | $32$ | ° | berechnet |
| Dauernde Auflast neben dem Fundament | $q_{Ed}$ | $0$ | kPa | Vorgabe |
| Tiefe der Sohle unter Terrain | $t$ | $1.2$ | m | Vorgabe |
| Tiefe des höchsten Grundwasserspiegels unter Terrain | $t_1$ | $5$ | m | Vorgabe |
| Neigung der Sohle | $\alpha$ | $0$ | ° | Vorgabe |
| Breite des Fundaments | $b$ | $3.1$ | m | Vorgabe |
| Neigung des Geländes | $\beta$ | $0$ | ° | Vorgabe |
| Kohäsion, Bemessungswert | $c_{eff}$ | $3.3$ | kPa | berechnet |
| Kohäsion, charakteristisch | $c'_k$ | $5$ | kPa | berechnet |
| Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Vorgabe |
| Raumlast des Bodens, ohne Partialfaktor | $\gamma$ | $22$ | kN/m³ | berechnet |
| Widerstandsbeiwert des Grundbruchs und des Gleitens | $\gamma_R$ | $1.2$ |  | Vorgabe |
| Raumlast des Bodens unter Auftrieb | $\gamma'$ | $13$ | kN/m³ | berechnet |
| Partialfaktor der Kohäsion | $\gamma_c$ | $1.5$ |  | Vorgabe |
| Raumlast des Bodens unter dem Grundwasser, gesättigt | $\gamma_g$ | $23$ | kN/m³ | berechnet |
| Partialfaktor des Reibungswinkels | $\gamma_{\varphi}$ | $1.2$ |  | Vorgabe |
| Raumlast des Grundwassers | $\gamma_w$ | $10$ | kN/m³ | berechnet |
| Erfüllungsgrad Gleiten – Gewicht günstig, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.39$ |  | berechnet |
| Erfüllungsgrad Gleiten – Gewicht ungünstig, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $2.08$ |  | berechnet |
| Erfüllungsgrad Grundbruch – Gewicht günstig, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.12$ |  | berechnet |
| Erfüllungsgrad Grundbruch – Gewicht ungünstig, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.67$ |  | berechnet |
| Reibungswinkel, Bemessungswert | $\varphi_{eff}$ | $31.19$ | ° | berechnet |
| Reibungswinkel, charakteristisch | $\varphi'_k$ | $36$ | ° | berechnet |
| Dauernde Auflast neben dem Fundament | $q_{Ed}$ | $0$ | kPa | Vorgabe |
| Tiefe der Sohle unter Terrain | $t$ | $1$ | m | Vorgabe |
| Tiefe des höchsten Grundwasserspiegels unter Terrain | $t_1$ | $1$ | m | Vorgabe |
| Neigung der Sohle | $\alpha$ | $0$ | ° | Vorgabe |
| Breite des Fundaments | $b$ | $2$ | m | Vorgabe |
| Neigung des Geländes | $\beta$ | $0$ | ° | Vorgabe |
| Kohäsion, Bemessungswert | $c_{eff}$ | $3.3$ | kPa | berechnet |
| Kohäsion, charakteristisch | $c'_k$ | $5$ | kPa | berechnet |
| Sohlreibungswinkel im Verhältnis zum Reibungswinkel, δ\_k/φ'\_k | $k_{\delta}$ | $1$ |  | Vorgabe |
| Raumlast des Bodens, ohne Partialfaktor | $\gamma$ | $22$ | kN/m³ | berechnet |
| Widerstandsbeiwert des Grundbruchs und des Gleitens | $\gamma_R$ | $1.2$ |  | Vorgabe |
| Raumlast des Bodens unter Auftrieb | $\gamma'$ | $13$ | kN/m³ | berechnet |
| Partialfaktor der Kohäsion | $\gamma_c$ | $1.5$ |  | Vorgabe |
| Raumlast des Bodens unter dem Grundwasser, gesättigt | $\gamma_g$ | $23$ | kN/m³ | berechnet |
| Partialfaktor des Reibungswinkels | $\gamma_{\varphi}$ | $1.2$ |  | Vorgabe |
| Raumlast des Grundwassers | $\gamma_w$ | $10$ | kN/m³ | berechnet |
| Erfüllungsgrad Gleiten – Gewicht günstig, γ\_G,inf | $\alpha_{eff,GL,\text{Gewicht günstig, γ\_G,inf}}$ | $1.34$ |  | berechnet |
| Erfüllungsgrad Gleiten – Gewicht ungünstig, γ\_G,sup | $\alpha_{eff,GL,\text{Gewicht ungünstig, γ\_G,sup}}$ | $1.72$ |  | berechnet |
| Erfüllungsgrad Grundbruch – Gewicht günstig, γ\_G,inf | $\alpha_{eff,GB,\text{Gewicht günstig, γ\_G,inf}}$ | $3.56$ |  | berechnet |
| Erfüllungsgrad Grundbruch – Gewicht ungünstig, γ\_G,sup | $\alpha_{eff,GB,\text{Gewicht ungünstig, γ\_G,sup}}$ | $3.87$ |  | berechnet |
| Reibungswinkel, Bemessungswert | $\varphi_{eff}$ | $31.19$ | ° | berechnet |
| Reibungswinkel, charakteristisch | $\varphi'_k$ | $36$ | ° | berechnet |
| Dauernde Auflast neben dem Fundament | $q_{Ed}$ | $0$ | kPa | Vorgabe |
| Tiefe der Sohle unter Terrain | $t$ | $1$ | m | Vorgabe |
| Tiefe des höchsten Grundwasserspiegels unter Terrain | $t_1$ | $1$ | m | Vorgabe |
| Bemessungswert der Druckfestigkeit in Faserrichtung | $f_{c,0,d}$ | $14.5$ | N/mm² | Vorgabe |
| Bemessungswert der Druckfestigkeit quer zur Faser | $f_{c,90,d}$ | $1.9$ | N/mm² | Vorgabe |
| Bemessungswert der Biegefestigkeit | $f_{m,d}$ | $16$ | N/mm² | Vorgabe |
| Bemessungswert der Zugfestigkeit in Faserrichtung | $f_{t,0,d}$ | $12$ | N/mm² | Vorgabe |
| Bemessungswert der Schubfestigkeit | $f_{v,d}$ | $1.8$ | N/mm² | Vorgabe |
| Rohdichte, 5%-Fraktil | $\rho_k$ | $380$ | kg/m³ | Vorgabe |
| Durchmesser des Pfahls | $D$ | $900$ | mm | Vorgabe |
| Steifemodul der Schicht 1, charakteristisch | $E_{s,k,1}$ | $10$ | MN/m² | berechnet |
| Steifemodul der Schicht 2, charakteristisch | $E_{s,k,2}$ | $60$ | MN/m² | berechnet |
| Steifemodul der Schicht 3, charakteristisch | $E_{s,k,3}$ | $120$ | MN/m² | berechnet |
| Erddruckbeiwert am Mantel in der Schicht 2 | $K_{2}$ | $0.44$ |  | Vorgabe |
| Erddruckbeiwert am Mantel in der Schicht 3 | $K_{3}$ | $0.41$ |  | Vorgabe |
| Länge des Pfahls | $L$ | $12$ | m | Vorgabe |
| Überdeckung der Wendel | $c$ | $75$ | mm | Vorgabe |
| Kohäsion der Schicht 1, charakteristisch | $c'_{k,1}$ | $0$ | kPa | berechnet |
| Kohäsion der Schicht 2, charakteristisch | $c'_{k,2}$ | $0$ | kPa | berechnet |
| Kohäsion der Schicht 3, charakteristisch | $c'_{k,3}$ | $5$ | kPa | berechnet |
| Dicke der Schicht 1 | $d_{1}$ | $2$ | m | Vorgabe |
| Dicke der Schicht 2 | $d_{2}$ | $6$ | m | Vorgabe |
| Dicke der Schicht 3 | $d_{3}$ | $15$ | m | Vorgabe |
| Reibungswinkel Pfahl–Boden in der Schicht 2, als Teil von φ'\_k | $k_{\delta,2}$ | $1$ |  | Vorgabe |
| Reibungswinkel Pfahl–Boden in der Schicht 3, als Teil von φ'\_k | $k_{\delta,3}$ | $1$ |  | Vorgabe |
| Umrechnungsfaktor des äusseren Widerstands | $\eta_a$ | $0.7$ |  | Vorgabe |
| Umrechnungsfaktor des inneren Widerstands | $\eta_i$ | $0.8$ |  | Vorgabe |
| Umrechnungsfaktor des äusseren Widerstands quer | $\eta_{a,tr}$ | $0.7$ |  | Vorgabe |
| Raumlast der Schicht 1 über dem Grundwasser | $\gamma_{1}$ | $19$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 über dem Grundwasser | $\gamma_{2}$ | $21$ | kN/m³ | berechnet |
| Raumlast der Schicht 3 über dem Grundwasser | $\gamma_{3}$ | $22$ | kN/m³ | berechnet |
| Raumlast der Schicht 1 unter dem Grundwasser | $\gamma_{g,1}$ | $20$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 unter dem Grundwasser | $\gamma_{g,2}$ | $22$ | kN/m³ | berechnet |
| Raumlast der Schicht 3 unter dem Grundwasser | $\gamma_{g,3}$ | $23$ | kN/m³ | berechnet |
| Raumlast des Grundwassers | $\gamma_w$ | $10$ | kN/m³ | berechnet |
| Zahl der Längsstäbe | $n$ | $12$ |  | Vorgabe |
| Erfüllungsgrad äusserer Widerstand – Tragsicherheit | $\alpha_{eff,a,\text{Tragsicherheit}}$ | $1.15$ |  | berechnet |
| Erfüllungsgrad innerer Widerstand – Tragsicherheit | $\alpha_{eff,i,\text{Tragsicherheit}}$ | $5.66$ |  | berechnet |
| Erfüllungsgrad Biegung im Pfahl – Tragsicherheit | $\alpha_{eff,M,\text{Tragsicherheit}}$ | $6.84$ |  | berechnet |
| Erfüllungsgrad Querkraft im Pfahl – Tragsicherheit | $\alpha_{eff,V,\text{Tragsicherheit}}$ | $2.69$ |  | berechnet |
| Erfüllungsgrad Bettungskraft – Tragsicherheit | $\alpha_{eff,E,\text{Tragsicherheit}}$ | $2.02$ |  | berechnet |
| Erfüllungsgrad äusserer Widerstand quer – Tragsicherheit | $\alpha_{eff,tr,\text{Tragsicherheit}}$ | $3.30$ |  | berechnet |
| Reibungswinkel der Schicht 1, charakteristisch | $\varphi'_{k,1}$ | $30$ | ° | berechnet |
| Reibungswinkel der Schicht 2, charakteristisch | $\varphi'_{k,2}$ | $32$ | ° | berechnet |
| Reibungswinkel der Schicht 3, charakteristisch | $\varphi'_{k,3}$ | $36$ | ° | berechnet |
| Durchmesser der Längsstäbe | $\varnothing_l$ | $20$ | mm | Vorgabe |
| Durchmesser der Wendel | $\varnothing_w$ | $10$ | mm | Vorgabe |
| Mantelreibung in der Schicht 1, charakteristisch | $q_{s,k,1}$ | $0$ | kPa | Vorgabe |
| Ganghöhe der Wendel | $s_w$ | $150$ | mm | Vorgabe |
| Querfeder, Kopf eingespannt | $K_{HH}$ | $149.93$ | MN/m | berechnet |
| Kopplung am Kopf | $K_{HM}$ | $-249.35$ | MN | berechnet |
| Drehfeder, Kopf nicht verschoben | $K_{MM}$ | $743.14$ | MNm/rad | berechnet |
| Querfeder, Kopf frei drehbar | $k_h$ | $66.26$ | MN/m | berechnet |
| Längsfeder auf Druck | $k_v$ | $1095$ | MN/m | berechnet |
| Längsfeder auf Zug | $k_{v,Z}$ | $936$ | MN/m | berechnet |
| Tiefe des Pfahlkopfs unter Terrain | $t_K$ | $1.5$ | m | Vorgabe |
| Tiefe unter Terrain, bis zu der die Bettung quer von null an wächst | $t_{red}$ | $2$ | m | Vorgabe |
| Tiefe des höchsten Grundwasserspiegels unter Terrain | $t_w$ | $3$ | m | Vorgabe |
| Grösstkorndurchmesser | $D_{max}$ | $32$ | mm | Vorgabe |
| Betrachtete Breite (x) | $b$ | $1000$ | mm | Vorgabe |
| Betrachtete Breite (y) | $b_y$ | $1000$ | mm | Vorgabe |
| Bewehrungsmass je Kubikmeter Beton | $\mu_s$ | $123$ | kg/m³ | berechnet |
| Überdeckung oben | $c_{nom,o}$ | $35$ | mm | Vorgabe |
| Überdeckung unten | $c_{nom,u}$ | $35$ | mm | Vorgabe |
| Höhe der Distanzhalter (OK innere untere bis UK innere obere Lage) | $h_{Dist}$ | $176$ | mm | berechnet |
| Grösstes Mass der Einlage (Breite oder Höhe) | $e_{Einlage}$ | $0$ | mm | Vorgabe |
| Plattendicke | $h$ | $300$ | mm | Vorgabe |
| Momentenwiderstand bei N\_Ed = 0, Zug oben | $M_{Rd}^{-}(N_{Ed} = 0)$ | $-78.3$ | kNm | berechnet |
| Momentenwiderstand bei N\_Ed = 0, Zug unten | $M_{Rd}^{+}(N_{Ed} = 0)$ | $230.6$ | kNm | berechnet |
| Druckwiderstand bei M\_Ed = 0 | $N_{Rd}^{-}(M_{Ed} = 0)$ | $-6000$ | kN | berechnet |
| Zugwiderstand bei M\_Ed = 0 | $N_{Rd}^{+}(M_{Ed} = 0)$ | $748.8$ | kN | berechnet |
| Querkraftwiderstand ohne Bügel bei M\_Ed = 0 und N\_Ed = 0 | $V_{Rd,max}$ | $266.3$ | kN/m | berechnet |
| Querkraftwiderstand ohne Bügel bei M\_Ed = M\_Rd und N\_Ed = 0 | $V_{Rd,min}$ | $162.9$ | kN/m | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug oben | $\left(x/d\right)^{-}$ | $0.078$ |  | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten | $\left(x/d\right)^{+}$ | $0.258$ |  | berechnet |
| Bewehrungsquerschnitt 1. Lage Grundbewehrung | $A_{s,1,y,g}$ | $754$ | mm² | berechnet |
| Stabdurchmesser 1. Lage Grundbewehrung | $\varnothing_{1,y,g}$ | $12$ | mm | Vorgabe |
| Teilung 1. Lage Grundbewehrung | $s_{1,y,g}$ | $150$ | mm | Vorgabe |
| Tiefe 1. Lage Grundbewehrung ab Oberkante | $z_{1,y,g}$ | $259$ | mm | berechnet |
| Bewehrungsquerschnitt 2. Lage Grundbewehrung | $A_{s,2,x,g}$ | $1696$ | mm² | berechnet |
| Stabdurchmesser 2. Lage Grundbewehrung | $\varnothing_{2,x,g}$ | $18$ | mm | Vorgabe |
| Teilung 2. Lage Grundbewehrung | $s_{2,x,g}$ | $150$ | mm | Vorgabe |
| Tiefe 2. Lage Grundbewehrung ab Oberkante | $z_{2,x,g}$ | $244$ | mm | berechnet |
| Bewehrungsquerschnitt 2. Lage Zulage | $A_{s,2,x,z}$ | $754$ | mm² | berechnet |
| Stabdurchmesser 2. Lage Zulage | $\varnothing_{2,x,z}$ | $12$ | mm | Vorgabe |
| Teilung 2. Lage Zulage | $s_{2,x,z}$ | $150$ | mm | Vorgabe |
| Tiefe 2. Lage Zulage ab Oberkante | $z_{2,x,z}$ | $241$ | mm | berechnet |
| Bewehrungsquerschnitt 3. Lage Grundbewehrung | $A_{s,3,x,g}$ | $754$ | mm² | berechnet |
| Stabdurchmesser 3. Lage Grundbewehrung | $\varnothing_{3,x,g}$ | $12$ | mm | Vorgabe |
| Teilung 3. Lage Grundbewehrung | $s_{3,x,g}$ | $150$ | mm | Vorgabe |
| Tiefe 3. Lage Grundbewehrung ab Oberkante | $z_{3,x,g}$ | $53$ | mm | berechnet |
| Bewehrungsquerschnitt 4. Lage Grundbewehrung | $A_{s,4,y,g}$ | $754$ | mm² | berechnet |
| Stabdurchmesser 4. Lage Grundbewehrung | $\varnothing_{4,y,g}$ | $12$ | mm | Vorgabe |
| Teilung 4. Lage Grundbewehrung | $s_{4,y,g}$ | $150$ | mm | Vorgabe |
| Tiefe 4. Lage Grundbewehrung ab Oberkante | $z_{4,y,g}$ | $41$ | mm | berechnet |
| Erfüllungsgrad Duktilität – 2. Lage | $\alpha_{eff,D,2}$ | $1.36$ |  | berechnet |
| Bezogene Druckzonenhöhe – 2. Lage | $\left(x/d\right)_{2}$ | $0.258$ |  | berechnet |
| Erfüllungsgrad Duktilität – 3. Lage | $\alpha_{eff,D,3}$ | $4.49$ |  | berechnet |
| Bezogene Druckzonenhöhe – 3. Lage | $\left(x/d\right)_{3}$ | $0.078$ |  | berechnet |
| Erfüllungsgrad lichter Abstand – 1. Lage | $\alpha_{eff,KR,a,1}$ | $4.31$ |  | berechnet |
| Erfüllungsgrad lichter Abstand – 2. Lage | $\alpha_{eff,KR,a,2}$ | $1.88$ |  | berechnet |
| Erfüllungsgrad lichter Abstand – 3. Lage | $\alpha_{eff,KR,a,3}$ | $4.31$ |  | berechnet |
| Erfüllungsgrad lichter Abstand – 4. Lage | $\alpha_{eff,KR,a,4}$ | $4.31$ |  | berechnet |
| Erfüllungsgrad Teilung – 2. Lage | $\alpha_{eff,KR,s,2}$ | $4.00$ |  | berechnet |
| Erfüllungsgrad Teilung – 3. Lage | $\alpha_{eff,KR,s,3}$ | $2.00$ |  | berechnet |
| Momentenwiderstand bei N\_Ed (x-Richtung) – Feld | $M_{Rd,x}(N_{Ed})_{\text{Feld}}$ | $230.6$ | kNm | berechnet |
| Erfüllungsgrad x-Richtung – Feld | $\alpha_{eff,x,\text{Feld}}$ | $2.31$ |  | berechnet |
| Momentenwiderstand bei N\_Ed (x-Richtung) – Feld mit Druck | $M_{Rd,x}(N_{Ed})_{\text{Feld mit Druck}}$ | $248.5$ | kNm | berechnet |
| Erfüllungsgrad x-Richtung – Feld mit Druck | $\alpha_{eff,x,\text{Feld mit Druck}}$ | $2.48$ |  | berechnet |
| Momentenwiderstand bei N = 0, negativ (x-Richtung) | $M_{Rd,x}(N=0)^{-}$ | $-78.3$ | kNm | berechnet |
| Momentenwiderstand bei N = 0, positiv (x-Richtung) | $M_{Rd,x}(N=0)^{+}$ | $230.6$ | kNm | berechnet |
| Grösster positiver Momentenwiderstand (x-Richtung) | $M_{Rd,x}^{+}$ | $319$ | kNm | berechnet |
| Grösster negativer Momentenwiderstand (x-Richtung) | $M_{Rd,x}^{-}$ | $-251.7$ | kNm | berechnet |
| Grösste aufnehmbare Druckkraft (x-Richtung) | $N_{Rd,x}^{-}$ | $-6000$ | kN | berechnet |
| Grösste aufnehmbare Zugkraft (x-Richtung) | $N_{Rd,x}^{+}$ | $1393.2$ | kN | berechnet |
| Momentenwiderstand bei N\_Ed (x-Richtung) – Stütze | $M_{Rd,x}(N_{Ed})_{\text{Stütze}}$ | $78.3$ | kNm | berechnet |
| Erfüllungsgrad x-Richtung – Stütze | $\alpha_{eff,x,\text{Stütze}}$ | $1.57$ |  | berechnet |
| Erfüllungsgrad Rissnormalkraft – 2. Lage x | $\alpha_{eff,NR,2,x}$ | $3.24$ |  | berechnet |
| Erfüllungsgrad Rissnormalkraft – 3. Lage x | $\alpha_{eff,NR,3,x}$ | $0.996$ |  | berechnet |
| Erfüllungsgrad Stahlspannung aus Rissbreite x-Richtung – Feld (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld (60 \%)}}$ | $4.47$ |  | berechnet |
| Erfüllungsgrad Stahlspannung aus Rissbreite x-Richtung – Feld mit Druck (60 %) | $\alpha_{eff,\sigma,w,x,\text{Feld mit Druck (60 \%)}}$ | $6.74$ |  | berechnet |
| Erfüllungsgrad Stahlspannung aus Rissbreite x-Richtung – Stütze (60 %) | $\alpha_{eff,\sigma,w,x,\text{Stütze (60 \%)}}$ | $3.03$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – 2. Lage x | $\alpha_{eff,SV,2,x}$ | $5.57$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – 3. Lage x | $\alpha_{eff,SV,3,x}$ | $1.89$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen unter Zug – 2. Lage x | $\alpha_{eff,SZ,2,x}$ | $2.82$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen unter Zug – 3. Lage x | $\alpha_{eff,SZ,3,x}$ | $0.87$ |  | berechnet |
| Erfüllungsgrad Verformung – Feld | $\alpha_{eff,w,\text{Feld}}$ | $1.17$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – 2. Lage x | $\alpha_{eff,ZB,2,x}$ | $6.49$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – 3. Lage x | $\alpha_{eff,ZB,3,x}$ | $2.12$ |  | berechnet |
| Vergrösserungsfaktor der Durchbiegung, Zug oben | $\omega_w'$ | $7.86$ |  | berechnet |
| Vergrösserungsfaktor der Durchbiegung, Zug unten | $\omega_w$ | $4.18$ |  | berechnet |
| Fläche des Bruttoquerschnitts | $A$ | $180000$ | mm² | berechnet |
| Stahlfläche der Bewehrung | $A_{s,tot}$ | $1483$ | mm² | berechnet |
| Trägheitsmoment um y | $I_y$ | $5400$ | ·10⁶ mm⁴ | berechnet |
| Deviationsmoment | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | berechnet |
| Trägheitsmoment um z | $I_z$ | $1350$ | ·10⁶ mm⁴ | berechnet |
| Grösste Neigung der Druckdiagonalen | $\alpha_{max}$ | $45$ | ° | Vorgabe |
| Kleinste Neigung der Druckdiagonalen | $\alpha_{min}$ | $30$ | ° | Vorgabe |
| Abminderung der Betondruckfestigkeit in der Druckdiagonalen | $k_c$ | $0.55$ |  | Vorgabe |
| Momentenwiderstand bei N\_Ed = 0, Zug links | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $70.4$ | kNm | berechnet |
| Momentenwiderstand bei N\_Ed = 0, Zug oben | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-56.2$ | kNm | berechnet |
| Momentenwiderstand bei N\_Ed = 0, Zug rechts | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-70.4$ | kNm | berechnet |
| Momentenwiderstand bei N\_Ed = 0, Zug unten | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $277.7$ | kNm | berechnet |
| Druckwiderstand bei gleichmässiger Dehnung | $N_{Rd}^{-}$ | $-4163.5$ | kN | berechnet |
| Zugwiderstand bei gleichmässiger Dehnung | $N_{Rd}^{+}$ | $644.7$ | kN | berechnet |
| Torsionswiderstand der Schubwände, allein | $T_{Rd}$ | $78.9$ | kNm | berechnet |
| Querkraftwiderstand in y der Schubwände, allein | $V_{y,Rd}$ | $157.7$ | kN | berechnet |
| Querkraftwiderstand in z der Schubwände, allein | $V_{z,Rd}$ | $394.3$ | kN | berechnet |
| Bewehrungsmass je Kubikmeter Beton | $\mu_s$ | $65$ | kg/m³ | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug links | $\left(x/d\right)_{z}^{+}$ | $0.317$ |  | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug oben | $\left(x/d\right)_{y}^{-}$ | $0.079$ |  | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug rechts | $\left(x/d\right)_{z}^{-}$ | $0.317$ |  | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten | $\left(x/d\right)_{y}^{+}$ | $0.167$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug links | $\alpha_{eff,x/d,\text{Zug links}}$ | $1.10$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug oben | $\alpha_{eff,x/d,\text{Zug oben}}$ | $4.41$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug rechts | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $1.10$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug unten | $\alpha_{eff,x/d,\text{Zug unten}}$ | $2.10$ |  | berechnet |
| Erfüllungsgrad Biegung und Normalkraft – Feld | $\alpha_{eff,\text{Feld}}$ | $1.34$ |  | berechnet |
| Erfüllungsgrad Biegung und Normalkraft – GZT, L2 bei x = 2.99 m | $\alpha_{eff,\text{GZT, L2 bei x = 2.99 m}}$ | $1.85$ |  | berechnet |
| Erfüllungsgrad Biegung und Normalkraft – GZT, L2 bei x = 6.00 m | $\alpha_{eff,\text{GZT, L2 bei x = 6.00 m}}$ | $3.74$ |  | berechnet |
| Grösste aufnehmbare Druckkraft | $N_{Rd}^{-}$ | $-4163.5$ | kN | berechnet |
| Grösste aufnehmbare Zugkraft | $N_{Rd}^{+}$ | $644.7$ | kN | berechnet |
| Erfüllungsgrad Rissnormalkraft – ganzer Querschnitt | $\alpha_{eff,NR}$ | $1.63$ |  | berechnet |
| Erfüllungsgrad Stahlspannung aus Rissbreite – Feld (60 %) | $\alpha_{eff,\sigma,w,\text{Feld (60 \%)}}$ | $3.52$ |  | berechnet |
| Erfüllungsgrad Stahlspannung aus Rissbreite – Quasi-ständig, L2 bei x = 0.00 m | $\alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 0.00 m}}$ | $9.22$ |  | berechnet |
| Erfüllungsgrad Stahlspannung aus Rissbreite – Quasi-ständig, L2 bei x = 3.04 m | $\alpha_{eff,\sigma,w,\text{Quasi-ständig, L2 bei x = 3.04 m}}$ | $2.96$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug links | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.83$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug oben | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.18$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug rechts | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.83$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug unten | $\alpha_{eff,Riss,\text{Zug unten}}$ | $5.85$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen unter Zug – ganzer Querschnitt | $\alpha_{eff,SZ}$ | $1.42$ |  | berechnet |
| Moment der Längszugkraft um y – Feld | $\Delta M_y$ | $0$ | kNm | berechnet |
| Moment der Längszugkraft um z – Feld | $\Delta M_z$ | $-13$ | kNm | berechnet |
| Längszugkraft aus Querkraft und Torsion – Feld | $\Delta N$ | $311.8$ | kN | berechnet |
| Erfüllungsgrad Querkraft und Torsion – Feld | $\alpha_{eff,V,\text{Feld}}$ | $1.75$ |  | berechnet |
| Moment der Längszugkraft um y – GZT, L2 bei x = 2.99 m | $\Delta M_y$ | $0$ | kNm | berechnet |
| Moment der Längszugkraft um z – GZT, L2 bei x = 2.99 m | $\Delta M_z$ | $0$ | kNm | berechnet |
| Längszugkraft aus Querkraft und Torsion – GZT, L2 bei x = 2.99 m | $\Delta N$ | $0$ | kN | berechnet |
| Moment der Längszugkraft um y – GZT, L2 bei x = 6.00 m | $\Delta M_y$ | $0$ | kNm | berechnet |
| Moment der Längszugkraft um z – GZT, L2 bei x = 6.00 m | $\Delta M_z$ | $0$ | kNm | berechnet |
| Längszugkraft aus Querkraft und Torsion – GZT, L2 bei x = 6.00 m | $\Delta N$ | $172.6$ | kN | berechnet |
| Erfüllungsgrad Querkraft und Torsion – GZT, L2 bei x = 6.00 m | $\alpha_{eff,V,\text{GZT, L2 bei x = 6.00 m}}$ | $3.96$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug links | $\alpha_{eff,ZB,\text{Zug links}}$ | $2.21$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug oben | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.26$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug rechts | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $2.21$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug unten | $\alpha_{eff,ZB,\text{Zug unten}}$ | $6.70$ |  | berechnet |
| Schwerpunkt, y | $y_S$ | $150$ | mm | berechnet |
| Schwerpunkt, z | $z_S$ | $300$ | mm | berechnet |
| Fläche des Bruttoquerschnitts | $A$ | $5000000$ | mm² | berechnet |
| Stahlfläche der Bewehrung | $A_{s,tot}$ | $30762$ | mm² | berechnet |
| Trägheitsmoment um y | $I_y$ | $64635416.7$ | ·10⁶ mm⁴ | berechnet |
| Deviationsmoment | $I_{yz}$ | $0$ | ·10⁶ mm⁴ | berechnet |
| Trägheitsmoment um z | $I_z$ | $91510416.7$ | ·10⁶ mm⁴ | berechnet |
| Grösste Neigung der Druckdiagonalen | $\alpha_{max}$ | $45$ | ° | Vorgabe |
| Kleinste Neigung der Druckdiagonalen | $\alpha_{min}$ | $30$ | ° | Vorgabe |
| Abminderung der Betondruckfestigkeit in der Druckdiagonalen | $k_c$ | $0.55$ |  | Vorgabe |
| Momentenwiderstand bei N\_Ed = 0, Zug links | $M_{z,Rd}^{+}(N_{Ed} = 0)$ | $79089.7$ | kNm | berechnet |
| Momentenwiderstand bei N\_Ed = 0, Zug oben | $M_{y,Rd}^{-}(N_{Ed} = 0)$ | $-65766.6$ | kNm | berechnet |
| Momentenwiderstand bei N\_Ed = 0, Zug rechts | $M_{z,Rd}^{-}(N_{Ed} = 0)$ | $-79089.7$ | kNm | berechnet |
| Momentenwiderstand bei N\_Ed = 0, Zug unten | $M_{y,Rd}^{+}(N_{Ed} = 0)$ | $65766.6$ | kNm | berechnet |
| Druckwiderstand bei gleichmässiger Dehnung | $N_{Rd}^{-}$ | $-111689.7$ | kN | berechnet |
| Zugwiderstand bei gleichmässiger Dehnung | $N_{Rd}^{+}$ | $13375$ | kN | berechnet |
| Bewehrungsmass je Kubikmeter Beton | $\mu_s$ | $48$ | kg/m³ | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug links | $\left(x/d\right)_{z}^{+}$ | $0.021$ |  | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug oben | $\left(x/d\right)_{y}^{-}$ | $0.023$ |  | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug rechts | $\left(x/d\right)_{z}^{-}$ | $0.021$ |  | berechnet |
| Bezogene Druckzonenhöhe bei N\_Ed = 0, Zug unten | $\left(x/d\right)_{y}^{+}$ | $0.023$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug links | $\alpha_{eff,x/d,\text{Zug links}}$ | $17.06$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug oben | $\alpha_{eff,x/d,\text{Zug oben}}$ | $15.32$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug rechts | $\alpha_{eff,x/d,\text{Zug rechts}}$ | $17.06$ |  | berechnet |
| Erfüllungsgrad Duktilität – Zug unten | $\alpha_{eff,x/d,\text{Zug unten}}$ | $15.32$ |  | berechnet |
| Grösste aufnehmbare Druckkraft | $N_{Rd}^{-}$ | $-111689.7$ | kN | berechnet |
| Grösste aufnehmbare Zugkraft | $N_{Rd}^{+}$ | $13375$ | kN | berechnet |
| Erfüllungsgrad Rissnormalkraft – ganzer Querschnitt | $\alpha_{eff,NR}$ | $1.19$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug links | $\alpha_{eff,Riss,\text{Zug links}}$ | $2.01$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug oben | $\alpha_{eff,Riss,\text{Zug oben}}$ | $1.97$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug rechts | $\alpha_{eff,Riss,\text{Zug rechts}}$ | $2.01$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen – Zug unten | $\alpha_{eff,Riss,\text{Zug unten}}$ | $1.97$ |  | berechnet |
| Erfüllungsgrad sprödes Versagen unter Zug – ganzer Querschnitt | $\alpha_{eff,SZ}$ | $1.04$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug links | $\alpha_{eff,ZB,\text{Zug links}}$ | $1.72$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug oben | $\alpha_{eff,ZB,\text{Zug oben}}$ | $1.70$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug rechts | $\alpha_{eff,ZB,\text{Zug rechts}}$ | $1.72$ |  | berechnet |
| Erfüllungsgrad Zwängung auf Biegung – Zug unten | $\alpha_{eff,ZB,\text{Zug unten}}$ | $1.70$ |  | berechnet |
| Schwerpunkt, y | $y_S$ | $6000$ | mm | berechnet |
| Schwerpunkt, z | $z_S$ | $5000$ | mm | berechnet |
| Thermischer Beiwert | $C_T$ | $1$ |  | Vorgabe |
| Meereshöhe des Standorts | $H_M$ | $600$ | m | Vorgabe |
| Neigung der linken Dachseite | $\alpha_1$ | $20$ | ° | Vorgabe |
| Neigung der rechten Dachseite | $\alpha_2$ | $45$ | ° | Vorgabe |
| Breite des Gebäudes längs des Firsts | $b$ | $30$ | m | Vorgabe |
| Dynamischer Faktor | $c_d$ | $1$ |  | Vorgabe |
| Tiefe des Gebäudes quer zum First | $d$ | $15$ | m | Vorgabe |
| Höhe des Gebäudes bis zum höchsten Punkt | $h$ | $10$ | m | Vorgabe |
| Reduktionsbeiwert, selten | $\psi_0$ | $0.9$ |  | berechnet |
| Reduktionsbeiwert, häufig | $\psi_1$ | $0.58$ |  | berechnet |
| Reduktionsbeiwert, quasi-ständig | $\psi_2$ | $0$ |  | berechnet |
| Schneelast: Dach links | $q_{k,1}$ | $1.26$ | kN/m² | berechnet |
| Schneelast: Dach rechts | $q_{k,2}$ | $0.63$ | kN/m² | berechnet |
| Schneelast auf waagrechtem Gelände | $s_k$ | $1.58$ | kN/m² | berechnet |
| Windkraft quer zum First | $Q_{k,1}$ | $194.9$ | kN | berechnet |
| Windkraft längs des Firsts | $Q_{k,2}$ | $83.7$ | kN | berechnet |
| Windkraft lotrecht | $Q_{k,3}$ | $-174.6$ | kN | berechnet |
| Staudruck am höchsten Punkt | $q_p$ | $0.9$ | kN/m² | berechnet |
| Breite des Fundaments | $B$ | $2$ | m | Vorgabe |
| Länge des Fundaments | $L$ | $2.5$ | m | Vorgabe |
| M\_E-Wert der Schicht 1, Erstbelastung | $M_{E,1}$ | $60$ | MN/m² | berechnet |
| M\_E-Wert der Schicht 2, Erstbelastung | $M_{E,2}$ | $15$ | MN/m² | berechnet |
| M\_E-Wert der Schicht 3, Erstbelastung | $M_{E,3}$ | $100$ | MN/m² | berechnet |
| M\_E-Wert der Schicht 1, Wiederbelastung | $M'_{E,1}$ | $180$ | MN/m² | berechnet |
| M\_E-Wert der Schicht 2, Wiederbelastung | $M'_{E,2}$ | $45$ | MN/m² | berechnet |
| M\_E-Wert der Schicht 3, Wiederbelastung | $M'_{E,3}$ | $250$ | MN/m² | berechnet |
| Dicke der Schicht 1 | $d_{1}$ | $2$ | m | Vorgabe |
| Dicke der Schicht 2 | $d_{2}$ | $3$ | m | Vorgabe |
| Dicke der Schicht 3 | $d_{3}$ | $4$ | m | Vorgabe |
| Grösste Dicke einer Teilschicht | $\Delta z_{max}$ | $0.5$ | m | Vorgabe |
| Erfüllungsgrad Setzung | $\alpha_{eff,s}$ | $2.54$ |  | berechnet |
| Pressung aus Erstbelastung | $q_E$ | $196$ | kN/m² | Vorgabe |
| Pressung aus Wiederbelastung | $q_W$ | $24$ | kN/m² | Vorgabe |
| Zulässige Setzung, je Bauwerk festzulegen | $s_{zul}$ | $25$ | mm | Vorgabe |
| Breite des Fundaments | $B$ | $3.1$ | m | Vorgabe |
| M\_E-Wert der Schicht 1, Erstbelastung | $M_{E,1}$ | $100$ | MN/m² | berechnet |
| M\_E-Wert der Schicht 1, Wiederbelastung | $M'_{E,1}$ | $250$ | MN/m² | berechnet |
| Dicke der Schicht 1 | $d_{1}$ | $5.4$ | m | Vorgabe |
| Grösste Dicke einer Teilschicht | $\Delta z_{max}$ | $0.5$ | m | Vorgabe |
| Erfüllungsgrad Setzung | $\alpha_{eff,s}$ | $8.56$ |  | berechnet |
| Pressung aus Erstbelastung | $q_E$ | $58.1$ | kN/m² | Vorgabe |
| Pressung aus Wiederbelastung | $q_W$ | $21.6$ | kN/m² | Vorgabe |
| Zulässige Setzung, je Bauwerk festzulegen | $s_{zul}$ | $20$ | mm | Vorgabe |
| Breite des Fundaments | $B$ | $2$ | m | Vorgabe |
| M\_E-Wert der Schicht 1, Erstbelastung | $M_{E,1}$ | $100$ | MN/m² | berechnet |
| M\_E-Wert der Schicht 1, Wiederbelastung | $M'_{E,1}$ | $250$ | MN/m² | berechnet |
| Dicke der Schicht 1 | $d_{1}$ | $5.4$ | m | Vorgabe |
| Grösste Dicke einer Teilschicht | $\Delta z_{max}$ | $0.5$ | m | Vorgabe |
| Erfüllungsgrad Setzung | $\alpha_{eff,s}$ | $20.41$ |  | berechnet |
| Pressung aus Erstbelastung | $q_E$ | $31.7$ | kN/m² | Vorgabe |
| Pressung aus Wiederbelastung | $q_W$ | $21.6$ | kN/m² | Vorgabe |
| Zulässige Setzung, je Bauwerk festzulegen | $s_{zul}$ | $20$ | mm | Vorgabe |
| Grösstkorn | $D_{max}$ | $32$ | mm | Vorgabe |
| Höhe der Mauer von der Sohle bis zur Oberkante | $H$ | $4$ | m | Vorgabe |
| Ständige waagrechte Kraft am Kopf der Mauer | $H_G$ | $0$ | kN/m | Vorgabe |
| Veränderliche waagrechte Kraft am Kopf der Mauer | $H_Q$ | $0$ | kN/m | Vorgabe |
| Zusammendrückungsmodul des Baugrunds | $M_E$ | $100$ | MN/m² | berechnet |
| Ständiges Moment am Kopf der Mauer | $M_G$ | $0$ | kNm/m | Vorgabe |
| Veränderliches Moment am Kopf der Mauer | $M_Q$ | $0$ | kNm/m | Vorgabe |
| Ständige Normalkraft am Kopf der Mauer | $N_G$ | $0$ | kN/m | Vorgabe |
| Veränderliche Normalkraft am Kopf der Mauer | $N_Q$ | $0$ | kN/m | Vorgabe |
| Neigung des Geländes hinter der Mauer | $\beta$ | $0$ | ° | Vorgabe |
| Überdeckung der Wand, vorn und hinten | $c_W$ | $40$ | mm | Vorgabe |
| Kohäsion der Schicht 1, charakteristisch | $c'_{k,1}$ | $0$ | kPa | berechnet |
| Kohäsion der Schicht 2, charakteristisch | $c'_{k,2}$ | $5$ | kPa | berechnet |
| Überdeckung der Fussplatte oben | $c_o$ | $40$ | mm | Vorgabe |
| Überdeckung der Fussplatte unten | $c_u$ | $50$ | mm | Vorgabe |
| Dicke der Schicht 1 | $d_{1}$ | $3.4$ | m | Vorgabe |
| Dicke der Schicht 2 | $d_{2}$ | $6$ | m | Vorgabe |
| Dicke der Wand oben | $d_o$ | $0.3$ | m | Vorgabe |
| Dicke der Wand unten, an der Fussplatte | $d_u$ | $0.3$ | m | Vorgabe |
| Erdbeschleunigung | $g$ | $10$ | m/s² | Vorgabe |
| Raumlast der Schicht 1 über dem Grundwasser | $\gamma_{1}$ | $21$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 über dem Grundwasser | $\gamma_{2}$ | $22$ | kN/m³ | berechnet |
| Lastbeiwert des Erddrucks aus Boden und Auflast | $\gamma_{G,Q}$ | $1.35$ |  | Vorgabe |
| Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten | $\gamma_{G,inf}$ | $1$ |  | Vorgabe |
| Lastbeiwert des Gewichts, günstig, für das Kippen | $\gamma_{G,inf,1}$ | $0.9$ |  | Vorgabe |
| Lastbeiwert des Gewichts, ungünstig | $\gamma_{G,sup}$ | $1.35$ |  | Vorgabe |
| Lastbeiwert der veränderlichen Lasten ausser dem Erddruck | $\gamma_Q$ | $1.5$ |  | Vorgabe |
| Raumlast der Schicht 1 unter dem Grundwasser | $\gamma_{g,1}$ | $22$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 unter dem Grundwasser | $\gamma_{g,2}$ | $23$ | kN/m³ | berechnet |
| Dicke der Fussplatte | $h_F$ | $0.4$ | m | Vorgabe |
| Länge der Fussplatte hinter der Wand | $l_H$ | $2.1$ | m | Vorgabe |
| Länge der Fussplatte vor der Wand | $l_V$ | $0.7$ | m | Vorgabe |
| Anteil des Ruhedrucks am erhöhten aktiven Erddruck | $\mu$ | $0.5$ |  | Vorgabe |
| Erfüllungsgrad Biegung – Fussplatte hinten | $\alpha_{M,\text{Fussplatte hinten}}$ | $2.23$ |  | berechnet |
| Erfüllungsgrad Biegung – Fussplatte vorn | $\alpha_{M,\text{Fussplatte vorn}}$ | $5.15$ |  | berechnet |
| Erfüllungsgrad Biegung – Wand | $\alpha_{M,\text{Wand}}$ | $1.44$ |  | berechnet |
| Erfüllungsgrad Druckzonenhöhe – Fussplatte hinten | $\alpha_{x/d,\text{Fussplatte hinten}}$ | $2.83$ |  | berechnet |
| Erfüllungsgrad Druckzonenhöhe – Fussplatte vorn | $\alpha_{x/d,\text{Fussplatte vorn}}$ | $4.58$ |  | berechnet |
| Erfüllungsgrad Druckzonenhöhe – Wand | $\alpha_{x/d,\text{Wand}}$ | $2.03$ |  | berechnet |
| Erfüllungsgrad Resultierende im Kern | $\alpha_{eff,KW}$ | $1.74$ |  | berechnet |
| Erfüllungsgrad Kippen | $\alpha_{eff,KF}$ | $2.66$ |  | berechnet |
| Erfüllungsgrad Mindestbewehrung gegen Risse – Fussplatte längs | $\alpha_{MB,\text{Fussplatte längs}}$ | $1.06$ |  | berechnet |
| Erfüllungsgrad Mindestbewehrung gegen Risse – Fussplatte oben | $\alpha_{MB,\text{Fussplatte oben}}$ | $1.75$ |  | berechnet |
| Erfüllungsgrad Mindestbewehrung gegen Risse – Fussplatte unten | $\alpha_{MB,\text{Fussplatte unten}}$ | $1.06$ |  | berechnet |
| Erfüllungsgrad Mindestbewehrung gegen Risse – Wand hinten | $\alpha_{MB,\text{Wand hinten}}$ | $2.24$ |  | berechnet |
| Erfüllungsgrad Mindestbewehrung gegen Risse – Wand längs | $\alpha_{MB,\text{Wand längs}}$ | $1.36$ |  | berechnet |
| Erfüllungsgrad Mindestbewehrung gegen Risse – Wand vorn | $\alpha_{MB,\text{Wand vorn}}$ | $1.36$ |  | berechnet |
| Erfüllungsgrad Querkraft – Fussplatte hinten | $\alpha_{V,\text{Fussplatte hinten}}$ | $3.53$ |  | berechnet |
| Erfüllungsgrad Querkraft – Fussplatte vorn | $\alpha_{V,\text{Fussplatte vorn}}$ | $5.54$ |  | berechnet |
| Erfüllungsgrad Querkraft – Wand | $\alpha_{V,\text{Wand}}$ | $2.31$ |  | berechnet |
| Erfüllungsgrad Sprödes Versagen – Fussplatte hinten | $\alpha_{SV,\text{Fussplatte hinten}}$ | $3.38$ |  | berechnet |
| Erfüllungsgrad Sprödes Versagen – Fussplatte vorn | $\alpha_{SV,\text{Fussplatte vorn}}$ | $2.04$ |  | berechnet |
| Erfüllungsgrad Sprödes Versagen – Wand | $\alpha_{SV,\text{Wand}}$ | $4.14$ |  | berechnet |
| Reibungswinkel der Schicht 1, charakteristisch | $\varphi'_{k,1}$ | $32$ | ° | berechnet |
| Reibungswinkel der Schicht 2, charakteristisch | $\varphi'_{k,2}$ | $36$ | ° | berechnet |
| Durchmesser der Längseisen | $\varnothing_l$ | $14$ | mm | Vorgabe |
| Durchmesser der Bewehrung in der Fussplatte oben | $\varnothing_{F,o}$ | $18$ | mm | Vorgabe |
| Durchmesser der Bewehrung in der Fussplatte unten | $\varnothing_{F,u}$ | $14$ | mm | Vorgabe |
| Durchmesser der Bewehrung in der Wand hinten | $\varnothing_{W,h}$ | $18$ | mm | Vorgabe |
| Durchmesser der Bewehrung in der Wand vorn | $\varnothing_{W,v}$ | $14$ | mm | Vorgabe |
| Anteil der veränderlichen Lasten im Gebrauch | $\psi$ | $1$ |  | Vorgabe |
| Ständige Auflast auf dem Gelände | $q_G$ | $0$ | kN/m² | Vorgabe |
| Veränderliche Auflast auf dem Gelände | $q_Q$ | $10$ | kN/m² | Vorgabe |
| Teilung der Längseisen | $s_l$ | $150$ | mm | Vorgabe |
| Teilung der Bewehrung in der Fussplatte oben | $s_{F,o}$ | $150$ | mm | Vorgabe |
| Teilung der Bewehrung in der Fussplatte unten | $s_{F,u}$ | $150$ | mm | Vorgabe |
| Teilung der Bewehrung in der Wand hinten | $s_{W,h}$ | $150$ | mm | Vorgabe |
| Teilung der Bewehrung in der Wand vorn | $s_{W,v}$ | $150$ | mm | Vorgabe |
| Tiefe der Sohle unter dem Gelände vorn | $t$ | $1$ | m | Vorgabe |
| Höhe der Mauer von der Sohle bis zur Oberkante | $H$ | $3$ | m | Vorgabe |
| Ständige waagrechte Kraft am Kopf der Mauer | $H_G$ | $0$ | kN/m | Vorgabe |
| Veränderliche waagrechte Kraft am Kopf der Mauer | $H_Q$ | $0$ | kN/m | Vorgabe |
| Ständiges Moment am Kopf der Mauer | $M_G$ | $0$ | kNm/m | Vorgabe |
| Veränderliches Moment am Kopf der Mauer | $M_Q$ | $0$ | kNm/m | Vorgabe |
| Ständige Normalkraft am Kopf der Mauer | $N_G$ | $0$ | kN/m | Vorgabe |
| Veränderliche Normalkraft am Kopf der Mauer | $N_Q$ | $0$ | kN/m | Vorgabe |
| Ausladung der Rückseite nach unten | $a_H$ | $0.4$ | m | Vorgabe |
| Ausladung der Vorderseite nach unten | $a_V$ | $1.1$ | m | Vorgabe |
| Neigung des Geländes hinter der Mauer | $\beta$ | $0$ | ° | Vorgabe |
| Kohäsion der Schicht 1, charakteristisch | $c'_{k,1}$ | $0$ | kPa | berechnet |
| Kohäsion der Schicht 2, charakteristisch | $c'_{k,2}$ | $5$ | kPa | berechnet |
| Dicke der Schicht 1 | $d_{1}$ | $2.4$ | m | Vorgabe |
| Dicke der Schicht 2 | $d_{2}$ | $6$ | m | Vorgabe |
| Breite der Mauer oben | $d_o$ | $0.5$ | m | Vorgabe |
| Erdbeschleunigung | $g$ | $10$ | m/s² | Vorgabe |
| Raumlast der Schicht 1 über dem Grundwasser | $\gamma_{1}$ | $21$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 über dem Grundwasser | $\gamma_{2}$ | $22$ | kN/m³ | berechnet |
| Lastbeiwert des Erddrucks aus Boden und Auflast | $\gamma_{G,Q}$ | $1.35$ |  | Vorgabe |
| Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten | $\gamma_{G,inf}$ | $1$ |  | Vorgabe |
| Lastbeiwert des Gewichts, günstig, für das Kippen | $\gamma_{G,inf,1}$ | $0.9$ |  | Vorgabe |
| Lastbeiwert des Gewichts, ungünstig | $\gamma_{G,sup}$ | $1.35$ |  | Vorgabe |
| Lastbeiwert der veränderlichen Lasten ausser dem Erddruck | $\gamma_Q$ | $1.5$ |  | Vorgabe |
| Raumlast der Schicht 1 unter dem Grundwasser | $\gamma_{g,1}$ | $22$ | kN/m³ | berechnet |
| Raumlast der Schicht 2 unter dem Grundwasser | $\gamma_{g,2}$ | $23$ | kN/m³ | berechnet |
| Anteil des Ruhedrucks am erhöhten aktiven Erddruck | $\mu$ | $0.5$ |  | Vorgabe |
| Erfüllungsgrad Abscheren in der Mauer | $\alpha_{eff,V}$ | $6.96$ |  | berechnet |
| Erfüllungsgrad Exzentrischer Druck in der Mauer | $\alpha_{eff,M-N}$ | $2.38$ |  | berechnet |
| Erfüllungsgrad Resultierende im Kern | $\alpha_{eff,KW}$ | $1.11$ |  | berechnet |
| Erfüllungsgrad Kippen | $\alpha_{eff,KF}$ | $2.95$ |  | berechnet |
| Erfüllungsgrad Klaffende Fuge in der Mauer | $\alpha_{eff,KL}$ | $2.22$ |  | berechnet |
| Reibungswinkel der Schicht 1, charakteristisch | $\varphi'_{k,1}$ | $32$ | ° | berechnet |
| Reibungswinkel der Schicht 2, charakteristisch | $\varphi'_{k,2}$ | $36$ | ° | berechnet |
| Anteil der veränderlichen Lasten im Gebrauch | $\psi$ | $1$ |  | Vorgabe |
| Ständige Auflast auf dem Gelände | $q_G$ | $0$ | kN/m² | Vorgabe |
| Veränderliche Auflast auf dem Gelände | $q_Q$ | $10$ | kN/m² | Vorgabe |
| Tiefe der Sohle unter dem Gelände vorn | $t$ | $1$ | m | Vorgabe |
| Dicke der Kehlnaht, auf jeder Seite des Blechs | $a$ | $7$ | mm | Vorgabe |
| Randabstand im Blech oben und unten | $e_1$ | $40$ | mm | Vorgabe |
| Randabstand im Blech zu seinem Ende | $e_2$ | $40$ | mm | Vorgabe |
| Randabstand im Steg zum Ende des Trägers | $e_T$ | $40$ | mm | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Spalt zwischen dem Träger und dem tragenden Bauteil | $g$ | $10$ | mm | Vorgabe |
| Erfüllungsgrad Abscheren der Schrauben – GZT | $\alpha_{Fv,\text{GZT}}$ | $1.76$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $2.95$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT | $\alpha_{Fw,\text{GZT}}$ | $3.80$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.80$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $2.84$ |  | berechnet |
| Abstand der Schrauben übereinander | $p_1$ | $60$ | mm | Vorgabe |
| Schrauben übereinander | $n_1$ | $3$ |  | Vorgabe |
| Dicke des Fahnenblechs | $t$ | $10$ | mm | Vorgabe |
| Abstand untereinander, längs der Faser des Stabs | $a_1$ | $85$ | mm | Vorgabe |
| Abstand der Reihen, quer zur Faser des Stabs | $a_2$ | $85$ | mm | Vorgabe |
| Von der äussersten Spalte bis zum Hirnholz des Stabs | $a_3$ | $85$ | mm | Vorgabe |
| Breite des Holzes | $b$ | $60$ | mm | Vorgabe |
| Breite des zweiten Holzes, bei zweien die eines einzelnen | $b_2$ | $120$ | mm | Vorgabe |
| Durchmesser der Stifte | $d$ | $12$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Zugfestigkeit der Bolzen | $f_{u,k}$ | $400$ | N/mm² | Vorgabe |
| Winkel zwischen Stab und zweitem Holz | $\gamma$ | $90$ | ° | Vorgabe |
| Höhe des Holzes | $h$ | $200$ | mm | Vorgabe |
| Höhe des zweiten Holzes, quer zu seiner Faser | $h_2$ | $200$ | mm | Vorgabe |
| Erfüllungsgrad Holz im Anschluss – GZT | $\alpha_{Hn,\text{GZT}}$ | $3.85$ |  | berechnet |
| Erfüllungsgrad Bolzen im Holz – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.58$ |  | berechnet |
| Reihen übereinander | $n_1$ | $2$ |  | Vorgabe |
| Hintereinander, längs der Faser | $n_2$ | $2$ |  | Vorgabe |
| Breite der Stütze, quer zur Schwelle | $b$ | $140$ | mm | Vorgabe |
| Breite der Schwelle | $b_2$ | $140$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Tiefe der Stütze, längs der Schwelle | $h$ | $140$ | mm | Vorgabe |
| Höhe der Schwelle | $h_2$ | $140$ | mm | Vorgabe |
| Erfüllungsgrad Druck zwischen den Hölzern – GZT | $\alpha_{Fc90,\text{GZT}}$ | $1.23$ |  | berechnet |
| Vorholz der Schwelle links der Stütze | $v_l$ | $200$ | mm | Vorgabe |
| Vorholz der Schwelle rechts der Stütze | $v_r$ | $200$ | mm | Vorgabe |
| Breite des Trägers | $b$ | $140$ | mm | Vorgabe |
| Breite des Unterzugs, längs des Trägers | $b_2$ | $140$ | mm | Vorgabe |
| Tiefe der Ausklinkung | $\Delta h$ | $40$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Höhe des Trägers | $h$ | $240$ | mm | Vorgabe |
| Höhe des Unterzugs | $h_2$ | $280$ | mm | Vorgabe |
| Auflagerlänge, längs des Trägers | $l$ | $140$ | mm | Vorgabe |
| Erfüllungsgrad Querkraft an der Ausklinkung – GZT | $\alpha_{Fv90,\text{GZT}}$ | $1.29$ |  | berechnet |
| Erfüllungsgrad Druck zwischen den Hölzern – GZT | $\alpha_{Fc90,\text{GZT}}$ | $2.45$ |  | berechnet |
| Vom Rand des Auflagers bis zur Ecke der Ausklinkung | $s$ | $10$ | mm | Vorgabe |
| Überstand des Trägers über das Auflager hinaus | $ü$ | $0$ | mm | Vorgabe |
| Vorholz des Unterzugs auf der einen Seite des Trägers | $v_l$ | $400$ | mm | Vorgabe |
| Vorholz des Unterzugs auf der anderen Seite des Trägers | $v_r$ | $400$ | mm | Vorgabe |
| Vorholz des Gurts, von seinem Ende bis zum Einschnitt | $a_v$ | $250$ | mm | Vorgabe |
| Breite der Strebe | $b$ | $140$ | mm | Vorgabe |
| Breite des Gurts | $b_2$ | $140$ | mm | Vorgabe |
| Winkel zwischen Strebe und Gurt | $\beta$ | $45$ | ° | Vorgabe |
| Höhe der Strebe, quer zu ihrer Achse | $d$ | $160$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Höhe des Gurts | $h$ | $200$ | mm | Vorgabe |
| Erfüllungsgrad Druck am Versatz – GZT | $\alpha_{Fca,\text{GZT}}$ | $1.17$ |  | berechnet |
| Erfüllungsgrad Gurt am Versatz – GZT | $\alpha_{Fva,\text{GZT}}$ | $1.69$ |  | berechnet |
| Tiefe des Einschnitts | $t_v$ | $40$ | mm | Vorgabe |
| Breite des Betons unter der Stütze, in der Richtung der Flansche | $B$ | $1500$ | mm | Vorgabe |
| Durchmesser des gerippten Stabs | $\varnothing_A$ | $20$ | mm | Vorgabe |
| Höhe des Betons unter der Stütze | $H$ | $1000$ | mm | Vorgabe |
| Länge des Betons unter der Stütze, in der Richtung des Stegs | $L$ | $1500$ | mm | Vorgabe |
| Dicke der Kehlnaht rings um die Stütze | $a$ | $6$ | mm | Vorgabe |
| Breite der Fussplatte, in der Richtung der Flansche | $b_p$ | $300$ | mm | Vorgabe |
| Abstand der Anker vom Rand der Platte, in der Richtung des Stegs | $e_A$ | $50$ | mm | Vorgabe |
| Druckfestigkeit des Mörtels, charakteristisch | $f_{ck,m}$ | $50$ | N/mm² | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Länge der Fussplatte, in der Richtung des Stegs | $h_p$ | $400$ | mm | Vorgabe |
| Länge der Anker im Beton, gerade | $l_v$ | $900$ | mm | Vorgabe |
| Reibbeiwert zwischen Fussplatte und Mörtel | $\mu$ | $0.2$ |  | Vorgabe |
| Anker je Seite der Stütze | $n_A$ | $2$ |  | Vorgabe |
| Erfüllungsgrad Anker auf Zug – GZT | $\alpha_{T,\text{GZT}}$ | $1.11$ |  | berechnet |
| Erfüllungsgrad Druck unter dem Flansch – GZT | $\alpha_{C,\text{GZT}}$ | $2.59$ |  | berechnet |
| Erfüllungsgrad Kehlnähte am Fuss – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.69$ |  | berechnet |
| Erfüllungsgrad Querkraft am Fuss – GZT | $\alpha_{V,\text{GZT}}$ | $2.00$ |  | berechnet |
| Erfüllungsgrad Biegung der Fussplatte – GZT | $\alpha_{Mp,\text{GZT}}$ | $6.02$ |  | berechnet |
| Abstand der Anker untereinander, längs des Flanschs | $p_A$ | $150$ | mm | Vorgabe |
| Lichter Abstand der Anker zu den Stäben im Fundament | $s_A$ | $0$ | mm | Vorgabe |
| Dicke der Fussplatte | $t$ | $30$ | mm | Vorgabe |
| Dicke der Mörtelfuge | $t_m$ | $30$ | mm | Vorgabe |
| Durchmesser der Stäbe durch die Fuge | $\varnothing$ | $12$ | mm | Vorgabe |
| Höhe des Betons unter der Fuge | $H$ | $500$ | mm | Vorgabe |
| Breite des Streifens, für den die Kräfte gelten | $b$ | $1000$ | mm | Vorgabe |
| Überdeckung der Stäbe zur Seite | $c$ | $35$ | mm | Vorgabe |
| Dicke der Fuge, in der Richtung von V | $d$ | $250$ | mm | Vorgabe |
| Länge der Stäbe über der Fuge | $l_o$ | $650$ | mm | Vorgabe |
| Länge der Stäbe unter der Fuge | $l_u$ | $300$ | mm | Vorgabe |
| Erfüllungsgrad Normalkraft und Moment in der Fuge – GZT | $\alpha_{MN,\text{GZT}}$ | $1.86$ |  | berechnet |
| Erfüllungsgrad Schub in der Fuge – GZT | $\alpha_{V,\text{GZT}}$ | $5.95$ |  | berechnet |
| Erfüllungsgrad Länge der Stäbe – GZT | $\alpha_{l,\text{GZT}}$ | $1.24$ |  | berechnet |
| Abstand der Stäbe von Achse zu Achse | $s$ | $150$ | mm | Vorgabe |
| Breite des Betons unter der Stütze, längs b | $B$ | $500$ | mm | Vorgabe |
| Höhe des Betons unter der Stütze | $H$ | $500$ | mm | Vorgabe |
| Länge des Betons unter der Stütze, längs h | $L$ | $500$ | mm | Vorgabe |
| Widerstand des Stützenschuhs gegen die Querkraft | $V_{R,d}$ | $12$ | kN | Vorgabe |
| Widerstand des Stützenschuhs gegen Zug | $Z_{R,d}$ | $20$ | kN | Vorgabe |
| Breite der Stütze | $b$ | $140$ | mm | Vorgabe |
| Breite der Fussplatte, längs b | $b_p$ | $180$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $0.8$ |  | Vorgabe |
| Druckfestigkeit des Mörtels, charakteristisch | $f_{ck,m}$ | $50$ | N/mm² | Vorgabe |
| Tiefe der Stütze | $h$ | $140$ | mm | Vorgabe |
| Länge der Fussplatte, längs h | $h_p$ | $180$ | mm | Vorgabe |
| Erfüllungsgrad Druck auf Mörtel und Beton – GZT | $\alpha_{N,\text{GZT}}$ | $5.01$ |  | berechnet |
| Erfüllungsgrad Druck im Holz – GZT | $\alpha_{Fc,\text{GZT}}$ | $1.89$ |  | berechnet |
| Erfüllungsgrad Querkraft und Abheben am Holz – GZT | $\alpha_{V,\text{GZT}}$ | $2.40$ |  | berechnet |
| Erfüllungsgrad Querkraft und Abheben am Holz – Wind hebt ab | $\alpha_{V,\text{Wind hebt ab}}$ | $1.11$ |  | berechnet |
| Dicke der Fussplatte | $t$ | $15$ | mm | Vorgabe |
| Dicke der Mörtelfuge | $t_m$ | $20$ | mm | Vorgabe |
| Dicke der Kehlnähte am Steg des Trägers | $a_w$ | $4$ | mm | Vorgabe |
| Dicke der Kehlnähte an den Flanschen des Trägers | $a_f$ | $6$ | mm | Vorgabe |
| Längsdruckspannung in der Stütze am Knoten, bezogen auf f\_y/γ\_M1 | $\eta_S$ | $1$ |  | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Erfüllungsgrad Kehlnaht am Flansch – GZT | $\alpha_{Ff,\text{GZT}}$ | $1.97$ |  | berechnet |
| Erfüllungsgrad Biegung im Knoten – GZT | $\alpha_{M,\text{GZT}}$ | $1.52$ |  | berechnet |
| Erfüllungsgrad Schubfeld in der Stütze – GZT | $\alpha_{VKn,\text{GZT}}$ | $1.70$ |  | berechnet |
| Erfüllungsgrad Kehlnaht am Steg – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.14$ |  | berechnet |
| Breite der Laschen aussen am Flansch | $b_L$ | $150$ | mm | Vorgabe |
| Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten | $e_1$ | $40$ | mm | Vorgabe |
| Fuge zwischen den beiden Trägern | $g$ | $10$ | mm | Vorgabe |
| Schrauben hintereinander am Steg, auf einer Seite des Stosses | $m_w$ | $2$ |  | Vorgabe |
| Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite | $n_f$ | $3$ |  | Vorgabe |
| Schrauben übereinander am Steg | $n_w$ | $3$ |  | Vorgabe |
| Erfüllungsgrad Abscheren der Schrauben – GZT | $\alpha_{Fv,\text{GZT}}$ | $2.78$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $3.69$ |  | berechnet |
| Erfüllungsgrad Zug im Flansch am Stoss – GZT | $\alpha_{Nf,\text{GZT}}$ | $1.80$ |  | berechnet |
| Erfüllungsgrad Druck in den Laschen – GZT | $\alpha_{NL,\text{GZT}}$ | $2.78$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.86$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $2.28$ |  | berechnet |
| Abstand der Schrauben hintereinander, am Flansch und am Steg | $p_1$ | $60$ | mm | Vorgabe |
| Abstand der Schrauben am Steg übereinander | $p_z$ | $70$ | mm | Vorgabe |
| Dicke der Laschen aussen am Flansch | $t_L$ | $12$ | mm | Vorgabe |
| Dicke einer Lasche am Steg | $t_S$ | $8$ | mm | Vorgabe |
| Abstand der beiden Reihen am Flansch, quer zum Steg | $w$ | $90$ | mm | Vorgabe |
| Breite der Laschen aussen am Flansch | $b_L$ | $200$ | mm | Vorgabe |
| Randabstand am Ende der Laschen und des Profils, am Steg auch oben und unten | $e_1$ | $40$ | mm | Vorgabe |
| Schrauben hintereinander am Steg, auf einer Seite des Stosses | $m_w$ | $2$ |  | Vorgabe |
| Schrauben hintereinander am Flansch, in jeder der zwei Reihen einer Seite | $n_f$ | $3$ |  | Vorgabe |
| Schrauben übereinander am Steg | $n_w$ | $2$ |  | Vorgabe |
| Erfüllungsgrad Abscheren der Schrauben – GZT | $\alpha_{Fv,\text{GZT}}$ | $4.10$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – Wind hebt ab | $\alpha_{Fv,\text{Wind hebt ab}}$ | $5.67$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $6.38$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – Wind hebt ab | $\alpha_{sig,\text{Wind hebt ab}}$ | $10.34$ |  | berechnet |
| Erfüllungsgrad Zug im Flansch am Stoss – GZT | $\alpha_{Nf,\text{GZT}}$ | $6.04$ |  | berechnet |
| Erfüllungsgrad Zug im Flansch am Stoss – Wind hebt ab | $\alpha_{Nf,\text{Wind hebt ab}}$ | $7.43$ |  | berechnet |
| Erfüllungsgrad Kontakt in der Fuge – GZT | $\alpha_{NK,\text{GZT}}$ | $3.30$ |  | berechnet |
| Erfüllungsgrad Druck in den Laschen – GZT | $\alpha_{NL,\text{GZT}}$ | $6.10$ |  | berechnet |
| Erfüllungsgrad Druck in den Laschen – Wind hebt ab | $\alpha_{NL,\text{Wind hebt ab}}$ | $13.18$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $4.69$ |  | berechnet |
| Erfüllungsgrad Lochleibung – Wind hebt ab | $\alpha_{Fb,\text{Wind hebt ab}}$ | $5.27$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $4.52$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – Wind hebt ab | $\alpha_{net,\text{Wind hebt ab}}$ | $5.07$ |  | berechnet |
| Abstand der Schrauben hintereinander, am Flansch und am Steg | $p_1$ | $60$ | mm | Vorgabe |
| Abstand der Schrauben am Steg übereinander | $p_z$ | $50$ | mm | Vorgabe |
| Dicke der Laschen aussen am Flansch | $t_L$ | $12$ | mm | Vorgabe |
| Dicke einer Lasche am Steg | $t_S$ | $8$ | mm | Vorgabe |
| Abstand der beiden Reihen am Flansch, quer zum Steg | $w$ | $110$ | mm | Vorgabe |
| Abstand untereinander, längs der Faser | $a_1$ | $85$ | mm | Vorgabe |
| Abstand der Reihen quer zur Faser | $a_2$ | $50$ | mm | Vorgabe |
| Von der vordersten Spalte bis zum Hirnholz | $a_3$ | $85$ | mm | Vorgabe |
| Breite des Holzes | $b$ | $160$ | mm | Vorgabe |
| Durchmesser der Stifte | $d$ | $12$ | mm | Vorgabe |
| Randabstand im Blech zu seinem Ende | $e_x$ | $40$ | mm | Vorgabe |
| Randabstand im Blech oben und unten | $e_z$ | $40$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Zugfestigkeit des Stabdübels | $f_{u,k}$ | $360$ | N/mm² | Vorgabe |
| Höhe des Holzes | $h$ | $240$ | mm | Vorgabe |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $4.43$ |  | berechnet |
| Erfüllungsgrad Holz im Anschluss – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.34$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $10.25$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $3.77$ |  | berechnet |
| Erfüllungsgrad Stabdübel im Holz – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.21$ |  | berechnet |
| Reihen übereinander | $n_1$ | $3$ |  | Vorgabe |
| Breite eines Schlitzes | $s$ | $10$ | mm | Vorgabe |
| Hintereinander, längs der Faser | $n_2$ | $4$ |  | Vorgabe |
| Dicke eines Schlitzblechs | $t$ | $8$ | mm | Vorgabe |
| Vom Gelenk bis zum Hirnholz | $u$ | $20$ | mm | Vorgabe |
| Knickwiderstand einer Schraube im Holz, als Bemessungswert | $R_{k,d}$ | $7$ | kN | Vorgabe |
| Zugwiderstand einer Schraube, als Bemessungswert | $R_{t,d}$ | $12$ | kN | Vorgabe |
| Mindestabstand vom Hirnholz zum Schwerpunkt des Gewindes | $a_{e,min}$ | $40$ | mm | Vorgabe |
| Mindestabstand zweier Schrauben, die sich kreuzen | $a_{x,min}$ | $12$ | mm | Vorgabe |
| Abstand gleich gerichteter Schrauben nebeneinander | $a_y$ | $56$ | mm | Vorgabe |
| Abstand der Reihen übereinander, in der Fuge gemessen | $a_z$ | $70$ | mm | Vorgabe |
| Winkel zwischen Schraube und Achse des Nebenträgers | $\alpha$ | $45$ | ° | Vorgabe |
| Breite des Nebenträgers | $b$ | $140$ | mm | Vorgabe |
| Breite des Hauptträgers | $b_2$ | $140$ | mm | Vorgabe |
| Abstand der beiden Schrauben eines Paars, wo sie sich kreuzen | $c$ | $12$ | mm | Vorgabe |
| Nenndurchmesser der Schrauben | $d$ | $8$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Höhe des Nebenträgers | $h$ | $200$ | mm | Vorgabe |
| Höhe des Hauptträgers | $h_2$ | $240$ | mm | Vorgabe |
| Gewinde im Nebenträger, längs der Schraube | $l_1$ | $120$ | mm | Vorgabe |
| Gewinde im Hauptträger, längs der Schraube | $l_2$ | $120$ | mm | Vorgabe |
| Erfüllungsgrad Gewinde im Holz – GZT | $\alpha_{Rax,\text{GZT}}$ | $1.46$ |  | berechnet |
| Erfüllungsgrad Zug und Knicken der Schrauben – GZT | $\alpha_{Rt,\text{GZT}}$ | $1.65$ |  | berechnet |
| Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers | $o$ | $0$ | mm | Vorgabe |
| Paare übereinander | $n_z$ | $1$ |  | Vorgabe |
| Paare nebeneinander | $n_y$ | $2$ |  | Vorgabe |
| Abstand untereinander, längs der Faser | $a_1$ | $40$ | mm | Vorgabe |
| Abstand der Reihen quer zur Faser | $a_2$ | $20$ | mm | Vorgabe |
| Von der vordersten Spalte bis zum Hirnholz | $a_3$ | $60$ | mm | Vorgabe |
| Breite des Holzes | $b$ | $120$ | mm | Vorgabe |
| Durchmesser der Stifte | $d$ | $4$ | mm | Vorgabe |
| Durchmesser der Löcher im Blech | $d_0$ | $5$ | mm | Vorgabe |
| Randabstand im Blech zu seinem Ende | $e_x$ | $10$ | mm | Vorgabe |
| Randabstand im Blech oben und unten | $e_z$ | $10$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Zugfestigkeit der Nägel, mindestens | $f_{u,k}$ | $600$ | N/mm² | Vorgabe |
| Höhe des Holzes | $h$ | $200$ | mm | Vorgabe |
| Länge eines Nagels | $l$ | $50$ | mm | Vorgabe |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $3.38$ |  | berechnet |
| Erfüllungsgrad Holz im Anschluss – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.35$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $7.40$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $3.67$ |  | berechnet |
| Erfüllungsgrad Nägel im Holz – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.97$ |  | berechnet |
| Abstand der Löcher im Blech, in beiden Richtungen | $a_L$ | $20$ | mm | Vorgabe |
| Reihen übereinander | $n_1$ | $5$ |  | Vorgabe |
| Hintereinander, längs der Faser | $n_2$ | $4$ |  | Vorgabe |
| Dicke eines Blechs | $t$ | $2$ | mm | Vorgabe |
| Vom Gelenk bis zum Hirnholz | $u$ | $5$ | mm | Vorgabe |
| Abstand untereinander, längs der Faser | $a_1$ | $40$ | mm | Vorgabe |
| Abstand der Reihen quer zur Faser | $a_2$ | $20$ | mm | Vorgabe |
| Von der vordersten Spalte bis zum Hirnholz | $a_3$ | $60$ | mm | Vorgabe |
| Breite des Holzes | $b$ | $100$ | mm | Vorgabe |
| Durchmesser der Stifte | $d$ | $4$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Zugfestigkeit der Nägel, mindestens | $f_{u,k}$ | $600$ | N/mm² | Vorgabe |
| Höhe des Holzes | $h$ | $200$ | mm | Vorgabe |
| Länge eines Nagels | $l$ | $100$ | mm | Vorgabe |
| Erfüllungsgrad Holz im Anschluss – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.61$ |  | berechnet |
| Erfüllungsgrad Nägel im Holz – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.35$ |  | berechnet |
| Reihen übereinander | $n_1$ | $6$ |  | Vorgabe |
| Hintereinander, längs der Faser | $n_2$ | $4$ |  | Vorgabe |
| Dicke einer Lasche | $t_L$ | $40$ | mm | Vorgabe |
| Von der Mitte des Stosses bis zum Hirnholz | $u$ | $0$ | mm | Vorgabe |
| Widerstand gegen Zug längs des Nebenträgers | $R_{N,k}$ | $0$ | kN | Vorgabe |
| Widerstand gegen eine Last nach unten | $R_{ab,k}$ | $20$ | kN | Vorgabe |
| Widerstand gegen Abheben | $R_{auf,k}$ | $0$ | kN | Vorgabe |
| Breite des Nebenträgers | $b$ | $100$ | mm | Vorgabe |
| Breite des Hauptträgers | $b_2$ | $140$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Höhe des Nebenträgers | $h$ | $200$ | mm | Vorgabe |
| Höhe des Hauptträgers | $h_2$ | $240$ | mm | Vorgabe |
| Höhe des Balkenschuhs, vom Boden aus | $h_S$ | $150$ | mm | Vorgabe |
| Erfüllungsgrad Formteil nach Datenblatt – GZT | $\alpha_{Rp,\text{GZT}}$ | $1.47$ |  | berechnet |
| Von der Oberkante des Hauptträgers bis zur Oberkante des Nebenträgers | $o$ | $0$ | mm | Vorgabe |
| Von der Unterkante des Nebenträgers zum obersten Nagel | $z_o$ | $130$ | mm | Vorgabe |
| Von der Unterkante des Nebenträgers zum untersten Nagel | $z_u$ | $20$ | mm | Vorgabe |
| Widerstand der Verstärkung gegen Querzug, als Bemessungswert | $R_{90,d}$ | $5$ | kN | Vorgabe |
| Widerstand eines Winkels längs des oberen Holzes | $R_{H,k}$ | $4$ | kN | Vorgabe |
| Widerstand eines Winkels gegen Abheben | $R_{auf,k}$ | $6$ | kN | Vorgabe |
| Breite des oberen Holzes | $b$ | $100$ | mm | Vorgabe |
| Breite des unteren Holzes | $b_2$ | $140$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Höhe des oberen Holzes | $h$ | $200$ | mm | Vorgabe |
| Höhe des unteren Holzes | $h_2$ | $200$ | mm | Vorgabe |
| Erfüllungsgrad Formteil nach Datenblatt – Wind hebt ab | $\alpha_{Rp,\text{Wind hebt ab}}$ | $1.28$ |  | berechnet |
| Erfüllungsgrad Druck zwischen den Hölzern – Volle Last | $\alpha_{Nc,\text{Volle Last}}$ | $2.22$ |  | berechnet |
| Erfüllungsgrad Querzug im Holz – Wind hebt ab | $\alpha_{Ft90,\text{Wind hebt ab}}$ | $1.59$ |  | berechnet |
| Von der Fuge zwischen den Hölzern zum obersten Nagel | $z_o$ | $80$ | mm | Vorgabe |
| Wie tief die Nägel von oben ins untere Holz reichen | $z_u$ | $60$ | mm | Vorgabe |
| Breite des Betons, quer zum Träger | $B$ | $1000$ | mm | Vorgabe |
| Höhe des Betons unter der Lagerplatte | $H$ | $1000$ | mm | Vorgabe |
| Abstand der Lagerplatte vom vorderen Rand des Betons | $a_R$ | $40$ | mm | Vorgabe |
| Breite der Lagerplatte, quer zum Träger | $b_p$ | $200$ | mm | Vorgabe |
| Tiefe des Betons, längs des Trägers | $d$ | $250$ | mm | Vorgabe |
| Druckfestigkeit des Mörtels, charakteristisch | $f_{ck,m}$ | $50$ | N/mm² | Vorgabe |
| Länge der Lagerplatte, längs des Trägers | $l_p$ | $150$ | mm | Vorgabe |
| Reibbeiwert zwischen Lagerplatte und Mörtel | $\mu$ | $0.2$ |  | Vorgabe |
| Erfüllungsgrad Druck unter der Lagerplatte – GZT | $\alpha_{N,\text{GZT}}$ | $2.21$ |  | berechnet |
| Erfüllungsgrad Kraft längs des Trägers – GZT | $\alpha_{V,\text{GZT}}$ | $4.00$ |  | berechnet |
| Erfüllungsgrad Steg über dem Auflager – GZT | $\alpha_{Fcw,\text{GZT}}$ | $3.77$ |  | berechnet |
| Dicke der Lagerplatte | $t$ | $20$ | mm | Vorgabe |
| Dicke der Mörtelfuge | $t_m$ | $20$ | mm | Vorgabe |
| Wie weit der Träger hinter der Lagerplatte weitergeht | $ü$ | $0$ | mm | Vorgabe |
| Durchmesser der Stäbe des Zugbands | $\varnothing$ | $14$ | mm | Vorgabe |
| Abstand der Last von der Stütze | $a_c$ | $150$ | mm | Vorgabe |
| Breite der Konsole | $b$ | $300$ | mm | Vorgabe |
| Breite der Lagerplatte, quer zur Konsole | $b_P$ | $200$ | mm | Vorgabe |
| Überdeckung des Zugbands, oben, zur Seite und vorn | $c$ | $35$ | mm | Vorgabe |
| Höhe der Konsole an der Stütze | $h$ | $400$ | mm | Vorgabe |
| Dicke der Stütze, in der Richtung der Konsole | $h_S$ | $400$ | mm | Vorgabe |
| Höhe der Konsole vorn | $h_v$ | $250$ | mm | Vorgabe |
| Wie weit die Konsole vor die Stütze steht | $l_K$ | $300$ | mm | Vorgabe |
| Länge der Lagerplatte, in der Richtung der Konsole | $l_P$ | $150$ | mm | Vorgabe |
| Länge der Stäbe in der Stütze | $l_S$ | $350$ | mm | Vorgabe |
| Stäbe des Zugbands | $n$ | $4$ |  | Vorgabe |
| Erfüllungsgrad Druck an der Lagerplatte – GZT | $\alpha_{N,\text{GZT}}$ | $1.92$ |  | berechnet |
| Erfüllungsgrad Schräge Strebe – GZT | $\alpha_{D,\text{GZT}}$ | $1.85$ |  | berechnet |
| Erfüllungsgrad Zugband – GZT | $\alpha_{T,\text{GZT}}$ | $1.37$ |  | berechnet |
| Erfüllungsgrad Verankerung des Zugbands – GZT | $\alpha_{l,\text{GZT}}$ | $1.24$ |  | berechnet |
| Durchmesser der Stäbe des Zugbands | $\varnothing$ | $14$ | mm | Vorgabe |
| Durchmesser der Bügel | $\varnothing_h$ | $10$ | mm | Vorgabe |
| Durchmesser der Stäbe unten im Träger | $\varnothing_u$ | $16$ | mm | Vorgabe |
| Abstand des Lagers von der Ausklinkung | $a_c$ | $100$ | mm | Vorgabe |
| Breite des Trägers und der Nase | $b$ | $300$ | mm | Vorgabe |
| Breite der Lagerplatte, quer zum Träger | $b_P$ | $200$ | mm | Vorgabe |
| Überdeckung aller Stäbe | $c$ | $35$ | mm | Vorgabe |
| Abstand des ersten Bügels von der Ausklinkung | $e_1$ | $40$ | mm | Vorgabe |
| Höhe der Nase | $h$ | $350$ | mm | Vorgabe |
| Höhe des Trägers hinter der Ausklinkung | $h_T$ | $650$ | mm | Vorgabe |
| Länge der Nase | $l_N$ | $260$ | mm | Vorgabe |
| Länge der Lagerplatte, längs des Trägers | $l_P$ | $100$ | mm | Vorgabe |
| Länge der Stäbe im Träger, ab der Ausklinkung | $l_S$ | $650$ | mm | Vorgabe |
| Stäbe des Zugbands | $n$ | $4$ |  | Vorgabe |
| Bügel der Aufhängung | $n_h$ | $4$ |  | Vorgabe |
| Stäbe unten im Träger, bis zur Stirne | $n_u$ | $3$ |  | Vorgabe |
| Erfüllungsgrad Aufhängebewehrung – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.37$ |  | berechnet |
| Erfüllungsgrad Druck an der Lagerplatte – GZT | $\alpha_{N,\text{GZT}}$ | $1.60$ |  | berechnet |
| Erfüllungsgrad Stäbe unten im Träger – GZT | $\alpha_{Tu,\text{GZT}}$ | $1.31$ |  | berechnet |
| Erfüllungsgrad Verankerung der Stäbe unten – GZT | $\alpha_{lu,\text{GZT}}$ | $1.22$ |  | berechnet |
| Erfüllungsgrad Schräge Strebe – GZT | $\alpha_{D,\text{GZT}}$ | $1.60$ |  | berechnet |
| Erfüllungsgrad Zugband – GZT | $\alpha_{T,\text{GZT}}$ | $1.36$ |  | berechnet |
| Erfüllungsgrad Verankerung des Zugbands – GZT | $\alpha_{l,\text{GZT}}$ | $1.12$ |  | berechnet |
| Abstand der Bügel unter sich | $s_h$ | $50$ | mm | Vorgabe |
| Dicke der Kehlnaht, auf jeder Seite des Blechs | $a$ | $5$ | mm | Vorgabe |
| Breite der Ankerplatte | $b_P$ | $200$ | mm | Vorgabe |
| Von den oberen Bolzen zum oberen Rand des Betons | $c_o$ | $1500$ | mm | Vorgabe |
| Von den äussersten Bolzen zum seitlichen Rand des Betons | $c_s$ | $1500$ | mm | Vorgabe |
| Von den unteren Bolzen zum unteren Rand des Betons | $c_u$ | $1500$ | mm | Vorgabe |
| Durchmesser des Schafts | $d$ | $22$ | mm | Vorgabe |
| Durchmesser des Kopfs | $d_K$ | $35$ | mm | Vorgabe |
| Dicke des Betons hinter der Platte | $d_W$ | $250$ | mm | Vorgabe |
| Abstand der Querkraft von der Platte | $e$ | $60$ | mm | Vorgabe |
| Zugfestigkeit der Bolzen | $f_{u,B}$ | $450$ | N/mm² | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Streckgrenze der Bolzen | $f_{y,B}$ | $350$ | N/mm² | Vorgabe |
| Abstand der Bolzen nebeneinander | $g$ | $120$ | mm | Vorgabe |
| Höhe des Blechs, längs der Platte | $h_B$ | $220$ | mm | Vorgabe |
| Länge der Bolzen mit Kopf, nach dem Schweissen | $h$ | $150$ | mm | Vorgabe |
| Höhe der Ankerplatte | $h_P$ | $260$ | mm | Vorgabe |
| Höhe des Kopfs | $k$ | $10$ | mm | Vorgabe |
| Kopfbolzen nebeneinander, in jeder der zwei Reihen | $n$ | $2$ |  | Vorgabe |
| Erfüllungsgrad Biegung der Ankerplatte – GZT | $\alpha_{Mp,\text{GZT}}$ | $2.96$ |  | berechnet |
| Erfüllungsgrad Druck unter der Ankerplatte – GZT | $\alpha_{C,\text{GZT}}$ | $17.93$ |  | berechnet |
| Erfüllungsgrad Beton auf Zug und Schub – GZT | $\alpha_{NV,\text{GZT}}$ | $1.35$ |  | berechnet |
| Erfüllungsgrad Beton auf Schub – GZT | $\alpha_{Vc,\text{GZT}}$ | $2.39$ |  | berechnet |
| Erfüllungsgrad Beton auf Zug – GZT | $\alpha_{Nc,\text{GZT}}$ | $1.95$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $4.36$ |  | berechnet |
| Erfüllungsgrad Stahl der Kopfbolzen – GZT | $\alpha_{B,\text{GZT}}$ | $4.12$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT | $\alpha_{Fw,\text{GZT}}$ | $3.15$ |  | berechnet |
| Abstand der zwei Reihen | $p$ | $160$ | mm | Vorgabe |
| Dicke des Blechs | $t_B$ | $12$ | mm | Vorgabe |
| Dicke der Ankerplatte | $t_P$ | $20$ | mm | Vorgabe |
| Breite des Betons unter der Stütze, in der Richtung der Flansche | $B$ | $1200$ | mm | Vorgabe |
| Höhe des Betons unter der Stütze | $H$ | $500$ | mm | Vorgabe |
| Länge des Betons unter der Stütze, in der Richtung des Stegs | $L$ | $1200$ | mm | Vorgabe |
| Dicke der Kehlnaht rings um die Stütze | $a$ | $6$ | mm | Vorgabe |
| Breite der Fussplatte, in der Richtung der Flansche | $b_p$ | $300$ | mm | Vorgabe |
| Druckfestigkeit des Mörtels, charakteristisch | $f_{ck,m}$ | $50$ | N/mm² | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Länge der Fussplatte, in der Richtung des Stegs | $h_p$ | $300$ | mm | Vorgabe |
| Reibbeiwert zwischen Fussplatte und Mörtel | $\mu$ | $0.2$ |  | Vorgabe |
| Erfüllungsgrad Druck unter der Fussplatte – GZT | $\alpha_{N,\text{GZT}}$ | $1.39$ |  | berechnet |
| Erfüllungsgrad Kehlnähte am Fuss – GZT | $\alpha_{Fw,\text{GZT}}$ | $1.52$ |  | berechnet |
| Erfüllungsgrad Querkraft am Fuss – GZT | $\alpha_{V,\text{GZT}}$ | $5.50$ |  | berechnet |
| Dicke der Fussplatte | $t$ | $25$ | mm | Vorgabe |
| Dicke der Mörtelfuge | $t_m$ | $30$ | mm | Vorgabe |
| Dicke der Kehlnaht, auf jeder Seite des Blechs | $a$ | $6$ | mm | Vorgabe |
| Randabstand im Blech oben und unten | $e_1$ | $40$ | mm | Vorgabe |
| Randabstand im Blech zu seinem Ende | $e_2$ | $40$ | mm | Vorgabe |
| Randabstand im Steg zum Ende des Trägers | $e_T$ | $40$ | mm | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Spalt zwischen dem Träger und dem tragenden Bauteil | $g$ | $10$ | mm | Vorgabe |
| Erfüllungsgrad Abscheren der Schrauben – GZT: Nutzlast, L2 am Anfang | $\alpha_{Fv,\text{GZT: Nutzlast, L2 am Anfang}}$ | $2.00$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – GZT: Nutzlast, L2 am Ende | $\alpha_{Fv,\text{GZT: Nutzlast, L2 am Ende}}$ | $2.00$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – GZT: nur ständige Lasten, L2 am Anfang | $\alpha_{Fv,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $5.17$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – GZT: nur ständige Lasten, L2 am Ende | $\alpha_{Fv,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $5.17$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – GZT günstig: Nutzlast, L2 am Anfang | $\alpha_{Fv,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $2.38$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – GZT günstig: Nutzlast, L2 am Ende | $\alpha_{Fv,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $2.38$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – GZT günstig: nur ständige Lasten, L2 am Anfang | $\alpha_{Fv,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $8.72$ |  | berechnet |
| Erfüllungsgrad Abscheren der Schrauben – GZT günstig: nur ständige Lasten, L2 am Ende | $\alpha_{Fv,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $8.72$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT: Nutzlast, L2 am Anfang | $\alpha_{sig,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.35$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT: Nutzlast, L2 am Ende | $\alpha_{sig,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.35$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT: nur ständige Lasten, L2 am Anfang | $\alpha_{sig,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $8.65$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT: nur ständige Lasten, L2 am Ende | $\alpha_{sig,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $8.65$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT günstig: Nutzlast, L2 am Anfang | $\alpha_{sig,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $3.98$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT günstig: Nutzlast, L2 am Ende | $\alpha_{sig,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $3.98$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT günstig: nur ständige Lasten, L2 am Anfang | $\alpha_{sig,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $14.60$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT günstig: nur ständige Lasten, L2 am Ende | $\alpha_{sig,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $14.60$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT: Nutzlast, L2 am Anfang | $\alpha_{Fw,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.70$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT: Nutzlast, L2 am Ende | $\alpha_{Fw,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.70$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT: nur ständige Lasten, L2 am Anfang | $\alpha_{Fw,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $9.55$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT: nur ständige Lasten, L2 am Ende | $\alpha_{Fw,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $9.55$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT günstig: Nutzlast, L2 am Anfang | $\alpha_{Fw,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $4.39$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT günstig: Nutzlast, L2 am Ende | $\alpha_{Fw,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $4.39$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT günstig: nur ständige Lasten, L2 am Anfang | $\alpha_{Fw,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $16.12$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT günstig: nur ständige Lasten, L2 am Ende | $\alpha_{Fw,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $16.12$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT: Nutzlast, L2 am Anfang | $\alpha_{Fb,\text{GZT: Nutzlast, L2 am Anfang}}$ | $2.04$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT: Nutzlast, L2 am Ende | $\alpha_{Fb,\text{GZT: Nutzlast, L2 am Ende}}$ | $2.04$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT: nur ständige Lasten, L2 am Anfang | $\alpha_{Fb,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $5.27$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT: nur ständige Lasten, L2 am Ende | $\alpha_{Fb,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $5.27$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT günstig: Nutzlast, L2 am Anfang | $\alpha_{Fb,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $2.42$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT günstig: Nutzlast, L2 am Ende | $\alpha_{Fb,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $2.42$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT günstig: nur ständige Lasten, L2 am Anfang | $\alpha_{Fb,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $8.90$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT günstig: nur ständige Lasten, L2 am Ende | $\alpha_{Fb,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $8.90$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT: Nutzlast, L2 am Anfang | $\alpha_{net,\text{GZT: Nutzlast, L2 am Anfang}}$ | $3.22$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT: Nutzlast, L2 am Ende | $\alpha_{net,\text{GZT: Nutzlast, L2 am Ende}}$ | $3.22$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT: nur ständige Lasten, L2 am Anfang | $\alpha_{net,\text{GZT: nur ständige Lasten, L2 am Anfang}}$ | $8.33$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT: nur ständige Lasten, L2 am Ende | $\alpha_{net,\text{GZT: nur ständige Lasten, L2 am Ende}}$ | $8.33$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT günstig: Nutzlast, L2 am Anfang | $\alpha_{net,\text{GZT günstig: Nutzlast, L2 am Anfang}}$ | $3.83$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT günstig: Nutzlast, L2 am Ende | $\alpha_{net,\text{GZT günstig: Nutzlast, L2 am Ende}}$ | $3.83$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT günstig: nur ständige Lasten, L2 am Anfang | $\alpha_{net,\text{GZT günstig: nur ständige Lasten, L2 am Anfang}}$ | $14.05$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT günstig: nur ständige Lasten, L2 am Ende | $\alpha_{net,\text{GZT günstig: nur ständige Lasten, L2 am Ende}}$ | $14.05$ |  | berechnet |
| Abstand der Schrauben übereinander | $p_1$ | $60$ | mm | Vorgabe |
| Schrauben übereinander | $n_1$ | $3$ |  | Vorgabe |
| Dicke des Fahnenblechs | $t$ | $10$ | mm | Vorgabe |
| Dicke der Kehlnaht, auf jeder Seite des Blechs | $a$ | $4$ | mm | Vorgabe |
| Winkel zwischen Stab und Naht | $\alpha$ | $45$ | ° | Vorgabe |
| Schrauben hintereinander | $n$ | $3$ |  | Vorgabe |
| Breite des Blechs an seinem Ende, quer zum Stab | $b_K$ | $120$ | mm | Vorgabe |
| Randabstand zum Ende des Stabs | $e_1$ | $40$ | mm | Vorgabe |
| Randabstand im Blech zu seinem Ende | $e_K$ | $40$ | mm | Vorgabe |
| Von der Systemlinie zur Mitte der Naht, längs der Naht | $e_N$ | $0$ | mm | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Von der Naht zum Ende des Stabs, auf der Systemlinie | $g$ | $60$ | mm | Vorgabe |
| Länge der Naht | $l_K$ | $260$ | mm | Vorgabe |
| Erfüllungsgrad Abscheren der Schrauben – GZT | $\alpha_{Fv,\text{GZT}}$ | $1.89$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $3.59$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT | $\alpha_{Fw,\text{GZT}}$ | $3.92$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.96$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $2.16$ |  | berechnet |
| Abstand der Schrauben längs des Stabs | $p_1$ | $60$ | mm | Vorgabe |
| Dicke des Knotenblechs | $t$ | $10$ | mm | Vorgabe |
| Vom Rücken des Winkels zu den Schrauben | $w$ | $45$ | mm | Vorgabe |
| Dicke der Kehlnaht, auf jeder Seite des Stegs | $a$ | $4$ | mm | Vorgabe |
| Randabstand in der Platte oben und unten | $e_1$ | $40$ | mm | Vorgabe |
| Randabstand in der Platte zur Seite | $e_2$ | $40$ | mm | Vorgabe |
| Zugfestigkeit des Schweissguts | $f_{uE}$ | $510$ | N/mm² | Vorgabe |
| Erfüllungsgrad Abscheren der Schrauben – GZT | $\alpha_{Fv,\text{GZT}}$ | $3.76$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $1.85$ |  | berechnet |
| Erfüllungsgrad Kehlnaht – GZT | $\alpha_{Fw,\text{GZT}}$ | $2.61$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $5.04$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $3.79$ |  | berechnet |
| Abstand der Schrauben übereinander | $p_1$ | $60$ | mm | Vorgabe |
| Schrauben übereinander, je Seite des Stegs | $n_1$ | $3$ |  | Vorgabe |
| Dicke der Stirnplatte | $t$ | $10$ | mm | Vorgabe |
| Abstand der beiden Spalten, quer zum Steg | $w$ | $110$ | mm | Vorgabe |
| Randabstand im Winkel oben und unten | $e_1$ | $40$ | mm | Vorgabe |
| Spalt zwischen dem Träger und dem tragenden Bauteil | $g$ | $10$ | mm | Vorgabe |
| Erfüllungsgrad Abscheren der Schrauben – GZT | $\alpha_{Fv,\text{GZT}}$ | $2.21$ |  | berechnet |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $3.77$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $1.22$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $2.13$ |  | berechnet |
| Abstand der Schrauben übereinander | $p_1$ | $60$ | mm | Vorgabe |
| Schrauben übereinander, in jedem Schenkel | $n_1$ | $3$ |  | Vorgabe |
| Vom Rücken des Winkels zu den Schrauben im Trägersteg | $w_1$ | $55$ | mm | Vorgabe |
| Vom Rücken des Winkels zu den Schrauben am tragenden Bauteil | $w_2$ | $55$ | mm | Vorgabe |
| Abstand untereinander, längs der Faser | $a_1$ | $115$ | mm | Vorgabe |
| Abstand der Reihen quer zur Faser | $a_2$ | $65$ | mm | Vorgabe |
| Von der vordersten Spalte bis zum Hirnholz | $a_3$ | $115$ | mm | Vorgabe |
| Breite des Holzes | $b$ | $120$ | mm | Vorgabe |
| Durchmesser der Stifte | $d$ | $16$ | mm | Vorgabe |
| Randabstand im Blech zu seinem Ende | $e_x$ | $40$ | mm | Vorgabe |
| Randabstand im Blech oben und unten | $e_z$ | $40$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Zugfestigkeit der Bolzen | $f_{u,k}$ | $400$ | N/mm² | Vorgabe |
| Höhe des Holzes | $h$ | $200$ | mm | Vorgabe |
| Erfüllungsgrad Spannung im Blech – GZT | $\alpha_{sig,\text{GZT}}$ | $9.80$ |  | berechnet |
| Erfüllungsgrad Holz im Anschluss – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.49$ |  | berechnet |
| Erfüllungsgrad Lochleibung – GZT | $\alpha_{Fb,\text{GZT}}$ | $15.67$ |  | berechnet |
| Erfüllungsgrad Riss durch die Löcher – GZT | $\alpha_{net,\text{GZT}}$ | $8.15$ |  | berechnet |
| Erfüllungsgrad Bolzen im Holz – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.05$ |  | berechnet |
| Reihen übereinander | $n_1$ | $2$ |  | Vorgabe |
| Hintereinander, längs der Faser | $n_2$ | $3$ |  | Vorgabe |
| Dicke eines Blechs | $t$ | $8$ | mm | Vorgabe |
| Vom Gelenk bis zum Hirnholz | $u$ | $20$ | mm | Vorgabe |
| Abstand untereinander, längs der Faser | $a_1$ | $115$ | mm | Vorgabe |
| Abstand der Reihen quer zur Faser | $a_2$ | $65$ | mm | Vorgabe |
| Von der vordersten Spalte bis zum Hirnholz | $a_3$ | $115$ | mm | Vorgabe |
| Breite des Holzes | $b$ | $120$ | mm | Vorgabe |
| Durchmesser der Stifte | $d$ | $16$ | mm | Vorgabe |
| Beiwert der Holzfeuchte | $\eta_w$ | $1$ |  | Vorgabe |
| Zugfestigkeit der Bolzen | $f_{u,k}$ | $400$ | N/mm² | Vorgabe |
| Höhe des Holzes | $h$ | $200$ | mm | Vorgabe |
| Erfüllungsgrad Holz im Anschluss – GZT | $\alpha_{Hn,\text{GZT}}$ | $1.63$ |  | berechnet |
| Erfüllungsgrad Bolzen im Holz – GZT | $\alpha_{Fh,\text{GZT}}$ | $1.40$ |  | berechnet |
| Reihen übereinander | $n_1$ | $2$ |  | Vorgabe |
| Hintereinander, längs der Faser | $n_2$ | $3$ |  | Vorgabe |
| Dicke einer Lasche | $t_L$ | $80$ | mm | Vorgabe |
| Von der Mitte des Stosses bis zum Hirnholz | $u$ | $0$ | mm | Vorgabe |
