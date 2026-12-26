# Unterlagen zu den Verbindungen

Die Grundlagen der App «Verbindungen» ([[TODO]]): was in der Praxis gängig ist,
welche Nachweise SIA 262, 263, 264 und 265 dafür geben, was fehlt und
Handrechnungen als Gegenprobe. Vier Helfer haben sie am 2026-12-22
zusammengetragen, aus den Normen im Ordner des Benutzers und, mit **[P]**
gekennzeichnet, aus allgemeinem Fachwissen. Der freigegebene Plan steht unter
[[Entscheide]].

Vor dem Einbauen gilt: jede Formel und Zahl noch einmal am Seitenbild der Norm
prüfen. Was gebaut ist, sagt der Code mit seiner Normstelle; diese Seite ist
die Vorarbeit für die Teile, die noch kommen.

---

## Stahl–Stahl

Stand 2026-12-22. Quellen: SIA 263:2013 samt Korrigenda C1 (13.10.2016, PDF S. 109–112), SIA 263/1:2013 samt
Korrigenda C1 (2015). Alle Formeln und Zahlen unter 2 sind am Seitenbild gelesen; gedruckte Seite = Seite des PDF.
«S. 67» heisst SIA 263, «/1 S. 22» heisst SIA 263/1.

Kennzeichen im Text:
- **[N]** steht in der Norm.
- **[P]** übliche Praxis, aus Allgemeinwissen; keine Norm, nicht nachgeschlagen. Im Code wäre das «nach Vorgabe».
- **[EC]** nicht in der SIA; Quelle wäre SN EN 1993-1-8. Sie liegt nicht vor.

### 0 Das Wichtigste

1. Die SIA regelt **Schrauben, Nähte, Lochschwächung, Krafteinleitung, Schubfeld und Hohlprofilknoten** vollständig
   genug für eine App. Sie sagt aber nicht, wie die Kräfte auf ein Schraubenbild verteilt werden; sie verlangt ein
   Gleichgewichtsmodell (6.6.3.1, S. 76; 5.4.1.8, S. 55).
2. Es gibt **eine grosse Lücke: Biegung von Stirnplatte und Stützenflansch samt Hebelkräften** (T-Stummel). Die Norm
   verlangt sie (6.2.2.4, 6.6.2.2), gibt aber keine Formel. Betroffen sind alle Stirnplatten mit Zug.
3. **Winkelprofile fehlen in der Profiltabelle** des Werkzeugs. Ohne sie gibt es keinen Winkelanschluss und keinen
   Verbandsstab aus L.
4. Der Kern kann aus wenigen Bausteinen bestehen: *Schraube*, *Schraubenbild*, *Blech mit Löchern*, *Nahtbild*,
   *Krafteinleitung*, *Schubfeld*. Eine Verbindung ist dann eine Zusammenstellung davon.

### 1 Katalog

#### 1.0 Gemeinsame Masse

| Schraube | d₀ | Regel p / e₁ / e₂ | Mindest p / e₁ / e₂ | A_s [mm²] | Wo üblich [P] |
|---|---|---|---|---|---|
| M12 | 14 | 40 / 25 / 20 | 35 / 20 / 15 | 84.3 | Geländer, Pfetten, Nebensächliches |
| M16 | 18 | 50 / 35 / 25 | 40 / 25 / 20 | 157 | leichte Träger, Verbände |
| M20 | 22 | 60 / 40 / 30 | 45 / 30 / 25 | 245 | Regelschraube im Hochbau |
| M24 | 26 | 70 / 50 / 40 | 55 / 35 / 30 | 353 | Rahmenecken, grosse Träger |
| M27 | 30 | 80 / 55 / 45 | 65 / 40 / 35 | 459 | schwere Stösse |
| M30 | 33 | 90 / 60 / 50 | 70 / 45 / 40 | 561 | selten |

- d₀ und Abstände: Tabelle 17, S. 71 [N]. Dort steht auch M10 (12; 30/20/15; 30/15/12).
- **A_s steht nicht in der SIA** (nur die Formel mit Flanken- und Kerndurchmesser, S. 67). Die Werte sind die bekannten
  der ISO 898-1; Gegenprobe: 0.64·1000·A_s trifft die Vorspannkräfte /1 S. 22 auf 1 kN genau.
- Lochspiel: M12–M24 2 mm, ab M27 3 mm (/1 5.4.3, S. 17). Passschraube: Loch = Schaft. Toleranz der übrigen Löcher
  ± 0.5 mm (/1 5.4.4).
- Sorten im Gebrauch: **4.6, 8.8 (SBS) und 10.9 (SHV)** (/1 Tabelle 1, S. 15). 5.6 steht in SIA 263, Tabelle 2, aber nicht
  in /1 Tabelle 1; 4.8, 5.8, 6.8 nennt Tabelle 2 in der Schweiz ungebräuchlich. Vorschlag: nur 4.6 / 8.8 / 10.9 anbieten.
- Bleche [P]: 8, 10, 12, 15, 20, 25, 30, 40 mm. Fahnenblech und Knotenblech meist 8–15, Stirnplatte gelenkig 8–12,
  biegesteif 15–30 (etwa Schraubendurchmesser bis 1.5 d).
- Nahtdicken [P]: a = 3, 4, 5, 6, 8, 10; darüber meist durchgeschweisst. Grenzen der Norm unter 2.8.

#### 1.1 Gelenkige Trägeranschlüsse (V, dazu kleines N)

**G1 Fahnenblech.** Ein stehendes Blech, mit zwei Kehlnähten an Stützenflansch, Stützensteg oder Hauptträgersteg
geschweisst; der Trägersteg liegt daran und ist mit einer senkrechten Reihe (selten zwei) verschraubt, einschnittig.
- Masse [P]: t = 8–12, 2–6 Schrauben M16–M24 8.8, Spalt Träger–Stütze 10–20 mm, Blechhöhe ≥ 0.6 h des Trägers.
- Kräfte: V in der Naht, Hebel z von der Naht zur Schraubenreihe. Annahme Gelenk an der Naht: die Schrauben tragen V und
  M = V·z. Annahme Gelenk in der Schraubenreihe: Blech und Naht tragen V und V·z. Siehe Lücke L2.

**G2 Winkel am Steg.** Zwei Winkel (oder einer) am Trägersteg, zweischnittig verschraubt; die abstehenden Schenkel an der
Stütze verschraubt, einschnittig.
- Masse [P]: L 80×80×8 bis L 120×120×12 oder ungleichschenklig 150×100×10; M16–M24.
- Kräfte: am Steg V und V·e (e = Winkelrücken bis Schraubenreihe); an der Stütze V/2 je Winkel und das Moment aus
  dem Hebel in der Ebene des Schenkels. Ohne Naht auf der Baustelle.

**G3 Kurze Stirnplatte (Querkraftanschluss).** Platte nur am Steg angeschweisst, kürzer als der Träger, 4–8 Schrauben.
- Masse [P]: t = 8–12 (dünn, damit sie sich verdreht), M16–M24, Wurzelmass 4–5, Höhe etwa 0.6 h.
- Kräfte: V zu gleichen Teilen auf alle Schrauben, Nähte am Steg tragen V. Kein rechnerisches Moment; die
  Verdrehbarkeit kommt aus der dünnen Platte (6.1.2, S. 66).

**G4 Nebenträger an Hauptträger, ausgeklinkt.** Wie G1–G3, aber der Oberflansch (oder beide) ist ausgeklinkt, damit die
Oberkanten bündig sind.
- Dazu: Nachweis des Restquerschnitts an der Ausklinkung mit M = V·c; Block nach Figur 29 rechts; Radius ≥ 5 mm,
  bei nicht vorwiegend ruhender Last ≥ 8 mm (/1 5.5, S. 17).

**G5 Auflagerknagge.** Blech oder Winkelstück unter dem Träger an die Stütze geschweisst, oben nur Sicherung.
- Knagge t = 30–50 [P]. Kräfte: V durch Pressung in den Trägersteg (4.6.2, 4.6.3), Naht mit V und V·e.

**G6 Träger auf Stützenkopf.** Kopfplatte t = 15–25, 2–4 Schrauben, Rippen im Träger über den Stützenflanschen.
- Kräfte: Kontakt; rippenlos (14), (15), sonst Rippe auf Knicken (4.6.5). Seitliches Ausweichen verhindern (Figur 9, S. 34).

#### 1.2 Biegesteife Trägeranschlüsse und Rahmenknoten (M, V, N)

**B1 Geschweisst, ohne Rippen.** Trägerflansche und -steg direkt an den Stützenflansch geschweisst.
- Kräfte: M als Kräftepaar H = M/(h_T − t_f,T) in den Flanschen, dazu Steganteil (6.6.2.3); V in den Stegnähten.

**B2 Geschweisst, mit Rippen.** Wie B1, dazu Rippen im Stützensteg auf Höhe der Trägerflansche, meist t ≈ t_f,T.
- Die Rippe nimmt die Flanschkraft; das **Schubfeld bleibt gleich schwach** (6.6.3.2). Dafür Schrägrippe oder
  Stegverstärkungsblech.

**B3 Stirnplatte bündig.** Platte so hoch wie der Träger, 4 oder 6 Schrauben, Zugschrauben innerhalb der Flansche.
- [P] t = 15–25, M20–M24 (M27) 8.8 oder 10.9, ganz angeschweisst. Hebelarm kleiner als h − t_f.

**B4 Stirnplatte überstehend.** Platte ragt auf der Zugseite über, je zwei Schrauben ausserhalb und innerhalb des
Zugflanschs, dazu zwei unten für V und Montage.
- [P] t = 20–30, M20–M27 10.9, vorgespannt. Zug gleich auf die vier Schrauben um den Flansch, wenn die Platte dort
  nicht unterschiedlich nachgibt; Druck im Druckflansch durch Kontakt. V den unteren Schrauben zuweisen oder allen, mit (78).

**B5 Rahmenecke, geschraubt oder geschweisst,** auch mit Voute. Wie B1–B4; Schubfeld fast immer massgebend.

**B6 Trägerstoss mit Laschen.** Aussen- und evtl. Innenlaschen an den Flanschen, zwei Laschen am Steg.
- Kräfte: Flanschlaschen N_f = M_f/(h − t_f) ± N·A_f/A; Steglaschen V, V·e und der Steganteil des Moments nach
  Steifigkeit, M_w = M·I_w/I, oder das ganze M den Flanschen (Gleichgewicht genügt, wenn die Flansche es tragen).

**B7 Trägerstoss mit Stirnplatten.** Wie B3/B4, spiegelgleich, ohne Stütze.

**B8 Trägerstoss geschweisst.** Durchgeschweisst, Bewertungsgruppe B: kein Nachweis, Widerstand des schwächeren Teils
(6.3.3.4, S. 74).

#### 1.3 Zug- und Druckstäbe, Verbände, Fachwerke (N)

**F1 Winkel an Knotenblech, einschenklig.** Eine Reihe von 1–4 Schrauben, einschnittig.
**F2 Doppelwinkel oder zwei UPE,** Knotenblech dazwischen, zweischnittig.
**F3 Flachstahl an Knotenblech,** auch gekreuzt. Schrauben in Reihe.
**F4 Stab an Knotenblech geschweisst.** Zwei Flankennähte, evtl. Stirnnaht. Beim Winkel Nähte so aufteilen, dass ihr
Schwerpunkt auf der Stabachse liegt, sonst 6.3.5.2.
**F5 Rohr mit Schlitz- oder Endblech.** Blech im geschlitzten Rohr, vier Kehlnähte; das andere Ende verschraubt.
**F6 Zugstange mit Gabelkopf oder Augenstab, Bolzen.** 6.2.5, Figur 32. Gewinde der Stange: −25 % (6.2.1.4).
**F7 I-Stab an Knotenblech** mit Laschen an Flanschen oder Steg (schwere Verbände).
- Masse [P]: Knotenblech t = 8–15, etwa so dick wie der dickste Stabteil, M16–M24. Achsen in einem Punkt.
- Kräfte: N gleichmässig auf die Schrauben; Exzentrizität Schraubenriss–Schwerachse beachten (5.4.1.2, S. 54).
  Knotenblech selbst an Gurt/Stütze: Naht mit Resultierender aus N·cos, N·sin und Versatzmoment.

**F8 Rohrknoten geschweisst** T, Y, X, K, N; rund und rechteckig (Anhang D, S. 88–95).
**F9 Knotenblech an Rohr** (D.2.5 S. 91, D.4.3 S. 95).

#### 1.4 Stützenstösse (N, kleines M und V)

**S1 Kontaktstoss mit Kopf- und Fussplatte,** 4 Schrauben, Platten t = 15–30 [P].
**S2 Kontaktstoss mit Laschen** an Flanschen (und Steg), Futterbleche beim Profilwechsel.
**S3 Durchgeschweisst.**
**S4 Rohrstoss mit Flanschplatten,** rund oder rechteckig, 4–8 Schrauben.
- Kontakt nur nahe an gehaltenen Knoten; Querkraft ≥ 2.5 % der Druckkraft (6.5.2.2, S. 75). Zug aus Moment oder
  Abheben tragen die Schrauben.

### 2 Nachweise aus der Norm

#### 2.1 Beiwerte
| Beiwert | Wert | Stelle |
|---|---|---|
| γ_M1 | 1.05, Festigkeit und Stabilität | 4.1.3, S. 21 |
| γ_M2 | 1.25, Verbindungsmittel und Nettoquerschnitt | 4.1.3, S. 21 |
| γ_Mi | Gleiten: 1.10 bis Gebrauchstauglichkeit; 1.25 bis Tragsicherheit; 1.40 Langloch bis Tragsicherheit | 6.2.3.2, S. 69 |
| γ_Mf | 1.0 / 1.15 / 1.15 / 1.35 | Tabelle 11, S. 39 |

#### 2.2 Werkstoffe
Baustahl: Tabelle 1, S. 18; im Code vorhanden. Schrauben, Tabelle 2, S. 19, in N/mm²:

| Klasse | 4.6 | 5.6 | 8.8 | 10.9 |
|---|---|---|---|---|
| f_yb | 240 | 300 | 640 | 900 |
| f_ub | 400 | 500 | 800 | 1000 |

Schweissgut: f_uE im Allgemeinen 510 (S. 73). Es muss mindestens f_u des Grundwerkstoffs haben (6.3.2.3, 3.4.4):
für **S460 (f_u = 550) genügt 510 nicht**.

#### 2.3 Schrauben (Tabelle 16, S. 67)
- **Abscheren je Fuge.** Gewinde in der Fuge: 4.6, 5.6, 8.8: F_v,Rd = 0.6 f_ub A_s/γ_M2 (73); 10.9 (und 4.8, 5.8, 6.8):
  0.5 f_ub A_s/γ_M2 (74). Glatter Schaft in der Fuge: 0.6 f_ub A/γ_M2 (75), A = πd²/4.
- **Lochleibung:** F_b,Rd = 0.85·(e₁/d₀)·(f_u/γ_M2)·d·t ≤ 2.4·(f_u/γ_M2)·d·t (76).
  Gilt bei e₂ ≥ 1.0 d₀ und p₂ ≥ 2.0 d₀; wer die Mindestabstände der Tabelle 17 einhält, erfüllt das immer.
  Ist p₁ < e₁ + d₀/2, tritt p₁ − d₀/2 an die Stelle von e₁ (Korrigenda: nur ein Schreibfehler berichtigt).
  Langloch quer zur Kraft: 60 % davon. f_u ist die des Blechs.
- **Zug:** F_t,Rd = 0.9 f_ub A_s/γ_M2 (77). Senkkopf, dünne Mutter, Innengewinde, Zugstange: −25 % (6.2.1.4, S. 66).
- **Zug und Schub:** (F_v,Ed/F_v,Rd)² + (F_t,Ed/F_t,Rd)² ≤ 1 (78), S. 68. Anders als im Eurocode: quadratisch, kein 1.4.
- **Langer Anschluss,** L_j > 15 d: β_Lf = 1 − (L_j − 15d)/(200d), 0.75 ≤ β_Lf ≤ 1 auf F_v,Rd (6.2.2.2, Figur 25, S. 67).
- **Futterblech,** t_p > d/3: β_p = 9d/(8d + 3t_p) ≤ 1 auf F_v,Rd (6.2.2.5, S. 68).
- **Geschnittenes Gewinde** ausserhalb der genormten Klassen: 0.85 (6.2.2.7).
- **Hebelkraft** H erhöht den Schraubenzug, ist zu berücksichtigen; keine Formel (6.2.2.4, Figuren 26/27, S. 68).
- **Klemmdicke > 5d** bei Abscheren: vorgespannte hochfeste Schrauben (6.2.6.3, S. 71).
- **Zug, nicht vorwiegend ruhend:** hochfest und vorgespannt (6.2.2.3); Klemmlänge < 5d: Verlust beachten.

Bemessungswerte in kN, gerechnet aus den Formeln (Gegenprobe für den Code):

| | F_v 4.6 (73) | F_v 8.8 (73) | F_v 10.9 (74) | Schaft 8.8 (75) | Schaft 10.9 (75) | F_t 4.6 | F_t 8.8 | F_t 10.9 |
|---|---|---|---|---|---|---|---|---|
| M12 | 16.2 | 32.4 | 33.7 | 43.4 | 54.3 | 24.3 | 48.6 | 60.7 |
| M16 | 30.1 | 60.3 | 62.8 | 77.2 | 96.5 | 45.2 | 90.4 | 113.0 |
| M20 | 47.0 | 94.1 | 98.0 | 120.6 | 150.8 | 70.6 | 141.1 | 176.4 |
| M24 | 67.8 | 135.6 | 141.2 | 173.7 | 217.1 | 101.7 | 203.3 | 254.2 |
| M27 | 88.1 | 176.3 | 183.6 | 219.9 | 274.8 | 132.2 | 264.4 | 330.5 |

