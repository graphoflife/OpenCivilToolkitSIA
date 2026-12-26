---
erzeugt: ef2c88ea9eb1
art: formel
tags: [formel]
---
> [!warning] Normstelle fehlt noch
> Sie kommt vom Benutzer und wird im Code eingetragen – von dort steht sie im Bericht und hier.

*In der Herleitung: «Erfüllungsgrad»*

$$
\alpha_{eff,x} = \frac{M_{Rd}}{M_{Ed}}
$$

*In der Herleitung: «Erfüllungsgrad»*

$$
\alpha_{KW} = \frac{\eta_{K,gr}}{\eta_K}
$$

*In der Herleitung: «Erfüllungsgrad»*

$$
\alpha_{KF} = \frac{e_{gr}}{\left|e\right|}
$$

*In der Herleitung: «Erfüllungsgrad»*

$$
\alpha_{KW} = \frac{e_K}{\left|e\right|}
$$

*In der Herleitung: «Erfüllungsgrad»*

$$
\alpha_{eff,GL} = \frac{T_{Rd}}{T_{Ed}}
$$

## Grössen

| Zeichen | Bedeutung | Einheit | Woher |
| --- | --- | --- | --- |
| $M_{Rd}$ | Biegewiderstand dort | kNm | [[Widerstand bei festgehaltenem N_Ed]], [[Widerstand in der Richtung der Einwirkung]], [[Biegewiderstand einer Fuge]], [[Biegewiderstand eines Rahmenknotens]], Zwischenwert, [[Biegewiderstand]], [[Plastischer Biegewiderstand mit β]] |
| $M_{Ed}$ | – | kNm | Zwischenwert, [[Moment oben am Anschnitt]] |

## Beispiel

Mit den Zahlen aus dem Beispielprojekt:

$$
\alpha_{eff,x,\text{Feld}} = \frac{M_{Rd}}{M_{Ed}} = \frac{230.6\,\mathrm{kNm}}{100\,\mathrm{kNm}} = 2.31 \quad \Rightarrow \quad \text{erfüllt}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\alpha_{KW,\text{Quasi-ständig}} = \frac{\eta_{K,gr}}{\eta_K} = \infty \quad \Rightarrow \quad \text{erfüllt}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\alpha_{KF,\text{Tragsicherheit}} = \frac{e_{gr}}{\left|e\right|} = \infty \quad \Rightarrow \quad \text{erfüllt}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\alpha_{KW,\text{Quasi-ständig}} = \frac{e_K}{\left|e\right|} = \infty \quad \Rightarrow \quad \text{erfüllt}
$$

Mit den Zahlen aus dem Prüfprojekt «Jeder Nachweis»:

$$
\alpha_{eff,GL,\text{Tragsicherheit – ungünstig, γ\_G,sup}} = \frac{T_{Rd}}{T_{Ed}} = \infty \quad \Rightarrow \quad \text{erfüllt}
$$

## Im Code