F_b,Rd bei t = 10 mm und Regelabständen (S235 / S275 / S355): M12 52.5/62.7/74.3; M16 76.2/91.0/107.9;
M20 89.0/106.3/126.1; M24 113.0/135.0/160.1; M27 121.2/144.7/171.7.

#### 2.4 Vorspannung und Gleiten (6.2.3, S. 68–69; /1 7.3, 7.5, S. 21–22)
- F_p,Cd = 0.64 f_ub A_s, nur 8.8 und 10.9 (80).
- F_s,Rd = k_s·n·μ·F_p,Cd/γ_Mi (79); n Gleitfugen.
- Mit Zug: F_s,ser = k_s·n·μ·(F_p,Cd − 0.8 F_t,ser)/γ_Mi (81).
- k_s = 1.0 normales Lochspiel; 0.85 grosses Lochspiel und kurze Langlöcher; 0.7 lange Langlöcher.
- Kurzes Langloch in Bewegungsrichtung bis d + 4 (M12), d + 6 (M16–M24), d + 10 (ab M27) (6.2.6.4, S. 71).
- μ = 0.25 ohne genauere Untersuchung (6.2.3.5) und mit den meisten Grundbeschichtungen; 0.4 Alkali-Zinksilikat 50–80 μm;
  0.5 gestrahlt Sa 2½ (/1 7.3.3, S. 21).
- Auch gleitfest: Abscheren, Lochleibung und Zug bei der Tragsicherheit nachweisen (6.2.3.3).
- Vorspannkraft 10.9 in kN (/1 Tabelle 2): M12 54, M16 100, M20 157, M24 226, M27 294, M30 359, M36 531. Dazu dort die
  Anziehmomente, z. B. M20: 450 Nm feuerverzinkt und geschmiert, 600 Nm wie hergestellt und leicht geölt.
  Für 8.8 gibt es keine Tabelle der Anziehmomente (Fussnote 4, S. 15).
- Dickenunterschied höchstens 2 mm, vorgespannt 1 mm (/1 7.1.1, S. 20).

#### 2.5 Lochschwächung (5.1.2, S. 46; 6.2.4, S. 69–70)
- **Zug:** min aus f_y A/γ_M1 (38) und 0.9 f_u A_net/γ_M2 (39); A_net über die kleinste Rissfläche mit Nennlöchern.
- **Druck:** Löcher vernachlässigen, ausser übergrosse Löcher und Langlöcher (6.2.4.1, 5.1.2.4).
- **Schub im Nettoquerschnitt:** V_eff,Rd = 0.9 f_u A_v,net/(√3 γ_M2) (82), Figur 28.
- **Block (Scheren und Abreissen):** V_eff,Rd = (0.9 f_u A_t + f_y/√3·A_v,brut)/γ_M2 (83), Figur 29.
  Abscherfläche **brutto**, Abrissfläche netto: A_t = (e₂ − d₀/2)t, bei n Schrauben A_v,brut = (Σp + e₁)t.
  Nicht ausgeklinkter Träger: die Abscherlinie geht von der untersten Schraube bis zum Flansch (Figur 29 links).
- **Winkel einschenklig, eine Reihe:** N_u,Rd höchstens (83) mit Figur 30 (6.2.4.4).
- **Eine einzige Schraube:** N_u,Rd = 0.9 f_u (2e₂ − d₀)t/γ_M2 (84) (6.2.4.5).
- Winkel mehrreihig: Exzentrizität besonders beachten, ohne Formel (6.2.4.6).

#### 2.6 Bolzen (6.2.5, S. 70; Figur 32, S. 72)
- Tabelle 16, Lochleibung höchstens 1.5 f_y d t/γ_M2.
- Beweglich, im Gebrauch: Lochleibung F_B,ser ≤ 0.4 f_y,B d t (85); Abscheren zweischnittig ≤ 0.3 f_y,B πd²/2 (86).
- Augenstab: Mittelblech t = 0.4d, Aussenbleche ≥ 0.25d, Rand in Kraftrichtung ≥ 1.1d, seitlich ≥ 0.75d (ab Lochrand).
- Biegung des Bolzens nennt die Norm nicht: Lücke, [EC].

#### 2.7 Durchgeschweisste Nähte (6.3.3, S. 74; 7.5.1.5, S. 81)
- Widerstand des schwächeren Teils, kein eigener Nachweis (6.3.3.4, 6.3.1.8). Bei Plastifizierung mindestens Gruppe B.
- DHY- und DY-Naht zählt als durchgeschweisst, wenn a₁ + a₂ ≥ t und Spalt c ≤ t/5, höchstens 3 mm. Sonst Kehlnaht.

#### 2.8 Kehlnähte (6.3.2, S. 73; 6.3.5–6.3.6, S. 74–75)
Resultierende je Länge, unabhängig von der Richtung. **Zwei Schnitte, beide nötig:**
- Wurzel: F_Ed ≤ a·ΔL·f_w/γ_M2, f_w = 0.6 f_uE (87)
- Schenkel: F_Ed ≤ s_min·ΔL·f_s/γ_M2, f_s = 0.8 f_y (88); s = a√2 bei gleichen Schenkeln

| a [mm] | Wurzel (510) | Schenkel S235 | S275 | S355 |
|---|---|---|---|---|
| 3 | 734 | **638** | 747 | 964 |
| 4 | 979 | **851** | 996 | 1285 |
| 5 | 1224 | **1063** | 1245 | 1607 |
| 6 | 1469 | **1276** | 1493 | 1928 |
| 8 | 1958 | **1702** | 1991 | 2570 |

(N/mm je Naht.) **Bei S235 ist der Schenkel massgebend,** ab S275 die Wurzel. Bei verschiedenen Stählen zählt je
Schenkel sein eigenes f_y.
- Doppelkehlnaht so stark wie das Blech (f_y t/γ_M1): a ≥ 0.53 t (S235), 0.54 t (S275), 0.69 t (S355).
- Länge ≥ 40 mm, kürzere zählen nicht (6.3.2.5, 6.3.6.2). Volle Länge, kein Abzug von 2a in der Norm.
- a ≤ 0.7·t_min (6.3.6.3). Empfohlen a ≥ 4 (t_max 13–17), 5 (18–25), 6 (≥ 26) (6.3.6.4).
- Überlappstoss: β_Lw = 1.2 − 0.2 L_j/(150a) ≤ 1, wenn die Kraft nicht stetig eingeleitet wird (6.3.5.1).
- Rippenlos auf Flansch: Nahtlänge höchstens s_s + 10 t_f (6.3.4); nach Korrigenda ist die Naht immer nachzuweisen.
- Unterpulver: a_eff = a_geom + 2 mm (7.5.1.3, S. 80). Einseitige Naht unter Querbiegung vermeiden (6.3.6.5).
- Gilt ab 4 mm Blechdicke (6.3.1.3).
- Unterbrochene Naht: Lücke ≤ min(200 mm; 12 t Druck; 16 t Zug) (6.3.6.6).
- Schrauben und Nähte im gleichen Stoss: das steifere Mittel für die ganze Kraft (6.4, S. 75).

#### 2.9 Krafteinleitung (4.6, S. 34–36)
- Festigkeit: F_Rd = (s_s + 10 t_f)·t·f_y/γ_M1 (14); im Steg s_s = t_A, t = t_w; im Anschlussteil s_s = t_w, t = t_A (Figur 10).
  Durch Platten 1:1, durch den Flansch 1:5 (Figur 11). Die Ausrundung r wird nicht mitgezählt.
- Stabilität, einseitig: F_Rd = 0.5 t_w² f_y √(E/f_y · t_f/t_w)·β₁β₂β₃β₄/γ_M1 (15).
- Stabilität, beidseitig: F_Rd = 3 t_w² f_y √(E/f_y · t_f/(h − t_f))·β₁β₃β₄/γ_M1 (16).
- β₁ = ⁴√(b/2/(5t_f)) ≤ 1.25; β₂ = √(60 t_w/(h − t_f)) ≥ 1.0; β₃ = 1 + s_s/(h − t_f) ≤ 1.5;
  β₄ = 1.5 − σ_x,Ed γ_M1/f_y ≤ 1.0. Am Trägerende halber Wert, ab h/2 Abstand voll, dazwischen linear.
- Rippen: Knicken mit Stegstreifen 25 t_w (Ende 12 t_w), L_K ≥ 0.75(h − t_f) (4.6.5).

#### 2.10 Rahmenknoten (6.6, S. 75–77)
- Geschweisst: M_Rd = H_Rd(h_T − t_f,T) + t_w,T(h_T − t_f,T)²/6·f_y,T/γ_M1 ≤ M_pl/γ_M1.
- Geschraubt: M_Rd = H_Rd(h_T − t_f,T) ≤ M_pl/γ_M1. H_Rd = kleinster Wert aller Kriterien in 6.6.2.2. (Ohne Gleichungsnummer.)
- N + M: Gleichgewichtsmodell für H (6.6.2.5).
- Schubfeld: V_Rd = V_S,Rd + ΔV_st,Rd (89); V_S,Rd nach 5.1.4 bzw. 5.2.4. Schrägrippe ΔV = f_y A_st sin α/γ_M1;
  Stegbleche ΔV = τ_y(t₁ + t₂)a/γ_M1. Waagrechte Rippen zählen nicht (6.6.3.2).
  Beanspruchung V_Kn,Ed = M_Ed/(h_T − t_f,T) minus Stützenquerkraft (aus Figur 36, eigenes Gleichgewicht).

#### 2.11 Hohlprofile (Anhang D, S. 88–95)
Voraussetzungen: vorwiegend ruhend, gleiche Stahlsorte, 2.5 ≤ t ≤ 25 mm, Klasse 1 oder 2, θ ≥ 30°, Exzentrizität
−0.55 bis +0.25 d₀ (h₀) vernachlässigbar; Naht mindestens so stark wie die Rohrwand (D.1.10). Faktor f* = 1.05 f_y/γ_M1.

**Rund (D.2):** 0.2 ≤ d₁/d₀ ≤ 1; 10 ≤ d/t ≤ 50 (X-Knoten: d₀/t₀ ≤ 40)
- T, Y: N = k_p (d₀/2t₀)^0.2 · f* t₀²/sin θ · [2.8 + 14.2(d₁/d₀)²]
- X: N = k_p f* t₀²/sin θ · 5.2/[1 − 0.81 d₁/d₀]
- K, N: N = k_g k_p f* t₀²/sin θ · (1.8 + 10.2 d₁/d₀)
- Durchstanzen (d₁ ≤ d₀ − 2t₀): N = π t₀ d₁ f*/√3 · (1 + sin θ)/(2 sin²θ)
- Abscheren Gurt (T, Y, X; cos θ > d₁/d₀): N = f*·(2A/π)/(√3 sin θ)
- k_p = 1 − 0.3 n_p(1 + n_p) bei Druck, 1 bei Zug; n_p = σ_p,Ed/f_y (D.2.6)
- k_g = γ^0.2[1 + 0.024 γ^1.2/(1 + e^(0.5g/t₀ − 1.33))], γ = d₀/2t₀ (Figur 45)
- Knotenblech längs, h₁/d₀ ≤ 4: N = 5 k_p t₀² f*(1 + 0.25 h₁/d₀), M = h₁N; σ_max t₁ ≤ 2t₀ f*/√3 (D.2.5)

**Rechteckig (D.3, D.4):** Grenzen Tabellen 19, 20: 0.5 ≤ h/b ≤ 2; b₀/t₀, h₀/t₀ ≤ 35
- T, X, Y: Flansch (b₁/b₀ ≤ 0.85) N = k_n/(1 − b₁/b₀)·f* t₀²/sin θ·[2h₁/b₀/sin θ + 4√(1 − b₁/b₀)], k_n = 1.3 − 0.4n/(b₁/b₀) ≤ 1;
  dazu Seitenwand, Abscheren Gurt, Strebe, Durchstanzen (S. 93)
- K, N mit Spalt: Flansch N_i = 8.9 k_ni √(b₀/2t₀)·f* t₀²/sin θ_i·(b₁+b₂+h₁+h₂)/(4b₀); dazu Abscheren, Interaktion, Strebe,
  Durchstanzen (S. 94). Spalt g ≥ t₁ + t₂ und g/b₀ ≥ 0.5(1 − (b₁+b₂)/2b₀)
- Querblech und Längsblech am Rechteckrohr: S. 95. Rundstreben am Rechteckrohr: Werte × π/4.

#### 2.12 Weitere Bestimmungen
- **Erdbeben,** duktil: Verbindungen auf das 1.2-fache des Widerstands der angeschlossenen Teile (4.9.1.5, S. 43);
  Zugschrauben 8.8/10.9 vorgespannt (4.9.1.4). Nicht-duktil: nichts Zusätzliches (4.9.1.2, S. 42).
- **Plastische Schnittgrössen:** Verbindung so stark wie das Teil, ausser duktil (6.1.3, S. 66).
- **Brand:** kein eigener Nachweis, wenn Ausnutzung und Schutz nicht schlechter als beim Bauteil (4.8.6, S. 42).
- **Ermüdung:** 4.7, Anhang E (Tabellen 21 und 25). Nicht vorgesehen; ein Hinweis genügt. Lastumkehr: gleitfest (4.7.5.4).
- **Schlupf** im Fachwerk bei Verformungen beachten (4.10.5.1, S. 45).
- **Knotenbleche:** Tragmodell im Gleichgewicht (5.4.1.8, S. 55); Spannungsnachweis (6), S. 25.

### 3 Welche Nachweise je Verbindung

x = nötig, (x) = je nach Fall, L = nötig, aber Lücke in der SIA

| Nachweis | G1 Fahne | G2 Winkel | G3 kurze Platte | G4 ausgeklinkt | B1/B2 geschweisst | B3/B4 Stirnplatte | B6 Laschen | F1–F3 Stab | F4/F5 geschweisst | S1/S2 Stütze |
|---|---|---|---|---|---|---|---|---|---|---|
| Abscheren (73)–(75) | x | x | x | x | – | x | x | x | – | x |
| Lochleibung (76), alle Bleche | x | x | x | x | – | x | x | x | – | x |
| Zug (77), Interaktion (78) | – | (x) | – | – | – | x | – | – | – | (x) |
| Hebelkraft, Plattenbiegung | – | (x) L | – | – | – | **L** | – | – | – | (x) L |
| Gleiten (79), (81) | (x) | (x) | (x) | (x) | – | (x) | (x) | (x) | – | (x) |
| Netto Zug (39) | – | – | – | – | – | – | x | x | (x) Schlitz | (x) |
| Netto Schub (82), Block (83) | x | x | x Platte | x | – | – | x Steg | x | – | – |
| Kehlnaht (87), (88) | x | – | x | (x) | x | x | – | Knotenblech | x | (x) |
| Blech: N, M, V, (6) | x | x | (x) | x + Restquerschnitt | – | – | x | x L | x L | – |
| Krafteinleitung (14)–(16) | – | – | – | – | x | x Druckseite | – | – | – | (x) |
| Schubfeld (89) | – | – | – | – | x | x | – | – | – | – |
| β_Lf, β_p, β_Lw | (x) | (x) | – | (x) | – | – | (x) | (x) | (x) | (x) |
| Verdrehbarkeit | L | L | L | L | – | – | – | – | – | – |
| Abstände, a_min, a_max | überall | | | | | | | | | |

F8/F9: nur Anhang D und Naht. G5/G6: Krafteinleitung, Naht, Rippe.

#### Lücken und Vorschläge

**L1 Stirnplatte und Stützenflansch auf Biegung, Hebelkraft.** [EC] T-Stummel mit drei Versagensarten:
Fliessen der Platte 4M_pl/m; Mischform (2M_pl + n ΣF_t)/(m + n); Schraubenbruch ΣF_t; mit M_pl = ¼ l_eff t² f_y/γ.
Das Prinzip ist reine Fliessgelenkstatik und lässt sich aus 5.1.1.2 (unterer Grenzwertsatz) und 6.2.2.4 selbst herleiten;
die **wirksamen Längen l_eff und der Beiwert α für den ausgesteiften Bereich stammen aus der EN** und fehlen.
Vorschläge:
 a) Der Benutzer beschafft SN EN 1993-1-8. Dann genau nach Komponentenmethode. **Empfohlen.**
 b) Bis dahin l_eff als eigene Vorgabe, vorsichtig: je Schraube Ausbreitung 45° vom Schraubenrand, höchstens halber
    Schraubenabstand bzw. Rand. «Nach Vorgabe, nicht nachgeschlagen».
 c) Nie: Schraubenzug ohne Hebelkraft rechnen. Das wäre zu günstig.
Als Gegenprobe taugt ein im Netz frei durchgerechnetes Beispiel (Dlubal, Knowledge Base 1497, Trägerstoss S235, 10.9):
m = 62.6, t = 25, l_eff = 393.3 → Art 1 922.8 kN; l_eff = 416.3, n = 75 → Art 2 499.2 kN. Diese zwei habe ich nachgerechnet.

**L2 Fahnenblech: wo liegt das Gelenk?** SIA verlangt nur, die Exzentrizität zu erfassen (6.6.3.1). Vorschlag: Gelenk an der
Naht (Stützenflansch), Schrauben mit V und V·z; **Blech und Naht zusätzlich mit V und V·z**. Beide Grenzlagen sind so
abgedeckt. Als Schalter «Gelenk an der Stütze / in den Schrauben / beides», Vorgabe «beides».

**L3 Verdrehbarkeit gelenkiger Anschlüsse.** 6.1.2 verlangt sie, ohne Kriterium. [EC und ECCS-Empfehlung für einfache
Anschlüsse] Vorschlag als Hinweis, nicht als Nachweis: Lochleibung vor Abscheren massgebend; Naht so stark wie das Blech;
Spalt gross genug für die Verdrehung des Trägers.

**L4 Verteilung auf ein Schraubenbild.** Vorschlag: elastisch, F_i = V/n und M·r_i/Σr², wie in der Praxis. Plastisch erst auf Wunsch.

**L5 Lochleibung bei schräger Kraft.** (76) kennt eine Kraftrichtung. Vorschlag: Kraft in zwei Richtungen zerlegen, je mit eigenem
e₁, p₁, dann √((F_x/F_b,x)² + (F_z/F_b,z)²) ≤ 1. Nach Vorgabe. Vorsichtiger wäre: Resultierende gegen den kleineren Wert.

**L6 Knotenblech, mittragende Breite.** Vorschlag: Ausbreitung 30° ab der ersten Schraube (nach Whitmore, [P]), brutto (38), netto (39);
bei Druck Knicken des freien Streifens als Stab. Nicht in der SIA.

**L7 Winkel einschenklig mit zwei Reihen, geschlitztes Rohr (ungleichmässiger Spannungsfluss), Bolzenbiegung, Rohrflansche:** keine
Formel in der SIA. Vorschlag: zuerst weglassen; Winkel nur mit einer Reihe.

**L8 Stegquerdruck mit gleichzeitigem Schub im Stützensteg.** 4.6.2.1 verweist auf (6) für besondere Fälle. Der Eurocode mindert mit
einem Beiwert ab. Vorschlag: Hinweis, sobald Schubfeld und Steg über 50 % ausgenutzt sind; oder (6) am Punkt.

**L9 Steifigkeit** (starr, halbsteif, gelenkig): 6.6.1.4 verweist auf die EN. Weglassen; der Benutzer entscheidet.

**L10 Mindestkraft:** In Kap. 6 habe ich keine Mindestbemessungskraft gefunden. Keine erfinden.

Standardanschlüsse des SZS: liegen nicht vor. Eine Websuche nennt die Konstruktionstabellen SZS C5/18 (2018) mit Widerständen von
Verbindungsmitteln und konstruktiven Angaben; ob es daneben ein eigenes Tabellenwerk für Stirnplatten gibt, fand ich nicht bestätigt.
Das deutsche Gegenstück heisst «Typisierte Anschlüsse im Stahlhochbau» (nach EN, also nicht SIA).

### 4 Eingaben je Verbindung

**Überall:** Stahl der Bleche (Vorgabe wie Träger), Schraube (M20), Klasse (8.8), Gewinde in der Fuge (ja), Abstände (Regelabstände der
Tabelle 17, änderbar), Ausführung (nicht vorgespannt / vorgespannt / gleitfest), Schnittgrössen je Kombination.
d₀, A_s, a_min rechnet der Kern. Abstände unter dem Mindestmass weist das Feld ab.

| Verbindung | Eingaben | Vorgabe |
|---|---|---|
| G1 | Träger, tragendes Bauteil (Flansch/Steg), V, N; t, Reihen, Schrauben je Reihe, Spalt, a, Lage der Oberkante | t 10, 1 × 3 M20, Spalt 10, a = voll |
| G2 | dazu Winkelprofil, ein oder zwei Winkel | 2 L 100×100×10 |
| G3 | Träger, Stütze, V; t, Platte b × h, n, Querabstand, a | t 10, 2 × 2 M20, a 4 |
| G4 | wie G1/G3, dazu Ausklinkung oben/unten, Länge, Tiefe, Radius | nur oben, Tiefe t_f + r aufgerundet, Radius 10 |
| B1/B2 | Träger, Stütze, M, V, N, V Stütze oben; a Flansch, a Steg (oder voll); Rippen ja/nein, t; Verstärkung keine/Schräg/Blech | ohne Rippen, a Flansch voll |
| B3/B4 | dazu t Platte, bündig/überstehend, Reihen mit Höhe, Querabstand | t 20, 2 × 3 M20 10.9 |
| B6 | Träger, M, V, N; Laschen aussen/innen t, b; Steglaschen; Bilder | Laschen so stark wie das Teil |
| F1–F3 | Stabprofil, N; n, Knotenblech t, Winkel zum Gurt; Naht am Gurt | 2 M20, t 10 |
| F4 | Stabprofil, N; a, L₁, L₂ | a 4 |
| F8 | Form (T, Y, X, K, N), Gurt, Streben, Winkel 45°, Spalt, N je Strebe, N₀, M₀ | K, g = t₁ + t₂ |
| S1/S2 | Stützen oben/unten, N, M, V; Platte t oder Laschen; Kontakt ja/nein | Kontakt, V ≥ 2.5 % N |

Zeichnung: Ansicht und Schnitt aus den Eingaben, Schrauben und Nähte massstäblich, Nachweis am Ort markiert.
Kräfte aus dem Balkensystem übernehmen wäre der nächste Schritt (Stabendkräfte).

### 5 Beispiele von Hand

#### A Fahnenblech (alles nach SIA, Annahme L2)
IPE 300 (t_w 7.1, S235) an HEA 200. Blech FL 200 × 10, S235. 3 × M20 8.8, Gewinde in der Fuge, p = 60, e₁ = 40, e₂ = 40 (Blech und
Trägerende), Spalt 10 → z = 50 mm. V_Ed = 100 kN.

- Schraube oben/unten: F_z = 100/3 = 33.3 kN; F_x = 100·50·60/(2·60²) = 41.7 kN; F = 53.4 kN
- Abscheren (73): 94.1 kN → **0.57**
- Lochleibung Trägersteg: waagrecht e₁ = 40 → 0.85·40/22 = 1.545 → 63.2 kN; senkrecht p₁ − d₀/2 = 49 → 1.893 → 77.4 kN;
  √((41.7/63.2)² + (33.3/77.4)²) = **0.79** (massgebend; vorsichtig mit 63.2: 0.84)
- Lochleibung Blech: 89.0 kN → 0.60
- Blech, Schub netto (82): A_v,net = (200 − 66)·10 = 1340 → 200.5 kN → 0.50
- Blech, Block (83): A_t = (40 − 11)·10 = 290; A_v = 160·10 = 1600 → 248.8 kN → 0.40
- Trägersteg, netto (82) auf h − 2t_f = 278.6: 225.9 kN → 0.44; Block (83), Abscherlinie 199.3: 207.0 kN → 0.48
- Blech an der Naht: M = 5.0 kNm; W_el f_y/γ_M1 = 14.9 kNm → 0.34; V: 135·2000/1.05 = 257 kN → 0.39 (< 0.5)
- Naht 2 × a = 6, L = 200, mit V und V·z: √(250² + 375²) = 451 N/mm; Wurzel 1469, Schenkel 1276 → **0.35**
- Voll angeschlossen ab a = 0.53·10 = 5.3 → a = 6 erfüllt; a ≤ 0.7·10 = 7 erfüllt
- Grösstes V bei diesem Bild: 100/0.787 = 127 kN. Lochleibung vor Abscheren: verformbar.

#### B Verbandsstab L 80×80×8 (S235), einschenklig, 2 × M20 8.8
p = 60, e₁ = 40, Riss 45 mm vom Rücken → e₂ = 35. A = 1227 mm² (aus der Literatur; das Profil fehlt im Werkzeug). Knotenblech S235.
- Abscheren 2 × 94.1 = 188.2 kN; Lochleibung Winkel 2 × 71.2 = 142.4 kN
- Block (83), Figur 30: A_t = (35 − 11)·8 = 192; A_v = 100·8 = 800 → **136.6 kN, massgebend**
- Brutto (38) 274.6 kN; netto (39) 272.4 kN
- Knotenblech nach L6, Breite 2·60·tan 30° = 69.3 mm: t = 10 → netto 122.6 kN (zu wenig für 136.6); t = 12 → 147.1 kN

#### C Rahmenknoten geschweisst, IPE 300 an HEA 200 (S235), Stützenquerkraft oben = 0, σ_x,Ed ≤ 0.5 f_y/γ_M1
- Hebelarm h_T − t_f = 289.3 mm; M_pl/γ_M1 = 140.6 kNm (W_pl = 628.4 cm³)
- Stützensteg (14): (10.7 + 100)·6.5·223.8 = 161.0 kN; Trägerflansch (14): (6.5 + 100)·10.7·223.8 = 255.0 kN
- Stabilität (15): β₁ 1.189, β₂ 1.472, β₃ 1.059, β₄ 1 → 325 kN, nicht massgebend
- Ohne Rippen: M_Rd = 161.0·0.2893 + 22.2 (Steganteil) = 68.8 kNm
- Schubfeld: A_v = 1808 mm² (A = 5383), V_S,Rd = 232.5 kN → M ≤ **67.2 kNm, massgebend, auch mit Rippen**
- Mit einem Stegblech t = 8, a = 134: V_Rd = 370.3 kN → 107.1 kNm (nur Schubfeld; dann braucht es auch Rippen)
- M_Ed = 60 kNm: V_Kn = 207.4 kN → 0.89; H = (60 − 22.2)/0.2893 = 130.8 kN → 0.81
- Flanschnaht 2 × a = 5 auf 106.5 mm (6.3.4): Schenkel massgebend, 226.5 kN ≥ 161.0

### 8 Nicht sicher

- Alle Zahlen der SIA waren am Bild lesbar. SIA 263/1 hat keine Textschicht; genau gelesen sind S. 15, 17, 20–22, der Rest nur in der Übersicht.
- Massangaben mit [P] und die Vorgaben unter 4 sind Fachwissen, nicht nachgeschlagen; der Benutzer sollte sie mit seiner Praxis vergleichen.
- Figur 29 links: dass die Abscherlinie bis an den Flansch reicht, lese ich aus der Zeichnung; die Norm sagt es nicht im Text.

---

## Holz–Holz und Stahl–Holz

Stand 2026-12-22. Zeichen dieser Datei:
- **[N]** = am Seitenbild der Norm gelesen (SIA 265:2012, wenn nichts anderes steht; «S.» = gedruckte Seite = PDF-Seite).
- **[P]** = Praxis/Fachgebrauch, keine Norm; Zahlen sind Vorgaben zum Ändern.
- **[L]** = Lücke der SIA 265:2012; «Quelle wäre …» sagt, wo es stünde.
- **[V]** = mein Vorschlag, «nach Vorgabe, nicht nachgeschlagen».

### 0. Zuerst: die Ausgabe der Norm

- Vorhanden ist **SIA 265:2012** (SN 505 265, gültig ab 2012-01-01, 100 Seiten, Scan ohne Textschicht).
- **Es gibt eine neuere: SIA 265:2021**, erschienen im Mai 2021 (Lignum-Medienmitteilung vom 17.08.2021). Laut Lignum bringt sie neu
  einen Tragsicherheitsnachweis für Anschlüsse mit Querzug, dazu Fehlerkorrekturen. Genau dieser Nachweis fehlt in 2012 (Lücke L1).
- Auch die Materialwerte sind andere. Lignum-Holzbautabellen HBT 1 | 2021, Korrigenda (beruht auf SIA 265:2021; Sekundärquelle,
  nicht die Norm) gegen Tabelle 6 von 2012:

| Vollholz C24 | 2012 (im Werkzeug) | HBT 1 2021 |
|---|---|---|
| f_m,d / f_t,0,d / f_c,0,d | 14 / 8 / 12 | 14.1 / 8.5 / 12.4 |
| E_90 / G | 300 / 500 | 370 / 690 |
| f_c,90,d, f_v,d, ρ_k | 1.8 / 1.5 / 350 | gleich |
| D30: E_0 / G | 10 000 / 1000 | 11 000 / 690 |

  GL24h: E 11 500 und G 650 statt 11 000 und 500. Das betrifft auch die bestehenden Holz-Apps, nicht nur die Verbindungen.
- Ob sich Kapitel 6 (k_α, k_red, Tabellen 17–37) geändert hat, weiss ich nicht. Alles unten ist 2012.
- SIA 265/1 fehlt: damit fehlen Holzwerkstoffe (Sperrholz-/OSB-Laschen), Klammern, Einpressdübel-Prüfung.
- Folge für den Code: die Zahlen je Ausgabe an **einer** Stelle halten, damit ein Wechsel auf 2021 billig ist.

### 1. Katalog der gängigen Verbindungen

Gemeinsame Bezeichnungen: d Stiftdurchmesser, t_1 Seitenholz, t_2 Mittelholz, α Winkel Kraft–Faser, a_1 Abstand längs Faser, n Anzahl hintereinander.

#### A. Stiftförmig, auf Abscheren

| Nr. | Verbindung | Übliche Masse [P], Grenzen [N] | Schnittgrössen |
|---|---|---|---|
| A1 | Stabdübel/Passbolzen, **1 Schlitzblech** | d 8, 10, **12**, 16, 20 (Norm 6–30); Stahl S235 (f_u 360), S355 (510); Blech 6, **8**, 10, 12 mm S235/S355; Schlitz = Blech + 2 mm; Loch im Blech höchstens d + 1 mm [N 8.5.4 S. 86]; Holz ≥ 100 mm | N, V, M |
| A2 | Stabdübel, **2–4 Schlitzbleche** | d 8–12, Bleche 5–10 mm; Holz ab etwa 160 mm; Fachwerkknoten, Zugstösse BSH | N, V, M |
| A3 | Selbstbohrende Stabdübel | d ≈ 7 mm, 1–3 Bleche ≤ 6–10 mm S235, ohne Vorbohren des Blechs; Fliessmoment vom Hersteller | N, V, M |
| A4 | **Aussenliegende Bleche** beidseitig, Bolzen/Passbolzen | M12, **M16**, M20, M24; 4.6, 5.6, 8.8; Bleche 5–10 mm | N, V, M |
| A5 | Bolzen/Bauschrauben Holz–Holz, 1- oder 2-schnittig (Zange) | M12–M24, 4.6/8.8; Unterlagsscheiben beidseitig [N 6.3.1.1]; Lochspiel ≤ 1 mm; Holz 60–120 mm | N, V |
| A6 | **Laschenstoss** Holz–Holz mit Stabdübeln, Bolzen, Nägeln, Schrauben | Laschen je ≥ halbe Stabdicke | N (M klein) |
| A7 | Nägel Holz–Holz | d 2.8, 3.1, 3.4, **4.0**, 4.5, 5.0, 6.0 (Norm 1.9–8.0, glatt bis 8.5), f_u ≥ 600; ρ_k > 420 vorbohren | N, V |
| A8 | **Lochblech/Nagelblech** mit Rillennägeln | Ankernägel 4.0×40/50/60/75, Loch 5 mm, Blech 1.5–3 mm verzinkt (S250GD) | N, V, M |
| A9 | Holzschrauben auf Abscheren | gewalzt d 6, **8**, 10, 12 (Norm 6–12 einfach, 4–24 genau); DIN 7998 d 6–12, 4.6, vorgebohrt | N, V |
| A10 | Holznägel aus Eiche/Buche (Bestand) | d 12–30, C24 | V, N klein; SIA 269/5 Anh. B |

#### B. In Schaftrichtung

| Nr. | Verbindung | Übliche Masse [P] | Schnittgrössen |
|---|---|---|---|
| B1 | **Vollgewindeschrauben 45°, parallel** (Zug, Kontaktdruck in der Fuge) | d 6, **8**, 10, 12; Länge 120–600 mm | Schub in der Fuge (Zugstoss, nachgiebig verbundene Träger) |
| B2 | **Vollgewindeschrauben 45°, gekreuzt** (Haupt-/Nebenträger, Stütze–Riegel) | 1–4 Paare, d 8/10 | V |
| B3 | Schrauben rechtwinklig auf Zug (Pfette gegen Windsog, aufgehängte Last) | Teilgewinde d 6–10 mit Tellerkopf | N Zug (+V) |
| B4 | Querzug-/Querdruckverstärkung mit Vollgewindeschrauben | d 8–12 | Zusatz zu A, B, C, D |
| B5 | Eingeklebte Gewindestangen/Rippenstähle | d 12–30, Einklebelänge ≥ 10 d [P]; BSH; FK 1 und 2 | N, V, M |

#### C. Zimmermannsmässig/Kontakt

| Nr. | Verbindung | Masse | Schnittgrössen |
|---|---|---|---|
| C1 | **Einfacher Versatz (Stirnversatz)**, doppelter Versatz | Strebe 30–60°, Kerve ≤ h/4 [N], Sicherung mit Bolzen/Schraube | N Druck |
| C2 | **Stütze–Schwelle, Auflager (Querdruck)** | Stütze 100–240, Schwelle 80–160 hoch | N Druck |
| C3 | Gerader/schiefer Druckstoss | – | N Druck |
| C4 | Zapfen, Schwalbenschwanz | Zapfen 40–60 mm dick, Höhe 1/3–2/3 h [P] | V |
| C5 | Ausgeklinktes Auflager, mit/ohne Verstärkung | h_ef ≥ 0.5 h [N] | V |
| C6 | Blatt mit Bolzen/Schrauben, Gerberstoss | – | V, N klein |

#### D. Formteile