- [[opencivil.core.nachweis#Vergleich.zeile|Vergleich.zeile]]

## Themen

- [[Biegung und Normalkraft]]
- [[Verformung]]
- [[Konstruktive Regeln]]
- [[Querkraft und Torsion]]
- [[Schiefe Biegung]]
- [[Stahlspannung aus Rissbreite]]
- [[Abscheren der Schrauben]]
- [[Lochleibung]]
- [[Riss durch die Löcher]]
- [[Spannung im Blech]]
- [[Kehlnaht]]
- [[Stabdübel im Holz]]
- [[Holz im Anschluss]]
- [[Druck unter der Fussplatte]]
- [[Querkraft am Fuss]]
- [[Kehlnähte am Fuss]]
- [[Bolzen im Holz]]
- [[Druck zwischen den Hölzern]]
- [[Querkraft an der Ausklinkung]]
- [[Druck am Versatz]]
- [[Gurt am Versatz]]
- [[Druck unter dem Flansch]]
- [[Anker auf Zug]]
- [[Biegung der Fussplatte]]
- [[Normalkraft und Moment in der Fuge]]
- [[Schub in der Fuge]]
- [[Länge der Stäbe]]
- [[Druck im Holz]]
- [[Druck auf Mörtel und Beton]]
- [[Querkraft und Abheben am Holz]]
- [[Biegung im Knoten]]
- [[Schubfeld in der Stütze]]
- [[Kehlnaht am Flansch]]
- [[Kehlnaht am Steg]]
- [[Zug im Flansch am Stoss]]
- [[Druck in den Laschen]]
- [[Kontakt in der Fuge]]
- [[Gewinde im Holz]]
- [[Zug und Knicken der Schrauben]]
- [[Nägel im Holz]]
- [[Formteil nach Datenblatt]]
- [[Querzug im Holz]]
- [[Druck unter der Lagerplatte]]
- [[Steg über dem Auflager]]
- [[Kraft längs des Trägers]]
- [[Druck an der Lagerplatte]]
- [[Schräge Strebe]]
- [[Zugband]]
- [[Verankerung des Zugbands]]
- [[Aufhängebewehrung]]
- [[Stäbe unten im Träger]]
- [[Verankerung der Stäbe unten]]
- [[Druck unter der Ankerplatte]]
- [[Biegung der Ankerplatte]]
- [[Stahl der Kopfbolzen]]
- [[Beton auf Zug]]
- [[Beton auf Schub]]
- [[Beton auf Zug und Schub]]
- [[Tiefe der Stütze im Köcher]]
- [[Druck unter dem Fuss der Stütze]]
- [[Druck der Stütze gegen den Köcher]]
- [[Ringe oben im Köcher]]
- [[Ringe unten im Köcher]]
- [[Biegung der Querwand]]
- [[Strebe in den Längswänden]]
- [[Senkrechte Stäbe des Köchers]]
- [[Stütze am Knoten]]
- [[Schub in der Stütze]]
- [[Steg hinter einem Blech]]
- [[Druck von beiden Seiten]]
- [[Nähte am Rohr]]
- [[Rohr am Schlitz]]
- [[Block im Knotenblech]]
- [[Kehlnähte]]
- [[Schrauben]]
- [[Riss und Fliessen neben den Fugen]]
- [[Schnitte der Teile]]
- [[Knicken der Bleche]]
- [[Wand hinter einem Blech]]
- [[Grundbruch]]
- [[Gleiten]]
- [[Setzung]]
- [[Äusserer Pfahlwiderstand]]
- [[Innerer Pfahlwiderstand]]
- [[Äusserer Pfahlwiderstand quer]]
- [[Innerer Pfahlwiderstand quer]]
- [[Kippen]]
- [[Resultierende im Kern]]
- [[Biegung]]
- [[Querkraft]]
- [[Druckzonenhöhe]]
- [[Sprödes Versagen]]
- [[Mindestbewehrung gegen Risse]]
- [[Exzentrischer Druck in der Mauer]]
- [[Klaffende Fuge in der Mauer]]
- [[Abscheren in der Mauer]]
- [[Erdbeben]]
- [[Duktilität]]
- [[Zwängung auf Normalkraft]]
- [[Sprödes Versagen unter Zug]]
- [[Zwängung auf Biegung]]
- [[Stahlspannung gegen Fliessen]]
- [[Knicken]]
- [[Duktilität je Richtung]]
- [[Sprödes Versagen je Richtung]]
- [[Stahlquerschnitt]]
- [[Knicken und Kippen]]
- [[Holzquerschnitt]]
- [[Knicken und Kippen eines Holzstabs]]
- [[Verbundquerschnitt]]
- [[Verbundstütze]]
- [[Blechverbunddecke]]
- [[Durchstanzen]]
- [[Steg am Blech]]
- [[Träger an der Ausklinkung]]
- [[Nähte der Rippen]]
- [[Naht der Stegbleche]]
- [[Steg von beiden Seiten]]
- [[Biegung des Stegs]]
- [[Knicken des Knotenblechs]]
- [[Mauerwerk]]
- [[Obere Bewehrung]]
- [[Örtliche Pressung]]
- [[Durchstanzen der Bodenplatte]]
- [[Querkraft der Bodenplatte]]
- [[Böschung]]

<!-- Ab hier von Hand: bleibt beim Neuerzeugen erhalten -->

## Theorie

Widerstand durch Einwirkung: 1 heisst gerade erfüllt, mehr heisst Reserve,
weniger nicht erfüllt. Beim M-N-Nachweis kommt es darauf an, in welcher
Richtung man misst:

- bei festgehaltener Normalkraft waagrecht bis zur Linie –
  $\alpha = M_{Rd}/M_{Ed}$;
- bei festgehaltenem Moment senkrecht – $\alpha = N_{Rd}/N_{Ed}$;
- als kürzester Abstand im normierten Diagramm (siehe
  [[Widerstand im normierten Diagramm]]).

«Automatisch» rechnet beide ersten Wege und nimmt den kleineren Grad. Wird
ein Fall vom Moment beherrscht, fällt der Grad bei festgehaltenem Moment
gross aus: dort ist in Richtung der Normalkraft viel Platz. Das ist kein
Fehler, sondern die Natur dieses Massstabs.

Wo ein Nachweis die Lage der Resultierenden begrenzt statt einer Kraft,
vergleicht der Grad Ausmitten: am Streifen die gerade noch zulässige mit
der vorhandenen, beim Kippen $\alpha = e_{gr}/|e|$, beim Kern
$\alpha = e_K/|e|$; am Rechteck bezogene Ausmitten, beim Kern die Summe
$\eta_K = |e_x|/B_x + |e_y|/B_y$ gegen ihre Grenze,
$\alpha = \eta_{K,gr}/\eta_K$ ([[Resultierende im Kern]]). Auch hier heisst
1 gerade erfüllt.