| Nr. | Verbindung | Masse | Schnittgrössen |
|---|---|---|---|
| D1 | **Balkenschuh**, Kombi | Breiten 60, 80, 100, 120, 140; Höhen 100–210; Blech 1.5, 2.0, 2.5 mm; Ankernägel 4.0×40/60 oder Schrauben 5.0 | V, V quer, Sog |
| D2 | Verdeckter Balkenträger (T-Profil + Stabdübel im Nebenträger, Nägel/Schrauben im Hauptträger) | Höhe 80–240+, Alu oder Stahl, Dübel 8–12 | V |
| D3 | Winkelverbinder, Zuganker, Sparrenpfettenanker | 90/105-Winkel, 2–3 mm | N, V |
| D4 | Ringdübel | d etwa 60–190 [P], Ringbreite b ≥ d/4 [N], mit Sicherungsbolzen | N, V |
| D5 | Einpressdübel (Zahndübel) | d 50–117+ mit M12–M24 [P] | N, V |
| D6 | Nagelplatten | Systemanbieter | – (nicht bauen) |

#### Kraftverteilung in der Gruppe

- N und V: gleichmässig auf alle Stifte; der Verlust durch Hintereinander steckt in k_red.
- M: **[L]** die Norm nennt kein Modell. [V] elastisch: F_M,i = M·r_i/Σr², Richtung quer zu r; mit N/n und V/n vektoriell addieren.
  Je Stift eigener Winkel α_i, damit eigenes f_h(α_i), k_β(α_i), k_red(α_i): Nachweis F_i ≤ R_i. K_ser längs doppelt so gross wie quer
  (Tab. 21) – die polare Verteilung vernachlässigt das; übliche Näherung, als Annahme nennen.
- M aus Ausmitte: V·e vom Gelenkpunkt zum Schwerpunkt der Gruppe. Der Gelenkpunkt ist eine Wahl (Ansicht Hauptträger / Gruppe).
- Fachwerk: gerechnet mit gelenkigen Knoten → Anschluss der Diagonalen mit Faktor 0.75 bei grosser Biegesteifigkeit abmindern
  [N 5.3.6.2.2 S. 48]. Als Ja/Nein-Schalter.
- Verschiedene Verbindungsarten zusammen: nach Steifigkeit [N 6.1.1.4 S. 57]. [V] nicht mischen lassen.

### 2. Nachweise und Zahlen der Norm

#### 2.1 Beiwerte

- R_d = R(η_w = η_t = 1) · η_w · η_t [N (1), (3), 2.2 S. 18].
- η_w Tragwiderstand FK 1/2/3: 1.0/0.80/0.60; **Steifigkeit 1.0/0.90/0.75** [Tab. 4 S. 23]. η_t = 1.4 stossartig, sonst 1 [2.2.6 S. 19].
  Es gibt kein k_mod: die Dauer steckt in η_M.
- γ_M/η_M Verbindungen: 1.7; bei D_s ≥ 3: 1.5 [Tab. 1 S. 19]. In k_α und den Tabellen schon enthalten; nur nötig bei R_k aus
  Hersteller oder Versuch und für K nach Theorie 2. Ordnung.
- Kriechzahl φ 0.6/0.8/2 (trocken eingebaut), 1/2/2 (feucht) [Tab. 5 S. 23], auch für Verbindungen.
- Brand: Verbindungen nach Kap. 6 dürfen ohne Nachweis R15 annehmen; mehr nach Lignum-Dokumentation [4.5.3.2 S. 38].

#### 2.2 Stabdübel, Passbolzen, Bolzen (6.1.4, 6.2, 6.3; S. 59–62)

- (87) M_u,k = 0.3·f_u,k·d^2.6 [Nmm], d 4–30.
- Tab. 18 (S. 60), f_h,k in N/mm²: Nadelholz vorgebohrt längs 0.082(1 − 0.01 d)ρ_k; quer: geteilt durch (1.35 + 0.015 d).
  Nicht vorgebohrt: 0.082·d^−0.3·ρ_k, längs = quer. Laubholz vorgebohrt: gleiche Längsformel, quer geteilt durch (0.90 + 0.015 d).
  **Schräg: linear zwischen 0° und 90°** (nicht die Hankinson-Formel des Eurocodes).
- (88) R_d,Verb = k_α·k_red·n_tot·p·k_β·√(M_u,k·f_h,k·d), k_α = 0.73; f_h,k ist die des Seitenholzes 1.
- (86) k_red = n^−0.1·(a_1/(10 d))^0.25·(90 − α)/90 + α/90 ≤ 1. Tab. 17 bei 7d, n = 1/2/3/4/5/10/15: 1.0/.85/.82/.80/.78/.73/.70.
  Achtung: bei n = 1 gibt die Formel 0.91, die Tabelle 1.0 → **n = 1: k_red = 1**. Bei Holz–Holz je Holzteil rechnen, kleinster Wert gilt.
- Tab. 19 (S. 61), mit w = √(f_u,k/f_h,k)·d^0.8 (f_h jeweils des betrachteten Holzes) und β_f = f_h,2/f_h,1:

| Ausbildung | erforderliche Dicke | k_β bei voller Dicke | Gl. |
|---|---|---|---|
| Holz–Holz 2-schnittig | t_1: 1.26(√(β/(1+β)) + 1)w_1; t_2: 2.52/√(1+β)·w_2 | √(4β/(1+β)) | (89) |
| – β = 1 | 2.15 w; 1.78 w | √2 | (90) |
| Holz–Holz 1-schnittig | t_1 wie oben; t_2: 1.26(1/√(1+β) + 1)w_2 | √(4β/(1+β)) | (91) |
| – β = 1 | 2.15 w; 2.15 w | √2 | (92) |
| Bleche aussen, 2-schnittig | t_2: 1.78 w | √2 | (93) |
| 1 Schlitzblech | t_1: 2.52 w | 2 | (94) |
| mehrere Bleche, Fuge A (aussen) | t_1: 2.52 w, wenn t_2 ≥ 2 t_1 | 2 | (95) |
| mehrere Bleche, Fuge B (innen) | t_2: 2.52 w, wenn t_1 ≥ 0.35 t_2 | 2 | (96) |

  Dünner: k_β proportional (kleinstes Verhältnis t/t_erf). Mehrschnittig: p·k_β = p_A·k_β1 + p_B·k_β2.
- Anhang A.1 (S. 89–91), genauer: Knick bei t_·,1. Seitenholz: k_β,1 = 0.6·k_β,2 bei t_1,1 = 0.44(…)w bzw. 0.75 w (β = 1);
  Schlitzblech/Fuge A: k = 1.2 bei 0.89 w, 2 bei 2.52 w. Mittelholz: Gerade durch null. 1-schnittig t_2 wie ein Seitenholz.
  Darunter gegen null linear. (118)–(131). **[V] immer Anhang A rechnen**: er enthält Tab. 19 und ist nie ungünstiger; die Versagensform
  (1 Lochleibung, 2 gemischt, 3 Stahl) fällt dabei ab.
- Abstände Tab. 20 (S. 62), ∥ / ⊥: untereinander 7d / 3d; beanspruchter Rand 7d, min. 80 mm / 4d; unbeanspruchter 5d / 3d. Bolzen gleich, dazu
  Platz für die Unterlagsscheibe.
- K_ser je Stift und Fuge, Tab. 21 (S. 62): Holz–Holz 3·√ρ_k·d^1.7 längs, 1.5 quer; Stahl–Holz 6 und 3. Schräg linear.
  Schlupf 0.5 mm; Bolzen 0.5–1 × Lochspiel.
- K_u = 2/3 K_ser [N 5.8.3.1 S. 55]; Theorie 2. Ordnung: K_u/(γ_M/η_M) (81).
- Bolzen auf Zug (97): Pressung unter der Scheibe ≤ f_c,α,d nach (13); Bolzen und Scheibe nach SIA 263.

#### 2.3 Nägel (6.4; S. 63–67)

- (98) R_d,Verb = k_red·n_tot·p·R_d. Vorbohren zwingend ab ρ_k > 420.
- R_d in N je Fuge. Tab. 22 ohne Vorbohren (∥ / ⊥), ×d^1.7: glatt HH 92/92, SH 104/104; Rillen/Schraub HH 104/92, SH 132/109;
  SH ∥ bis 161 bei s = 12d und Blech ≥ 0.5 d und ≥ 2 mm.
  Tab. 27 mit Vorbohren, ×√ρ_k·d^1.7: glatt HH 6/4.8, SH 6.6/5.4; Rillen HH 5.4/4.8, SH 6.9/5.7 (bis 8.4 bei 12d).
- Einschlagtiefe 9d, bis 6d proportional, darunter null (letzte Fuge). Holzdicke 9d; Mindestdicke ohne Vorbohren 7d, mit 4d und 24 mm.
  Beide zu klein: kleineres Verhältnis.
- Abstände ∥ / ⊥, Tab. 24 ohne Vorbohren: untereinander 10d (d > 4: 12d) / 5d; beanspr. Rand 15d / 10d; unbeanspr. 7d (d > 4: 9d) / 10d (5d, wenn
  t ≥ 14d). Tab. 29 mit: 7d/4d; 12d/6d; 7d/4d. Höchstens 40d / 20d.
- K_ser ohne Vorbohren Tab. 25: HH 60/30, SH 120/60 ×d^1.7; mit: wie Stabdübel.
- Ausziehen Tab. 26 (S. 65), N: Rillen k_α·f_ax,k·d·l_ef mit k_α = 0.62, oder 20·10⁻⁶ρ_k²·d·l_ef; glatt 10·10⁻⁶ (angetrocknet 5·10⁻⁶).
  l_ef ≥ 12d glatt, 8d Rillen; ≤ 20d. ρ_k ≤ 500. Glatt nur kurzfristig. Vorgebohrt: kein Ausziehen ohne Versuche.
- Kopfdurchziehen (99) 0.62·f_head,k·d_h² oder (100) 40·10⁻⁶ρ_k²·d_h².
- Zusammen (101): (F_ax/R_ax)^m + (F/R)^m ≤ 1, m = 1 glatt, 2 Rillen.

#### 2.4 Holzschrauben (6.5, A.2; S. 68–74, 91–92)

- (102) R_d,Verb = k_red·n_tot·R_d. R_d in N (∥/⊥):
  Tab. 30, DIN 7998, 4.6, d 6–12, ×√ρ_k·d^1.8: Schaft HH 3.3/2.8, SH 4.0/3.4; Gewinde HH 2.2/1.9, SH 2.8/2.5 (Schaft nur, wenn Fuge ≥ 4d vom Gewinde).
  Tab. 31, gewalzt, f_u ≥ 800, d 6–12, 0.6 ≤ d_1/d ≤ 0.75: ohne Vorbohren HH 2.9, SH 3.6 (×√ρ_k·d^1.65); mit HH 2.5/2.2, SH 3.0/2.7 (×√ρ_k·d^1.8).
  Gewinde beidseits ≥ 6d: HH darf die SH-Werte nehmen.
- Einschraubtiefe 9d, bis 6d proportional; Holzdicke 9d, Mindestmass 7d (ohne) bzw. 4d und 24 mm (mit).
- Abstände, d_1/d ≤ 0.75: Tab. 34 ohne Vorbohren: 10d (d = 4: 8d) / 5d; beanspr. 13d / 8d; unbeanspr. 7.5d (d = 4: 6d) / 8d (4d bei t ≥ 14d). Tab. 35 mit:
  6d/3.5d; 10d/5d; 6d/3.5d. Sonst wie Nägel.
- Genau (132): R = 0.73·k_red·n·k_β·√(M_u,k·f_h,k·d_ef) + min(0.25 R_ax; R_Absch) (133); d_ef = d_s (Schaft) oder 1.1 d_1; t_1,erf, s_erf (134)–(136).
- **Ausziehen** (103): R_ax,d = n^0.9·π·d·l_ef·f_v,α,d; (104) α ≥ 30°: f_v,α,d = 0.62·f_ax,k/(π(sin²α + 1.2cos²α)); (105) α < 30°:
  20·10⁻³(π d(l_ef − d))^−0.2·ρ_k. (106) f_ax,k = 0.52·d^−0.5·l_ef^−0.1·ρ_k^0.8·min(d/8; 1). Hersteller: (107) mit (ρ_k/ρ_a)^0.8.
  α ist Schraubenachse–Faser. l_ef ≥ 6d; im Hirnholz ≥ 8d und Tiefe ≥ 100 mm, nur FK 1/2.
- Kopfdurchziehen (108): 0.62·n^0.9·f_head,k·d_h²·(ρ_k/ρ_a)^0.8.
- Sechs Versagensarten [6.5.3.2 S. 71]: Ausziehen, Kopf ab, Kopf durch, Schraube reisst, Schraube knickt (Druck), Holz schert aus. Formeln nur für die 1. und 3. → L3.
- Abstände axial, t ≥ 12d, Tab. 36: a_1 7d, a_2 5d (vorgebohrt bis 3d mit Abminderung (a_2/5d)^0.35), a_1,CG 10d, a_2,CG 4d.
- Zusammen: (101) mit Exponent 2 [6.5.4].

#### 2.5 Dübel besonderer Bauart (6.8; S. 74–76)

- Ringdübel (109) R_d = 18·d^1.5 N, ∥, Nadelholz, b ≥ d/4; (110) ×(1 − α/180). Dicke ≥ 1.5b/30 mm einseitig, 2b/50 mm beidseitig.
  Tab. 37: untereinander 4/3(3/2 − α/180)d ∥, 4/3 d ⊥; beanspr. 1.8d / 0.8d; unbeanspr. 0.8d / 2/3 d. Mehr als 2 hintereinander −10 %, mehr als 4 −20 %.
  K_ser d² ∥, 0.5 d² ⊥ (111)(112). Schlupf 1 mm. Je Dübel ein Bolzen.
- Einpressdübel: nur Versuche → Herstellerwert.

#### 2.6 Kontakt, Versatz, Querdruck

- Gerader Stoss Holz–Holz: 0.8·f_c,0,d; mit Stahleinlage 1.0 [6.9.1 S. 77]. Schief (113): 0.8f_c0·f_c90/(0.8f_c0·sin²α + f_c90·cos²α).
- Versatz (S. 77–78), β Winkel Strebe–Faser: (114) Vorholz a ≥ F·cosβ/(b·k·f_v,d), k = 0.6 Vollholz, 0.8 BSH, a ≥ 150 mm;
  (115) Kerve t ≥ F·cosβ/(b·f_c,α,d), α = β/2 einfach, 3β/4 doppelt; (116) Strebenhöhe d ≥ F/(b·f_c,β,d).
  Tab. 38: t ≤ h/4 bis 50°, h/6 ab 60°, linear; doppelt t_1 ≤ h/6, t_2 ≤ h/4, t_1 < t_2 − 10 mm. Verformung 1–1.5 mm.
- Querdruck (11) mit Tab. 6/7 (S. 25, 27), f_c,90,d generell / mit Vorholz ≥ 100 beidseits / Endauflager, in Klammern bei grösserer Eindrückung:
  C16 1.5/2.0(2.6)/1.5(2.6); C24 1.8/2.3(2.9)/1.8(2.9); C30 2.0/2.7(3.3)/2.0(3.3); D30 5.3/7.0/5.3;
  GL24 1.9/2.5(4.0)/2.5(4.0); GL28 2.0/2.7(4.3)/2.7(4.3); GL32 2.1/2.8(4.4)/2.8(4.4); GL36 2.2/3.0(4.7)/3.0(4.7).
- Oder Anhang C (S. 94): F ≤ b·l_ef·k_c,90·f_c,90,d (137); l_ef = l + je Seite min(30; v; l; l_1/2) (139). k_c,90 = 1.0; bei l_1 ≥ 2h und
  verträglicher Eindrückung Schwelle 1.25/1.5 (VH/BSH), Auflager 1.5/1.75. f_c,90,d **hier andere**: C16 1.3, C24 1.5, C30 1.7, D30 4.9;
  GL24k 1.5, GL24h/28k 1.7, GL28h/32k 1.8, GL32h/36k 2.0, GL36h 2.2.

#### 2.7 Holz im Anschluss

- Nettoquerschnitt [6.1.1.8 S. 57]: alle Schwächungen in 150 mm Länge zusammenzählen (Projektion). Ausgenommen Nägel ≤ 5 mm ohne Vorbohren;
  satt gefüllte Löcher in Druckzonen. Nachweis (6), (21), (22) – vorhanden.
- Abscheren (26)/(27) S. 31: τ ≤ 0.6 f_v,d Vollholz, 0.8 BSH; Fläche mindestens 150 mm lang.
- Schub + Querzug (28) S. 31.
- Ausklinkung (57) S. 43: 1.5 V/(b·h_ef) ≤ k_red·f_v,d; Tab. 12 S. 44: Querzug k = √(Δh_0/h) / [√(h_ef/h − (h_ef/h)²) + 0.8(c/h)√(h/h_ef − (h_ef/h)²)];
  c = Δh_ef: √((h_ef/h)(Δh_0/Δh_ef)); Querdruck 1. Δh_0 = 25 mm Schnittholz, 45 BSH. Gilt c ≤ 0.4h, h_ef ≥ 0.5h.
- Queranschluss, Anhang D.2 (S. 95): verstärken bei a/h < 0.7 für (140) F_t,90 = [1 − 3(a/h)² + 2(a/h)³]·F_90. a = grösster Abstand vom beanspruchten Rand.
  Verstärkung über > 0.7 h führen; je Seite längs nur ein Stift. Zugfestigkeit quer nicht mitrechnen.
- Ausklinkung verstärken (141) S. 96: 1.3[3(Δh/h)² − 2(Δh/h)³]·V.
- Stabdübel kombiniert mit Exzentrizität: örtliche Ausmitten in den Werten enthalten [6.1.1.9], äussere nicht [6.1.1.10].

#### 2.8 Duktilität, Erdbeben

- Tab. 16 S. 58: D_s > 3, wenn Dicken/Tiefen voll (Stabdübel t ≥ t_erf bzw. t_1 ≥ t_1,1 und t_2 ≥ t_2,2; Nägel, Schrauben ≥ 9d); sonst 1–2 (auch Kontakt, axial, Ringdübel, Klebung).
- Erdbeben Tab. 11 S. 41: Tragwerkstyp B mit Mindestabständen, C und D mit 1.5-fachen längs. Nicht duktile Teile auf 1.2 × Widerstand der duktilen [4.6.3.1].

#### 2.9 Stahlblech, SIA 263:2013 (Einzelheiten: der Stahl-Bericht)

- Lochleibung (76) S. 67: 0.85(e_1/d_0)·f_u·d·t/γ_M2 ≤ 2.4…; e_2 ≥ 1.0 d_0, p_2 ≥ 2.0 d_0; p_1 klein: p_1 − d_0/2. Tabelle 16 trägt im Scan eine Korrigenda-Marke.
- Blech Zug: brutto (38) f_y·A/γ_M1, netto (39) 0.9 f_u·A_net/γ_M2 (S. 46). Kombiniert Abscheren/Abreissen (83) S. 69.
- Stiftabscheren (73)–(75), Bolzen Zug (77), beides (78). γ_M1 = 1.05, γ_M2 = 1.25.

#### 2.10 Holznägel, SIA 269/5:2011 Anh. B (S. 18–19), nur Bestand

- (7) R_d,act = 9·d^1.8 N je Schnitt, C24, Eiche/Buche D30, d 12–30, Teile ≥ 2d. Genauer (1)–(6). Rand ≥ 2d, Hirnende ≥ 3d.
- Bestand: Abstände bis 6d mit k_red zulässig [4.5.2 S. 12].

### 3. Matrix und Lücken

X = nötig, (X) = je nach Fall.

| Nachweis | A1–A3 Schlitz | A4–A6 Bolzen, Laschen | A7/A8 Nagel | A9 Schraube | B1/B2 VG 45° | C1 Versatz | C2/C3 Kontakt | C5 Ausklinkung | D1/D2 Schuh | D4 Ring |
|---|---|---|---|---|---|---|---|---|---|---|
| R_d Stift | X | X | X | X | – | – | – | – | Hersteller | X |
| Ausziehen/Kopf | – | (X) Scheibe | (X) | (X) | X | – | – | (X) | Hersteller | – |
| Stahlzug der Schraube | – | (X) | – | (X) | X | – | – | (X) | – | – |
| Gruppe k_red bzw. n^0.9 | X | X | X | X | X | – | – | – | – | X |
| Abstände, Dicken | X | X | X | X | X | X | – | X | X | X |
| Netto/Ausmitte Holz | X | X | (X) | X | (X) | X | – | X | – | X |
| Ausreissen/Block | X | X | (X) | (X) | (X) | X Vorholz | – | – | – | X |
| Querzug a/h | (X) | (X) | (X) | (X) | X | – | – | X | X Hauptträger | (X) |
| Querdruck | – | (X) | – | – | – | X | X | X | X | – |
| Blech | X | A4 | A8 | (X) | – | – | – | – | Hersteller | – |
| K_ser, Schlupf, D_s | X | X | X | X | L | 1–1.5 mm | 1–1.5 mm | – | Hersteller | X |

**Lücken**

- **L1 Querzug am unverstärkten Queranschluss.** 6.1.1.7 verlangt ihn, 2012 gibt keine Formel; D.2.1 regelt nur die Verstärkung bei a/h < 0.7. SIA 265:2021 hat laut Lignum einen Nachweis.
  Quelle wäre SIA 265:2021, sonst EN 1995-1-1, 8.1.4 (aus dem Fachgebrauch: F_90,Rk = 14·b·√(h_e/(1 − h_e/h)); am Original nicht geprüft).
  [V] Bis 2021 vorliegt: a/h ≥ 0.7 → kein Nachweis (Umkehrschluss aus D.2.1); darunter immer Verstärkung nach (140) verlangen und bemessen. Sicher und nur mit der Norm.
- **L2 Blockscheren** der Dübelgruppe. Quelle wäre EN 1995-1-1, Anhang A. [V] Ausscheren mit (26)/(27) über die Gruppenlänge plus Endabstand, Seitenflächen allein, ab 150 mm.
- **L3 Vollgewindeschraube:** Zugbruch, Kopfabriss, Knicken, K_ser axial. Quelle wäre die ETA. [V] f_tens,k, f_ax,k/ρ_a, f_head,k als Eingabe; ohne Eingabe Ausziehen nach (106) und der Rest grau.
  Schraubenliste ohne Firmennamen, Werte leer oder deutlich «Herstellerwert eingeben».
- **L4 Mehrere Bleche ausserhalb 2t_1 ≤ t_2 ≤ 2.86 t_1:** die Norm gibt nur in diesem Band Formeln. [V] ausserhalb nur rechnen, wenn beide Dicken voll sind (Form 3 überall), sonst sagen, was fehlt.
- **L5 Ein Blech aussen, einschnittig, mit Bolzen/Stabdübel** fehlt in Tab. 19/42. [V] wie Schraube A.2: k_β = √2, Tiefe nach (136).
- **L6 Gruppe unter Moment:** kein Modell, auch nicht k_red im Dübelkreis und Schub im Knotenfeld. [V] Abschnitt 1; Rahmenecke mit Dübelkreis erst später.
- **L7 Zapfen, Schwalbenschwanz:** nichts. Quelle wäre der deutsche Anhang zu EN 1995-1-1 oder Hersteller. [V] Zapfen = Ausklinkung (57) + Querdruck am Zapfen + Queranschluss am Hauptträger.
- **L8 Formteile** (Balkenschuh, Winkel, Einpressdübel, Nagelplatten): die Norm verweist auf Anbieter [8.6 S. 87]. [V] Eingabe F_Rk aus der ETA; R_d = F_Rk·η_w·η_t/1.7 (D_s unter 3), dazu Querzug am Hauptträger rechnen.
  Ob 1.7 auf ETA-Werte des Eurocodes passt, sollte der Benutzer entscheiden.
- **L9 Eingeklebte Stangen:** Ausziehkraft nur aus Versuchen [6.10.2.5 S. 79]. [V] Herstellerwert; Norm nur Zusammenwirken (117) und Quertragwirkung.
- **L10 Schraubenlöcher im Netto** ohne Vorbohren: nur Nägel sind ausgenommen. [V] mit d abziehen.
- **L11 k_α = 0.73** gilt laut Norm auch bei dünnem Holz, obwohl Tab. 1 dort 1.7 statt 1.5 nennt. [V] wie gedruckt, D_s als Hinweis.
- **L12 Bleche aussen dick/dünn:** SIA unterscheidet nicht, EC5 schon. Wie gedruckt, sichere Seite.

### 4. Eingaben je Verbindung (kleinste Maske)

Allen gemeinsam: Art (Bild), Holz aus dem Projekt, Querschnitt b × h, Feuchteklasse, Lastfälle N/V/M mit «stossartig», Winkel. Vorgabe C24 bzw. GL24h, FK 1.

| Verbindung | Eingaben (Vorgabe) |
|---|---|
| Schlitzblech | Anzahl Bleche (1), Blechdicke (8) und Stahl (S235), Schlitz (t + 2), d (12), Stahl des Stifts (S235, f_u), Reihen × Spalten (3 × 2), a_1, a_2, Randabstände (aus Mindestmass, grün/rot am Feld) |
| Bleche aussen / Bolzen Holz–Holz / Laschen | t_1, t_2, zweites Holz und sein Winkel, d (M16), Güte (4.6/8.8), Raster, Unterlagsscheibe |
| Nägel, Nagelblech | glatt/Rillen, vorgebohrt ja/nein, d (4.0) × l (60), Blech (2), Raster |
| Schrauben quer | Typ (gewalzt/DIN 7998), d (8), l, Gewindelänge, d_1 (Vorgabe 0.65 d), vorgebohrt, t_1, Raster |
| VG-Schraube 45° | parallel/gekreuzt, Anzahl Paare (2), d (8), l_ef je Seite (120), Winkel (45°), f_tens,k und f_ax,k (leer) |
| Versatz | einfach/doppelt, β (45°), b, h Gurt, d Strebe, t, a (Vorschlag aus (114), (115), auf 5 mm auf) |
| Querdruck | Auflagerlänge l, Vorholz links/rechts, Lage (Schwelle/Auflager), Eindrückung zulässig ja/nein, Verfahren (Tab. 6/7 oder Anh. C) |
| Ausklinkung | h_ef, c, Verstärkung (keine/Schrauben) |
| Balkenschuh | F_z,Rk, F_y,Rk, Blechhöhe → a, h des Hauptträgers |
| Ringdübel | d, b, Raster, Bolzen |

Je Verbindung Ausgabe: Erfüllungsgrad je Nachweis, massgebende Versagensform, D_s, K_ser (für die Federn im Balkensystem).

### 5. Handrechnungen (Gegenprobe)

Alle Werte mit einem kleinen Skript gerechnet, Zwischenwerte gerundet.

#### 5.1 Zugstab GL24h 160 × 240, ein Schlitzblech, N_Ed = 120 kN, FK 1

ρ_k = 380; d = 12, f_u = 360; 3 Reihen × 4 hintereinander = 12 Stk., a_1 = 7d = 84, a_2 = 60, Rand 60, Endabstand 90; Blech 8 × 200 S235, Loch 13, e_1 = 40; Schlitz 10.
1. t_1 = (160 − 10)/2 = 75 mm. f_h,0,k = 0.082·0.88·380 = 27.42 N/mm². M_u,k = 0.3·360·12^2.6 = 69 071 Nmm.
2. t_1,erf = 2.52·√(360/27.42)·12^0.8 = 66.7 ≤ 75 → k_β = 2, D_s > 3.
3. Je Fuge 0.73·2·√(69 071·27.42·12) = 6.96 kN. k_red (n = 4, 7d) = 4^−0.1·0.7^0.25 = 0.796.
4. **R_d,Verb = 0.796·12·2·6.96 = 133.0 kN** ≥ 120 (Grad 1.11).
5. Netto: Reihen im Abstand 84 < 150 mm, aber hintereinander auf gleicher Höhe: (160 − 10)(240 − 3·12) = 30 600 mm²; ·12 = 367 kN.
6. Ausscheren (L2, Vorschlag): 2 Flächen·150·(3·84 + 90)·0.8·1.8 = 147.7 kN ≥ 120.
7. Blech: Lochleibung 0.85·40/13 = 2.62 > 2.4 → 2.4·360/1.25·12·8 = 66.4 kN je Stift gegen 10 kN; brutto 235·1600/1.05 = 358 kN; netto 0.9·360·(200 − 39)·8/1.25 = 333.8 kN.
8. K_ser = 6·√380·12^1.7 = 7.99 kN/mm je Fuge → 24 Fugen 191.8 kN/mm. FK 2: Widerstand 0.8·133.0 = 106.4 kN (**nicht** erfüllt), K_ser 172.6.

#### 5.2 Nebenträger C24 140 × 240 an Schlitzblech, V_Ed = 12 kN, e = 100 mm (M = 1.2 kNm)

4 Stabdübel d 12 (f_u 360) übereinander, Abstand 48, Rand 48 = 4d (y = ±72, ±24); t_1 = (140 − 10)/2 = 65; ρ_k = 350.
1. Σr² = 11 520 mm². Oberster: F_x = 1.2·10⁶·72/11 520 = 7.50 kN; F_z = 12/4 = 3.0; F = 8.08 kN, α = 21.8°.
2. f_h,0 = 25.26, f_h,90 = 25.26/1.53 = 16.51 → bei 21.8° linear 23.14 N/mm².
3. t_erf = 72.6 > 65: Tab. 19 k_β = 1.791; Anhang A: t_1,1 = 25.6, k_β = 1.2 + 0.8(65 − 25.6)/(72.6 − 25.6) = 1.871.
4. R je Stift, 2 Fugen: 11.45 kN (Tab. 19), **11.96 kN (Anhang A)**; k_red = 1 (n = 1). Ausnutzung 0.705 bzw. 0.675. D_s: t_1 ≥ t_1,1 → nach Tab. 16 über Anhang A duktil.
   Innere Stifte: α = 50.2°, F = 3.91, R = 10.82 (Anhang A) → 0.36.
5. Querzug: a = 48 + 3·48 = 192; a/h = 0.8 ≥ 0.7 → keine Verstärkung (L1).

#### 5.3 Kurzproben

- **Versatz** C24, F = 45 kN, β = 45°, b = 140, h = 200, Strebe 160: f_c,22.5° = 5.87; t ≥ 38.7 (≤ h/4 = 50 → 40); Vorholz a ≥ 252.5 (→ 260); f_c,45° = 3.03; d ≥ 106.
  Restquerschnitt 160 mit Ausmitte 20 mm: 1.42/8 + 1.07/14 = 0.25.
- **VG-Schrauben gekreuzt**, C24, d 8, l_ef = 120 je Seite, 45°, 2 Paare: f_ax,k = 0.52·8^−0.5·120^−0.1·350^0.8 = 12.35; f_v,45,d = 2.216; Gruppe je 2 Schrauben 2^0.9·6.68 = 12.47 kN;
  V_Rd = 2·12.47·sin 45° = **17.6 kN**. Nebenträger massgebend; im Hauptträger 90° zur Faser 13.72 kN.
- **Stütze 140 × 140 auf Schwelle C24** 140 breit, durchlaufend: generell 35.3 kN; mit Vorholz 45.1 (56.8 mit Eindrückung); Anhang C l_ef = 200, k = 1.0: 42.0, k = 1.25: 52.5 kN.
- Rillennagel 4.0: SH ∥ 1.39 kN, ⊥ 1.15; HH ∥ 1.10. Schraube 8 ohne Vorbohren C24: HH 1.68, SH 2.08 kN. Holznagel d 20: 1.98 kN.

### 8. Quellen im Netz (gelesen, nur Praxis)

- Lignum, Medienmitteilung 17.08.2021: https://www.lignum.ch/files/images/Downloads_deutsch/Neue_Lignum-Holzbautabellen_ab_Mitte_September_bestellbar.pdf
- Lignum, HBT 1 | 2021 Korrigenda: https://www.lignum.ch/files/shopimages/Korrigenda_HBT1_2021_V4.pdf
- Würth, Bohrstabdübel: https://www.wuerth.de/web/media/downloads/caas/Bohrstabduebel_BSD_2018_04_10.pdf (d 6.9, M_y,Rk 43.5 Nm, 1–3 Bleche, S235)
- Würth, Balkenschuhe: https://www.wuerth-ag.ch/media/downloads/zulassungen/holzbau_neu/4_holzverbinder/4.1.3_Holzverbinder_Bemessungstabellen_Anschluesse.pdf
- Colling, Vollgewindeschrauben (2007): https://www.tha.de/~colling/holzbau-colling/pdf/2007-ZiKa-Vollgewindeschrauben.pdf (Kraftzerlegung 45°, parallel und gekreuzt)

Die übrigen Masse mit [P] sind Fachwissen ohne Beleg.

---

## An Beton

Grundlage für den Plan, Stand 2026-12-22. Alles in eigenen Worten. Herkunft jeder Angabe:

- **[N]** aus einer vorliegenden Norm, am Seitenbild gelesen (Ziffer, Seite = gedruckte Seite = PDF-Seite).
- **[P]** Praxis oder Mechanik, keine Normstelle. Im Code: «nach Vorgabe, nicht nachgeschlagen».
- **[EC]** Regel aus SN EN 1993-1-8 oder SN EN 1992-4, liegt nicht vor; nur aus Lehrunterlagen im Netz oder Fachwissen. Vor dem Einbau an der Norm prüfen.

Kürzel: 262 = SIA 262:2025, 263 = SIA 263:2013, 264 = SIA 264:2014, 265 = SIA 265:2012, 269/2 = SIA 269/2:2011.

---

### 0. Das Wichtigste

1. **Die Druckseite ist mit den vorhandenen Normen gut nachweisbar**: örtliche Pressung (262, 4.2.1.11), Mörtelfuge (262, 4.3.4.3.2 und 5.5.5.5), Stahl, Schrauben und Nähte (263, Kap. 6).
2. **Die Zugseite im Beton ist die Lücke.** Keine vorliegende Norm enthält Betonausbruch, Herausziehen, Spalten oder Betonkantenbruch. Sie verweisen weiter:
   - 263, 6.8.2.3 (S. 78): für Ankerschrauben auf SIA 179.
   - 263, 6.8.1.3 (S. 78): Krafteinleitung in den Beton nach den Grundsätzen der SIA 262.
   - 263, 6.8.1.1 (S. 78): nur Verbindungen mit bekanntem Tragverhalten und durch Versuche belegter Bemessung; vor dem Versagen muss sich die Verankerung duktil verformen.
   - 269/2, 7.3.2.7 (S. 30): Dübel im bestehenden Beton nach SIA 179 oder nach versuchsgestützten Angaben des Herstellers; 0.2.1 (S. 5) führt SIA 179 als Empfehlung «Befestigungen in Beton und Mauerwerk».
   - 262 nennt in 0.3 (S. 5–6) **weder SIA 179 noch EN 1992-4**. 5.10 (S. 97) verlangt von einbetoniertem Zubehör nur dieselben Anforderungen wie vom Bauteil.
3. **Kopfbolzen auf Zug:** 264, 6.1.2.2 (S. 42) lässt Zug nur bis 0.1·P_Rd ausser Acht. Darüber muss der Schubwiderstand aus Versuchen kommen. Eine Ankerplatte mit Moment ist mit Kopfbolzen allein nach den vorliegenden Normen also **nicht** nachweisbar.
4. **Der ehrliche Ausweg** ist Bewehrung statt Betonzug: Anker aus geripptem Betonstahl mit l_bd nach 262, (108), und ein Übergreifungsstoss mit der Bewehrung des Bauteils (262, 5.2.6). Für Dübel und Produkte: Widerstand aus dem Produktblatt eingeben.
5. **Zuerst bauen:** Stützenfuss mit Fussplatte, erst N und V, dann N + M + V.

---

### 1. Katalog

Masse sind übliche Praxis [P], wo keine Ziffer steht.

#### A Stahl–Beton

| Nr. | Verbindung | Übliche Masse | Schnittgrössen | Kraftfluss |
|---|---|---|---|---|
| A1 | **Fussplatte, gelenkig** (I-Profil oder Rohr) | Platte Profil + 50–100 mm je Seite, t = 15–40 mm; Mörtel 20–50 mm; 2 oder 4 Anker M16–M24 | N (Druck), V, kleiner Zug | N über die wirksame Fläche um das Profil in Mörtel und Beton; V über Reibung, dann Knagge oder Anker |
| A2 | **Fussplatte, eingespannt** | t = 25–60 mm, evtl. mit Rippen; 4–8 Anker M20–M36 ausserhalb der Flansche | N, M_y (M_z), V | Druck unter dem gedrückten Flansch, Zug in der Ankerreihe gegenüber; V über Reibung aus der Druckkraft oder Knagge |
| A3 | **Schubknagge** (Zusatz zu A1, A2) | Stück HEB 100–160 oder Blechkreuz, 60–150 mm im Beton unter dem Mörtel; Aussparung vergossen | V | Pressung auf die Stirnfläche im Beton; Biegung und Schub in der Knagge; Naht zur Platte |
| A4 | **Einbetonierte Stütze** (Köcher oder Aussparung) | Einbindetiefe 1.5–2.5·h | N, M, V | Kräftepaar aus waagrechten Pressungen; N über Fussplatte |
| A5 | **Ankerplatte mit Kopfbolzen**, oberflächenbündig | t = 15–25 mm; 4–8 Bolzen ⌀16–22, h = 100–200 mm | V mit Exzentrizität e, dadurch M; N | V je Bolzen; M als Druck Platte/Beton und Zug in den oberen Bolzen |
| A6 | **Ankerplatte mit angeschweissten Bewehrungsstäben** (gerade, abgebogen, Schlaufen) | Stäbe ⌀12–20, B500B | wie A5, auch grosser Zug | Zug in den Stäben mit l_bd, Schub in Bolzen oder Schrägstäben |
| A7 | **Träger auf Betonwand**: Auflagerplatte oder Lagertasche | Platte 150–300 mm lang, Mörtel 20–30 mm; Elastomer möglich | V (N aus Zwang) | örtliche Pressung, Randabstand massgebend |
| A8 | **Fahnenblech oder Winkel an Betonwand**, an A5/A6 geschweisst oder gedübelt | Schrauben M16–M24 | V, e, N | wie A5; Stahlteil siehe Gebiet Stahl–Stahl |
| A9 | **Nachträglich mit Dübeln** (Verbundanker, Schwerlastanker, Betonschraube) | M10–M24, Tiefe 8–20·d | N, V, M | Verteilung auf die Anker wie A2/A5, Widerstand je Produkt |
| A10 | **Verbundträger**: Kopfbolzen auf dem Flansch | ⌀19 oder 22 | Längsschub | in der App Querschnittsanalyse schon vorhanden |
| A11 | **Stahlpilz, Stützenkopf an Flachdecke** | Produkt | V, M | in der App Durchstanzen schon vorhanden |

#### B Holz–Beton

| Nr. | Verbindung | Übliche Masse | Schnittgrössen | Kraftfluss |
|---|---|---|---|---|
| B1 | **Stützenschuh mit Stahlplatte**, Hirnholz auf Platte, eingeschlitztes Blech | Platte 10–20 mm; Blech 8–12 mm; Stabdübel ⌀8–16; Abstand zum Boden 150–300 mm gegen Spritzwasser | N, V, abhebend | Druck: Hirnholz auf Stahl, dann Platte auf Beton. Zug und V: Stabdübel, Blech, Anker |
| B2 | **Stützenschuh mit Rohr oder Gewindestange** (auch höhenverstellbar) | Produkt | N, kleines V | Produktwert; Pressung in Holz und Beton rechenbar |
| B3 | **Schwelle auf Beton**, Holzrahmen- oder Massivholzwand | Schwelle 60–120 mm hoch, Mörtelbett 20–40 mm, Anker alle 0.6–1.2 m | N/m, V/m (Schub der Scheibe) | Querdruck in der Schwelle; Schub über Anker (und Reibung) |
| B4 | **Zuganker am Wandende** (Hold-down) | Blech mit Nägeln oder Schrauben, 1 Anker M16–M24 | Z | Nägel im Holz, Blech, Anker im Beton |
| B5 | **Schubwinkel** | Produkt | V längs | Nägel, Winkel, 1–2 Anker |
| B6 | **Balken in Wandtasche oder auf Konsole** | Auflager ≥ 100 mm; Luft an der Stirn, Trennlage | V | Querdruck im Holz, Pressung im Beton |
| B7 | **Streichbalken (Schwelle an der Wand)** | Balken 100–160 mm, Anker M12–M20 alle 0.4–0.8 m | V, dazu Zug aus e | einschnittige Verbindung, Zug aus Exzentrizität |
| B8 | **Holz-Beton-Verbunddecke**: Schrauben, Kerven, eingeklebte Bleche | Beton 80–120 mm | Längsschub | nachgiebiger Verbund; Verbinder nach Produkt |
| B9 | **Eingeklebte Stangen**, Holz an Fundament | M12–M24, in Holz ≥ 10–15·d | N, M, V | biegesteifer Fuss; Auszug aus Holz nur aus Versuchen |

#### C Beton–Beton

| Nr. | Verbindung | Übliche Masse | Schnittgrössen | Kraftfluss |
|---|---|---|---|---|
| C1 | **Bewehrungsanschluss durch Übergreifung** (Fundament–Wand, Wand–Decke) | ⌀10–20, alle 100–200 mm | N, M, V je Meter | Zug und Druck im Stoss; Schub in der Betonierfuge |
| C2 | **Betonierfuge** (Arbeitsfuge, Überbeton, Elementdecke) | glatt, rau, verzahnt | Schub, Normalspannung | Haftung + Reibung + Bewehrung quer zur Fuge |
| C3 | **Rückbiegeanschluss** (Verwahrkasten) | ⌀8–12 alle 150–200 mm | V, kleines M | wie C1/C2; Kastenfläche nach Produkt |
| C4 | **Schraubmuffe** | ⌀12–40 | Zug, Druck | Kraft des Stabs, Produkt |
| C5 | **Nachträglich eingeklebte Bewehrung** | ⌀8–25 | Zug | Verbund wie einbetoniert, wenn die Zulassung es sagt |
| C6 | **Konsole** | a_c ≤ h; h = 300–600 mm; Lagerplatte 150–250 mm | F_v, H (oft 0.2·F_v) [P] | Zugband oben, geneigte Druckstrebe; bei Anhängung Aufhängebewehrung |
| C7 | **Ausgeklinktes Trägerende** | halbe Trägerhöhe | V, H | Aufhängebewehrung neben der Ausklinkung, Zugband im Nocken |
| C8 | **Köcherfundament** | Einbindung 1.5·h (rau) bis 2·h (glatt); Fuge 50–100 mm; Wand ≥ 200 mm | N, M, V | glatt: Kräftepaar waagrecht; rau: Fachwerk über die Fuge, Übergreifung mit der Köcherbewehrung |
| C9 | **Fertigteilstütze auf Mörtelfuge**, mit Dornen, Hüllrohren oder Stützenschuhen | Fuge 20–50 mm | N, V, M | Druck durch den Mörtel, Zug in vergossenen Stäben |
| C10 | **Querkraftdorn** in Dilatationsfuge | ⌀20–40, Fuge 20–60 mm; Platte ≥ 160–200 mm | V | Biegung des Dorns, Pressung im Beton, Aufhängebewehrung am Rand |
| C11 | **Auflager auf Elastomer**, Gleitlager | Produkt | V, Verschiebung | Pressung, Rückstellkraft |
| C12 | **Kragplattenanschluss** (gedämmt) | Produkt | M, V | nur Typenliste des Herstellers |

---

### 2. Nachweise aus den vorliegenden Normen

#### 2.1 Beton unter Druck

| Was | Formel und Zahlen | Quelle |
|---|---|---|
| Bemessungswert | f_cd = η_fc·η_t·f_ck/γ_c, γ_c = 1.5; η_fc = (40/f_ck)^(1/3) ≤ 1; η_t = 1.0, sonst 0.85 (Bedingungen 4.2.1.3), 1.2 bei Stoss | 262, 2.4.2.3 (2), 2.4.2.6, S. 21; 4.2.1.2 (26), 4.2.1.3, S. 48 |
| f_cd in N/mm² | C20/25 13.5; C25/30 16.5; C30/37 20.0; C35/45 23.3; C40/50 26.7; C50/60 30.9 | 262, Tab. 8, S. 48 |
| τ_cd = 0.3·√f_ck/γ_c | C20/25 0.90; C25/30 1.00; C30/37 1.10; C35/45 1.20; C40/50 1.25; C50/60 1.40 | 262, 2.4.2.4 (3), S. 21; Tab. 8, S. 48 |
| **Örtliche Pressung** | k_c·f_cd mit k_c = √(A_c1/A_c0) ≤ 3.0; a_1 = min(a; h), b_1 = b_0 + a_1 − a_0, Zuordnung so, dass a − a_0 ≤ b − b_0 | 262, 4.2.1.11 (32), S. 50; Fig. 15, S. 51 |
| – Bedingungen | Teilfläche gleichmässig und zentrisch belastet; Querzug durch Querdruck oder Bewehrung aufgenommen; andere Formen sinngemäss | ebenda, S. 50 |
| – nicht kumulieren | nicht mit k_c aus Umschnürung (29) kombinieren | 262, 4.2.1.13, S. 51 |
| Umschnürung | k_c = 1 − 4·σ_1/f_cd ≤ 4 (σ_1 negativ) | 262, 4.2.1.9 (29), S. 49 |
| Druckfelder und Streben | k_c = 1.0 Knoten, ungestörte Strebe; 0.8 Risse parallel, Bewehrung quer dazu; 0.55 schiefe Bewehrung; 0.4 dazu plastische Gurte | 262, 4.2.1.7, S. 49 |
| Unbewehrt | f_cd um 20 % kleiner | 262, 5.5.1.2, S. 89 |

#### 2.2 Mörtelfuge und zusammengesetzte Bauteile

| Was | Formel und Zahlen | Quelle |
|---|---|---|
| Mörtelfuge | Druckfestigkeit des Mörtels mit k_c = 0.6 | 262, 4.3.4.3.2, S. 58 |
| Dicke, Güte | Fuge höchstens 15 % ihrer Breite dick; Mörtel ≥ 20 N/mm² | 262, 5.5.5.5, S. 93 |
| Fugen zusammengesetzter Bauteile | f_cd mit k_c = 0.5, f_yd mit k_f = 0.8 | 262, 4.3.4.3.1, S. 58 |
| **Schubfestigkeit der Fuge** | τ_cd,red = k_cτ·τ_cd − k_cσ·σ_d ≤ 0.30·f_cd (Druck negativ) | 262, 4.3.4.3.2 (54), S. 58 |
| Beiwerte k_cτ / k_cσ | sehr glatt 0.033/0.5; glatt 0.27/0.6; rau 0.50/0.7; formschlüssig (Nocken ≥ 10 mm) 0.50/0.9 | 262, Tab. 11, S. 59 |
| σ_d | aus äusserer Kraft oder aus innerem Gleichgewicht (Druckfeld mit Zugbändern) – so zählt Bewehrung quer zur Fuge | 262, 4.3.4.3.2, S. 58; im Bestand ausdrücklich 269/2, 7.3.2.3, S. 30 |
| Arbeitsfuge ohne Nachweis | in der Regel genügend, wenn sauber, feucht und Rauheit ≥ 6 mm auf ≤ 40 mm | 262, 4.3.4.2, Fig. 19, S. 58 |
| Stahl nicht einbetoniert | unzugänglich: korrosionsbeständig | 262, 5.5.5.6, S. 93 |

**Lesart der Bewehrung in der Fuge [P]:** σ_d = −(N/A + ρ·k_f·f_yd), mit k_f = 0.8. Ein Stab, der schon M oder N-Zug trägt, zählt nur mit dem Rest. Beidseits muss er verankert sein.

#### 2.3 Verankerung und Stoss von Betonstahl

| Was | Formel und Zahlen | Quelle |
|---|---|---|
| Rechnerische Überdeckung | c_d = min(0.5·c_s; c_x; c_y; 3.75·⌀) | 262, 5.2.5.3 (105), S. 83 |
| mit Querbewehrung | c_d = min(c_x; c_y + 25·⌀_t²/s_t; c_s/2; 3.75·⌀) + Δc_d ≤ 6·⌀; Δc_d = 70·(π·⌀_c²/(4·s_c))·(n_c/n_b) | 262, 5.2.5.4 (106), (107), S. 83 |
| **Verankerungslänge** | l_bd = 50·k_cp·⌀·(σ_sd/435)^(3/2)·(25/f_ck)^(1/2)·(⌀/20)^(1/3)·(1.5·⌀/c_d)^(1/2) ≥ 10·⌀ | 262, 5.2.5.6 (108), S. 84 |
| Verbund | k_cp = 1.0 gut, 1.2 mässig, 1.4 unter Bentonit; gut: Neigung über 45°, oder bis 300 mm ab unten, oder mehr als 300 mm unter der Oberfläche | 262, 5.2.5.3, S. 83; 5.2.5.6, S. 84 |
| Druckstab | l_bd − 15·⌀, wenn Überdeckung am Stabende > 5·⌀; ≥ 10·⌀ | 262, 5.2.5.7, S. 84 |
| Querdruck oder Endhaken | l_bd − 15·⌀; ≥ 10·⌀ (Haken ≥ 135°, gerades Ende ≥ 5·⌀ und ≥ 50 mm) | 262, 5.2.5.8, Fig. 38, S. 84 |
| **Ankerkopf, Schlaufe** | erlaubt, Wirksamkeit einzeln nachweisen, Sprödbruch im Stahl ausschliessen; Kopf in der Regel ≥ 3·⌀ (f_yk = 500) | 262, 5.2.5.11, S. 85 |
| Querzug am Anker | mit Bewehrung aufnehmen | 262, 5.2.5.12, S. 85 |
| **Stoss** | l_sd = 1.2·l_bd ≥ 15·⌀; ohne Ausschluss plastischer Dehnung mit 1.2·σ_sd, ausser umschnürt (ρ_w ≥ 0.1 %), ebener Spannungszustand oder höchstens 1/3 (Balken) bzw. 1/2 (Platte) gestossen | 262, 5.2.6.5, 5.2.6.6, S. 86 |
| Stäbe auseinander | lichter Abstand über 50 mm oder 4·⌀: Stosslänge um den Achsabstand länger, dazu Querbewehrung | 262, 5.2.6.3, S. 85 |
| Querbewehrung im Stoss | ≥ 25 % des gestossenen Stabs | 262, 5.2.6.2, S. 85 |
| Druckstoss | 1.0·σ_sd, alle Stäbe im selben Schnitt erlaubt | 262, 5.2.6.7, S. 86 |
| Muffe, Schweissung, Ankerkörper | erlaubt, wenn nachgewiesen | 262, 5.2.6.1, S. 85; 5.2.6.9, S. 86 |
| Biegerolle | Bügel, Haken: 4·⌀ bis ⌀16, 7·⌀ darüber; Abbiegung 15·⌀ | 262, 5.2.4.1, S. 81 |
| Schweissen von Betonstahl | normierte Stähle schweissgeeignet; mit Stahlteilen verbinden nur vorwiegend statisch (Lichtbogen, MAG, Reibschweissen); Abbiegung ≥ 10·⌀ von der Naht | 262, 3.2.2.8, Tab. 6, S. 36–37; 5.2.4.4, S. 82 |
| f_yd | B500: 435 N/mm² | 262, Tab. 9, S. 51 |

(108) gilt nach 5.2.5.1 (S. 82) **nur für Betonstahl** nach 262, 3.2. Eine glatte Ankerschraube oder eine Gewindestange deckt sie nicht.

#### 2.4 Kräfte im Bauteil

| Was | Regel | Quelle |
|---|---|---|
| Krafteinleitung | Spannungsfelder; Krafteinleitungszonen gesondert untersuchen | 262, 4.3.1.1, 4.3.1.4, S. 53 |
| Einzelkraft durchstanzt | V_Rd,c = k_r·τ_cd·d_v·u; k_r = 1/(0.45 + 0.18·ψ·d·k_g) ≤ 2; Schnitt 0.5·d_v um die Fläche; für andere konzentrierte Kräfte sinngemäss | 262, 4.3.6.1.1, S. 60; 4.3.6.2.2, S. 60; (58), (59), S. 62 |
| Last unten eingeleitet | Aufhängebewehrung zusätzlich | 262, 4.3.3.4.5, S. 57 |
| Bügel, Druckfeld | V_Rd,s = A_sw/s·z·f_yd·cot α; V_Rd,c = b_w·z·k_c·f_cd·sin α·cos α | 262, (45), (47), S. 57 |
| Freier Plattenrand | einfassen, Schenkel ≥ 2·h und ≥ l_sd | 262, 5.5.3.5, Fig. 42, S. 90 |
| Stütze am Anschluss | Bügelabstand halbiert, ⌀ ≥ ⌀_sl,max/3 | 262, 5.5.4.9, S. 92 |
| Betonzug, Ausnahme | f_ctd = f_ctk,0.05/(3·γ_c), nur unbedeutende unbewehrte Bauteile und Umlenkkräfte. **Kein Ersatz für den Nachweis des Betonausbruchs** | 262, (110), S. 87; 5.5.1.4, S. 89 |

#### 2.5 Stahl, Anker, Nähte

| Was | Formel und Zahlen | Quelle |
|---|---|---|
| Beiwerte | γ_M1 = 1.05; γ_M2 = 1.25 | 263, 4.1.3, S. 21 |
| Schraubenstahl f_yb/f_ub | 4.6: 240/400; 5.6: 300/500; 8.8: 640/800; 10.9: 900/1000 | 263, Tab. 2, S. 19 |
| **Zug** | F_t,Rd = 0.9·f_ub·A_s/γ_M2 | 263, Tab. 16 (77), S. 67 |
| – Abminderungen | −25 % bei Zugstangen, dünnen Muttern u. a. (6.2.1.4, S. 66); ×0.85 bei geschnittenem Gewinde ohne genormte Klasse (6.2.2.7, S. 68) | 263 |
| Abscheren | F_v,Rd = 0.6·f_ub·A_s/γ_M2 (4.6, 5.6, 8.8), 0.5 statt 0.6 bei 10.9; glatter Schaft 0.6·f_ub·A/γ_M2 | 263, (73)–(75), S. 67 |
| Lochleibung | F_b,Rd = 0.85·(e_1/d_0)·f_u·d·t/γ_M2 ≤ 2.4·f_u·d·t/γ_M2 | 263, (76), S. 67 |
| Zug und Schub | (F_v,Ed/F_v,Rd)² + (F_t,Ed/F_t,Rd)² ≤ 1 | 263, 6.2.2.6 (78), S. 68 |
| Hebelkräfte | in den Schrauben berücksichtigen | 263, 6.2.2.4, S. 68 |
| Kehlnaht | Wurzel: a·0.6·f_uE/γ_M2 (f_uE = 510); Schenkel: s_min·0.8·f_y/γ_M2, je Länge, mit der Resultierenden | 263, (87), (88), S. 73 |
| – Masse | a ≤ 0.7·t_min; a ≥ 4/5/6 mm bei t_max 13–17/18–25/≥ 26 mm; Länge ≥ 40 mm | 263, 6.3.6.2–4, S. 74 |
| Kontaktstoss | zentrischer Druck durch Kontakt erlaubt, wenn eben und gehalten; knickgefährdet: 2.5 % der Druckkraft quer | 263, 6.5.2.1, 6.5.2.2, S. 75 |
| **Anker allgemein** | Ausreissen erst nach dem Fliessen des Schafts; hochfeste Anker nicht schweissen | 263, 6.8.2.1, S. 78 |
| **Querkraft** | bevorzugt über Schubanker; sonst Lochspiel und Lochleibung im Verguss berücksichtigen | 263, 6.8.2.2, S. 78 |
| Ankerplatte | Naht darf nicht zuerst versagen; Zug quer zur Dicke über 30 mm: besondere Qualität, Ultraschall | 263, 6.8.3.1–2, S. 78; 3.2.1.4, S. 17 |
| Erdbeben, Rahmen | Fuss bemessen für M_Ed = M_Ed,G + 1.2·M_Ed,E | 263, 4.9.2.4 (35), S. 43 |

**Wirksamer Überstand der Platte.** Der Streifen neben Flansch oder Steg kragt unter f aus. Elastisch: f·c²/2 ≤ (t²/6)·f_y/γ_M1, also

    c = t·√( f_y / (3·f·γ_M1) )

Das ist reine Mechanik [P] und dieselbe Form wie in SN EN 1993-1-8, 6.2.5 [EC]. 263 enthält keine eigene Regel für Fussplatten.

**Reibung Stahlplatte–Mörtel:** in 262, 263 nicht geregelt. Die 0.25 in 263, 6.2.3.5 (S. 69) gelten Stahl auf Stahl. Vorschlag: Vorgabe 0.20 [EC], als Feld. Nur mit dem kleinsten gleichzeitigen N.

**Schubknagge [P]:** Pressung V/(b·h_n) ≤ k_c·f_cd mit h_n der Tiefe im Beton (Mörtel zählt nicht); M = V·(t_Mörtel + h_n/2); Knagge auf Biegung und Schub nach 263, 5.1; Naht nach (87), (88). Abstand zum Betonrand: Kantenbruch siehe Kap. 3.

#### 2.6 Kopfbolzen

| Was | Formel und Zahlen | Quelle |
|---|---|---|
| Schub | P_Rd = min(0.29·d²·√(f_ck·E_cm); 0.8·f_u·π·d²/4)/γ_v, γ_v = 1.25; 16 ≤ d ≤ 25 mm; h_D ≥ 4·d; f_u ≤ 500 | 264, 6.1.2.1 (30), (31), S. 41–42 |
| f_u | 450, f_y 350 N/mm² (S235J2, auch für Ankerplatten genannt) | 263, Tab. 3, S. 19 |
| ausserhalb von Verbundträgern | erlaubt, wenn der Beton die Kräfte aufnimmt und weiterleitet | 263, 6.8.1.4, S. 78 |
| **mit Zug** | bis 0.1·P_Rd ohne Einfluss, darüber Versuche | 264, 6.1.2.2, S. 42 |
| Abstände | > 5·d in Kraftrichtung, > 4·d quer; Platte t ≥ 0.5·d; Flanschrand ≥ 20 mm; Kopf ≥ 1.5·d, 0.4·d hoch | 264, 7.1.2, 7.1.4, 7.1.7, S. 45; 7.1.11, S. 46 |

P_Rd bei C25/30 (E_cm = 10 000·33^(1/3) = 32 075): ⌀16 53.2, ⌀19 75.0, ⌀22 100.6, ⌀25 129.8 kN, immer die Betonstauchung massgebend.

SIA 264/1 enthält hierzu nichts (gelesen: Geltungsbereich und die Brandtabellen, S. 5–9).

#### 2.7 Holz an Beton

| Was | Formel und Zahlen | Quelle |
|---|---|---|
| Hirnholz auf Stahl oder Beton | σ_c,0,d ≤ f_c,0,d; die Abminderung 0.8 der Holz-Holz-Stösse entfällt bei steifem Gegenstück; Setzung 1–1.5 mm | 265, 6.9.1.1, 6.9.1.3, 6.9.1.4, S. 77 |
| f_c,0,d in N/mm² | C24 12; GL24k 13; GL24h 14.5; GL28h 17 | 265, Tab. 6, S. 25; Tab. 7, S. 27 |
| **Querdruck (Schwelle, Auflager)** | f_c,90,d generell C24 1.8, GL24h 1.9; mit Vorholz ≥ 100 mm beidseits 2.3 (2.9) bzw. 2.5 (4.0) | 265, 4.2.2.2 (11), S. 29; Tab. 6, 7 |
| – oder Anhang C | F_c,90,Rd = b·l_ef·k_c,90·f_c,90,d; l_ef = l + je Seite min(30 mm; v; l; 0.5·l_1); f_c,90,d C24 1.5, GL24h 1.7; k_c,90 = 1.0, bei l_1 ≥ 2·h und unschädlicher Eindrückung 1.25/1.5 (Schwelle) und 1.5/1.75 (Auflager), Voll-/Brettschichtholz | 265, (137)–(139), Tab. 45, 46, S. 94 |
| Feuchte | η_w = 0.8 (Klasse 2), 0.6 (Klasse 3) | 265, Tab. 4, S. 23 |
| Stabdübel, Bolzen | R_d = k_α·k_red·n·p·k_β·√(M_u,k·f_h,k·d), k_α = 0.73; eingeschlitztes Blech: k_β = 2·min(t_1/t_1,erf; 1), t_1,erf = 2.52·√(f_u,k/f_h,k)·d^0.8 | 265, 6.2.1.1 (88), S. 60; (94), S. 61 |
| Bolzen auf Zug | Bolzen nach 263, Pressung unter der Scheibe nach 4.2.2.3 | 265, 6.3.2 (97), S. 62 |
| Eingeklebte Stangen | Auszug nur aus Versuchen; nur Feuchteklasse 1 und 2; Zug und Schub quadratisch | 265, 6.10.1.1, S. 78; 6.10.2.5, (117), S. 79 |
| **Holz-Beton-Verbund** | 264, 0.1.3 (S. 5) verweist auf 265. Dort nur Grundsätze: Anfangs- und Endzustand, Nachgiebigkeit der Fuge, s_ef = 0.75·s_min + 0.25·s_max, mitwirkende Breite nach 262/264, Biegung mit Zug im Holz | 265, 5.6.1–5.6.8 (75), S. 53 |
| – Verbinder | keine Werte; wo Kap. 6 keine Regel hat, Versuche | 265, 6.1.1.11, S. 58 |
| Feuchteschutz | Trennung gegen aufsteigende Feuchte; Spritzwasserschutz am Pfostenfuss | 265, 7.2.2, 7.2.4, S. 82 |

**Lücke Holz einschnittig auf Beton (B3, B7):** 265, Tab. 19 (S. 61) kennt Holz–Holz und zweischnittig Stahl–Holz, aber kein Holz–Beton und keine einschnittige Stahlplatte. Sichere Näherung [P]: Holz–Holz einschnittig mit β_f = 1, k_β = √2 (92); ein steiferes Gegenstück gäbe mit (91) mehr, bis k_β = 2.

---

### 3. Welche Verbindung braucht was, und was fehlt

● nachweisbar mit den vorliegenden Normen · ◐ mit einer Annahme oder nur teilweise · ✗ Quelle fehlt · – entfällt

| | A1 | A2 | A3 | A5 | A6 | A7 | A9 | B1 | B3 | B4 | B7 | C1 | C2 | C6 | C8 | C9 | C10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Örtliche Pressung Beton | ● | ● | ● | ● | ● | ● | ● | ● | ● | – | ● | – | – | ● | ● | ● | ◐ |
| Mörtelfuge | ● | ● | – | – | – | ● | – | ● | ● | – | – | – | – | – | ● | ● | – |
| Platte biegt sich | ◐ | ◐ | – | ◐ | ◐ | ◐ | ◐ | ◐ | – | – | – | – | – | – | – | – | – |
| Profil und Nähte | ● | ● | ● | ● | ● | – | ● | ● | – | – | – | – | – | – | – | – | – |
| Stahl des Ankers (Zug, Schub) | ● | ● | – | ● | ● | – | ◐ | ● | ● | ● | ● | ● | ● | ● | – | ● | ◐ |
| Verankerung durch Rippenverbund | ◐ | ◐ | – | – | ● | – | – | ◐ | ◐ | ◐ | ◐ | ● | ● | ● | ● | ● | – |
| Betonausbruch, Herausziehen, Spalten | ✗ | ✗ | – | ✗ | ◐ | – | ✗ | ✗ | ✗ | ✗ | ✗ | – | – | – | – | – | – |
| Schub in den Beton: Kantenbruch | ✗ | ✗ | ✗ | ✗ | ✗ | – | ✗ | ✗ | ✗ | – | ✗ | – | – | – | – | – | ✗ |
| Fugenschub | – | – | – | – | – | – | – | – | – | – | – | ● | ● | ● | ● | ● | – |
| Stabwerkmodell | – | – | – | – | – | – | – | – | – | – | – | – | – | ● | ◐ | – | ◐ |
| Holz | – | – | – | – | – | – | – | ● | ◐ | ● | ◐ | – | – | – | – | – | – |

#### Nicht nachweisbar ohne weitere Quellen

| Lücke | Quelle wäre … | Was die App stattdessen bietet |
|---|---|---|
| Betonausbruch, Herausziehen, Spalten, Kantenbruch | SN EN 1992-4 mit Nationalem Anhang, SIA 179 | Zug: gerippte Anker und Übergreifung mit der Bewehrung. Sonst Eingabe N_Rd, V_Rd je Gruppe |
| Verbund-, Schwerlastanker, Betonschrauben | Zulassung (ETA) und Bemessung des Herstellers | die App gibt N_Ed, V_Ed je Anker aus und vergleicht mit dem eingegebenen Widerstand, Produkt und Quelle als Pflichttext |
| Glatte Ankerschraube, Gewindestange: Verbund | SN EN 1992-4, Produkt | Ankerkopf oder Fussplättchen als örtliche Pressung (4.2.1.11) plus Hinweis: Ausbruch nicht geprüft |
| Kopfbolzen mit Zug > 0.1·P_Rd | SN EN 1992-4, Versuche | Zug an angeschweisste Stäbe geben (A6), Bolzen nur Schub |
| Eingeklebte Bewehrung (C5) | ETA des Mörtels | l_bd nach 262, mit Produktfaktor als Eingabe |
| Querkraftdorn (C10), Kragplattenanschluss (C12), Muffe (C4), Verwahrkasten (C3) | Hersteller | V_Rd bzw. M_Rd eingeben; Aufhängebewehrung nach 4.3.3.4.5 rechnen |
| Holz-Beton-Verbinder: Widerstand, K_ser | ETA/Zulassung | beides eingeben |
| Köcher: Einbindetiefe, Reibbeiwerte | SN EN 1992-1-1 | Vorgabe von Hand; Kräfte, Pressung, Fuge, Stoss rechnen |
| Stirnplatten- und Fussplattenmodell im Einzelnen | SN EN 1993-1-8 (263 verweist in 6.6.1.4 und 6.7.3 darauf) | mechanisches Modell, unten |

**Mögliche Brücke für Einzelanker mit Kopf:** Durchstanzen «sinngemäss» nach 262, 4.3.6.1.1, mit dem Kopf als gestützter Fläche und d_v vom Kopf bis zur oberen Bewehrung. Nach 262 vertretbar, aber für Gruppen und nahe am Rand nicht belegt, und 4.3.6 setzt eine Biegebewehrung voraus. Nicht als Vorgabe; nur, wenn der Benutzer es will.

**Regel für die Anzeige:** Fehlt der Beton-Zugnachweis, steht er in der Liste als «nicht nachgewiesen» mit dem Grund, nie als erfüllt, und das Gesamturteil sagt es.

---

### 4. Rechenmodell der Fussplatte (Vorschlag)

1. f = min(k_c·f_cd; 0.6·f_cd,Mörtel). k_c mit der ganzen Platte als Teilfläche: das ist sicher, denn eine kleinere A_c0 gäbe ein grösseres k_c. Der Mörtel bekommt kein k_c.
2. c nach Kap. 2.5, je Seite höchstens der wirkliche Überstand und innen höchstens der halbe Abstand. Wirksame Fläche: Flansche und Steg, je um c verbreitert.
3. Nur N: N_Rd = A_eff·f.
4. N + M: Druck C im gedrückten Flanschstreifen, Zug T in der Ankerreihe.
   T = (M − N·z_c)/(z_t + z_c), C = N + T, z_c = (h − t_f)/2, z_t = Abstand Ankerreihe–Achse.
   T ≤ 0: kein Ankerzug; dann beide Flanschstreifen (C_1,2 = N/2 ± M/(2·z_c)).
   Das ist ein Gleichgewichtszustand (263, 6.6.2.5, S. 76, verlangt für Rahmenknoten ein solches Modell). Ein gleichmässiger Spannungsblock ab dem Rand der wirksamen Fläche gibt etwas kleinere Kräfte (Beispiel 2) und kann später folgen.
   Falsch wäre ein Block ab dem **Plattenrand**: er rechnet mit einem Hebelarm, den die Platte nicht hält.
5. Zugseite: Platte als Kragarm der Breite b_p vom Naht-Rand bis zum Anker, plastisch b_p·t²/4·f_y/γ_M1. Hebelkräfte bei langen Ankern klein [EC].
6. Schub der Reihe nach: Reibung; sonst Knagge, die ganz V nimmt; sonst Anker mit (78) und Hinweis auf den Kantenbruch. Reibung und Anker nicht addieren [P].

Zweiachsige Biegung und Rohre: zweite Stufe.

---

### 5. Eingaben je Verbindung

Grundsatz: eine Verbindung wählt Materialien und Profil aus dem Projekt; Schnittgrössen je Kombination, Druck positiv.

**A1/A2 Stützenfuss**
- Profil (Projekt/Tabelle), Stahl der Platte (S235).
- Platte a × b × t: Vorgabe Profil + 2·50 mm; mit Moment + 2·100 mm; t = 25 mm.
- Beton (C25/30), Bauteil A × B × h, Randabstände bei nicht mittiger Platte.
- Mörtel: Dicke 30 mm, f_ck 50 N/mm² (≥ 20).
- Anker: keine / 2 / 4 / 6; ⌀, Klasse (Vorgabe 5.6), Randabstand; Art: «gerippter Stab», «mit Kopf», «Produkt»; Länge l_v.
- Schub: Schalter Reibung / Knagge / Anker; μ = 0.20.
- Naht a: Vorgabe Mindestwert aus 263, 6.3.6.4.
- N, V_y, V_z, M_y, M_z.

**A5/A6 Ankerplatte:** Platte a × b × t (200 × 200 × 15); Bolzen n_x × n_y, ⌀19, h_D 100; Zugstäbe ⌀, Anzahl, Länge; Beton, Bauteildicke, Randabstände; V, e, N.

**A7/B6 Auflager:** Auflagerfläche, Abstand zum Rand, Bauteil, Mörtel ja/nein, V; bei Holz Sorte, h, Vorholz.

**B1 Stützenschuh:** Holz b × h, Sorte, Feuchteklasse (Vorgabe 2); Platte; Blech t, Stabdübel ⌀ und Raster (vom Gebiet Holz); Anker wie A1; N (auch Zug), V.

**B3 Schwelle:** b × h, Sorte; Ständerbreite, -abstand oder Linienlast; Anker ⌀, Abstand; n, v je Meter.

**C1/C2 Anschluss mit Fuge:** Dicke, Beton (alt, neu), Oberfläche (4 Stufen, Vorgabe glatt), ⌀ und Abstand je Seite, Überdeckung, plastische Dehnung möglich ja/nein; n, m, v je Meter.

**C6 Konsole:** b, h, a_c, Lagerplatte, Überdeckung; Zugband n × ⌀, Verankerung (Haken, Schlaufe, Platte); F_v, H (Vorgabe 0.2·F_v).

**C8 Köcher:** Stütze, Einbindetiefe (1.5·h), Fuge, Oberfläche, Wanddicke, Bewehrung; N, M, V.

**«Widerstand aus Produktblatt»** (A9, B2, B5, C4, C10, C12): Produkt, Quelle, N_Rd, V_Rd, Exponent der Interaktion (Vorgabe 1.0 = geradlinig, sicher).

---

### 6. Beispiele als Gegenprobe

Von Hand aufgestellt und mit einem kleinen Skript nachgerechnet.

#### Beispiel 1: Fussplatte unter N

HEB 200 (h = b = 200, t_w 9, t_f 15, r 18), S235; Platte 300 × 300 × 25, S235; Mörtel 30 mm, f_ck 50; Fundament 1.20 × 1.20 × 0.50 m, C25/30. N_Ed = 1200 kN, V_Ed = 40 kN.

1. a_1 = min(1200; 500) = 500, b_1 = 300 + 500 − 300 = 500; k_c = √(500²/300²) = **1.667**; k_c·f_cd = 1.667·16.5 = 27.5 N/mm².
2. Mörtel: f_cd = (40/50)^(1/3)·50/1.5 = 30.94; ·0.6 = **18.57 N/mm²**, massgebend. Dicke 30 ≤ 0.15·300 = 45 mm ✓.
3. c = 25·√(235/(3·18.57·1.05)) = 50.1 mm; aussen höchstens 50.
4. Flansche: 2 · 300 · (50 + 15 + 50.1) = 69 068 mm²; Steg: (9 + 100.2)·(170 − 100.2) = 7 621 mm²; A_eff = **76 689 mm²**.
5. **N_Rd = 1424 kN** ≥ 1200; Ausnutzung 0.84. (Ohne Mörtelgrenze wäre c = 41.2 mm und N_Rd = 1732 kN.)
6. Naht a = 5 ringsum, U = 1151 mm: Wurzel 5·1151·306/1.25 = 1409 kN; Schenkel 7.07·1151·188/1.25 = **1224 kN** ≥ 1200 ✓ (0.98). a_min = 5 bei t = 25 ✓. Mit a = 4 nicht erfüllt (979 kN). Mit Kontakt (6.5.2.1) genügt weniger.
7. Schub: 0.20·1200 = 240 kN ≥ 40 ✓, solange N gleichzeitig wirkt. 2.5 % von N = 30 kN ✓.
8. Querzug im Fundament: Bewehrung nötig, da k_c > 1.

#### Beispiel 2: Fussplatte unter N + M

HEB 200, S235; Platte 400 (in Richtung M) × 300 × 30; Mörtel wie oben; Fundament 1.50 × 1.50 × 0.60 m, C25/30. Anker 2 je Seite, 150 mm von der Achse, Abstand quer 200 mm. N_Ed = 400 kN, M_Ed = 100 kNm, V_Ed = 45 kN.

1. a − a_0 = 1100 ≤ b − b_0 = 1200, also a_0 = 400, b_0 = 300; a_1 = 600, b_1 = 500; k_c = √(300 000/120 000) = **1.581**; 26.1 N/mm². Mörtel **18.57** massgebend.
2. c = 30·√(235/(3·18.57·1.05)) = 60.1 mm (< 100 aussen).
3. z_c = 92.5, z_t = 150 mm. T = (100 000 − 400·92.5)/242.5 = **259.8 kN**; C = **659.8 kN**.
4. Druck: Streifen 15 + 2·60.1 = 135.3 mm × 300 mm; C_Rd = **753 kN** ≥ 660 ✓ (0.88).
   Zum Vergleich der Block ab dem Rand der wirksamen Fläche: x = 113.3 mm, C = 631, T = 231 kN.
5. Anker, je 129.9 kN: M24 5.6: 0.9·500·353/1.25 = 127.1 kN ✗ (1.02). M24 8.8: **203.3 kN** ✓ (0.64); mit der Abminderung für Zugstangen 152.5 kN ✓ (0.85).
6. Platte, Zugseite: Hebel 50 − 0.8·6·√2 = 43.2 mm; M = 11.2 kNm; plastisch 300·30²/4·235/1.05 = **15.1 kNm** ✓ (0.74); elastisch 10.1 kNm ✗.
7. Naht am Zugflansch, a = 6: Kraft M/(h − t_f) − N·A_f/A = 540.5 − 153.7 = 387 kN; Länge 200 + (200 − 9 − 36) = 355 mm; Schenkel **453 kN** ✓ (0.85), Wurzel 521 kN. a_min = 6 ✓.
8. Schub: Reibung mit N allein 0.2·400 = 80 kN ≥ 45 ✓ (mit C: 132 kN).
9. Verankerung mit geripptem Stab ⌀26, A = 531 mm²: c_d = min(0.5·174; 3.75·26) = 87 mm (Rand grösser); σ_sd = 244.7 N/mm²; l_bd = **401 mm**. Damit der Stahl zuerst fliesst (263, 6.8.2.1): σ_sd = 435, l_bd = **950 mm**, Stoss mit der Fundamentbewehrung l_sd = 1140 mm plus Achsabstand, wenn die Stäbe mehr als 50 mm auseinander liegen. Beides passt nicht in 0.60 m gerade: Haken (−15·⌀ = 390 mm, also 560 mm), dünnere und mehr Stäbe oder ein tieferes Fundament. **Das ist der typische Befund, den die App zeigen soll.**
10. Betonausbruch: nicht nachgewiesen (SN EN 1992-4).

#### Kurzprobe Betonierfuge (C2), je Meter

Wand 250 mm, C25/30, Fuge glatt, ⌀12 alle 150 mm beidseits (1508 mm²/m), N = 100 kN/m Druck, Stäbe ohne andere Kraft: σ_d = −(0.40 + 1508·0.8·435/250 000) = −(0.40 + 2.10) N/mm²; τ = 0.27·1.0 + 0.6·2.50 = **1.77** ≤ 0.30·0.5·16.5 = 2.48 N/mm²; V_Rd = **442 kN/m**.

---

### 10. Unsicher gelesen oder nicht geprüft

- 263, Tabelle 16 (S. 67) trägt am Rand ein Korrigenda-Zeichen «C». Die Korrigenda liegt nicht vor; ob die gelesenen Formeln schon berichtigt sind, ist offen.
- 262, 5.2.5.8 (S. 84) verweist für l_bd auf (107); gemeint ist wohl (108).
- SN EN 1993-1-8, SN EN 1992-4 und SIA 179 wurden nicht gelesen. Reibwert 0.20 und der Überstand c stehen so in einer Vorlesungsunterlage der TU Prag (Wald, «Column Bases», auf Basis des Entwurfs prEN 1993-1-8:2003). Eine Arbeit der OST (2018) beschreibt, dass die Empfehlung SIA 179 von 1998 in eine Norm überführt wird; die heute gültige Ausgabe habe ich nicht belegt gefunden.
- Übliche Masse in Kapitel 1 sind Fachwissen, nicht mit einer Schweizer Quelle belegt (Suche nach SZS- und Lignum-Unterlagen ohne Treffer).

---

## Aus dem Netz

Gelesen am 2026-12-25, nachdem der Benutzer die Suche online freigegeben hat. Alles in
eigenen Worten. Keine dieser Quellen ist die Norm selbst: Ziffern der SN EN stehen so,
wie die Quelle sie nennt. Im Code heisst es darum «nach …, aus zweiter Hand», und in
[[Annahmen]] steht es auch.

### Anker und Kopfbolzen im Beton (SN EN 1992-4)

Quelle A: IDEA StatiCa, «Normnachweis der Anker (EN)». Quelle B: Rybinski, Universität
Stuttgart 2014 (Mitteilung 2014-1), Kap. 2.3.4, nach dem Vorläufer CEN/TS 1992-4-2 und
der CEB-Methode. Beide stimmen überein, ausser beim Beiwert k₁: B rechnet mit der
Würfelfestigkeit, das gäbe umgerechnet 9.5 statt 8.9. Es gilt A, kleiner und neuer.

| Was | Formel und Zahlen | Ziffer laut A |
|---|---|---|
| Stahl auf Zug | N_Rk,s = A_s·f_uk; γ_Ms = 1.2·f_uk/f_yk, mindestens 1.4 | 7.2.1.3 |
| Betonausbruch | N_Rk,c = N⁰·(A_c,N/A⁰_c,N)·ψ_s·ψ_re·ψ_ec·ψ_M; N⁰ = k₁·√f_ck·h_ef^1.5 (N, mm); Kopfbolzen k₁ = 8.9 gerissen, 12.7 ungerissen | 7.2.1.4 |
| – Abstände | s_cr = 3·h_ef, c_cr = 1.5·h_ef, A⁰ = s_cr² | |
| – Rand | ψ_s = 0.7 + 0.3·c/c_cr ≤ 1; bei drei und mehr nahen Rändern ein kleineres h_ef | |
| – Schale | ψ_re = 0.5 + h_ef/200 ≤ 1 | |
| – ausmittig | ψ_ec = 1/(1 + 2·e_N/s_cr), je Richtung, multipliziert | |
| – Druck daneben | ψ_M = 2 − z/(1.5·h_ef) ≥ 1; 1, wo ein Rand nahe ist oder der Druck unter 80 % des Zugs bleibt | |
| Herausziehen | N_Rk,p = k₂·A_h·f_ck, k₂ = 7.5 gerissen, 10.5 ungerissen; A_h Fläche des Kopfs ohne Schaft | 7.2.1.5 |
| Seitlicher Ausbruch | nur wo c ≤ 0.5·h_ef: N⁰ = k₅·c₁·√A_h·√f_ck, k₅ = 8.7 / 12.2 | 7.2.1.8 |
| Stahl auf Schub | V_Rk,s = 0.6·A_s·f_uk (f_uk ≤ 500, sonst 0.5); γ_Ms = f_uk/f_yk, mindestens 1.25 | 7.2.2.3 |
| Rückwärtiger Ausbruch | V_Rk,cp = k₈·N_Rk,c; k₈ = 1 unter h_ef = 60 mm, sonst 2; mit Rückhängebewehrung 0.75-fach | 7.2.2.4 |
| Kantenbruch | V⁰ = k₉·d^α·l_f^β·√f_ck·c₁^1.5, k₉ = 1.7 / 2.4; α = 0.1·√(l_f/c₁), β = 0.1·(d/c₁)^0.2; l_f = min(h_ef; 12·d) bis d = 24; A⁰ = 4.5·c₁² | 7.2.2.5 |
| – Beiwerte | ψ_s = 0.7 + 0.3·c₂/(1.5·c₁) ≤ 1; ψ_h = √(1.5·c₁/h) ≥ 1; ψ_ec = 1/(1 + 2·e_V/(3·c₁)); ψ_α nach dem Winkel | |
| Zug und Schub | Stahl: Quadrate, Summe ≤ 1; Beton: Hochzahl 1.5; mit Bewehrung nur für eines von beiden: 2/3 | Gl. 7.54, 7.55 |
| Beton | γ_Mc = γ_c = 1.5 | Tab. 4.1 |

Reisst eine Kante, zählt nur die Reihe, die ihr am nächsten ist, und sie bekommt die
ganze Querkraft (nach einem Aufsatz von 2026, der 6.2.2.2 und 7.2.2.5 nennt).
Rückhängebewehrung zählt nur bis 0.75·h_ef neben dem Bolzen (Hilti, Webinar 2021; auch B).
Nicht gelesen: das Spalten.

### Biegesteife Stirnplatte (SN EN 1993-1-8, Ersatz-T-Stummel)

Quellen: Weynand, Oerder und Demonceau (Lüttich); Weynand und Jaspart, Eurocode-Kurs
Brüssel, Oktober 2014; Dlubal, Artikel 001497.

- **Drei Arten zu versagen**, mit M_pl = 0.25·l_eff·t_f²·f_y/γ_M0 und n = min(e; 1.25·m):
  die Platte fliesst, F₁ = 4·M_pl,1/m; Platte und Schrauben, F₂ = (2·M_pl,2 +
  n·ΣF_t)/(m + n); die Schrauben, F₃ = ΣF_t.
- **Wirksame Länge** der äusseren Reihe ohne Rippen, kreisförmig: das Kleinste aus 2π·m_x,
  π·m_x + w, π·m_x + 2e; sonst: 4·m_x + 1.25·e_x, e + 2·m_x + 0.625·e_x, 0.5·b_p,
  0.5·w + 2·m_x + 0.625·e_x. Stützenflansch ohne Rippen: 2π·m und 4·m + 1.25·e. Neben
  einer Rippe oder unter dem Zugflansch: α·m.
- **α** kommt aus einem Diagramm mit λ₁ = m/(m + e) und λ₂ = m₂/(m + e). Eine Formel dafür
  stand in keiner gelesenen Quelle; abgelesen: λ₁ = 0.53, λ₂ = 0.55 gibt 5.5; λ₁ = 0.45,
  λ₂ = 0.30 gibt 6.65.
- **Gegenprobe:** IPE 220 an HEB 140, S235, Platte 15 mm, 4 M16 8.8, w = 80, p = 60, u = 10:
  Stützenflansch 182.5 / 138.5 / 180.9 kN, Stirnplatte 291 / 162.1 kN, Stützensteg Schub
  159.7, Druck 189.1, Zug 178.7 kN, Trägerflansch 318.2 kN. Massgebend 138.5 kN mal
  z = 165.4 mm: M_Rd = 22.9 kNm.
- **Fehlt noch:** die α-Kurven, die Regel für mehrere Zugreihen und die Gruppen.

### Köcher

Quelle: FRILO, Handbuch FD+, S. 5 und 43–47, nach Leonhardt und Mönnig, Teil 3, 16.3.3.

- **Glatte Schalung**, Tiefe t: H_o = 1.5·M/t + 1.25·H, H_u = 1.5·M/t + 0.25·H, Hebelarm
  z = 2/3·t. Beide Kräfte brauchen waagrechte Bügel.
- **Raue Schalung:** H_o = 1.2·M/t + 1.2·H, H_u = 1.2·M/t + 0.2·H, z = 5/6·t. Nur oben
  braucht es Bügel.
- **Senkrechte Bügel:** Z_v = H_o·tan α mit tan α = z/(0.85·a₀ − d_w/2), a₀ die äussere
  Breite des Köchers, d_w seine Wand.
- **Tiefe** mindestens 1.5·h der Stütze bis M/(N·h) = 0.15, 2·h ab 2, dazwischen geradlinig;
  bei glatter Schalung 40 % mehr; mindestens 500 mm.
- **Durchstanzen:** bei glatter Schalung vom Fuss der Stütze aus, bei rauer vom Köcher.
- Die Wände biegen sich auch waagrecht (Dlubal, Artikel 001972, mit Zahlen für 300 × 400).

### Ausgeklinktes Auflager und Konsole

Quelle: FRILO, Handbuch TB-BAD, S. 2–4. Zwei Stabwerke, eines für V, eines für H, die
Stabkräfte zusammengezählt; senkrechte Aufhängebewehrung; Zugband F·a_v/z plus H. Unter
der Lagerplatte und am Knoten 0.75·(1.1 − f_ck/500)·f_cd. Das stützt den Ansatz mit den
Feldern der SIA 262; deren Beiwerte gelten.

### Links

- https://www.ideastatica.com/de/support-center/support-center-knowledge-base/check-of-anchors-according-to-eurocode
- https://www.preprints.org/manuscript/202609.2638
- https://elib.uni-stuttgart.de/server/api/core/bitstreams/1b493672-9f4c-4b03-aee3-c6194e3c1be3/content
- https://www.hilti.ch/content/dam/documents/pdf/e3/2021_05_18_Zusatzbewehrung%20für%20Zug_Interkation_DE_PDF.pdf
- https://orbi.uliege.be/bitstream/2268/126293/1/Paper_Weynand_et_al.pdf
- https://www.slideshare.net/YOGESHGOPAL7/07eurocodessteelworkshopweynandpdf
- https://www.dlubal.com/en/support-and-learning/support/knowledge-base/001497
- https://www.dlubal.com/de/support-und-schulungen/support/knowledge-base/001972
- https://www.frilo.eu/wp-content/uploads/DE/Manuals/fl_fd.pdf
- https://www.frilo.eu/wp-content/uploads/DE/Manuals/tb-bad.pdf
