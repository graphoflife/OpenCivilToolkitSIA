# Was noch offen ist

Reihenfolge ungefähr nach Dringlichkeit. Erledigtes wandert raus — was dabei
gelernt wurde, steht in [[Entwicklung]].

---

## Einzel- und Streifenfundamente – die Apps (Teil D des Plans vom 2026-12-18)

Gebaut am 2026-12-18, siehe [[Entwicklung]]: Einträge, gebundener
Grundbruch und gebundene Setzungen, Seite mit Schnitt und Grundriss,
Beispiele, Datenfassung 7.

Frage an den Benutzer:

- [x] **Welche Endausbildung gibt die App vor?** Bis 2026-12-19 gerade,
      wie der Kern. Damit erfüllt die Verankerung eines neuen Fundaments nie,
      0.00, mit Haken ebenso; aufgebogen gäbe 0.97 beim Einzelfundament
      und 1.25 beim Streifen. Gerade Stäbe genügen bei gedrungenen
      Fundamenten nach 5.5.3.7 nie (siehe unten, Rechenkern); drei der
      vier Beispiele nehmen aufgebogene Stäbe, das vierte, ein breiter,
      dünner Streifen, Haken. Empfehlung: aufgebogen – so umschliesst die
      Bewehrung den freien Rand, wie 5.5.3.5 es für freie Plattenränder
      vorsieht. Ein gespeichertes Fundament trägt seine Endausbildung;
      ändern würde sich nur, was neu angelegt wird. **Entschieden
      (Benutzer, 2026-12-19): aufgebogen**, im Eintrag und im Kern.
      **Abgelöst (Benutzer, 2026-12-21):** die Rechnung wählt die
      Stabenden selbst, so dass jeder Stab f_yd verankert; siehe
      [[Entwicklung]].
- [ ] **Was ein neues Fundament sonst rot zeigt:** der Streifen mit den
      Stäben des Kerns, quer ⌀12 @ 150 und längs ⌀10 @ 200 bei
      h = 0.5 m, verfehlt die Mindestbewehrung gegen Risse (4.4.2.3),
      quer 0.73, längs 0.38; ⌀14 @ 125 gäbe 1.18.
      Der gebundene Grundbruch: 0.81 beim Einzelfundament, 0.49 beim
      Streifen – mit dem Grundwasser am Terrain und dem Boden
      «Lockergestein» eines neuen Projekts, wie die Sandbox des
      Grundbruchs selbst (0.01). Vorläufig so gelassen.

Nach Vorgabe, nicht nachgeschlagen – je prüfen, abhaken oder korrigieren:

- [ ] **Vorsilben** «i» (Einzelfundament) und «l» (Streifenfundament):
      «e» und «s» waren vergeben.
- [ ] **Der Grundbruch** rechnet mit dem Boden der Schicht unter der
      Sohle, auch die seitliche Auflast, wo darüber ein anderer Boden
      liegt; seine Herleitung sagt es. T_Ed ist der Betrag aus V_x und V_y.
- [ ] **Die Setzung** rechnet mit der mittleren Pressung, die Ausmitte
      bleibt aussen vor (sie verkantet das Fundament). q_W reicht bis zur
      wirksamen Spannung vor dem Aushub, σ'_v mit dem Grundwasser am
      höchsten Spiegel t_1 – das gibt die grössere Setzung. Ist das
      Fundament nach K ≥ 0.1 nicht starr, rechnet sie schlaff, unter der
      Mitte.
- [ ] **Die Auflast h_A** liegt bei der Vertiefung nur ausserhalb der
      Aussenwand, auf der Seite ohne Platte, von der Wand bis zum Rand der
      Sohle (Benutzer, 2026-12-21); sonst über der ganzen Oberseite.
- [x] **Querbewehrung** ist seit 2026-12-21 auch im Fundament ein Hinweis
      (Benutzer).
- [ ] **Stababstand beim Anzug** mit h an der Stütze; anders wäre es nur
      bei h_R < 250 mm. Seit 2026-12-21 ein Hinweis, kein Nachweis.
- [ ] **Stabenden** (`fundament/ausbildung.py`): die Verankerung beginnt
      c/2 + 3·d_v von der Achse (5.5.3.7, beim Streifen sinngemäss),
      höchstens am Rand; l_bd nach (108) mit σ_sd = f_yd. Der Bogen am Rand
      zählt mit seiner ganzen Länge; der lotrechte Schenkel reicht bis
      unter die obere Überdeckung, ohne obere Bewehrung bis c_u unter die
      Oberseite.
- [ ] **Steifigkeit, Stababstand, Querbewehrung** als Hinweis statt
      Nachweis (Benutzer, 2026-12-21): die Grenzen K ≥ 0.1, s_max nach
      5.5.3.1 und 20 % nach 5.5.3.2 bleiben, nur ohne Urteil.
- [ ] **Bodenplatte** (Benutzer, 2026-12-21: «Pressung unter der
      Sohle»): durch den Schnitt der Platte geht, was die Pressung unter
      der Sohle ausserhalb von ihm trägt. Liegt er fast am Rand der Sohle,
      bleibt wenig: im Beispiel «Aussenwand» 1/195 des Widerstands.
- [ ] **Durchstanzen, e_u:** aus den Momenten am Fuss der Stütze, ohne
      V · h und ohne die Pressung innerhalb des Schnitts – an (57) und
      ihrer Erläuterung prüfen, ob die Gegenwirkung des Bodens die
      Ausmitte mindert.

Fürs Gegenlesen der Übersetzungen (en, fr, it):

- [ ] **Neuer Begriff [Expositionsklasse]:** en «exposure class», fr
      «classe d’exposition», it «classe di esposizione» – aus einer Suche
      im Netz, nicht an der Norm geprüft, im Lexikon darum unsicher.
- [ ] **Untergrund** (unter der Sohle: Magerbeton oder Boden): en
      «Subgrade», fr «Support», it «Sottofondo» – seit 2026-12-21 nur noch
      in der Hilfe der Überdeckung und im Satz des Übergangs zu
      Datenfassung 8.
- [ ] **Stabenden und Hilfe der Überdeckung** (2026-12-21): «aufgebogen»
      en bent up, fr relevé, it piegato verso l’alto; «oben weitergeführt»
      en continued along the top, fr prolongé en haut, it proseguito in
      alto; Sauberkeitsschicht en blinding layer, fr [Beton:un] de
      propreté, it magrone; it «Fondazione nel terreno sciolto» klingt
      schwer.
- [ ] **«Lehm, steif»:** en «Loam, stiff», fr «Limon argilo-sableux
      raide», it «Limo argilloso-sabbioso consistente».
- [ ] **it, der Boden einer Schicht:** «Il terreno sciolto dello strato»
      klingt schwer; fr nennt die Stäbe über [Stab] «barres»; die Knöpfe
      im Italienischen stehen im Infinitiv.

---

## Grundbruch und Setzung erweitert (Teil B des Plans vom 2026-12-18)

Gebaut am 2026-12-18, siehe [[Entwicklung]]: Streifen, Momente mit b' und
L', Kippen, örtliches Abscheren; Datenfassung 5.

Fragen an den Benutzer:

- [x] **Örtliches Abscheren am Winkel oder an seinem Tangens?** Im
      Auftrag stand tan φ* = ⅔·tan φ', im Plan «φ' und c' auf ⅔». Gebaut
      ist φ* = ⅔·φ'_k, wie der Fuss des Pfahls. Am Text geprüft
      (2026-12-18): das Buch, Kap. 9.2.7, S. 147, nennt Terzaghis
      Vorschlag, c und φ selbst auf zwei Drittel zu setzen, und rechnet
      im Beispiel 17.14 so (36° → 24°); mit dem Tangens gäbe es 25.9°.
      So bleibt es.
- [ ] **«Kippen – kein Nachweis» bei jedem Grundbruch ohne Moment:** in
      alten Dateien und im Beispiel steht je Kombination eine Zeile mehr in
      der Zusammenfassung, wie bei jedem Nachweis ohne Einwirkung. Oder
      das Kippen ganz weglassen, solange keine Kombination ein Moment hat?
- [ ] **Eine Kombination für Grundbruch, Gleiten und Kippen:** das Kippen
      gehört nach Typ 1 gebildet (SIA 260:2013, Tabelle 1), Grundbruch und
      Gleiten nach Typ 2; das Werkzeug nimmt dieselbe Kombination und sagt
      es als Annahme. Je Kombination wählen, wofür sie gilt?
- [x] **b'_c, b'_q, b'_γ in der Tabelle der Zusammenfassung:** so hiessen
      dort die Sohlneigungsfaktoren, wie in der Tabelle des Benutzers –
      jetzt heisst auch die wirksame Breite b'. **Umbenannt (Benutzer,
      2026-12-19)** in b_c, b_q, b_γ, wie schon in der Herleitung.

Nach Vorgabe, nicht nachgeschlagen – je prüfen, abhaken oder korrigieren:

- [ ] **Örtlich am charakteristischen Wert:** 2/3 von φ'_k und c'_k, dann
      γ_φ und γ_c. Das Buch rechnet ohne Partialfaktoren.
- [ ] **Das Gleiten rechnet auch örtlich mit φ'_k;** die Sohle gleitet,
      der Boden bricht dort nicht.
- [ ] **Den Gleitkörper misst der ganze Winkel** (φ_Gl), auch örtlich: er
      ist grösser, das Grundwasser zählt eher.
- [ ] **Im Tiefenfaktor und für den Gleitkörper das ganze b,** auch
      ausmittig (der Plan nannte den Tiefenfaktor; der Gleitkörper kam
      dazu, aus demselben Grund).
- [ ] **Formfaktoren aus b'/L':** Kap. 9.2.11 rechnet mit der reduzierten
      Fläche, sagt aber nicht ausdrücklich, dass auch die Formfaktoren aus
      ihr kommen. Ist L' kürzer als b', tauschen beide.
- [ ] **Liegt die Resultierende ausserhalb der Sohle,** ist der Grundbruch
      rot mit dem Grad 0, undrainiert auch das Gleiten.
- [ ] **Das Vorzeichen der Momente zählt nicht,** nur ihr Betrag; im Bild
      liegt eine positive Ausmitte auf der Seite, zu der T zeigt.
- [ ] **Undrainiert, T_Ed > s_u · b' · L':** «nicht führbar», grau, wie
      vorher mit b · L.

Zum Gegenlesen der Übersetzungen (Teil B):

- [ ] «Streifen» als Form: en “Strip”, fr «Semelle filante», it
      «Fondazione nastriforme» – am Streifen der Setzung ebenso.
- [ ] «Abscheren» über [Schub]: “general/local shear”, «cisaillement
      généralisé/local», «taglio generale/locale», wie beim Pfahl.
- [ ] «Kippen» des Fundaments ohne Lexikon: “overturning”, «basculement»,
      «ribaltamento» – [Kippen] ist dort das Biegedrillknicken.
- [ ] «Ausmittig» an einer Kombination: fr «excentrée», it «eccentrica»
      (die Kombination ist weiblich); an der Last fr «excentrée», it
      «eccentrico».

---

## Fundamente aus Stahlbeton – Rechenkern (2026-12-18)

Der Kern der Apps «Einzelfundamente» und «Streifenfundamente» steht,
`opencivil/fundament/`; siehe [[Entwicklung]], 2026-12-18.

- [x] **Anbindung:** Projekteintrag, Aufbau, Seite, Datenfassung,
      Beispiele – gebaut am 2026-12-18 (Teil D), siehe oben. Grundbruch,
      Gleiten und Setzung lesen die Kräfte an der Sohle aus
      `Fundamentbefund.sohlkraefte`.

Nach Vorgabe, nicht nachgeschlagen – je prüfen, abhaken oder korrigieren:

- [x] **Kippen mit γ_G,inf = 0.90** nach SIA 260, Tabelle 1, Typ 1 –
      geklärt am Seitenbild (2026-12-18): SIA 267:2013, 8.5.3.6 (S. 56)
      nennt das Kippen einen Grenzzustand Typ 1; die 1.0 aus 8.5.2.4, (35),
      gelten nur für Typ 2, Gleiten und Grundbruch. Die Lasten der Stütze
      nimmt der Nachweis, wie die Kombination sie gibt; dass sie fürs
      Kippen nach Typ 1 gehören, sagt seine Herleitung als Annahme.
- [ ] **Steifigkeit beim Anzug:** als Dicke gilt das Volumen durch die
      Fläche der Sohle.
- [ ] **Die Bewehrung wirkt über die ganze Breite,** im Biegewiderstand
      und in der Querkraft; die Druckzone hat die Form des Schnitts.
- [ ] **Durchstanzen:** nur der geschlossene Schnitt um die Stütze, keine
      Schnitte bis zum Rand (Figur 22d). In (60) Näherungsstufe 1 mit
      r_s = B/2 je Richtung und m_sd/m_Rd = 1; e_u = |M|/N aus den
      Momenten der Stütze (57). Beim Anzug ψ mit d an der Stütze, die
      Schnitte weiter aussen mit der kleinsten Höhe auf dem Schnitt. Die
      Hinweise zu ψ ≤ 0.020 (4.3.6.1.2) und zur Sicherung gegen
      Totaleinsturz (4.3.6.1.3) bleiben: 4.3.6.1.1 (S. 60) nennt
      Fundamente ausdrücklich (geklärt am Seitenbild, 2026-12-18).
- [ ] **Bodenplatte bei der Vertiefung:** der Schnitt 0.5·d_v vor der
      einspringenden Ecke (Figur 24c), mit der Begrenzung der Ecken nach
      4.3.6.2.3 wie um eine grosse Stütze; r_s = B/2 je Richtung wie innen
      (seit 2026-12-21; vorher 0.22·√A_E) und m_sd/m_Rd = 1; k_e aus den
      Momenten der Stütze; ε_v in (38) nach Stufe 1. Die ganze Last kommt
      auf die Sohle der Vertiefung; durch den Schnitt geht die Pressung
      unter der Sohle ausserhalb von ihm.
- [ ] **Obere Bewehrung:** das Gewicht gleichmässig über den abgehobenen
      Teil, mal γ_G,sup = 1.35; beide Richtungen gleich, d bis zur Mitte
      der beiden oberen Lagen. Zieht die Stütze (N < 0), rechnet der Kern
      das Abheben nicht; liegt die Resultierende der Stützenlasten allein
      ausserhalb der Sohle, sagt der Nachweis, dass er nicht führbar ist.
- [x] **Verankerung** – seit 2026-12-21 kein Nachweis mehr: die Rechnung
      wählt die Stabenden (siehe oben, Apps). Was hier stand: die Lesart
      ist geklärt am Seitenbild (2026-12-18):
      nach 5.5.3.7 (S. 90) ist die Verankerung 2.5·d_v ausserhalb des
      Durchstanzschnitts vollständig, spätestens ab dem Nullpunkt des
      Moments, beim Fundament dem Rand; dazu 5.5.3.5 (Figur 42): freie
      Plattenränder mit aufgebogener Längsbewehrung oder Bügeln
      umschliessen. Gerade Stäbe genügen so bei gedrungenen Fundamenten
      nie; der Nachweis bleibt so. Nach Vorgabe: Querdruck nicht
      angerechnet; beim Streifen 4.3.2.2 sinngemäss (die Ziffer steht nur
      im Kommentar, nicht in `referenz=` – nachschlagen). Die App gibt
      vorläufig gerade vor; die Frage steht oben bei den Apps.
- [ ] **Örtliche Pressung** (32) ohne die Momente der Stütze; die runde
      Stütze mit dem Kreis.
- [x] **Überdeckung:** seit 2026-12-21 eine Eingabe mit Hilfe am Feld
      (5.2.2.1, 5.2.2.2, 5.2.2.5, Tabelle 18 und Tabelle 1, am Seitenbild
      geprüft), kein Nachweis mehr.
- [ ] **Querkraft beim Anzug:** d_v über die Breite gemittelt, weil die
      Oberseite auch quer zum Schnitt fällt.
- [ ] **Lagen beim Streifen:** die Stäbe quer zur Wand liegen zuunterst,
      die Längsstäbe darüber; der Hinweis nach 5.5.3.2 vergleicht die längs
      mit denen quer.
- [ ] **Steifigkeit, Stabenden:** K mit E_cm des Betons; beim Streifen nur
      quer, längs ist er endlos.

Fürs Gegenlesen der Übersetzungen (en, fr, it):

- [x] **Kern der Sohle:** ein eigener Begriff [Querschnittskern] statt
      [Kern], das den Kern eines Gebäudes meint – en «kern», fr «noyau
      central», it «nocciolo centrale d’inerzia». Nicht nachgeschlagen,
      im Lexikon darum unsicher.
- [ ] **Wörter der Formen:** Quader en Block, Trog en Flared, Anzug en
      Sloped top, Vertiefung en Thickening of the base slab (fr
      Surépaisseur du radier, it Ispessimento della platea); Sohle über
      [Fundamentsohle]; Anschnitt en face, fr nu, it filo.
- [x] **Gesehen, nicht Teil der Fundamente:** in
      `en/saetze/durchstanzen.py` gaben sechs Sätze mit «Wirksame
      statische Höhe» aufgelöst «Effective effective depth»; jetzt
      «Shear-resisting effective depth», wie der fib Model Code 2010 d_v
      nennt (nicht nachgeschlagen). fr und it hatten die Doppelung nicht.

---

## Boden als Material (Teil A des Plans vom 2026-12-18)

Gebaut am 2026-12-18, siehe [[Entwicklung]]. Offen:

- [ ] **Die Moduln des Lockergesteins** – nach Vorgabe, nicht
      nachgeschlagen: weder das Buch noch SIA 267 nennen eine Tabelle.
      M_E = 30 MN/m² vorsichtig zu φ'_k = 30° (das Beispiel des Buches
      nimmt für Sand 50, S. 290), M'_E = 3 · M_E wie die Vorgabe der
      Setzung bis 2026-12-18 (das Buch: grob das 8- bis 10-Fache,
      Kap. 5.3), E_s,k = 30 MN/m² wie die des Pfahls. Auch γ = 20 und
      γ_g = 21 kN/m³ sind keine Tabelle, sondern die Vorgabe der Böschung.
- [ ] **Undrainiert unter dem Grundwasser:** der Grundbruch rechnet
      undrainiert mit totalen Spannungen und dort mit γ über die ganze
      Tiefe, wie vor dem 2026-12-18. Unter dem Spiegel wäre γ_g die
      totale Raumlast. Fragen, ob es so bleiben soll.
- [ ] **Der Hang einer gezeichneten Böschung** bekommt im Übergang einen
      Boden wie jede Schicht, obwohl er dort nicht rechnet – er rechnete
      erst mit «unendlich lang», und seine Zahlen sollen dann bleiben.
      Darum nennt der Satz beim Öffnen auch ihn («die Schichten S1, S2 und
      der Hang wählen jetzt …»).
- [ ] **Gegenlesen, Übersetzungen:** «Steifemodul» heisst “stiffness
      modulus”, «module de rigidité», «modulo di rigidezza», der
      Zusammendrückungsmodul “modulus of compressibility”, «module de
      compressibilité», «modulo di compressibilità» – die französische
      und italienische SIA 267 nachsehen. Das Erdbeben nennt den Baugrund
      «sol meuble», das Lexikon das Lockergestein «roche meuble»; einer
      ist anzugleichen. «ne correspond à aucun sol» für «ist kein Boden».
- [x] **«Verformungsmodul» in der Steifigkeit des Pfahls** (2026-12-18):
      am Seitenbild geklärt, SIA 267:2013, 1.2.1, S. 17: E_s ist der
      Steifemodul (meist aus dem Oedometer), E_V der Verformungsmodul
      (Plattendruckversuch, 1.1, S. 15), M_E der Zusammendrückungsmodul.
      Die Sätze in `pfahl/steifigkeit.py` sagen jetzt Steifemodul, in
      allen vier Sprachen. γ_E nach 5.3.2.5 (S. 36) nennt die Norm für
      M_E und E_V; für E_s gilt er sinngemäss – so steht es im Code.
- [ ] **Namen ohne Anführung:** eine Schicht ohne Namen heisst im Satz
      beim Öffnen «Schicht 2», neben benannten in «…»: «die Schichten
      «Kies» und Schicht 2». Ob das genügt.

---

## Erddruck – Rechenkern und App (2026-12-18)

Der Kern steht, siehe [[Entwicklung]], 2026-12-18: `opencivil/geotechnik/erddruck.py`
für die Regeln, `opencivil/erddruck/` für die Wand und ihre Herleitung.

- [x] **Phase 2 – die App:** Eintrag im Projekt, Aufbau mit dem Material
      «Boden» (je Schicht γ, γ_g, Verhalten, φ'_k, c'_k, s_u,k), γ_w aus
      dem Material «Wasser», Seite mit Zeichnung (Verlauf je Strecke, der
      Gleitkeil aus seinen Ecken), Datenfassung, Beispiele. `spannungen`
      in `erddruck/wand.py` durch das gemeinsame Profil des Bodens
      ersetzen, sobald es steht. Erledigt am 2026-12-18, siehe
      [[Entwicklung]], «Erddruck: die App».
- Die App – vorläufig entschieden, den Benutzer fragen:
  - [ ] **Kein Nachweis:** unter der Wand stehen nur ihre Bemessungswerte
        je Meter als Kennzahlen (E_h,d, E_v,d; beim Erdwiderstand R_h,d,
        R_v,d; mit Wasser W_h,d). Ein Nachweis gehört zum Bauteil, auf das
        der Erddruck wirkt. Soll die Wand selbst etwas nachweisen?
  - [ ] **Fehlt dem Boden die Festigkeit,** die sein Verhalten braucht
        (φ'_k drainiert, s_u,k undrainiert), ist das rot, nicht grau: der
        Boden ist gewählt, passt aber nicht.
  - [ ] **Was eine neue Wand mitbringt,** aus keiner Quelle: 3 m hoch,
        lotrecht, waagrechtes Gelände ohne Auflast, eine Schicht von 3 m
        im ersten Boden, aktiver Erddruck an einer rauen Wand; der Spiegel
        liegt zuerst 1.5 m tief.
  - [ ] **Die Zugzone als Schalter** nur beim aktiven und beim erhöhten
        aktiven Erddruck; beim Ruhedruck und beim Erdwiderstand rechnet
        der Kern ohne sie, und die Seite zeigt sie nicht.
  - [ ] **Die Zeichnung** zeigt die Druckfigur waagrecht und die
        Resultierenden charakteristisch; die Bemessungswerte stehen rechts.
- Nach Vorgabe, nicht nachgeschlagen – je prüfen:
  - [ ] μ = 0.5 für den erhöhten aktiven Erddruck, e = e_a + μ·(e_0 − e_a)
        je Komponente; der Keil nur gestrichelt.
  - [ ] Waagrechte Schichtgrenzen auch unter geneigtem Gelände, jede
        Schicht mit ihrem Coulomb und der Last darüber.
  - [x] K_0 nach SIA 261:2020, Gl. (5), als Beiwert der Resultierenden
        parallel zum Gelände gelesen: waagrecht K_0·cos β = (1 − sin φ')·
        (1 + sin β). Wer Gl. (5) als waagrechten Anteil liest, bekommt
        e_0h um 1/cos β grösser. Geprüft am 2026-12-18: bei β = φ' gibt
        Gl. (5) K_0 = cos φ', genau den einzigen Zustand, den ein Hang mit
        β = φ' haben kann (Rankine, unendliche Böschung: aktiv und passiv
        fallen dort zusammen, γ·z·cos β parallel zum Gelände). Als
        waagrechter Anteil gelesen, läge die Resultierende darüber. So
        bleibt es.
  - [ ] Der Ruhedruck an einer geneigten Wand wie an der lotrechten, unter
        δ zur Normalen der Wand; glatt δ = 0 mit demselben K_0.
  - [ ] Die 5 kN/m² der Zugzone (SIA 261:2020, 4.3.2.2) als
        max(Rechenwert; 5), nur in Schichten mit Kohäsion – bis der
        Rechenwert 5 kN/m² erreicht, ohne Sprung. Undrainiert gilt die
        Zugzone gleich, mit s_u,k.
  - [ ] Die Auflast am Keil mit f_q = 1/(1 − tan α · tan β), aus dem
        Gleichgewicht des Keils; für α = 0 oder β = 0 ist f_q = 1.
  - [ ] Undrainiert nur unter waagrechtem Gelände, sonst rot.
  - [ ] Die veränderliche Auflast zählt im Erdwiderstand nicht.
  - [x] Der Wasserdruck immer mit γ_W = 1.20, auch vor dem Erdwiderstand
        (die Herleitung nennt SIA 267:2013, Gl. (80), (81)). Am Seitenbild
        geprüft (SIA 267:2013, S. 93, 12.5.2.1): für eingebundene
        Stützwände dürfen die Wasserdrücke beidseits denselben Lastbeiwert
        tragen.
  - [ ] ϑ je Schicht aus dem Keil ohne Kohäsion, undrainiert aus der
        Kohäsion allein (45° − α/2).
- [ ] **Druckfehler im Buch, Kap. 14.5 (S. 250):** im Nenner von l steht
      cos α, richtig wäre cos ϑ – für α = β = 0 gäbe cos α die Breite des
      Keils statt der Länge der Gleitfläche. Gerechnet ist mit cos ϑ.
- [x] **Tabelle 10.6 an zwei Stellen gut 1 % unter Coulomb:** φ' = 17.5°,
      δ = −φ'/3: 2.10 statt 2.127; φ' = 22.5°, δ = −φ'/2: 2.95 statt
      2.989. Die Nachbarn passen auf ±0.01; der Test lässt dort ±0.04 zu.
      Am Seitenbild gegengelesen (2026-12-18): das Buch druckt 2.10 und
      2.95, und die Spalten nach Caquot-Kérisel im Code stimmen in allen
      zwölf Zeilen. So lassen.
- [ ] **Nur als Hinweis, nicht gerechnet:** Verdichtungsdruck, Umlagerung
      nach SIA 261:2020, Tabelle 2, die Verschiebung, die der
      Erdwiderstand braucht, die lotrechten Kräfte bei δ < 0, die tiefere
      Sohle Δa (SIA 267:2013, 12.4.2.1) und der Erddruck unter der
      Aushubkote ohne Lastbeiwert (SIA 267:2013, Gl. (78)).
- [ ] **Übersetzungen gegenlesen:** fr «pression des terres active» statt
      «poussée active» (im Lexikon ist Erddruck der Oberbegriff); «angle»
      gehört in fr der Ecke, darum «frottement de paroi δ» statt «angle de
      frottement de paroi»; it «Angoli del cuneo» für die Ecken des Keils
      («vertici»?); en «The share μ is by default, not looked up» holpert.
      Im Italienischen stand «terreno» für den Boden und für das Gelände;
      die Erddrucksätze nennen den Boden jetzt über das Lexikon,
      [Boden:…], «terreno sciolto» (2026-12-18). In Pfahl, Grundbruch,
      Setzung und Böschung steht noch «terreno» für den Boden, etwa
      «Reazione del terreno», «il terreno cede» – dort ebenso umstellen.
- [ ] **Übersetzungen der App gegenlesen** (2026-12-18): en «The
      surcharge lies unlimited and uniform on the terrain surface» holpert;
      «rechnet nicht» heisst wie anderswo «does not compute», «ne se
      calcule pas». Der Lastbeiwert heisst wie in Böschung und Fundament
      «Coefficient de [Last]», «Coefficiente di [Last]», en «[Last] factor».
      Mit Wasser heisst «present», «présente», «presente», neben «none»,
      «aucune», «nessuna» ohne. Die Stützmauer heisst fr «mur de
      soutènement», it «muro di sostegno», nicht [Wand] – im Lexikon gibt
      es keine Mauer.

---

## Balkensystem analytisch (Plan vom 2026-12-17)

Vom Benutzer am 2026-12-17 gewünscht und als Plan freigegeben: das
2D-Balkensystem ohne Zahlen. Knoten auf Vielfachen von L, je Stab ein
Vielfaches von EI und EA oder ∞, Lasten als Vielfache von q (auch Trapez
und Dreieck), F und M, Federn k und k_φ. Die Ergebnisse sind Formeln – N,
V, M, u_x, u_z, φ –, beim einfachen Balken in der Mitte qL²/8; die Stelle
eines Extremwerts nur, wo sie nicht vom Verhältnis zweier Zeichen abhängt.
«Vereinfachen» drückt alles in EI oder EA aus (EA = a·EI/L²) und alle
Lasten in q, F oder M (F = b·qL), oder lässt es allgemein. Freigegeben wird
erst auf sein Wort, als Fassung 1.3.

Entschieden (Benutzer, 2026-12-17): Dateien ohne Datenfassung gehen nicht
mehr auf, mit klarer Meldung; ein neuer Stab hat 1·EI und 1·EA, ∞ ist
starr; die aufgezwungene Verschiebung ist eine Last in einem Lastfall –
mit Zahlen in mm und rad (Vorgabe 1 und 1), analytisch als Faktor·L und in
rad (Vorgabe 0.001), ohne eigene Zeichen; der Name «Balkensystem
analytisch» (en «Analytical beam system», fr «Système de poutres
analytique», it «Sistema di travi analitico»). Festgelegt im Plan: Achsen
wie im Balkensystem (x rechts, z oben); Lastfälle und Kombinationen wie
dort; Eingaben als Brüche («1/3», «0.25», «1/3 + 1/4»), gespeichert als
Text; ohne Bettung, Linienlager, Eigengewicht und Linienmomente – ihre
Lösung ist kein Polynom, oder es fehlt das Material.

- [x] **Teil A – Lager, die sich verschieben oder drehen; Datenfassung 2.**
      Siehe [[Entwicklung]], 2026-12-17.
- [x] **Teil B – exakte Algebra**, `opencivil/algebra/`. Siehe
      [[Entwicklung]], 2026-12-17.
- [x] **Teil C – die Rechnung**, `opencivil/analytisch/`. Siehe
      [[Entwicklung]], 2026-12-17.
- [x] **Teil D – Formeln, Extremstellen, Herleitung**. Siehe
      [[Entwicklung]], 2026-12-17.
- [ ] **Ein Ω für alle starren Stäbe** – nach Vorgabe, nicht
      nachgeschlagen; die Herleitung nennt es als Annahme. Ist ein starrer
      Teil in sich statisch unbestimmt – zwei starre Stäbe nebeneinander –,
      teilen sie die Kraft, als wären sie gleich steif; bestimmt ist sie
      nicht. Ob man es erkennen und melden kann (mit je einem eigenen Ω
      gerechnet hängt das Ergebnis vom Verhältnis ab), ist offen.
- [x] **Teil E, F – Projekt, Anbindung, Seite, Datenfassung 3.** Siehe
      [[Entwicklung]], 2026-12-17.
- [x] **Teil G – Sprachen, Beispiele, Notizen.** Siehe [[Entwicklung]],
      2026-12-17. Das Lexikon brauchte keine neuen Begriffe: Wegfeder und
      Drehfeder stehen als Feder gegen Verschiebung und gegen Verdrehung,
      dehnstarr und biegestarr als Satz («der Stab dehnt sich nicht»).
- [ ] **Zum Gegenlesen der Übersetzungen (Balkensystem analytisch).**
      «Stelle offen» heisst “Position open”, « Position ouverte »,
      «Posizione aperta» – vielleicht besser «unbestimmt». «Verhältnis» ist
      im Französischen «quotient», weil das Lexikon «rapport» für den
      Bericht braucht. Der Riegel heisst englisch “beam”, wie im Beispiel
      des Rahmens mit Zahlen; «Einfacher Balken» “Simply supported beam”,
      « Poutre simple », «Trave semplice».
- [ ] **Lagerverschiebung im 3D-Balkensystem eingeben.** Gerechnet wird sie
      dort schon (`stabwerk`, Teil A); der Schalter der Knotenlast im 3D hat
      die Stellungen Verschiebung und Verdrehung noch nicht.
- [ ] **Extremwerte über das ganze System.** Heute stehen sie je Stab. Der
      Plan sah den grössten Wert aller Stäbe vor, wo alles in einem Zeichen
      steht und keine Veränderliche bleibt; gebaut ist er nicht.
- [ ] **Fang im Zeichenfenster des Systems analytisch.** Ein Punkt aus
      Mitte, Schnitt oder Lot wird der einfachste Bruch, der höchstens
      5·10⁻⁷ L daneben liegt (`bs_zahlen.js`). Hat der genaue Bruch einen
      grossen Nenner (über etwa 1400), steht still eine Näherung da. Der
      Plan wollte nur an Raster und Knoten fangen; ob man es so einschränkt
      oder sagt, dass es genähert ist, ist offen.
- [ ] **App «Python»:** ein Beispielskript, das ein System in Zeichen
      rechnet (`opencivil.analytisch`), gibt es noch nicht.
- [ ] **Gesehen bei Teil A, nicht Teil des Plans: die Kopfzeile zählt die
      Meldungen eines Balkensystems nicht.** Hält bei einer Lagerverdrehung
      kein Lager die Drehung oder ist ein System beweglich, meldet das
      System es rot; oben steht trotzdem «alle Nachweise erfüllt». Die
      Kopfzeile zählt Nachweise, fehlende Eingaben und falsche Einträge,
      nicht die Meldungen der Rechnung (`app.js`, Zustand oben). Vorschlag:
      eine rote Meldung der Rechnung zählt wie ein falscher Eintrag.

---

## Schritt 8 – Herleitung und Bericht in vier Sprachen (Plan vom 2026-12-17)

Vom Benutzer am 2026-12-17 freigegeben, mit den Empfehlungen. Übersetzt
wird, was jede Rechnung über sich schreibt, und der Bericht (Markdown,
LaTeX, PDF). Rund 2 300 verschiedene Texte, etwa 2 000 Vorlagen, drei
Sitzungen. Deutsch bleibt Zeichen für Zeichen, die Datenfassung bleibt 1.

Entschieden (Benutzer, 2026-12-17):

- Ein Wort im Index eines Formelzeichens (`M_{Riss}`, `N_{Ed,häufig}`,
  `\mathrm{Litze}`) bleibt in jeder Sprache; die Sprachprobe zählt es
  nicht. Fürs Gegenlesen kommt eine Liste der Indizes hierher; stört eines,
  wird es in allen Sprachen umbenannt, auch im Deutschen.
- Normstellen: nur die Wörter werden übersetzt (Tabelle, Figur, Gl., Kap.,
  Anhang, «nach Vorgabe, nicht nachgeschlagen»), aus einem festen
  Wortschatz; Nummern, Titel und Namen bleiben.
- Der Bericht des Startbeispiels kommt in jeder Sprache in den
  Schnappschuss – auch als Vorlage fürs Gegenlesen.
- ~~`FERTIG` wird erst nach dem Gegenlesen umgestellt, mit Fassung 1.2.~~
  Ersetzt am 2026-12-17: der Benutzer wollte die Sprachen gleich
  veröffentlichen; `FERTIG` sind alle vier, das Gegenlesen folgt. «Was ist
  neu» von 1.2 sagt, dass die deutsche Fassung massgebend ist.
- Aufräumen: die Normstellen nur angleichen, wo der Wortschatz ein Wort
  nicht kennt; die sechs Meldungen der Bauweise des PDF mit 8.6 übersetzen.

- [x] 8.1 Messen (2026-12-17): die Probe zeigt die Herleitung ohne Wiederholungen
      (`--zeigen herleitung`, `--nur`); `titel=` in f-Strings zählte die
      Sperrklinke schon
- [x] 8.2 Wörter in Formeln (2026-12-17): `als_text` gibt einen Satz
      (`TextInFormel`), `formeltext` verbindet LaTeX-Stücke, ohne ihn zu
      verlieren; das Urteil, «in» der Einheiten, die Fälle der
      Werkstoffgesetze, `Mathe` mit Satz, das Einsetzen der Symbole. Die
      Probe nimmt den Index eines Zeichens aus. 27 472 → 24 417 Zeilen
      - [ ] Fürs Gegenlesen: «wo sie V mitträgt» ist «where it carries part
            of V too», «là où il porte une part de V lui aussi», «dove porta
            una parte di V anch’esso»; «x-Vereinfachung» «x-simplification»
- [x] 8.3 Normstellen (2026-12-17): `Normstelle`, ein Satz, dessen Wörter
      aus dem Wortschatz `NORMSTELLE` in `<sprache>/woerter.py` kommen; an
      Formeln, Werten, Kurven, Katalog und Vorgaben. «Tabelle 8» wird
      «tableau 8». `TestNormstellen` liest jede Normstelle im Code. Kein
      Angleichen nötig: die Wendungen («als Grenzdehnung nach Vorgabe»)
      stehen ganz im Wortschatz. Der Katalog ist ganz übersetzt
      - [ ] Fürs Gegenlesen: «nach Vorgabe» ist «by default», «par défaut»,
            «per impostazione»; «Bild» (Buch) wie «Figur»; «Buch» «Book»,
            «Livre», «Libro»
      - [ ] Eine Normstelle als Wert in einem Satz (`{referenz}`) braucht
            `normstelle(…)`; die Probe findet sie in 8.5
      - [ ] Der Werteabdruck weicht schon vor Schritt 8 in den Legenden
            der Zeichnungen ab (Pfahl, Geschosse; `voll.json` 33 Stellen),
            nicht in Zahlen: nachsehen, ob ein Übergang oder ein neuer
            Abdruck fehlt
- [x] 8.4 Das Gemeinsame (2026-12-17): die Abschnitte des Berichts und
      der Kopf der Wertetabelle, die Herkunft eines Werts, die Titel unter
      «Verwendete Formeln» (`OhneZahlenangabe`), «Hinweise:» der Konsole,
      die Abschnitte je Bauteil («Pfahl: {name}»), die Angaben der Platte.
      Herleitung 24 262 → 23 717 Zeilen
      - [ ] Fürs Gegenlesen: «Herkunft» ist «Origin», «Origine»;
            «vom Benutzer überschrieben» «overridden by the user»
- [x] 8.5 Titel und Texte der Herleitung, je App – Herleitung in der Sprachprobe
      27 472 → 0 Zeilen (2026-12-17); offen nur, was unten fürs Gegenlesen steht
  - [x] nachweis: 762 Vorlagen, von vier Helfern übersetzt, je Stapel eine
        Stichprobe aufgelöst gelesen
      - [ ] Fürs Gegenlesen, von den Helfern gemeldet:
        - «Mitwirkende Breite» (Stahl, Klasse 4): largeur efficace oder
          «largeur participante»? larghezza efficace
        - «Rissaktive Dicke»: épaisseur active pour la fissuration /
          spessore attivo per la fessurazione – in zwei Fassungen, angleichen
        - «Schlupf» (Verbund): einmal glissement relatif / scorrimento
          relativo, einmal mouvement relatif / movimento relativo –
          angleichen; das Lexikon meint mit «Gleiten» das Fundament
        - «Ungewollte Ausmitte»: excentricité non intentionnelle /
          eccentricità non intenzionale – sagt die SIA «involontaire»?
        - «Wertigkeit» n: modular ratio / coefficient d’équivalence /
          coefficiente di omogeneizzazione
        - «Kammerbeton» umschrieben: béton entre les ailes / calcestruzzo
          tra le ali; «Kopfbolzendübel»: connecteur goujon à tête /
          connettore a piolo con testa
        - «ideelle Kippspannung», «ideale Knicklast»: fr/it «critique /
          critico», en «ideal»
        - «Schublänge»: luce di taglio (it unüblich); «Sicken»: raidisseurs
          emboutis / irrigidimenti stampati; «hinterschnitten»: en queue
          d’aronde / a coda di rondine
        - «Spalte EE» (SIA 263, Fig. 3): en «case EE», fr «cas EE», weil
          column/colonne im Lexikon die Stütze sind
        - «Stab» der Bewehrung: en «bar», it «barra» als Wort; das Lexikon
          meint mit «Stab» member/asta
        - it «Knicken aus der Ebene»: «instabilità flessionale laterale» nur
          angenähert; «Tabelle 17, Fussnote 1»: «annotazione 1»
        - fr «Résistance à la flexion plastique» holprig; besser
          «résistance plastique à …», braucht eigene Lexikonformen
  - [x] Mauerwerk (222 Vorlagen) und Durchstanzen (196), von einem Helfer
      - [ ] Fürs Gegenlesen, vom Helfer gemeldet:
        - fr: die Sätze mit `{system.ELEMENT}` stimmen männlich ab
          («goujons … ancrés»); bei Bügeln, «branches d’étriers», weiblich,
          lesen sie sich falsch – je System ganze Sätze oder ein Geschlecht
          im Lexikon
        - «Gutachten» des Herstellers: expert opinion / expertise / perizia
        - Stufe eines Plattenbereichs: fr «ressaut», teils schon «palier» –
          angleichen; it «gradino»
        - Einspringende Wandecke nur «angle de paroi» / «angolo di parete»
        - Mauerwerk: Brandschutz «tragend, raumabschliessend»
          loadbearing/separating, porteur/séparant, portante/separante;
          die Klasse fr «durée», it «durata»
      - Bewusst deutsch: Quellen der Hersteller (`mauerwerk/produkte.py`,
        `durchstanzen/produkte.py`, QUELLE_*), wie in Schritt 7
  - [x] Pfahl (157 Vorlagen), Böschung (157), Grundbruch und Setzung (80),
        von einem Helfer. Die Kapitel des Buchs (`pfahl/buch.py`) und zwei
        Normstellen der Verbundstütze sind jetzt Normstellen: auch als Wert
        in einem Satz kommt «Kap.» als «chap.»
      - [ ] Fürs Gegenlesen, vom Helfer gemeldet:
        - fr «angle», it «angolo» meint im Lexikon die Ecke: darum
          «Sohlreibungswinkel» → «Frottement à la base» / «Attrito alla
          base», «Winkel der Einbindetiefe» → «Mesure angulaire …»
        - «Überlagerung auf Höhe der Sohle»: «Poids des terres
          sus-jacentes …» / «Sovrapressione litostatica …»
        - Pfahl: Spitzenwiderstand «Toe resistance» / «résistance au pied»;
          Gurt chord / membrure / corrente; Einbindung pénétration /
          penetrazione
        - Böschung: Verankerungskörper anchor body / bulbe de scellement /
          bulbo d’ancoraggio
        - Ältere Sätze in `geotechnik` schreiben «Kap.» noch als Wort in der
          Übersetzung – auf «chap.»/«cap.» angleichen
  - [x] Balkensystem (100), Erdbeben (34), Material (22), Stahlprofile,
        Bewehrungssuche, Stahlbau und Verbund (72), von einem Helfer
      - [ ] Fürs Gegenlesen, vom Helfer gemeldet:
        - «Lager» im Balkensystem: bearing / appareil d’appui / apparecchio
          d’appoggio – passt es zum Stabwerk?
        - Erdbeben: «Eckperiode» Limit period / Période limite / Periodo
          limite; «Dach» roof / toiture / copertura; «Bedeutungsbeiwert»
          Importance factor
        - Mauersteine eigene Wörter (Clay bricks, Briques de terre cuite,
          Mattoni in laterizio, Calcium silicate bricks, Blocs de ciment)
        - Holz: Bois massif résineux, Bois lamellé-collé, Legno lamellare
          incollato di conifera
        - Stahlbau «mitwirkende Breite»: largeur participante / larghezza
          collaborante – in nachweis steht largeur efficace / larghezza
          efficace: angleichen
        - Verbund «Kammer» chamber / chambre / camera – gängiger Begriff?
          «kammerbetoniert» partially encased
        - it «X volte» als «moltiplicata per X» (volte = Gewölbe im Lexikon)
  - [x] Querschnitt (151), Decke mit FEM (107), Spannungsanalyse (110),
        Fachwerkmodell (37), von einem Helfer
      - [ ] Fürs Gegenlesen, vom Helfer gemeldet:
        - Ground Structure: en «layout optimisation», fr/it bleibt
        - «Zugglieder» tension chords / membrures tendues / correnti tesi
        - «reisst» umschrieben (produces a crack / fait apparaître une
          fissure / provoca una fessura)
        - Ecke fr «sommet», it «vertice»; Band fr «bande renforcée», it
          «fascia»; fr Träger und Balken beide «poutre»
  - [x] Nachlese: was übersetzte Stücke wieder zu Text klebte (Titel der
        Werkstoffgesetze, Namen der Bleche, Schubwände, `_WAHL`, Formelzeile)
  - [ ] Noch deutsch ausserhalb der Herleitung, von den Helfern gefunden:
        f-Strings in Meldungen von `projekt/aufbau/querschnittsanalyse.py`
        (403–436, 501), `aufbau/kern.py` (618, 636, 637), `aufbau/faelle.py:45`,
        `staebe.py` (307, 314), `grundbruch.py:188`. `nachweis/querkraft.py`
        mit `Zugseite.value`: behoben in 8.8, ein Satz je Seite
      - [ ] `werkzeug/sprache_umschreiben.py` setzt T(…) auch um
        Typverweise, assert-Meldungen und Schlüssel, verdoppelt Klammern in
        Texten, die später `.format` füllt, und übersieht eine lokale
        Variable `T` – nachbessern
- [ ] 8.6 Bericht als PDF in jeder Sprache
  - [x] Die sechs Meldungen beim Bauen des PDF übersetzt
  - [ ] Das PDF selbst je Sprache bauen: auf diesem Rechner ist keine
        TeX-Maschine; babel je Sprache steht bereit
- [x] 8.7 Schnappschüsse je Sprache: `tests/schnappschuss/beispiel.{en,fr,it}.md`;
      nach jedem weiteren Teil von 8.5 neu festhalten
- [ ] 8.8 Durchsicht und Notizen
  - [x] Im Browser (2026-12-17, 8081, `?sprachen=alle`): Platte, Pfahl,
        Durchstanzen in en, fr, it – kein Fehler in KaTeX, Normstellen
        übersetzt («tableau 18», «chap. 12.5»), «⇒ satisfait»
  - [x] Die Seite «Zug unten» (`Zugseite.beschriftung`) ist eine
        `beschriftung(…)`: für sich gross, mitten im Satz ausser auf Deutsch
        klein – «Facteur d’amplification, traction en bas»
  - [x] Eine Wahl als Wort in einer Vorlage («Zug {seite}» → «traction
        unten»): fünf Stellen behoben (Kennzahlen, Verformung, Querkraft,
        Ränder der Interaktion und des Mauerwerks). Die Prüfsprache setzt
        das Wort einer Wahl in «⸢…⸣», die Probe zählt es; `.value` sieht sie
        nicht – eine Suche nach `.value` in `T(…)` fand nur Kürzel und
        Wahlen, deren Wert schon ein Satz ist
  - [x] Die Probe sieht am Ausgang auch kurze Wörter («Aus N und M»,
        «ε oben/unten») und Teile mit Bindestrich
        («Momenten-Krümmungs-Linie») – `deutsch_am_ausgang`
  - [x] Übersetzungen mit «Kap.», «Bild» statt der Wörter der Sprache: 13 je
        Sprache aus dem Wortschatz `NORMSTELLE` ersetzt («(ch. 12.5)»);
        `geotechnik/setzung.py` `KAP_STEIFIGKEIT` ist wieder eine Normstelle
  - [x] Die Probe sah kleingeschriebene deutsche Wörter nicht («gerechnet»,
        «x und y», «nur x»): auf der Seite behoben – Halt des
        Fachwerkmodells, Mantel des Pfahls, Hilfe des Pfahls, Holz «mit k_h»,
        die Analysearten der Spannungsanalyse
  - [ ] Die Probe erkennt ein einzelnes kleingeschriebenes deutsches Wort
        ohne Umlaut noch immer nicht («gerechnet»): mit Leerzeichen nur über
        `KURZE_WOERTER`. Ein Wörterbuch oder eine Liste der Schlüssel der
        Schalter, die die Probe auslässt, wäre der nächste Schritt
  - [ ] Französisch: im Markdown des Berichts und in der Konsole steht
        «**Hypothèse:**» ohne schmales Leerzeichen vor «:» (`_hinweis` in
        `bericht/markdown.py` und `bericht/konsole.py` setzen den
        Doppelpunkt selbst, ohne die Sprache zu kennen); im PDF setzt babel
        es
  - [x] Durchsicht eines Helfers (2026-12-17), behoben: «Zug allein»,
        «λ_rel,m zwischen 0.75 und 1.4», «Ressort axial en Zug»,
        «drainiert», Kopf «Art» zweier Tabellen, «Enrobage … oben» (die
        Seite der Platte ist ein Satz, «oben|platte»), REFERENZ_BUEGEL eine
        Normstelle, «S420 oder S460: 0.8»; Meldungen der Zeichnung und der
        Spannglieder, `str(fehler)` der Bewehrungssuche, Grundbruch
        «{satz}.», Fallnamen mit «(2)», die Meldungen der Stabvorlagen,
        «keine», «gemischt»; die Beschriftungen von Hangwasser, Aufteilung,
        Spitze, Abscheren, Lagerhalt, Pfeilseite, Halterung, Richtung «in
        x», «verschmiert», Verbund «mit/ohne», Kopf «frei drehbar»,
        «R_a,k auf Zug», Profilachse, «quer y», «voll angenommen»,
        «γ_M,a quer», «rau etwa 1», Kohäsion «nur, wo sie dauerhaft wirkt»
  - [x] Die Probe kennt die deutschen Wörter jetzt aus den Vorlagen
        (`wortschatz()`: was in keiner Übersetzung vorkommt) – «Zug»,
        «drainiert», «zwischen» –, in Texten mit Leerzeichen. Eine Antwort
        an Claude, die JSON ist, liest sie als Werte, nicht als Text mit
        Schlüsseln; eine Kennung, in der ein gespeicherter Name stand, gilt
        nicht als Satz. Stand: Oberfläche 29, Herleitung 0 – die 29 sind
        Namen der Schnittstelle für Claude (Apps, Materialarten), eine
        erfundene falsche Eingabe und der Befehl der Einrichtung
  - [ ] Offen aus der Durchsicht:
    - Ein Fallname im Index eines Erfüllungsgrads bleibt deutsch:
      `α_{eff,x/d,\text{Zug unten}}`, `α_{eff,V,\text{Tragsicherheit, L7 bei
      x = 3.77 m}}` (`core/nachweis.py` `fallgrad`, f-String). Nach
      Entscheid 1 bleibt ein Index; ist es dem Benutzer recht, dass auch ein
      Fallname aus dem Code darin deutsch steht? Sonst braucht es einen
      Baustein für Formelzeichen (`zeichen(basis, *index)` → `formeltext`)
      und `bedingung`, `vergleich`, `_groesse`, `zahlformel`, `urteil`,
      `formelbaum._setzen` mit `formeltext`
    - `lastindex = T("häufig")` (`nachweis/spannungsgrenzen.py:248`) geht in
      einem rf-String unter und steht als `M_{Ed,häufig}` mit Umlaut im
      Mathemodus – pdflatex bricht daran wohl, KaTeX streng auch;
      `quasi-ständig` steht in `\text{}`. Angleichen, wie Entscheid 1 sagt
    - `\sum_{\text{Stäbe}}` (`stabwerk/herleitung.py:58`): Index, bleibt?
    - `Stand` und `Bauweise` haben als Beschriftung ihren Schlüssel
      («erfuellt», «stahlbeton»): nachsehen, ob die Seite ihn zeigt
    - Ein Test, dass jede Beschriftung einer Wahl mit Buchstaben ein Satz
      ist, ausser Kürzeln (Z1a, SIMP, FEM, I–III, ancoPLUS)
    - Französisch: Zellen `f"{i}: {name}"` (Erdbeben, Pfahl) und die
      Normstellen der Kurzform, mit «; » verbunden, ohne schmales
      Leerzeichen
    - Bau: sieben Unterklassen von Satz wenden je eine Umformung nach dem
      Übersetzen an (Satzanfang, OhnePunkt, OhneZahlenangabe, TextInFormel,
      Normstelle, Eingesetzt, Beschriftung) – ein allgemeines
      `umgeformt(text, funktion)` täte es; `Verbunden` und `Formeltext`
      sind fast eine Klasse
    - `gespeichert()` nimmt Namen des Beispiels («Zug», «Feld») überall als
      ganzes Wort aus, auch wo sie Text des Codes sind
  - [x] Die Probe ist null in Oberfläche und Herleitung; die Namen der
        Schnittstelle für Claude (`schnittstelle()`) und ihre erfundenen
        Eingaben nimmt sie aus Sätzen aus, nicht aus Kennungen
  - [ ] `starter.sprache_merken`: die Meldung zu einer unbekannten Sprache
        ist ein f-String (sieht nur, wer die Schnittstelle falsch ruft)
  - [ ] Fürs Gegenlesen: «trazione sotto/sopra» und «trazione in basso/in
        alto» standen nebeneinander, jetzt überall «in basso/in alto»;
        «nappe extrême» für die äusserste Lage; «Rand links» en «Left edge»,
        fr «Bord gauche», it «Bordo sinistro»
  - [ ] Fürs Gegenlesen, Entscheid 1 – Wörter im Index eines
        Formelzeichens, die aus dem Code kommen (die übrigen sind Namen
        des Beispiels, «Feld mit Druck»): `_{Riss}`, `_{gewählt}`,
        `_{Ed,häufig}`, `_{Ed,\text{quasi-ständig}}`, `_{Einlage}`,
        `_{Dist}`, `_{Zellen}`, `_{\text{Stäbe}}`, `_{oben}`, `_{unten}`,
        `_{T,fein}`, `_{T,grob}`, `_{fikt}`, `_{frei}`, `_{\text{Rand}}`,
        `_{d,\mathrm{Tab}}`, `\mathrm{Litze}`, `\mathrm{runde}`,
        `\mathrm{vollfugig}`, `_{\mathrm{Balken}}`, `_{\mathrm{Lager}}`,
        `_{\mathrm{daneben}}`, `_{\mathrm{nicht\ getragen}}`,
        `_{\mathrm{kurz}}`, `_{\mathrm{lang}}`,
        `_{\mathrm{Beton,\ Betonstahl}}`; dazu die Seite im Erfüllungsgrad,
        `η_{eff,Riss,\text{Zug unten}}`, `η_{eff,x/d,\text{Zug oben}}`.
        Gesammelt aus den deutschen Schnappschüssen

---

## Schritt 7 – Oberfläche und Meldungen in vier Sprachen (Plan vom 2026-12-12)

Vom Benutzer am 2026-12-12 freigegeben, mit den Empfehlungen. Übersetzt
wird alles, was man bedient und liest, ausser Herleitung und Bericht
(Schritt 8). Grob 4000 Sätze je Sprache, rund fünf Sitzungen. Deutsch
bleibt Zeichen für Zeichen, die Datenfassung bleibt 1.

Entschieden (Benutzer, 2026-12-12):

- Helfer übersetzen in Stapeln je Gebiet; ein Werkzeug trägt nur ein, was
  die Prüfungen besteht (Platzhalter, Begriffe über das Lexikon, Schrift);
  Claude liest je Stapel eine Stichprobe. Vor Fassung 1.2 liest eine
  Fachperson Französisch und Italienisch gegen.
- Was in Maske und Herleitung zugleich steht – Feldbeschreibungen, Titel
  der Gruppen, Namen der Nachweise –, übersetzt Schritt 7; bis Schritt 8
  ist die Herleitung gemischt. Gleichungen und Tabellen der Karten gehören
  zur Herleitung.
- Tastenkürzel: die Buchstaben bleiben in jeder Sprache gleich; nur die
  Namen der Tasten wechseln (Strg/Entf → Ctrl/Del, Ctrl/Suppr, Ctrl/Canc).
- Der Haftungsausschluss wird übersetzt, mit dem Satz, dass die deutsche
  Fassung massgebend ist; neu bestätigt wird er nur, wenn sich der
  deutsche Text ändert.
- Mit dabei: der Fehler in «felder» für Claude (`json.dumps` vor `auf`),
  `Satz` in `bericht/zusammenfassung.py` heisst `Kartensatz`, der Zähler
  der Sperrklinke sieht auch einzelne Wörter, `\uXXXX` und `index.html`
  und übergeht `Error(`, `console.` und `performance.`.

- [x] 7.1 Messen und Werkzeug: die Sprachprobe trennt Oberfläche und
      Herleitung, fragt mehr; der Zähler; die Tafeln je Sprache als Paket
      mit Teilen je Gebiet; `werkzeug/sprache_eintragen.py` (2026-12-12;
      die Wege des Programms fragt die Probe erst mit 7.7, wenn sie die
      Sprache kennen)
- [x] 7.2 Meldungen aus Teilen: `Ort` als Ding, `ProjektFehler` mit
      `T("{wo}: {grund}")`, `verbunden`, die Sätze von `Bereich`
- [x] 7.3 Die Urteilswörter an einer Stelle (`Stand.wort`)
- [x] 7.4 Ein Wort, zwei Bedeutungen: `T(…, zusammenhang=…)`, `t(…, {}, …)`
- [ ] 7.5 Der Kern: Katalog und Meldungen, je App ein Commit
      - [x] projekt: Vorlagen und übersetzt (2026-12-13)
      - [x] core, web, material: Vorlagen und übersetzt (2026-12-13); die
            Bilddaten der Apps (`web/*daten.py`) kommen mit ihrer App, auch
            «#» für die Schicht in `core/vorgaben.py` (mit Pfahl und Setzung)
      - [x] nachweis: Vorlagen und übersetzt (2026-12-13)
      - [x] Querschnittsanalyse (querschnitt, stahlprofile, spannungsanalyse,
            verbund, stahlbau, bewehrungssuche): Vorlagen und übersetzt (2026-12-13)
      - [x] Balkensystem, Decke, Mauerwerk, Fachwerkmodell, Erdbeben (stabwerk,
            decke, mauerwerk, fachwerkmodell, erdbeben): Vorlagen und übersetzt
            (2026-12-13); die Herleitung der Decke (`decke/herleitung.py`)
            kommt ganz in Schritt 8
      - [x] Pfahl, Durchstanzen, Böschung, Grundbruch/Setzung (pfahl,
            durchstanzen, boeschung, geotechnik): Vorlagen und übersetzt
            (2026-12-13)
      - [x] Die Legenden der Bilder (`web/*daten.py`): ganze Sätze mit den
            Formeln als Werten (`Gemischt`), übersetzt (2026-12-13). In Stücken
            bleibt die Zeile «Quer, in «…» …» des Pfahls: je Kombination eine
            Formel, beliebig viele
      - [x] Die Karten der Übersicht (`bericht/zusammenfassung.py`): Titel,
            Köpfe und Sätze übersetzt (2026-12-13)
      - [ ] Einzelne Wörter, die der Zähler nicht als Ort meldete und die darum
            noch deutsch eingesetzt werden: «schlaff» (Spannglied),
            «charakteristisch» (`gesetzwahl.py`), «T-Balken», «Doppel-T»
            (`querschnitt/vorlagen.py`), «links»/«rechts», «verschieben und
            drehen», «{verband}» im Mauerwerk, «{mit}» im Fachwerkmodell,
            «Bauwerksklasse II und Zone 3a» im Erdbeben; «{n}. Lage
            {art.beschriftung}» gibt en «layer 1 Basic reinforcement» mit
            grossem Wort mitten im Satz
      - [ ] Fürs Gegenlesen vor 1.2, von den Helfern gemeldet: «Bemessungswert»
            heisst in den SIA-Normen wohl «valeur de calcul» – das Lexikon
            sagt «valeur de dimensionnement», «valore di dimensionamento»;
            «Festigkeit» hat kein eigenes Wort und nimmt fr/it «Widerstand»
            (résistance); «Bruchdehnung» des Betons ist eine Stauchung, fr
            «déformation spécifique ultime» statt «allongement à la rupture»;
            «Stab» als Bewehrungsstab (bar, barre, barra) gegen den Stab eines
            Stabwerks (member, asta); «Mappe» als en «binder», fr «classeur»,
            it «raccoglitore»; einzelne Urteilswörter stehen männlich
            («satisfait»), wo meist eine «vérification» gemeint ist. Dem
            Lexikon fehlen «Klasse» (Querschnittsklasse; fr/it laufen über
            «Sorte»), «Versagen» (über «Bruch»), «Profilblech» (en «profiled
            sheeting» frei) und «Ebene» der Dehnung (it «piano» ist das
            Geschoss); «Stab» als Bewehrungsstab steht en/it frei («bars»,
            «barre»). Die Stufen der Rissanforderung fr/it («accrue», «élevée»)
            an der SIA 262 in Französisch und Italienisch prüfen. Ebenso an
            SIA 266 und 261: «Verbandmauerwerk» (appareillée, ammorsata),
            «Überbindemass» (recouvrement), «Stockwerksverschiebung»
            (déplacement relatif d’étage, spostamento di interpiano),
            «Vordehnung» (prestrain, pré-allongement); «Ground Structure» heisst
            en «layout optimisation», weil «ground» und «structure» Wörter des
            Lexikons sind. Beim Durchstanzen heissen die Doppelkopfanker
            «anchors», «goujons», «pioli» frei, weil «Anker» im Lexikon der
            Erdanker ist – ein eigener Begriff «Doppelkopfanker» wäre sauberer;
            «Bettungskraft» heisst «soil reaction», «Terrain» en «soil surface»
      - [ ] Nachlese (gefunden beim Rundgang auf Französisch, 2026-12-14): am
            Ausgang stehen noch rund 3400 Texte der Oberfläche deutsch –
            `katalog` 700, `rechnen jeder nachweis` 2300 (`tests/sprachprobe.json`).
            Ohne Vorlage blieben etwa die Erklärungen der Schalter in
            `mauerwerk/modell.py` und `decke/modell.py`, die Hilfetafeln in
            `pfahl/hilfe.py`, die Hinweise der Felder in `erdbeben/ersatzkraft.py`
            und `geotechnik/setzung.py` («Dicke der #» als gewöhnlicher Text),
            `spannungsanalyse/art.py` («Aus N und M»), `querschnitt/bauweise.py`
            und `stabwerk/system.py` («Kein Stab – …»). Ziel: «oberflaeche» null
            - [x] Erster Durchgang (2026-12-14): 3001 → 2338. Titel aus Teilen
                  über `verbunden` (Nachweis – Fall, Erfüllungsgrad – Fall,
                  Grösse, Profil, `Mass.heisst`, die Rechenwahl), die Felder
                  mit «#» von Pfahl und Setzung, «x-Richtung», rund 150
                  Hinweise, Erklärungen und Meldungen; übersetzt
            - [x] Was bleibt (2026-12-16): die Probe nimmt gespeicherte Namen
                  aus; dann einzeln 417 → 27 Zeilen. Es bleiben: die
                  Normstellen mit «nach Vorgabe» im `referenz` der Kennwerte
                  (12, gehen mit der Herleitung in Schritt 8), das LaTeX der
                  Angaben in der Antwort «rechnen» an Claude (5, Schritt 8),
                  Formeln mit «ü» («ü = 150 mm ≥ ü_min»), die der Zähler für
                  deutsch hält (8), das Beispielskript der App «Python» und
                  ein Befehl der Einrichtung
            - [ ] Fürs Gegenlesen: «Pfeil» ohne Wort (pointe/punta);
                  «Reibungswinkel Pfahl–Boden» fr/it ohne «Winkel», weil angle
                  und angolo im Lexikon die Ecke sind; «Eckpunkte» vertices,
                  sommets, vertici; «Wirksame Höhe (Einlage nicht massgebend)»
                  en «effective shear depth»; Duktilitäts- und
                  Querschnittsklasse fr/it über «Sorte»; die Wand als Dübel der
                  Böschung dowel, goujon, spinotto; Schlupf über «Gleiten»
- [x] 7.6 Die Seite: jeder Text über `t()`, je Gruppe von Modulen (2026-12-14)
      - [ ] Funde der Helfer: «Knoten» als Werkzeug braucht einen Zusammenhang
            `werkzeug` (heute übersetzt Mehrzahl); die Lagerarten und Zugseiten
            haben im Katalog keine übersetzte Beschriftung – die Seite hält
            eigene Tafeln (`LAGERARTEN`, `SEITEN` in `bs_eigenschaften.js`,
            `RAND` in `plattenkapitel.js`), die besser aus dem Kern kämen;
            `_{Riss}` in `spannungsbild.js`; «Die Suche brach ab: {fehler}»
            setzt `fehler.message` aus `fw_suche.js` ein, deutsch; «{art}
            hinzufügen» gibt en «Add Concrete» mit grossem Wort
      - [ ] Fürs Gegenlesen: «Pfeil» heisst fr/it «Pointe/Punta», weil
            flèche und freccia gesperrt sind; «Ebene» it giacitura/sezione;
            «Enter» bleibt fr, weil «Entrée» ein Wort des Lexikons ist;
            «Tragend» en «[Last]-carrying», «Tragglied» «Steel element»
      - [x] `haftung.js` mit 7.9. Die Startfehler des
            Arbeiters (`kern_arbeiter.js`) bleiben deutsch wie der Ladeschirm:
            sie nennen Befehle für Entwickler («python3 -m
            opencivil.web.bruecke»)
- [x] 7.7 Claude und das Programm (2026-12-14): die Antworten der Werkzeuge
      (`mcp/ausgabe.py`, `werkzeuge.py`, `sitzung.py`, `zeiger.py`) und die
      Fehler von JSON-RPC sind Vorlagen; das Programm zeigt Einrichtung und
      Aktualisierung in der Sprache der Seite, mit `einrichtung.js` und
      `aktualisierung.js`; die Sprachprobe fragt beide
      - Deutsch bleiben, wie geplant: die Beschreibungen der Werkzeuge und
        ihrer Eingaben, `ANLEITUNG`, was nur im Terminal steht, das Menü des
        Systems (`.desktop`) und der Dateiname der Sicherung «vor OpenCivil»
      - [ ] Gespeichert und darum in der Sprache von damals: der letzte
            Fehler beim Fragen von GitHub (`Gemerkt.fehler`) und der Grund,
            warum eine Fassung ein neues Paket braucht (`unpassend.grund`) –
            beide als Text, also deutsch. Statt Text Schlüssel und Werte
            speichern, wenn es stört
      - [ ] Fürs Gegenlesen: «Mappe» en binder, fr classeur, it
            raccoglitore; «Kennung» ID, identifiant, identificativo;
            «Fassung» version/versione, «Freigabe» release/publication/
            pubblicazione, «Paket» package/paquet/pacchetto; «Verbindung»
            (Netz) fr transfert, it trasferimento, weil connexion und
            connessione im Lexikon die Verbindung des Tragwerks sind; «Eintrag
            im Menü» fr inscription
- [x] 7.8 Beispiele und «Wasser» (2026-12-14): Titel und Beschreibung der
      73 Beispiele sind Vorlagen, `laden` legt die Beschreibung in der
      Sprache der Seite in die Sandbox; eine Sorte, deren Name ein Wort ist,
      heisst über `Materialart.namen` – «Eau», in der Datei weiter «Wasser»
      (`anzeigename` im Kern und in `zustand.js`)
      - [ ] Deutsch bleiben die Namen im Inneren der Beispiele, die Einträge
            und Lastfälle, die ein Beispiel anlegt («Decke über EG», «Feld»,
            «Wand 230», «P1 – GZT»): sie stehen danach im Projekt wie
            eigene Namen. Übersetzen hiesse je Beispiel `name=T(…)` und ein
            `auf` beim Laden – rund 400 Namen. Den Benutzer fragen
      - [ ] Fürs Gegenlesen: «Riegel» fr traverse, it traverso (nicht im
            Lexikon); «Unterzug» downstand beam, poutre en retombée, trave
            ribassata; «Pendelstütze» pin-ended column, colonne pendulaire,
            pilastro pendolare; «Wandscheibe» it lastra (setto?);
            «Erdgeschoss» en «lowest storey», weil ground der Baugrund ist;
            «Hang» en über [Böschung]; «Sohle» it «piano di posa della
            fondazione»; «tief eingebunden» fr/it encastré/incastrato;
            «geht nicht auf» is not satisfied, n’est pas satisfait, non è
            soddisfatto; «Beweglich» it Labile; «Einzelfundament» it
            fondazione isolata (plinto?); «Schubwände» im dünnwandigen
            Querschnitt über [Schubwand] – shear wall passt dort kaum; it
            «una volta» und «piano» gesperrt, darum «insieme», «prima …
            poi», «parallelamente a essa»
- [x] 7.9 Haftungsausschluss (2026-12-14): die Brücke schreibt je Sprache
      einen Abschnitt in `<template id="haftung">`, eine Übersetzung schliesst
      mit «massgebend ist der deutsche Text»; die Marke rechnet weiter nur
      über den deutschen Text, sie blieb 72012a34985e
      - [ ] Fürs Gegenlesen – ein Rechtstext, von Claude übersetzt:
            «Gewähr» warranty/garantie/garanzia, «Fachperson» qualified
            professional, personne qualifiée, persona qualificata; fr «encore
            en cours d’élaboration», it «in fase di elaborazione», weil
            développement und sviluppo im Lexikon die Herleitung sind
- [x] 7.10 Durchsicht (2026-12-14): ein Helfer las das Gerüst ohne meine
      Begründungen und mass zur Laufzeit, wo ein Satz seine Vorlage verliert
      - [x] Behoben: `str(fehler)` an zehn Stellen (`meldung_von`), Ort und
            Satz im f-String (Warnungen der Querschnittsanalyse, `netz.py`,
            die `wo` der Querschnittsanalyse), die Sätze der Ergebniskarte,
            der Mauerwerksurteile und der Geschosse im Erdbeben, die Titel
            im Katalog (Bauwerksklasse, Feuchteklasse, «stossartig»), die
            Erklärung von η_a, die Grenzen der Spannungsanalyse, die Gründe
            beim Durchstanzen und die Meldungen der Fachwerksuche
      - [x] Neu: `TestKeinSatzImFString` wacht darüber, dass kein Satz in
            einem f-String steht – die Sperrklinke im Quelltext sah die ohne
            deutsches Wort nicht; was bleibt, steht in seinem `BLEIBT`
      - [x] Die Sprachprobe nimmt verschachtelte Marken ganz weg: 97 Zeilen
            zählten als deutsch, obwohl übersetzt
      - [x] Die Sprachprobe nimmt aus, was in jeder Sprache gleich bleibt
            (2026-12-16): gespeicherte Namen und Beschreibungen, «Sandbox»,
            Normstellen aus mehreren Teilen, `eigennamen()` («Stahl II», die
            Titel der Unterlagen der Hersteller), den Schlüssel einer Gruppe
            und das Formelzeichen eines Werts
      - [x] Die Sprachprobe zählt alle Sprachen zusammen, in `xx`
            (2026-12-17): so bleibt es – was ausserhalb einer Vorlage steht,
            ist in jeder Sprache deutsch, und was je Sprache fehlt, sagt
            `bereit()`; der Test sagt es jetzt. Formeln mit «ü» («ü = 150 mm
            ≥ ü_min») zählen nicht mehr als deutsch: ein Umlaut zählt erst
            in einem Wort von zwei Buchstaben an
      - [ ] Die Produktnamen von ZEUS («Kreuz», «Doppelkreuz», «H-Kreuz»)
            sind jetzt übersetzt, «ZEUS Croix 470 × 470 mm» – prüfen, ob der
            Hersteller sie in Französisch und Italienisch so nennt; sonst
            als Eigennamen deutsch lassen
      - [x] Doppelte Regeln in Kern und Seite (2026-12-17): `undListe` in
            `dom.js` ist weg, die Seite zählt nur mit `aufzaehlen` auf –
            gleich wie `aufgezaehlt` im Kern, gemeinsame Fälle in
            `test_seitensprache`; den Satz am Geschoss im Erdbeben schickt
            der Kern ganz; die zehn `${a}: ${b}` der Oberfläche laufen über
            `t('{wo}: {grund}')` und eigene Vorlagen (der Rest war schon
            umgestellt oder ist eine Meldung für Entwickler)
      - [x] Getestet (2026-12-17): eine Übersetzung der Seite braucht nur
            `{name}` und `{n:a|b}` (`test_nur_was_die_seite_einsetzen_kann`);
            der Rückfall von «Feld|knopf» auf «Feld» lief schon in
            `TestWieImKern`
      - [x] `sprache_nachziehen` (2026-12-17): steht der alte Satz noch im
            Code, bekommt der neue eine Kopie der Übersetzung, statt sie ihm
            zu nehmen; gehört der neue in ein anderes Gebiet, zieht der
            Eintrag in dessen Teil (`sprachquellen.eintrag_entfernen`)
      - [x] `text.py` (2026-12-17): `_GEMERKT` (die Grösse der Zwischenspeicher)
            und `_TRENNVORLAGEN` statt zweimal `_VORLAGEN`; die Vorgabe der
            Sprache ist ein `ContextVar`, je Faden und Aufgabe eigen
      - [x] Die App «Python» (2026-12-17): die Meldungen der Konsole und des
            Zeichenmoduls sind Vorlagen, und was das Werkzeug wirft – auch ein
            `ProjektFehler` aus einem Skript –, steht in der letzten Zeile
            der Fehlermeldung in der Sprache der Seite; was Python selbst
            sagt («division by zero»), bleibt
      - [ ] Fürs Gegenlesen: «Leiste», «Anker» und «Bügelschenkel» stehen
            in den Tafeln gross, als Beschriftung – mitten im Satz der Gründe
            beim Durchstanzen dann auch («aucun élément «Rail»»)
- [x] 7.11 Notizen (2026-12-14): die Muster in [[Arbeitsweise]]

---

## Schritt 6 – Sprachen: Gerüst und Lexikon (Plan vom 2026-12-12) – erledigt

Abgeschlossen am 2026-12-12. Offen bleiben die unsicheren Wörter des
Lexikons (unten); was Schritt 7 und 8 übernehmen, steht am Ende dieses
Abschnitts.

Vom Benutzer am 2026-12-12 freigegeben, mit den Empfehlungen. Was der Plan
vom 2026-12-04 zu den Sprachen festlegt, gilt weiter (unten, «Plan vom
2026-12-04»). Neu entschieden (Benutzer, 2026-12-12):

- Halbfertige Sprachen nur auf Wunsch: der Schalter bietet eine Sprache
  erst an, wenn sie fertig ist (`FERTIG`); vorher nur mit `?sprachen=alle`
  an der Adresse. So bleibt `main` jederzeit freigebbar.
- «Sandbox» heisst in allen Sprachen «Sandbox»: beim Öffnen prüft das
  Werkzeug den Namen.
- Die Kürzel eigener Materialien (BE1, S1, H1 …) bleiben in jeder
  Sprache gleich.
- Die Urteilswörter («erfüllt», «nicht erfüllt», «kein Nachweis»), die
  noch an rund 20 Stellen neben `Stand.wort` stehen, ziehen in Schritt 7
  an ihre eine Stelle, bevor sie übersetzt werden.
- Die Fachbegriffe suchen Helfer in öffentlichen Quellen (TERMDAT,
  öffentliche französische und italienische Texte zu SIA-Normen und
  Eurocodes), nur Seiten, keine Dateien. Legt der Benutzer SIA 262 oder
  267 auf Französisch oder Italienisch in den Ordner der Normen, gelten
  die Begriffe von dort.

Grundsatz: übersetzt wird erst am Ausgang. `T("…{wert}…", wert=…)` ist ein
`str` mit dem deutschen Satz und merkt sich Vorlage und Werte; `auf(daten,
sprache)` übersetzt am Ausgang. Auf Deutsch ändert sich kein Buchstabe.
Je Punkt ein Commit; Schnappschuss und Werteabdruck bleiben, die
Datenfassung bleibt 1.

- [x] 6.1 Paket `opencivil/core/sprache/` mit `T`, `auf`, `meldung_von`,
      `SPRACHEN`, `FERTIG` und der Prüfsprache `xx` (2026-12-12)
- [x] 6.2 Lexikon: `Wort`, `Begriff`, `Begriffe`, die Formen je Sprache,
      die Tafeln `de/en/fr/it`; das Geschlecht der Materialarten zieht ein
      (2026-12-12)
- [x] 6.3 Die Ausgänge bekommen die Sprache: `darstellen`, Dienst, HTTP,
      Pyodide, MCP, Konsole, `ergebnis.py`, babel je Sprache (2026-12-12)
- [x] 6.4 Schlüssel und Anzeige trennen: Gruppen, Beispiele, «Mitte» der
      Setzung (2026-12-12)
- [x] 6.5 Namen, die das Werkzeug vergibt, in der gewählten Sprache
      (2026-12-12)
- [x] 6.6 Seite und Programm: `sprache.js`, `t()`, der Schalter, die
      Tafeln der Seite, «Was ist neu» je Sprache, die Sprache im Programm
      (2026-12-12). Die Sätze von `einrichtung.py`/`aktualisieren.py` und
      `einrichtung.js`/`aktualisierung.js` bleiben deutsch bis Schritt 7.
- [x] 6.7 Werkzeuge (`sprache_umschreiben`, `sprache_nachziehen`, dazu
      `ZU_PRUEFEN` in den Tafeln), Tests der Übersetzungen, Sperrklinke,
      Sprachprobe in `xx` (2026-12-12)
- [x] 6.8 Rund 200 Fachbegriffe mit Quelle; die Seite «Lexikon» zur
      Durchsicht (2026-12-12: 250 Begriffe; unsicher je Sprache 163–192
      Wörter, davon gut die Hälfte nicht nachgeschlagen)
- [ ] Die unsicheren Wörter des [[Lexikon]]s bestätigen: vom Benutzer
      oder aus den französischen und italienischen Fassungen von SIA 260,
      261, 262 und 267, falls sie in den Ordner der Normen kommen.
- [x] 6.9 Arbeitsweise, Abschnitt «Sprache» (2026-12-12)

Aus der Durchsicht des Gerüsts nach 6.3 (2026-12-12): was das Gerüst
betraf, ist eingebaut ([[Entwicklung]]). Der Rest gehört zu den Schritten,
die es betrifft:

- [x] 6.4: Die Kennungen einer Antwort (`id`, `raum`, `wert_id`,
  `namensraum`, `formelseite`) sind in der Prüfsprache dieselben wie
  deutsch. Ein Test hält es fest, bevor die ersten Titel ein Satz werden
  (`TestKennungenBleiben`, 2026-12-12).
- [x] 6.6: Die Sprache gilt je Anfrage, auch im Faden der Seite
  (`kern_arbeiter.js`), statt einmal beim Start (2026-12-12). Die Vorgabe der Konsole
  (`vorgabe_setzen`) ist eine Grösse des ganzen Prozesses: für ein Skript
  reicht das, für zwei Sprachen nebeneinander nicht.
- [x] 6.7 (2026-12-12):
  - Das erste Argument von `T(` ist ein fester Text: `T(f"…")` setzt
    nie eine Vorlage, die es gibt.
  - Eine Übersetzung, deren deutsche Vorlage es nicht mehr gibt, meldet
    ein Test.
  - Die Sprachprobe läuft auch auf Englisch, Französisch und Italienisch
    und zählt, wo eine Übersetzung erst mit den Werten nicht aufging und
    die deutsche Vorlage galt.
- Schritt 7 (aus 6.8 verschoben, 2026-12-12): Ein Schlüssel mit
  Zusammenhang, wo dasselbe deutsche Wort zwei Übersetzungen braucht:
  «Feld» einer Platte, «Feld» einer Maske. Im Lexikon heisst «Feld» das
  Feld einer Platte oder eines Balkens; die erste Kollision unter den
  Sätzen kommt, wenn die Masken übersetzt werden. Vorschlag: `T("Feld",
  zusammenhang="Maske")`, auf Deutsch derselbe Satz, in `SAETZE` unter
  einem eigenen Schlüssel.
- Schritt 7: Eine Meldung aus Teilen verliert heute ihre Vorlage: der
  `ProjektFehler` mit Ort und Grund, `ort()`, jedes `join`. Dafür
  `T("{wo}: {grund}")` und eine Hilfe, die Sätze verbindet, ohne sie zu
  Text zu machen.
- Schritt 8: Wörter in `\text{}` einer Formel (`core/latex.py`) brauchen
  einen eigenen Weg in die Übersetzung, etwa eine Umwandlung `{w!L}`.

---

## Umbau: Befunde der Strukturdurchsicht vom 2026-12-10

Zwei Durchsichten des Aufbaus, nicht der Richtigkeit:

- die Schritte 1–5 mit Fassung 1.0;
- die drei Wochen seit 2026-11-19, in neun Bereichen.

Vom Benutzer am 2026-12-10 freigegeben, vor Schritt 6 (Sprachen): was
doppelt steht, würde sonst viermal übersetzt.

Entschieden dabei (Benutzer, 2026-12-10):

- Alte Punkte kommen nur mit, wo eine neue Durchsicht sie wiederfand,
  dazu die kleinen.
- Der PDF-Weg des Servers fällt weg.
- «+» ohne nötiges Material legt an und meldet grau, was fehlt.
- Ein Material ist nur dort vor dem Löschen geschützt, wo es wirkt.
- Python-Skripte nehmen ohne Angabe das erste passende Material, wie die
  Oberfläche.

Je Punkt ein Commit. Keine Zahl ändert sich, ausser bei 1.1. Der Bericht
ändert sich nur, wo ein Punkt es sagt, und die Datenfassung bleibt 1.

### Phase 1 – Fehler, die man merkt

- [x] 1.1 Stahl über 40 mm in der Querschnittsanalyse: f_y^{t>40} nach der
      Dickenregel des Stahlbaus, eine Funktion für beide (2026-12-10;
      Tabelle 1 am Seitenbild geprüft)
- [x] 1.2 Die Bewehrungssuche verschluckt Fehler (`laengs.py`,
      `bewertung.py`, `spannungsanalyse/analysen.py`); dazu rechnet der
      Teillauf des Auges keine Bilder mehr (2026-12-10)
- [x] 1.3 Antworten des Kerns landen im richtigen Projekt (`kernAntwort`,
      2026-12-10)
- [x] 1.4 Balkensystem (2026-12-10):
  - [x] `vergeben` nach dem Teilen
  - [x] neue Kennungen der Lasten beim Kopieren
- [x] 1.5 Eine Anfrage `zeichnung` für alle Zeichenfenster; Unfertiges grau
      (2026-12-10; dazu der Umriss eines Deckenstreifens ohne Lösung)
- [x] 1.6 Anfragen mit Unterschrift: Fehlendes und Unbekanntes → 400
      (2026-12-10; dazu fällt «pruefen» weg, die niemand stellte)
- [x] 1.7 Zugang für Claude: die Apps aus `BAUTEILE` (2026-12-10)
- [x] 1.8 Reihenfolge im Bericht wie im Baum (`Bauteilart.felder`; 2026-12-10)
- [x] 1.9 Bauweise der Querschnittsanalyse: eine Tafel je Bauweise, gegen den
      Kern geprüft; ohne Bauweise steht grau, warum (2026-12-10; statt
      `kapitel` in der Antwort)
- [x] 1.10 `teillauf`: ein Fehler ist nicht immer «Fall gelöscht» (2026-12-10;
      der Kern nennt unbekannte Ziele als Liste, jeder andere Fehler steht
      in der Herleitung)
- [x] 1.11 Alte Deckenplatten: «Richtungen von Hand» im Übergang 0 → 1 (2026-12-10;
      mit einem Satz je Platte, der Leser ergänzt nichts mehr)

### Phase 2 – Löschen und Kleines

- [x] 2.1 «Noch keine Fassung» löschen (`OHNE_NUMMER`, `ordnername`) (2026-12-10)
- [x] 2.2 Den PDF-Weg des Servers entfernen (2026-12-10)
- [x] 2.3 `_form` aus `_feldtyp` ableiten (2026-12-10)
- [x] 2.4 Kleineres aus Fassung 1.0 (2026-12-10):
  - [x] `datei.schreiben`
  - [x] `als_text`
  - [x] `pruefsumme`
  - [x] `freigaben._name`
  - [x] Vorsilben
  - [x] `CFBundleShortVersionString` (fällt weg, statt aus `FASSUNG`; so
        bestätigt vom Benutzer, 2026-12-11)
- [x] 2.5 Tests (2026-12-10):
  - [x] `test_rechenwerk.py` teilen
  - [x] Sinnbilder: nur, was die Seite lädt; die Familien leitet erst 4.2 ab
  - [x] Startbeispiel
  - [x] Texte der Beispiele
- [x] 2.6 Kleine alte Punkte vom 2026-11-15/19 (2026-12-10)

### Phase 3 – Kern: eine Stelle je Regel

- [x] 3.1 Urteil als `Stand`; die Böschung urteilt nicht mehr selbst
      (2026-12-10; «massgebend» erst nach dem Stand, dann nach dem Grad:
      im Beispiel «Spannbeton» steht die Duktilität jetzt rot)
  - [x] Frage an den Benutzer: ein Gleitkörper, den Wände und Anker
        allein halten, steht in Zeichnung und Bericht als «kein Nachweis»,
        neutral. Bis 2026-12-10 stand er in der Zeichnung grün «erfüllt».
        Soll er in beiden «erfüllt, ∞» heissen? Nein: «kein Nachweis»
        bleibt (Benutzer, 2026-12-11).
- [x] 3.2 `Lastfallnachweis(Teilnachweis)` für die qa-Nachweise
- [x] 3.3 Die massgebende Querschnittsklasse einmal
- [x] 3.4 Formeln aus ihren Konstanten (Knicken, Kippen, Pfähle)
- [x] 3.5 Sprödes Versagen unter Zug: eine Basisklasse
- [x] 3.6 Werkstoffe:
  - [x] Rollen an der Materialart
  - [x] Gesetze einmal
  - [x] `baue`
- [x] 3.7 Profilform als Objekt; der Flachstahl einheitlich (2026-12-11; im
      Verbund gilt (29) jetzt auch für Vollstahl)
- [x] 3.8 Materialfelder überall; Löschschutz nur, wo es wirkt (2026-12-11)
- [x] 3.9 Fabriken des Projekts: `_anlegen`, `baukasten.py` (2026-12-11)
- [x] 3.10 Erdbeben-Standort einmal (2026-12-11)
- [x] 3.11 Boden einmal (`Festigkeitswerte`, `lagen()`) (2026-12-11; im
      Grundbruch heissen φ_k und c_k jetzt φ'_k und c'_k, wie in SIA 267 und
      bei Pfahl und Böschung)
  - [x] Frage an den Benutzer: SIA 267:2013, 1.2.1, nennt die undrainierte
        Scherfestigkeit c_u, das Buch s_u. Die App schreibt überall s_u,k,
        wie das Buch, nach dem Grundbruch und Pfahl rechnen. Vorschlag: so
        lassen. Entschieden: s_u,k bleibt (Benutzer, 2026-12-11).
- [x] 3.12 Ebene Geometrie einmal (`core/ebene.py`) (2026-12-11; die
      Toleranz bleibt je App in ihrer Einheit, statt relativ zur
      Ausdehnung – siehe [[Entwicklung]])
  - [x] Dabei: `gegen_uhrzeiger` steht in `decke/geometrie.py`, seit 2.6
    nimmt es auch das Durchstanzen; `flaeche` steht dort und in
    `querschnitt/geometrie.py`. Alle drei nach `core/ebene.py`.
- [x] 3.13 Stabwerk: eine Herleitung, ein Paket (2026-12-11)
- [x] 3.14 Durchstanzen: `rotation.py`, `_leisten_schreiben` geteilt (2026-12-11)
  - [x] Offen, nicht in 3.14, weil es Zahlen ändert: am Plattenrand und
    hinter Aussparungen zählt ein Teilstück des Schnitts (1 mm) noch ganz
    oder gar nicht, je Grenze ±0.5 mm; neben den Ecken ist es seit 3.4
    genau. Entschieden: genau rechnen (Benutzer, 2026-12-11), gebaut am
    2026-12-11, siehe [[Entwicklung]].
  - [x] Gefunden dabei: wo die Platte Bereiche verschiedener Dicke hat,
    gilt im Schnitt um die Stütze das d eines Teilstücks noch nach seiner
    Mitte, an jeder Grenze zweier Dicken auf 0.5 mm. Die Länge u stimmt,
    nur ihre Teilung auf die Dicken nicht ganz. Entschieden: genau
    (Benutzer, 2026-12-11), gebaut am 2026-12-11 nach Fassung 1.1, durch
    Halbieren, siehe [[Entwicklung]].
- [x] 3.15 Elemente der Querschnittsanalyse aus einer Tafel (2026-12-11)
- [x] 3.16 `lesen.py` teilen: `meldung.py`, `felder.py`, `feldkatalog.py` (2026-12-11)

### Phase 4 – Dienst und Bericht

- [x] 4.1 Eine Zusammenfassung (`karten()`) (2026-12-11)
- [x] 4.2 `api.py` teilen; `stellungen` einmal (2026-12-11)
  - [x] `stellungen` einmal; die Seite wirft bei einer unbekannten Stellung
        (2026-12-11)
  - [x] `VORGABEN` an der Eintragsklasse, `klassen()` ins Projekt (2026-12-11)
  - [x] `api.py` in `katalogdaten.py` und `loesungsdaten.py` (2026-12-11)
  - [x] Dabei: eine Stellung mit Bild trägt ihr `zeichen` aus dem Kern. Dann
    prüft der Test der Sinnbilder jedes `zeichen` des Katalogs, und die
    Liste `familien` in `tests/test_bauteilarten.py` und `mitBild` fallen
    weg. Aus den Aufrufen von `mitBild` lassen sie sich nicht ableiten:
    die Hälfte geht über Hilfsfunktionen, deren Liste und Vorsilbe
    Variablen sind (2026-12-10). Erledigt am 2026-12-11; nur die Zulage der
    Platte baut ihren Schalter selbst und steht im Test für sich.
- [x] 4.3 `dienst.py`: Zwischenspeicher nach `speicher.py` (2026-12-11)

### Phase 5 – Seite: der Kern sagt, die Seite zeigt

- [x] 5.1 Zahlfelder fragen den Kern (2026-12-11)
  - [ ] Beim Prüfen gesehen: die Querdehnungszahl ν_c eines eigenen Betons
        nimmt 0.7, k_c der Druckdiagonale 1.5 – beide haben nur «grösser
        als null». Nachschlagen, ob die Norm für k_c eine obere Grenze
        setzt; ν unter 0.5 verlangt die Mechanik, keine Norm. Nicht
        geändert: eine neue Grenze ist eine neue Regel.
- [x] 5.2 «+», Kopieren und Löschen über den Kern (2026-12-11)
  - [x] Die Einträge der Apps und die Materialien
  - [x] Lastfälle und Kombinationen
  - [x] Die Zahl der Lasten je Lastfall zählt die Seite noch selbst
        (`lastenVon` in decke.js, balkensystem.js, mauerwerk.js); der Kern
        kennt sie (`alle_lasten`). Mit 5.5 aus dem Kern holen. Erledigt:
        `LASTEN` je Klasse, `lastorte` im Katalog (2026-12-11).
  - [x] Den Namen des nächsten eigenen Materials im Fenster «Neues
        Material» und die freien Normsorten rechnet die Seite selbst
        (`eigenerName`, materialwahl.js) – zu 5.9. Erledigt (2026-12-11):
        der Name kommt aus `naechsterName`, derselben Regel wie
        `naechster_name` im Kern, ein Test hält beide gleich. Die freien
        Normsorten blendet das Fenster weiter selbst aus: es zeigt nur
        nicht an, was der Kern beim Anlegen ohnehin abweist.
- [x] 5.3 Querschnittsanalyse: alle Elementarten wie `qa_umriss.js` (2026-12-11)
  - [x] Jede Art sagt Felder, Titel, Bild, Angaben, Vorschau und
        Trefferradius selbst (`web/js/qa_elemente.js`).
  - [x] Die Vorsilben stehen im Kern und kommen über den Katalog.
  - [x] Die Antwort zur Zeichnung nennt ihre Listen wie die Analyse.
- [x] 5.4 Interaktionsdiagramm: Grössen aus dem Kern (2026-12-11)
  - [x] Die Diagramme der Platte und der Querschnittsanalyse schreiben
        «erfüllt» und «NICHT erfüllt» selbst, aus `erfuellt` je Fall
        (`diagrammdaten.py`, `platte_bilder.js`, `qa_diagramme.js`). Ihre
        Punkte sollen Stand und Wort aus dem Kern tragen (gefunden mit 3.1).
        Erledigt: Stand je Punkt, Wort aus dem Katalog.
  - [x] Das Band der Schubwand steht einmal (`band` in `qa_elemente.js`).
  - [x] Gefunden dabei: der M-N-Nachweis der Platte sagte ohne Last
        «erfüllt, ∞» und ausserhalb jeder Linie «nicht geführt». Jetzt
        «Keine Einwirkung → kein Nachweis.» und «nicht erfüllt».
- [x] 5.5 Teile der gezeichneten Apps aus einer Tafel (2026-12-11)
  - [x] Die Tafel `TEILE` in Decke, Durchstanzen, Fachwerkmodell,
        Mauerwerk und Böschung: Kennungen, Meldungen, Skripte und das
        Zeichenfenster lesen sie.
  - [x] Die Zahl der Lasten je Lastfall aus dem Kern (siehe 5.2).
- [x] 5.6 Erdbeben-Verlauf aus dem Kern (2026-12-11)
- [x] 5.7 Balkensystem (2026-12-11):
  - [x] Werkstoffe: aus den Zeichendaten der Platte oder Analyse
        (2026-12-11)
  - [x] Woher ein Querschnitt kommt (`querschnittsarten[].bezug`, 2026-12-11)
  - [x] Lastregeln, Halt und Schrittweiten aus dem Katalog (2026-12-11)
  - [x] Vorsilben aus der Tafel der Teile im Kern (2026-12-11)
  - [x] eben oder räumlich einmal: kein eigenes `raum` mehr (2026-12-11)
- [x] 5.8 Bildgeometrie einmal (2026-12-11)
  - [x] Einpassen an einer Stelle: `einpassung` in `cad_ansicht.js` für
        sechs Bilder und das Zeichenfenster (`einpassen`); `umrissVon` von
        `cad_app.js` dorthin.
  - [x] Zettel und Beschriftung der Spitzenwerte in `achsen.js`
        (`zeigerEinrichten`, `anschreiben`) für Balkendiagramme, den
        Schnitt der Decke und die Konsole; dazu `fest`.
  - [x] Eine Richtung auf Länge 1: `einheit` in `cad_modell.js`, statt
        elfmal von Hand.
- [x] 5.9 Hilfetexte und Namensregeln einmal
  - [x] Namensregeln: «kein Beton» kommt als Satz am Materialfeld aus dem
        Kern (`keines`), das eigene Material heisst über `naechsterName`
        (2026-12-11)
  - [x] Hilfetexte der Nachweise (`nachweise.js`) und der Pfähle aus den
        Konstanten des Kerns (2026-12-11): Knicken und Stahlspannungen
        nennen die Vorgaben ihrer Rechenwahl, der Pfahl jede Zahl aus
        `opencivil/pfahl/hilfe.py`
  - [ ] Offen: die Hilfe der übrigen Apps nennt Zahlen und Formeln des
        Kerns noch selbst, je in einer Tafel `HILFE` der Seite – 15 Module,
        rund 740 Zeilen (Stand 2026-12-20): `querschnittsanalyse.js`,
        `qa_stabilitaet.js`, `qa_laengsschub.js`, `plattenkapitel.js`,
        `decke.js`, `durchstanzen.js`, `fachwerkmodell.js`, `mauerwerk.js`,
        `mw_querlasten.js`, `grundbruch.js`, `setzung.js`, `boeschung.js`,
        `bo_hang.js`, `fundament.js` und `erdbeben.js`. Etwa 0.85·f_cd,
        k_d = 0.8, η_t = 1.4, γ_v = 1.25, x_p/h ≤ 0.15 und 435 N/mm² in der
        Querschnittsanalyse, 0.85·x und k·435/f_yd bei der Platte,
        φ_eff = arctan(tan φ'_k / γ_φ) samt Normstelle beim Grundbruch.
        Ändert der Kern eine Zahl, steht in der Hilfe die alte. Schritt 6
        hat diese Sätze übersetzt, aber in der Seite gelassen. Bei der
        Durchsicht des Codes am 2026-12-20 wieder gefunden; der Benutzer
        wollte es hier festgehalten. Empfehlung: wie beim Pfahl
        (`opencivil/pfahl/hilfe.py`) je App eine Tafel im Kern, die Seite
        zeigt sie nur
- [x] 5.10 Einstellungen des Programms: je Tat ein Weg (2026-12-11)
  - [x] Was sich das Programm über die Updates merkt, liest es einmal
        geprüft (`Gemerkt`); welche Fassung sich holen lässt, sagt eine
        Regel für den Knopf und das Holen im Hintergrund (`Lage.holbar`)
        (2026-12-11)
  - [x] Je Tat ein Weg; Stellungen, Erklärungen und Einträge aus dem Kern
        (2026-12-11)

### Phase 6 – Dateien an ihren Nähten

- [x] `bausteine.js` → `maske.js` (2026-12-11)
- [x] `sinnbilder.js` je App (2026-12-11)
- [x] `stahlprofile/tabelle.py` → `zeilen.py` (2026-12-11)
- [x] `analyse.py` → `zeichnung.py` (2026-12-11)
- [x] Die CSS der Bausteine in ein eigenes Blatt (2026-12-11)

### Phase 7 – Programm je System

- [x] 7.1 Betriebssystem als Objekt, mit einer Probe auf GitHub (2026-12-11)
- [ ] **Das Zip für Updates wächst mit dem Code:** 6.6 MB am 2026-12-04, gut
  10 MB am 2026-12-18; die Grenze in `tests/test_paket.py` steht seither auf
  15 MB (Pyodide allein hätte gut 13). Ein Viertel davon ist
  `web/kern/quellen.json` (2.8 MB gepackt): es trägt die Quellen unter
  `opencivil/` ein zweites Mal, für das Pyodide der App «Python». Der Server
  des Programms könnte die Datei aus `opencivil/` selbst liefern, mit
  derselben Funktion der Brücke und derselben Marke – dann käme sie nicht
  mehr ins Zip.

---

## Plan vom 2026-12-04: vier Sprachen, eine App, Datenfassungen

Vom Benutzer am 2026-12-04 freigegeben, mit den Empfehlungen: die Seite im
Netz nur bei einer Freigabe (Zweig `freigabe`), GitHub Actions nur für
Freigaben, auf Englisch nur Startseite, «KI-Agenten» und Übersicht der
Bibliothek, und zuerst Datenfassungen, Freigabe und App, danach die
Sprachen. Ausserdem gilt, was der Plan «selbst festgelegt» nennt, unter
anderem: Dezimalpunkt in jeder Sprache, die deutsche Fassung ist
massgebend, Schlüssel in der Datei bleiben deutsch, Updates zu Beginn
«nur melden», vorerst ohne Signatur, der Haftungsausschluss sagt weiter
«Prototyp».

- [x] 1 Datenfassungen: jede Datei trägt ihre Nummer, alte gehen auf
- [x] 2 Fassungen und Freigabe (`opencivil/fassung.py`, Zweig `freigabe`,
      `.github/workflows/freigabe.yml`)
- [x] 3 Die App für Linux (`opencivil/programm/`, Python mitgeliefert,
      `werkzeug/paket.py`)
- [x] 4 Updates von GitHub (`opencivil/programm/aktualisieren.py`,
      `freigaben.py`)
- [x] 5 Windows und Mac (das Python je System, `opencivil/programm/system.py`,
      `werkzeug/systempaket.py`; am 2026-12-05 grün auf den vier Rechnern
      von GitHub: alle Tests, packen, ausgepackt starten)
- [x] **Fassung 1.0**, freigegeben am 2026-12-05 (`v1.0.0`), die Seite
      im Netz nachgezogen
- [x] **Fassung 1.1**, freigegeben am 2026-12-11 (`v1.1.0`), die Seite
      im Netz nachgezogen
- [x] **Fassung 1.1.1**, freigegeben am 2026-12-11 (`v1.1.1`), zwei
      Korrekturen; die Seite im Netz nachgezogen
- [x] 6 Sprachen: Gerüst und Lexikon
- [x] 7 Oberfläche und Meldungen in vier Sprachen
- [x] 8 Herleitung und Bericht in vier Sprachen → **Fassung 1.2**
- [x] **Fassung 1.2**, freigegeben am 2026-12-17 (`v1.2.0`), die vier
      Sprachen; die Seite im Netz nachgezogen
- [x] **Fassung 1.3**, freigegeben am 2026-12-17 (`v1.3.0`), das
      Balkensystem analytisch; die Seite im Netz nachgezogen
- [x] **Fassung 1.4**, freigegeben am 2026-12-19 (`v1.4.0`), Erddruck,
      Einzel- und Streifenfundamente, der Boden als Material; die Seite
      im Netz nachgezogen
- [x] **Fassung 1.4.1**, freigegeben am 2026-12-21 (`v1.4.1`), an den
      Fundamenten weniger Nachweise und mehr Gewähltes, drei Korrekturen;
      die Seite im Netz nachgezogen
- [ ] 9 Formelsammlung und Dokumentation auf Englisch – vorgesehen für
      Fassung 1.3, die dann anderes brachte
- [ ] 10 Claude live im offenen Fenster – vorgesehen für Fassung 1.4, die
      dann anderes brachte

Fassung 1.1 bringt zuerst den Umbau vom 2026-12-10 und seine
Fehlerkorrekturen, die Sprachen kommen danach (Benutzer, 2026-12-11).

Jeder Download braucht vorher die Erlaubnis des Benutzers, mit Datei,
Quelle und Grösse. Erlaubt (Benutzer, 2026-12-04): Python 3.14.10 für
Linux aus python-build-standalone,
`cpython-3.14.10+20261201-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz`,
36.9 MB, einmal auf diesen Rechner und bei jeder Freigabe auf den
Linux-Rechner von GitHub (`werkzeug/laufzeit.py`). Ebenso erlaubt
(Benutzer, 2026-12-04, für Schritt 5), je einmal auf diesen Rechner und bei
jeder Freigabe auf die Rechner von GitHub – eingetragen in
`werkzeug/laufzeit.py`, auf diesen Rechner geladen am 2026-12-04:

- Windows: `python-3.14.10-embed-amd64.zip` von python.org,
  <https://www.python.org/ftp/python/3.14.10/python-3.14.10-embed-amd64.zip>,
  12.6 MB, SHA-256
  `90905e64a840557d8c1bc4f5b74db3d7ee85e3ffb217611cac1c7813acea4159`;
- Mac mit Apple-Chip:
  `cpython-3.14.10+20261201-aarch64-apple-darwin-install_only_stripped.tar.gz`
  aus python-build-standalone 20261201, 26.9 MB, SHA-256
  `3106ec6408d5b9ebbb759ca09a1206e5191223d571af57de5fb34fe8c30fa703`;
- Mac mit Intel:
  `cpython-3.14.10+20261201-x86_64-apple-darwin-install_only_stripped.tar.gz`,
  ebenda, 27.1 MB, SHA-256
  `644e71fbc22f61118444e0efaa3a20ef1d427c4ebe345916acded7f02f44d8ad`.

Für den Update-Test erlaubt (Benutzer, 2026-12-11), einmal in einen
Ordner im Scratchpad: «OpenCivil-Programm.zip» (6.9 MB) und «SHA256SUMS»
der Freigabe 1.1 von GitHub, geladen vom Programm 1.0 selbst.

- [x] **Wie gross ein Update ist** (Schritt 4): Pyodide kommt nur mit
      dem ganzen Paket, wie Python (Vorschlag vom 2026-12-04, der Benutzer
      hat mit «ok, mach weiter» geantwortet). Das Zip eines Updates hat
      damit 6.6 MB statt 20 MB; das Paket der Kernquellen bleibt darin.

- [x] **Updates einmal gegen GitHub selbst,** nach der ersten Freigabe:
      «Jetzt prüfen», holen, neu starten, zurückwählen. Bis dahin geprüft
      gegen eine nachgebaute Freigabe; dass das Python des Pakets GitHub
      über TLS erreicht und die Liste liest, am 2026-12-04. Am 2026-12-11
      von 1.0 auf 1.1, mit Erlaubnis des Benutzers: alles wie gedacht,
      nur zeigte das Programm vor dem Holen nicht, was neu ist – behoben
      am selben Tag, siehe [[Entwicklung]].

- [ ] **Das Paket für Linux einmal von Hand** (Benutzer): auspacken,
      `./OpenCivil`, im Fenster «Willkommen» beides einschalten, Claude
      Desktop ganz beenden und neu starten. Dann aus dem Menü starten, und
      in Claude Desktop unter Einstellungen → Entwickler steht «opencivil».
      Geprüft ist es nur in leeren Ordnern: ob das Menü von GNOME den
      Eintrag gleich zeigt und ob Claude Desktop einen fremden Eintrag in
      seiner Datei behält, wenn es sie selbst schreibt, zeigt erst der echte
      Rechner.

- [ ] **Die Pakete für Windows und den Mac einmal von Hand** – bis dahin
      geprüft nur von den Rechnern von GitHub, ohne Bildschirm. Solange es
      niemand getan hat, sagt es die Seite der Freigabe
      (`NICHT_VON_HAND` in `werkzeug/freigabe.py`, danach dort löschen).
      Zu sehen ist dabei:
      - die Warnungen beim ersten Start und ihre Knöpfe, wie die Anleitung
        sie nennt (nach Vorgabe, nicht nachgeschlagen): unter Windows
        «Der Computer wurde durch Windows geschützt», «Weitere
        Informationen», «Trotzdem ausführen» und «Möchten Sie diese Datei
        ausführen?»; auf macOS 15 «Fertig», dann unter «Datenschutz &
        Sicherheit» «Dennoch öffnen»;
      - ob «Alle extrahieren» unter Windows die Namen mit Umlauten richtig
        auspackt, etwa die Seiten der Formelsammlung;
      - der Eintrag im Startmenü und im Ordner Programme, mit Zeichen,
        und dass er ohne Konsole und ohne Terminal startet;
      - die Zeile für Claude Code unter Windows in cmd – und ob PowerShell
        das «--» darin verschluckt; dann gehörte das in die Anleitung;
      - Claude Desktop aus dem Microsoft Store: liegen seine Einstellungen
        unter `%LOCALAPPDATA%\Packages\Claude_…`
        (`einrichtung.claude_datei`, nach Vorgabe, nicht nachgeschlagen)?

- [ ] **Dateien von vor dem 2026-11-25 gehen nicht auf** – schon vor den
      Datenfassungen nicht: der Werkstoffsatz gilt seit 2026-11-20 je
      Material (`werkstoffsatz` → `werkstoffsaetze`), die Rechenart seit
      2026-11-25 je Beton (`rechenart` → `rechenarten`). Zwei Umbauten mehr
      im Übergang 0 → 1 öffneten auch sie. Frage an den Benutzer, ob er
      solche Dateien hat. (Den Schalter «Richtungen» der Deckenplatte setzt
      der Übergang seit 2026-12-10 mit einem Satz.)

---

## Fragen an den Benutzer – Plan vom 2026-11-27

Der Benutzer will den Plan vom 2026-11-27 ganz abgearbeitet haben und die
Fragen erst am Schluss mit Claude durchgehen (2026-11-27). Bis dahin
sammeln sie sich hier, je mit dem, was vorläufig gebaut ist.

Am 2026-12-03 durchgegangen: Was der Benutzer entschieden hat, ist gebaut
und steht in [[Entwicklung]]. Die übrigen Einträge bleiben offen, bis er
die Liste gelesen hat (Benutzer, 2026-12-03) – erst dann gelten ihre
Vorschläge.

- [x] **Knicken im Stahlbeton: die Spalten in den Kern?** Kopf und Titel
      eines Knickfalls der Querschnittsanalyse (N_Ed, M_Ed,1, l, l_cr)
      stehen noch in `querschnittsanalyse.js` (`knick`), wie bis
      2026-12-03 die eines Lastfalls. Vorschlag: gleich umziehen wie diese
      (`opencivil/projekt/qa_lastfaelle.py`). Vorläufig unverändert.
      Erledigt (2026-12-03), so gewünscht: `knickspalten` in
      `projekt/eintraege.py` nennt sie, für die Platte und die Analyse –
      beide liefen durch dieselbe Maske. Zwei Titel ändern ein Satzzeichen.
- [ ] **App-Kacheln: kürzere Namen?** In den kleineren Kacheln braucht
      «Querschnittsanalyse» drei Zeilen («Quer-schnitts-analyse»), die
      anderen höchstens zwei. Vorschlag: so lassen, die Reihe ist nur so
      hoch wie nötig. Sonst etwa «Querschnitt». Vorläufig mit Trennstellen.
- [ ] **Seitenleiste: ab welcher Breite neben der Zeichnung?** Die Felder
      eines Werkzeugs stehen rechts der Zeichnung, sobald das Zeichenfenster
      mindestens 640 px breit ist, sonst darunter. Bei einem Bildschirm von
      1366 px ist es in der Mitte nur 465 px breit: die Leiste steht unter
      der Zeichnung, man rollt zu ihr. Neben der Zeichnung steht sie ab
      etwa 1715 px Bildschirmbreite, im Vollbild (bei 1366 px: Zeichnung
      595, Leiste 360 px) oder wenn man die Mitte breiter zieht. Die
      andere Möglichkeit wäre die Regel des Fensters «Knicken und Kippen»:
      die Mitte wird breiter, solange der rechten Tafel 300 px bleiben –
      bei 1366 px stünde die Leiste dann neben der Zeichnung, aber der
      Bericht hätte nur noch 300 statt 519 px. Vorschlag: so lassen, für
      langes Zeichnen das Vollbild. Vorläufig: 640 px.
- [x] **Wasser: «fest» statt «SIA»?** Erledigt (2026-12-03), siehe
      [[Entwicklung]]. Das Wasser bleibt wie eine Normsorte, wie es ist,
      steht aber in keiner Norm. Es heisst darum «Feste Sorte» und trägt
      die Marke «fest», wo Normsorten «SIA» tragen. Entschieden (Benutzer,
      2026-12-03): «fest» bleibt, aber in Blau; rot ist nur «SIA».
- [ ] **Beim Umschalten die Zahl der anderen Stellung übernehmen?** Heute
      behält jede Stellung ihre Zahl. Vorschlag: so lassen, hin und her geht
      nichts verloren; sonst wäre eine früher eingegebene Zahl weg.
      Vorläufig: jede Stellung behält ihre Zahl. Zwei Stellen:
      - Spannglied: wer 4 Litzen ⌀15.7 hat (600 mm²) und auf «Fläche A_p»
        schaltet, sieht dort 150 mm², die Vorgabe, oder was er früher
        eingab – nicht 600 mm².
      - Pfahl (Schritt 6): wer nach einem statischen Versuch η_a «aus der
        Grundlage» hat (1.0) und auf «von Hand» schaltet, sieht dort 0.7,
        die Vorgabe, oder was er früher eingab – nicht 1.0.
- [ ] **Erdbeben: die Tabellen der Herleitung von unten nach oben?** Die
      Listen der Eingabe stehen jetzt von oben nach unten wie das Gebäude
      (Schritt 8), die Tabellen der Herleitung – Gewichte, Steifigkeit,
      Auslenkung, Kräfte – weiter von unten, «1: EG» zuerst. Vorschlag: so
      lassen; die Formeln zählen von unten (z_i = Σ h_j, j ≤ i), und die
      Summen lesen sich von der Einspannung her. Sonst umdrehen wie die
      Eingabe. Vorläufig: von unten.
- [ ] **Erdbeben: «+ Geschoss» über der Liste?** Ein neues Geschoss kommt
      oben dazu, mit Kern und η_EI des obersten; der Knopf steht darum über
      der Liste, wo es erscheint, nicht darunter wie in den anderen Listen.
      Vorschlag: so lassen. Vorläufig: oben.
- [ ] **Erdbeben: mit T₁ von Hand braucht jedes Geschoss einen Kern, sobald
      eines einen hat?** Hat ein Geschoss einen Kern, rechnet das Gebäude
      erst, wenn jedes einen hat – auch mit T₁ von Hand, wo nur der Kern am
      Fuss die Kräfte verteilt. Vorschlag: so lassen; ein Geschoss ohne Kern
      ist meist vergessen, und die Meldung sagt, welches. Sonst genügte mit
      T₁ von Hand der Kern am Fuss. Vorläufig: jedes braucht einen.
- [ ] **Schubfluss: Δx = 10 mm und das Vorzeichen von ΔM?** Gerechnet wird
      v = |F′(M + ΔM) − F′(M)|/Δx mit ΔM = |V|·Δx, im Vorzeichen von M – das
      Moment wächst im Betrag. Gibt es bei M + ΔM keine Gleichgewichtslage,
      gilt M − ΔM. Angegeben ist der Betrag von v. Beispiel Plattenbalken:
      ΔM = 400 kN · 10 mm = 4 kNm, v = 210.9 kN/m; mit Δx = 1 mm ändert
      sich v um weniger als 0.01 %, mit 100 mm um 0.2 %. Vorschlag: so
      lassen. Vorläufig: 10 mm, im Betrag wachsend.
- [ ] **Schubfluss: der Pfeil zeigt zuerst links der Zeichenrichtung?** Wer
      von links nach rechts zeichnet, bekommt den Pfeil nach oben; der
      Schalter «Pfeil» nennt die Richtung im Bild, «nach oben | nach
      unten». Für v spielt die Seite kaum eine Rolle: was der eine Teil
      gewinnt, verliert der andere – nur ein Stab genau auf dem Schnitt
      zählt nie zum abgetrennten Teil. Sie bestimmt, welcher Teil getönt
      ist und welche Fläche A′ dasteht. Vorschlag: so lassen. Vorläufig:
      links.
- [ ] **FEM: höchstens 3000 Knoten** (`KNOTEN_HOECHSTENS`, nach Vorgabe,
      nicht nachgeschlagen): auf der Seite etwa 9 s je Rechnung. Wer die
      Netzweite feiner wählt, liest am Ort, ab welcher Weite die Decke
      rechnet – bei «Kolloquium 4 nach FEM» 0.15 m. Vorschlag: so lassen.
      Vorläufig: 3000.
- [ ] **FEM: die Stütze als Punkt?** Sie hält die Platte nur in ihrer Mitte;
      b_x und b_y rechnen nicht mit. Über ihr wachsen die Momente mit
      feinerem Netz ohne Grenze – der Bericht sagt es in einem Hinweis.
      Anders ginge es mit allen Knoten in b_x × b_y festgehalten; das braucht
      aber ein Netz, das feiner ist als die Stütze. Vorschlag: so lassen.
      Vorläufig: Punkt.
- [ ] **FEM: was nach Vorgabe gebaut ist, nicht nachgeschlagen.** Je mit dem
      Vorschlag «so lassen»:
      - eine Einzellast über l_x × l_y verteilt, wie in der Streifenmethode,
        statt im Punkt;
      - der Steg eines Trägers (b × h_T) wiegt mit, in beiden Verfahren,
        wenn der Lastfall das Eigengewicht hat;
      - eine Last geht an die Ecken ihres Dreiecks, als wäre w dort linear;
      - die Kraft längs eines Linienlagers mit den Nachbarn ausgeglichen
        (1-2-1), an Enden, Ecken und Stössen im Punkt;
      - ein Träger auf der Fuge zweier Platten nimmt h der ersten;
      - Zonen gelten nur in der Streifenmethode; in der FEM sagt es eine
        graue Meldung.
- [ ] **Fachwerkmodell: das Lagerzeichen immer unter dem Punkt?** Ein
      Lager fest in x und y oder nur in y steht mit seinem Dreieck unter
      dem Punkt, eines nur in x links davon – auch wo es oben an der
      Scheibe hängt; dann liegt das Zeichen auf ihr. Vorschlag: so lassen,
      später nach aussen drehen, wo kein Material ist. Vorläufig: unten,
      nur in x links.
- [ ] **Fachwerkmodell: die Suche von selbst starten?** Heute sucht sie nur
      auf Knopfdruck, «Fachwerk suchen» im Fenster «Verfahren»; nach einer
      Änderung sagt die Kachel grau «neu zu suchen». Auf der Seite dauerte
      die Suche für die Wandscheibe mit Türe am 2026-11-27 4.5 s bei
      h = 0.55 m und 40 s bei 0.25 m, seit dem 2026-11-28 eher weniger;
      von selbst liefe sie nach jedem Verschieben eines Knotens an.
      Vorschlag: so lassen. Vorläufig: auf Knopfdruck.
- [ ] **Fachwerkmodell: unter gleich leichten Fachwerken das mit den
      wenigsten Stäben?** Tragen zwei Wege gleich leicht – etwa zwei
      Diagonalen –, endet die Optimierung in ihrer Mitte: beide mit halber
      Kraft. Danach fallen die Stäbe unter N_min der grössten Kraft weg
      (Vorgabe 1 %), und das Gleichgewicht wird ohne sie neu gesucht; was
      darüber liegt, bleibt. Bei h = 0.4 m sind es so 116 statt 119 Stäbe,
      gleich leicht. Ein Schritt am Schluss, der unter den gleich leichten
      eines mit wenigen Stäben wählt, wäre eigene Arbeit. Ein höheres
      N_min hilft nur, wo das Gleichgewicht ohne die dünnen Stäbe aufgeht;
      sonst halbiert die Suche die Schwelle, bis es aufgeht, und ein grauer
      Hinweis sagt, dass dünne bleiben. Bei h = 0.4 m geben N_min = 1, 5
      und 10 % dieselben 116 Stäbe: ohne die Stäbe unter 0.5 % der
      grössten Kraft blieben 0.9 % der grössten Last offen (gemessen
      2026-12-18, mit dem Raster durch Lager, Lasten und Ecken). Vorschlag:
      so lassen. Vorläufig: so.
- [x] **Fachwerkmodell: der graue Hinweis zu den dünnen Stäben wie ein
      Fehler?** Er lautete «Ohne die Stäbe unter der kleinsten Stabkraft
      ginge das Gleichgewicht nicht auf – sie bleiben.» Das Fachwerk ist
      dabei im Gleichgewicht; die Suche hat nur die Schwelle gesenkt, bis
      es ohne die übrigen dünnen Stäbe aufging. Der Satz enthielt aber
      «Gleichgewicht … nicht auf» wie die rote Meldung, wenn eine Last
      offen bleibt, und liess sich mit ihr verwechseln – gemeldet wurde am
      2026-12-17 «kein Knotengleichgewicht». **Umgeschrieben (Benutzer,
      2026-12-19):** «Einige Stäbe unter der kleinsten Stabkraft bleiben:
      ohne sie trüge das Fachwerk nicht alle Lasten.» Die Übersetzungen
      dazu sind neu geschrieben, nicht nachgezogen.
- [ ] **Fachwerkmodell: mit «Zug nur waagrecht und senkrecht» im feinen
      Raster viele Bänder?** Die Konsole 1 × 2 m hat mit dem Schalter im
      Raster von 1 m 7 Stäbe (V = 400 kNm), bei 0.5 m 14 (375 kNm), bei
      0.25 m 39 (372.5 kNm): der Zug verteilt sich auf viele dünne Bänder,
      wie eine verteilte Bewehrung. Das ist das Optimum dieser Aufgabe;
      ohne die dünnen Bänder geht das Gleichgewicht nicht auf, auch ein
      höheres N_min räumt nicht auf. Vorschlag: so lassen; für ein Modell
      zum Lesen das gröbere Raster. Vorläufig: so.
- [ ] **Fachwerkmodell: was nach Vorgabe gebaut ist, nicht nachgeschlagen.**
      Je mit dem Vorschlag «so lassen»:
      - die Rasterweite h = 0.5 m;
      - waagrecht oder senkrecht heisst bis auf 10⁻⁹ der Länge, also nur
        Rundung;
      - die Linien des Rasters: alle h ab der Ecke unten links des
        Rechtecks um die Scheiben, dazu je eine waagrechte und eine
        senkrechte durch jedes Lager, jede Last und jede Ecke an einem
        waagrechten oder senkrechten Rand; eine Ecke zwischen zwei schrägen
        Rändern ist ein Knoten ohne Linien (seit 2026-12-18);
      - höchstens 600 Knoten; ein Raster mit mehr als 200 000 Punkten im
        Rechteck um die Scheibe wird gar nicht erst gelegt; sind es zu
        viele, schlägt die Meldung die feinste Rasterweite auf 5 cm vor, die
        passt, gesucht ab der Weite, die die Fläche der Scheiben gibt;
      - die erste Runde nur mit Stäben bis 1.5 h;
      - w_Z = 1, Zug zählt wie Druck, wählbar von 0.1 bis 10; N_min = 1 %
        der grössten Kraft, wählbar von 0 bis 50 %;
      - geht das Gleichgewicht ohne die dünnen Stäbe nicht auf, halbiert
        die Nachbearbeitung die Schwelle, höchstens 30-mal und nur in der
        letzten Runde – in jeder Runde dauerte die Suche bei 0.5 m 5 statt
        2 s;
      - zwei Stäbe in einer Flucht durch einen Knoten ohne Last und Lager
        werden einer;
      - die Optimierung: Genauigkeit 10⁻⁸, höchstens 100 Schritte, je
        Schritt 99.5 % des Wegs zum Rand; offen bleiben darf vom
        Gleichgewicht 10⁻⁶ der grössten Last, und ein Rest kostet das
        Tausendfache dessen, was die Last über die Diagonale der Scheibe zu
        tragen kostete.
- [ ] **SIMP: das Fachwerk schwerer als das der Ground Structure?** Die
      Wandscheibe mit Türe hat mit der Ground Structure V = 6985 kNm im
      Raster von 1 m und 6787 kNm bei 0.5 m. Aus der Form von SIMP kommen
      bei der Netzweite 0.1 m 7030 kNm (34 Stäbe), bei 0.2 m 7566 kNm
      (20 Stäbe) und bei 0.15 m 8194 kNm (24 Stäbe), gemessen 2026-12-18.
      Bis 2026-12-17, ohne die Ecken als Knoten, waren es 7836, 8706 und
      11 970 kNm: bei 0.15 m blieb an der Ecke über der Türe ein kleines
      Dreieck stehen. Die Form ist die
      steifste, nicht die mit dem kleinsten V; das Fachwerk folgt ihr und
      nimmt einen Stab neben ihr nur, wo es ohne nicht geht. Vorschlag: so
      lassen – SIMP zeigt, wie die steife Scheibe trägt, die Ground
      Structure das leichteste Fachwerk; wer beides sehen will, kopiert
      das Modell. Vorläufig: so.
- [ ] **SIMP: die Netzweite 0.2 m als Vorgabe?** Gemessen an der
      Wandscheibe mit Türe, 6 × 3 m:
      - bei 0.2 m 406 Elemente und 93 Schritte: auf der Seite 8 s, ohne
        Browser 3 s;
      - bei 0.1 m 1580 Elemente und 114 Schritte: auf der Seite 89 s, ohne
        Browser 36 s; auf einem Handy länger (nicht gemessen).
      Feiner wird das Fachwerk leichter, 7030 statt 7566 kNm (oben). Eine
      Wand von 10 × 5 m hätte bei 0.1 m 5000 Elemente, mehr als die 2500,
      die das Werkzeug rechnet; bei 0.2 m sind es 1250. Die Form wächst im
      Bild sichtbar, und «Anhalten» liest das Fachwerk jederzeit aus ihr.
      Vorschlag: 0.2 m; wer es feiner will, stellt 0.1 m. Vorläufig: 0.2 m.
      Wohin die Zeit geht (gemessen am 2026-12-03): Ein Schritt bei 0.2 m
      dauert ohne Browser 24 ms. Gut die Hälfte davon braucht die Zerlegung
      der Steifigkeitsmatrix (`Zerlegung` in `stabwerk/matrix.py`). Einen
      einfachen Weg, sie ohne fremde Pakete schneller zu machen, gibt es
      nicht; kürzer würde es nur mit weniger Schritten.
- [ ] **SIMP: «Zug nur waagrecht und senkrecht» nur bei der Ground
      Structure?** Die Form kennt keine Richtung des Zugs. Bei SIMP fehlt
      der Schalter; war er an, sagt ein grauer Satz, dass er nur bei der
      Ground Structure gilt. Man könnte beim Fachwerk aus der Form die
      geneigten Stäbe auf Druck beschränken – nur folgen sie dann der Form
      nicht mehr, und oft ginge das Gleichgewicht nicht auf. Vorschlag: so
      lassen. Vorläufig: so.
- [ ] **SIMP: wie das Werkzeug die Form liest – anders als die Quelle.**
      Xia, Langelaar & Hendriks (2020) verbinden die Knoten längs der
      Mittellinien. Das allein war oft beweglich oder schwer: eine
      gebogene Strebe wurde eine Gerade quer durch die Scheibe. Darum:
      - eine Linie, die mehr als 1.5 Netzweiten von der Geraden abbiegt,
        bekommt dort einen Knoten (Douglas & Peucker);
      - Äste, die frei enden, fallen weg, ebenso, was an keinem Lager und
        keiner Last hängt;
      - ein Stab weniger als 10° schief zur Senkrechten oder Waagrechten
        durch ein Lager oder eine Last wird genau so gerückt;
      - jede Ecke von Umriss und Loch ist ein Knoten, auch wo die Form
        keinen zeigt: sonst fand das Fachwerk um die Türe oft keinen Weg
        (seit 2026-12-18);
      - jedes Paar von Knoten ist ein möglicher Stab, wenn er im Material
        liegt; neben der Form kostet er bis zum Zehnfachen.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **SIMP: was nach Vorgabe gebaut ist, nicht nachgeschlagen.** Aus der
      Quelle (Andreassen et al. 2011) sind E_min = 10⁻⁹, p = 3, der Filter
      bis 1.5 Netzweiten, die Änderung von höchstens 0.2 je Schritt, die
      Halbierung bis 10⁻³ und das Ende bei einer Änderung unter 0.01; aus
      Xia et al. (2020) die Schwelle 0.5 und die 5 %. Nach Vorgabe, je mit
      dem Vorschlag «so lassen»:
      - ν = 0.2 wie für Beton, die Quelle nimmt 0.3;
      - höchstens 200 Schritte und 2500 Elemente;
      - je Anfrage der Seite eine Sekunde Schritte;
      - ein Lager und eine Last gehen an die nächste Ecke eines Elements;
      - Netzweite 0.2 m und Anteil Material 30 %, wählbar von 5 bis 80 %;
      - beim Lesen der Form 1.5 Netzweiten, 10°, das Zehnfache, das
        Wegfallen freier Äste, die Paare und die Ecken (oben).
- [ ] **Aus dem Balkensystem: Kombinationen des Gebrauchs?** Eine
      Kombination des Systems hat keine Art. Jede wird Lastfall der
      Tragsicherheit, und die Analyse leitet daraus ihre häufigen und
      quasi-ständigen ab wie aus den eigenen – auch aus einer Kombination,
      die im System schon quasi-ständig gemeint ist. Vorschlag: so lassen;
      später bekommt eine Kombination des Systems eine Art [Tragsicherheit |
      häufig | quasi-ständig] und geht nur in ihre Nachweise. Vorläufig:
      jede als Tragsicherheit.
- [ ] **Aus dem Balkensystem: System und Analyse lassen sich nicht
      löschen?** Nimmt eine Analyse die Stellen eines Systems, zeigt sie auf
      es; ist sie zugleich Querschnitt eines seiner Stäbe, zeigt auch das
      System auf sie. Dann lässt sich keines löschen, bis man eine
      Verbindung löst, etwa in der Kachel das System auf «– wählen –»
      zurückstellt. Vorschlag: so lassen; die Meldung beim Löschen sagt,
      wer zeigt («„Träger" wird gebraucht von: …»). Vorläufig: so.
- [ ] **Aus dem Balkensystem: was nach Vorgabe gebaut ist, nicht
      nachgeschlagen.** Je mit dem Vorschlag «so lassen»:
      - die Vorzeichen: der Querschnitt vom Anfang des Stabs her gesehen,
        M_z und V_y umgekehrt;
      - V_z und V_y je ein Kriterium, nicht die Resultierende;
      - unter 0.001 N oder Nm gilt eine Schnittgrösse als null;
      - nur die Kombinationen, nicht die einzelnen Lastfälle des Systems;
      - bei gleichen Werten die vorderste Stelle des ersten Stabs; ist der
        Extremwert an einem Sprung auf beiden Seiten, beide.
- [ ] **Plattenbereiche: die Eckenregel an den Stufen.** Von einem Schnitt
      an einer Stufe zählt nur, was höchstens 1.5·d_v von einer Ecke
      entfernt liegt, wie um eine grosse Stütze (Figur 23a): zur Stütze hin
      von den Ecken des Bereichs, auf der Gegenseite von den Ecken des
      Schnitts selbst. Auf der Gegenseite ist das streng. Beispiel: Stütze
      400 × 400 mm, Platte 240 mm, Bereich 1200 × 1200 mm mit 320 mm. Um die
      Stütze trägt sie 335.4 kN, an der Stufe 290.1 kN – die Stufe ist
      massgebend. Ohne die Regel zählte der ganze Schnitt innen, denn
      gestützt ist die Platte nur an der Stütze, und die Stütze wäre
      massgebend. Nach Vorgabe, nicht nachgeschlagen. Vorschlag: so lassen,
      es liegt auf der sicheren Seite. Vorläufig: so.
- [ ] **Plattenbereiche: wann an der Stütze d des Bereichs gilt.** Ist ein
      Bereich auf der Gegenseite dicker, gilt sein d an der Stütze nur, wenn
      er weiter als sein d_v über die Stütze hinausreicht. Sonst endete der
      Riss jenseits der Stufe, wo die Zugbewehrung höher liegt, und es gilt
      d der Platte. Beispiel: Stütze 400 × 400 mm, Bereich 800 × 800 mm mit
      320 mm in einer Platte von 240 mm – er reicht 200 mm über die Stütze
      hinaus, d_v im Bereich ist 274 mm: an der Stütze gilt d = 194 mm der
      Platte. Dieselbe Regel gilt an jeder Stufe zur Stütze hin. Nach
      Vorgabe, nicht nachgeschlagen. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Plattenbereiche: ψ mit dem kleinsten d um die Stütze.** Gewählt
      war «ψ aus der Grundplatte, das Konservative». Gebaut ist: ψ rechnet
      mit der kleinsten statischen Höhe der Platte und der Bereiche, die die
      Stütze umschliessen. Meist ist das die Platte; ist ein Bereich um die
      Stütze dünner, ist es seine – mit ihr dreht sich die Platte mehr, das
      bleibt auf der sicheren Seite. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Plattenbereiche: die Kennzahl, wenn eine Stufe massgebend ist.**
      Die Kennzahl «Durchstanzwiderstand am Schnittpunkt» ist die Querkraft
      im Schnitt um die Stütze bei der grössten Stützenkraft, bei der jeder
      Schnitt hält. Ist eine Stufe massgebend, ist sie kleiner als V_Rd,c um
      die Stütze, im Beispiel oben 290.1 statt 335.4 kN, und die Herleitung
      sagt, an welcher Stufe es liegt. So bleibt sie mit V_d eines Nachweises
      vergleichbar. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Plattenbereiche: die Dicke eines neuen Bereichs.** Ein neuer
      Bereich hat h = 360 mm, gleich wie dick die Platte ist; die Seite
      zeigt es im Feld, bevor man zeichnet. Vorschlag: so lassen. Sonst
      etwa die Dicke der Platte plus 80 mm, die der Kern vorgäbe.
      Vorläufig: 360 mm.
- [ ] **Bereich neben der Stütze: wie der Schnitt durch verschiedene
      Dicken gesucht wird.** Die Norm verlangt, jeden möglichen Schnitt zu
      rechnen (4.3.6.2.7), sagt aber nicht, wie. Beispiel: Stütze
      400 × 400 mm, Platte 240 mm, 100 mm neben der Stütze ein Streifen mit
      180 mm – um die Stütze 275.4 kN, durch den Streifen 269.2 kN. Nach
      Vorgabe, nicht nachgeschlagen, je mit dem Vorschlag «so lassen»:
      - 72 Strahlen von der Stützenachse, je 5°, bis 4·d der Platte über
        die Stütze und die Bereiche um sie hinaus, abgetastet alle 0.1·d
        des dünnsten Teils; weiter draussen geht ein Bereich nicht in die
        Schnitte ohne Durchstanzbewehrung ein, ein Hinweis sagt es – in den
        äusseren Schnitt der Leisten geht er ein;
      - der Schnitt hält an jeder Stelle 0.5·d_v ihres d von der Stütze und
        von jedem Bereich, der auf der Druckseite weiter vorsteht;
      - in einen dünneren Bereich darf er gleich an dessen Rand, wo dort
        schon das kleinere d zählt – das ist streng, an der Stufe in
        Schritt 13b lag der Schnitt 0.5·d_v daneben;
      - von der Stütze zählt nur, was höchstens 1.5·d_v ihres d von ihren
        Ecken liegt, mit d der Stelle; an Ecken der Bereiche zählt alles;
      - gesucht wird mit k_e der Stütze, der gefundene Schnitt rechnet mit
        seinem eigenen; die Schatten der Aussparungen nimmt die Suche vom
        Schnitt um die Stütze, die genaue Rechnung von ihm selbst;
      - ein Schnitt mit überall demselben d fällt weg, und ohne Last gibt
        es keinen (ψ hängt von ihr ab) – die Kennzahl sucht ihn trotzdem;
      - der Schnitt um die Stütze und die an den Stufen rechnen weiter mit
        einem d, auch wo ein Bereich daneben in sie reicht.
      Vorläufig: so.
- [ ] **Schnitt durch verschiedene Dicken: blau.** Im Grundriss steht er
      blau, nicht orange wie im Plan – orange ist schon der äussere Schnitt
      der Leisten. Vorschlag: so lassen. Vorläufig: blau.
- [ ] **Leisten im Stützenkopf: ψ in Gleichung (69).** Im Plan stand für
      (69) das ψ des Bereichs, je Formel das Ungünstigere. Gebaut ist:
      (69) rechnet mit demselben ψ wie V_Rd,c – ψ ist die Drehung der
      Platte um die Stütze, eine Zahl –, d ist das an der Stütze. Beispiel:
      Kopf 1200 × 1200 mm mit 320 mm in einer Platte von 240 mm,
      Spannweite 2.5 m, V_d = 800 kN: σ_sd = 364 N/mm²; mit ψ aus dem d
      des Kopfs wären es 258 N/mm². Bei 7 m Spannweite erreicht σ_sd mit
      beiden f_yd. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Leisten mit Plattenbereichen: wo sie liegen.** Sie stehen im
      innersten Bereich um die Stütze, so hoch, wie er dick ist, und
      bleiben c_nom vor seiner Stufe; aus jedem anderen Bereich bleiben sie
      draussen, auch mit c_nom – wie bei einer Aussparung. Beispiel: im
      Kopf 1200 × 1200 mm mit 320 mm sind die Anker 255 mm hoch statt
      175 mm in der Platte; neben einem dünneren Streifen 100 mm vor der
      Stütze fällt die Leiste zum Streifen hin weg. Nach Vorgabe, nicht
      nachgeschlagen. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Leisten mit Plattenbereichen: der äussere Schnitt je Stelle.**
      Jedes Stück des äusseren Schnitts trägt mit k_r und
      d_v,out = d − c_v seiner Stelle, auch wo dort keine Leisten stehen
      (Benutzer, 2026-12-03). Selbst festgelegt, nach Vorgabe, nicht
      nachgeschlagen:
      - wo der Schnitt liegt und was nach Figur 26 von einer Geraden
        zählt, rechnet mit d_v,out der Leisten, d an der Stütze − c_v;
      - k_e gilt für den ganzen Schnitt;
      - massgebend bleibt der kürzeste Schnitt, auch wo ein längerer durch
        dünnere Stellen weniger trüge;
      - auch Bereiche weiter als 4·d draussen gehen ein.
      Beispiel: Kopf 900 × 900 mm mit 320 mm, Platte 240 mm,
      V_d = 400 kN – der Schnitt liegt ganz in der Platte und trägt 389.1
      statt 448.3 kN. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mit Plattenbereichen kein Stahlpilz.** Reicht die erste
      Druckdiagonale mit Leisten nicht, sucht das Werkzeug mit Bereichen
      keinen Pilz; ein Hinweis sagt es. Der Pilz rechnet mit der Dicke der
      Platte und kennt keine Stufen. Vorschlag: so lassen, bis jemand
      einen Pilz in einem Stützenkopf braucht. Vorläufig: so.
- [ ] **Leisten an der Stufe: wie sie stehen.** Hält der Schnitt an der
      Stufe eines Kopfs nicht, setzen eigene Leisten am Rand des Bereichs
      an wie an einer Stütze: der Kopf ist ihre gestützte Fläche, sie sind
      so hoch, wie die Platte jenseits dick ist, und es gelten die Werte
      des Schnitts an der Stufe, ψ der Stütze und k_sys wie an der Stütze.
      Beispiel: Kopf 1200 × 1200 mm mit 320 mm, Platte 240 mm,
      V_d = 400 kN – 24 ancoPLUS DX3-0175 um den Kopf, 175 mm hoch. Nach
      Vorgabe, nicht nachgeschlagen. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Keine eigenen Leisten auf der Gegenseite und durch verschiedene
      Dicken.** Dort liegt der Schnitt im Bereich oder läuft an keiner
      Stufe entlang, an der eine Leiste ansetzen könnte; ein Hinweis sagt,
      dass das Werkzeug dort keine vorschlägt. Vorschlag: so lassen, bis
      jemand es braucht. Vorläufig: so.
- [x] **Ein Feld fragt den Kern: auch anderswo?** Seit 2026-12-03 fragen
      die Dicken des Durchstanzens – die der Platte und die eines Bereichs
      – den Kern, bevor sie eine Zahl nehmen, und weisen eine zu dünne
      Platte ab (`fragt` am Feld, Dienst `eintrag_pruefen`). Dieselbe Frage
      könnten dort c und die Durchmesser stellen, ebenso die Dicke einer
      Platte in der App «Platten», die ihre Überdeckungen fassen muss. Die
      Dicke für den nächsten Bereich fragt nicht: einen Bereich gibt es da
      noch nicht. Vorschlag: so lassen, bis es jemand vermisst. Vorläufig:
      so. Entschieden (2026-12-03): so lassen, bis es jemand vermisst
      (Benutzer: «Nur die Knickfälle»).
- [x] **Rot, was falsch ist: die übrigen Regeln.** Seit 2026-12-03 kann
      ein Fehler sagen, dass sich der Eintrag widerspricht und nicht nur
      etwas fehlt (`ProjektFehler(…, falsch=True)`); dann steht «Nichts zu
      rechnen» hervorgehoben statt grau. So gekennzeichnet sind bisher ein
      Material der falschen Art, die zu dünne Platte (Platte und
      Durchstanzen) und die Bereiche des Durchstanzens. Die übrigen Regeln,
      die einen Widerspruch melden – etwa zwei gleich benannte Materialien
      oder α_min über α_max aus einer Datei –, stehen noch grau. Je Regel
      ein Wort im Code; welche falsch sind, wäre einmal durchzugehen. Auch
      die Kopfzeile oben rechts sagt bei einem falschen Bauteil noch
      «einem Bauteil fehlt noch etwas».
      Erledigt (2026-12-03), so gewünscht: jede Regel sagt es. Falsch, rot,
      ist ein Eintrag, wo man ändern muss, was dasteht – eine Zahl
      ausserhalb ihres Bereichs, α_min über α_max, zwei gleiche Fallnamen,
      L kleiner als b, η_a über dem Grenzwert, Stäbe ohne Platz, eine
      Zeichnung, die sich kreuzt, ein Kern mit zwei Betonen. Es fehlt,
      grau, wo man ergänzt – ein Name, eine Zahl, eine Wahl, eine Schicht.
      Die Kopfzeile sagt rot «ein Bauteil ist falsch», neben «einem
      Bauteil fehlt noch etwas». Zwei gleich benannte Materialien standen
      nie grau: sie halten das ganze Projekt an, rot (nächster Punkt).
- [x] **Zwei gleich benannte Materialien: die Meldung nennt Kennungen.**
      Heissen zwei Materialien gleich – nur aus einer Datei möglich, das
      Namensfeld weist es ab –, hält das ganze Projekt an: «Der Name 'Mein
      Beton' ist zweimal vergeben (b77 und b78). …». «b77» und «b78» sind
      Kennungen, die der Benutzer nirgends sieht (`Projekt.regeln` in
      `projekt/projekt.py`). Vorschlag: die Klammer weglassen; und
      vielleicht nur die beiden Materialien anhalten, rot, statt das ganze
      Projekt. Gesehen am 2026-12-03.
      Erledigt (2026-12-03), so gewünscht: «Der Name «Mein Beton» ist
      zweimal vergeben. …», ohne Klammer. Das ganze Projekt hält weiter an.
- [ ] **Mauerwerk: die Dichte je Sorte.** Für das Eigengewicht nimmt jede
      Sorte eine Zeile der SIA 261:2020, Anhang A, Tabelle 28 – die der
      gelochten Steine ihrer Art: Backstein 13, Zementstein und
      Kalksandstein 18, Porenbeton 7 (MP) und 6 kN/m³ (MPL).
      Leichtsteine haben dort keine eigene Zeile und nehmen die ihrer Art –
      ein Leichtbackstein wiegt also wie ein Backstein. Nach Vorgabe, nicht
      nachgeschlagen. Vorschlag: so lassen; wer es genauer weiss, legt ein
      eigenes Mauerwerk mit seiner Dichte an. Vorläufig: so.
- [ ] **Mauerwerk: Porenbeton kriecht wie Kalksandstein.** Tabelle 2 der
      SIA 266 nennt den Endkriechwert für gebrannte, zementgebundene und
      hydrothermisch gebundene Steine; Porenbeton steht nicht dabei. Er
      härtet im Dampf wie Kalksandstein und bekommt darum dessen φ = 1.5.
      Nach Vorgabe. Vorschlag: so lassen. Vorläufig: φ = 1.5.
- [ ] **Mauerwerk: die üblichen Dicken.** Der Schalter unter der Dicke
      bietet je Sorte die Masse an, in denen die Steine meist gehandelt
      werden, etwa Kalksandstein 100, 120, 150, 175, 200 und 250 mm;
      Porenbeton bis 365 mm. Eine andere Dicke rechnet gleich, ein grauer
      Hinweis sagt nur, dass sie unüblich ist – etwa 180 mm. Die Norm nennt
      keine solche Liste. Vorschlag: die Listen mit dem vergleichen, was du
      auf Baustellen siehst. Vorläufig: so.
- [ ] **Mauerwerk: nur rechteckige Wände.** Eine Wand mit schräger Krone,
      etwa ein Giebel, steht rot: «… rechnet das Werkzeug noch nicht». Ihre
      Pfeiler wären verschieden hoch. Vorschlag: so lassen, bis du einen
      Giebel brauchst. Vorläufig: nur Rechtecke.
- [ ] **Mauerwerk: «nicht vollfugig».** Der Schalter der Stossfugen heisst
      [nicht vollfugig | vollfugig]; Tabelle 7 nennt nur die zweite Zeile
      eigens. «Knirsch» wäre enger: ganz ohne Mörtel in der Stossfuge.
      Vorschlag: so lassen. Vorläufig: «nicht vollfugig».
- [ ] **Mauerwerk im neuen Projekt.** Ein neues Projekt hat neu auch das
      Mauerwerk MB, wie es je Materialart eine Sorte hat; so rechnet die
      erste Wand gleich. Vorschlag: so lassen. Vorläufig: mit MB.
- [ ] **Zur Kenntnis – der Plan war ungenau:** In MBL, MCL und MPL steht
      das L für Leichtsteine (SIA 266:2015, 3.1.1.1), nicht für
      Leichtmörtel, wie der Plan schrieb. Gebaut nach der Norm.
- [ ] **Mauerwerk: Knicken bei grosser Ausmitte.** Das Werkzeug rechnet
      k_N selbst nach Figur 3 und 4 der SIA 266 und trifft so die Kurven
      der Figur 5 bis e/t = 0.30 auf 0.006. Die Kurve e/t = 0.35 liegt
      dagegen fast doppelt so hoch: bei h/t = 12 zeigt Figur 5 k_N = 0.155,
      die Rechnung gibt 0.089. Vermutlich lässt Figur 5 die Wand dort, wo
      die Ausmitte 0.375 t erreicht, als Gelenk weiterdrehen (4.3.1.1); das
      Werkzeug hört dort auf. Vorschlag: so lassen – es liegt auf der
      sicheren Seite, und so grosse Ausmitten sind selten. Sonst das Gelenk
      mitrechnen. Vorläufig: nach Figur 3 und 4.
- [ ] **Mauerwerk: drei Annahmen beim Knicken**, alle nach Vorgabe, nicht
      nachgeschlagen:
      - B_yd = E_xd · I_y wie in Gl. (8), ohne den Faktor √(1 − N/(2 A f))
        der Figur 3: nur so treffen die Kurven der Figur 5, mit ihm lägen
        sie bis 20 % tiefer.
      - Die Normalkraft gilt über die ganze Höhe so gross wie am Fuss, samt
        dem ganzen Eigengewicht: auf der sicheren Seite.
      - Am Kopf greift sie mit der Ausmitte der Lasten an, ohne das
        Eigengewicht: eine Decke 20 mm neben der Mitte gibt 20 mm, wie viel
        die Wand auch wiegt. Zuerst teilte das Werkzeug durch die Normalkraft
        am Fuss; das machte im Beispiel 18 mm daraus und lag nicht sicher.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: wie die Lasten zu den Pfeilern kommen.** Die Norm regelt
      das nicht; das Werkzeug rechnet nach Vorgabe:
      - was über einem Pfeiler liegt, trägt er; was über einem
        Sturzauflager liegt, ganz dieses; was über der Öffnung liegt,
        teilt der Sturz als einfacher Balken zwischen den Mitten seiner
        Auflager. Beispiel: Türe 1 m, Auflager je 150 mm, oben 10 kN/m –
        jedes Auflager trägt 1.5 + 5 = 6.5 kN;
      - eine Brüstung unter einem Fenster geht neben den Pfeilern in den
        Fuss;
      - die Ausmitte einer Last wirkt am Kopf der Pfeiler, die sie tragen,
        auch wenn sie über einen Sturz zu ihnen kommt;
      - Linienlasten nur waagrecht, eine schräge steht rot;
      - e ist positiv zur Seite, von der man die Ansicht sieht, wie e_u am
        Fuss.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: k_m = 1 unter den Stürzen.** Die Teilflächenpressung nach
      Gl. (4) dürfte bis 1.5 steigen, wenn die gedrückte Fläche kleiner ist
      als die verteilende. Das Werkzeug nimmt den Sturz so breit wie die
      Wand und das Auflager am Rand der Öffnung: dann sind beide gleich,
      und k_m = 1 (nach Vorgabe). Beispiel MK im Verband, 150 · 175 mm:
      R_Rd = 2.98 N/mm² · 26 250 mm² = 78.1 kN. Vorschlag: so lassen; ein
      schmalerer Sturz bekäme später ein eigenes Feld. Vorläufig: k_m = 1.
- [ ] **Mauerwerk: die Verdrehung der Decke rechnet das Werkzeug nicht.**
      Eine Decke, die sich über der Wand dreht, zwingt ihr eine Verdrehung
      auf (4.3.1.3, 4.3.1.4); teilweise eingebundene Decken haben eine
      eigene Regel (4.3.1.5, Gl. (12), Figur 6). Beides fehlt: man gibt die
      Ausmitte e der Last von Hand. Auch den einfachen Nachweis nach
      Gl. (7) bis (10) rechnet es nicht, nur den erweiterten nach Theorie
      2. Ordnung, der immer gilt. Vorschlag: so lassen, bis du die
      Deckenverdrehung brauchst. Vorläufig: so.
- [ ] **Mauerwerk: die Wand als Scheibe.** Wie waagrechte Lasten zu den
      Pfeilern kommen, regelt die Norm nicht; das Werkzeug rechnet nach
      Vorgabe:
      - über der höchsten Öffnung ist die Wand starr, dort greifen die
        waagrechten Lasten an; tiefer steht eine rot;
      - jeder Pfeiler ist am Fuss eingespannt und am oberen Rand der
        höchsten Öffnung neben ihm an den starren Teil angeschlossen; eine
        Brüstung zählt nicht;
      - ein Pfeiler wirkt ungerissen, mit E_xd · I, G_d · A / 1.2 und
        E_xd · A;
      - waagrecht schieben nur Punktlasten, mit H; eine Decke, die Wind
        abgibt, setzt man als Punktlast an die Krone;
      - die Normalkraft aus dem Kippen wirkt am Kopf wie am Fuss, mittig
        quer zur Wand: im entlasteten P1 des Prüfprojekts wird die
        Ausmitte am Kopf so aus 20 mm 24 mm, in einem gedrückten Pfeiler
        kleiner.
      Beispiel: zwei Pfeiler, je 1 m breit und 2 m hoch, 3 m auseinander,
      H = 100 kN – je 50 kN Querkraft, am Fuss je 51.8 kNm, dazu ±32.1 kN.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: das Moment der lotrechten Lasten in der Wandebene.**
      Eine Last steht nicht immer über der Mitte des Pfeilers, der sie
      trägt: der Sturz einer Türe legt sein Auflager an den Rand. Das
      Moment aller dieser Lasten um die Mitten, M_v, verteilt der starre
      Teil nach b³ auf die Pfeiler; ihre Normalkräfte aus dem Lastabtrag
      bleiben. Zuerst zählte es je Pfeiler für sich: in einer Probe kam der
      erste Pfeiler mit dem Türsturz an seinem Rand so auf l_2 = 239 statt
      800 mm und verfehlte den Schub (0.79); jetzt erfüllt er ihn (1.63).
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: Schub bei ausmittiger Normalkraft.** Steht die
      Normalkraft quer zur Wand ausmittig, nennt die Norm Gl. (18) mit dem
      Beiwert k_V der Figur 9 und der Dicke t_nom (4.3.3.1). Das Werkzeug
      rechnet stattdessen die Druckstrebe nach Gl. (13) mit t_nom statt t_w;
      e_z ist die grösste Ausmitte der verformten Wand unter N_xd. Den
      erweiterten Nachweis nach 4.3.2.3 rechnet es nicht. Vorschlag: so
      lassen; Figur 9 käme in einem eigenen Schritt. Vorläufig: so.
- [ ] **Mauerwerk: was am Kopf nach Vorgabe gilt.** Seit 2026-12-03
      prüfen Schub, Gleiten und Randdehnung Fuss und Kopf – die
      Randdehnung auf Wunsch des Benutzers vom selben Tag, obwohl Gl. (23)
      nur den Fuss nennt. Drei Regeln dazu stehen nicht in der Norm: Am
      Kopf zählt, was von oben in den Pfeiler geht – was der Sturz einer
      tieferen Öffnung abgibt, kommt erst darunter dazu. Gl. (17) nimmt
      die kürzere gedrückte Länge der beiden Enden, mit N_xd am Fuss. Eine
      Wand ohne Öffnung rechnet eine waagrechte Last unter der Krone am
      Kopf, als griffe sie dort an: 10 kN auf 1.2 m einer 2.5 m hohen Wand
      geben dort −13 kNm. Die beiden letzten liegen auf der sicheren
      Seite. Vorschlag: die drei Regeln so lassen. Vorläufig: so.
- [ ] **Mauerwerk: Gl. (17) nur mit ausmittiger Normalkraft.** Steht die
      Normalkraft quer zur Wand mittig, bleibt die Normalkraft bei Gl. (11)
      mit der ganzen Länge l_w; das Moment in der Ebene prüft dann die
      Druckstrebe nach Gl. (13) auf l_2. Kippt die Wand (l_2 ≤ 0), steht so
      nur die Strebe rot. Vorschlag: so lassen – 4.3.2 ist der Fall mit
      mittiger, 4.3.3 der mit ausmittiger Normalkraft. Vorläufig: so.
- [ ] **Zur Kenntnis – Mauerwerk:** Die Zusammenfassung der Wand ist jetzt
      die gemeinsame aller Nachweise: oben die Angaben und die
      Bemessungswerte von Mauerwerk und Wand nebeneinander, darunter je
      Pfeiler und Auflager ein Urteil. Die eigenen Karten «Öffnungen» und
      «Pfeiler» von Schritt 14a fallen weg; die Pfeiler stehen mit Lage und
      Breite in der Herleitung. Getönt sind die Pfeiler nach ihrem Urteil
      im Bild der Zusammenfassung und auch im Zeichenfenster.
- [ ] **Mauerwerk: die Normalkraft des lotrechten Gewölbes.** Unter
      Querlast rechnet das lotrechte Gewölbe über die ganze Höhe mit der
      Normalkraft in halber Höhe, N_m = N_Ld + (N_xd − N_Ld)/2. Welche
      gilt, sagt die Norm nicht; die am Fuss wäre zu günstig, denn Druck
      hält das Gewölbe zusammen. Beispiel: P1 im Prüfprojekt unter «GZT
      Wind» – am Kopf 43.35 kN, am Fuss 51.10 kN, gerechnet mit 47.23 kN.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: woher ein Pfeiler Querlast bekommt.** Bis zur Mitte
      der Öffnungen neben ihm, am Ende der Wand bis zu diesem: Brüstungen
      und Stürze geben ihre Querlast an die Pfeiler daneben ab (nach
      Vorgabe). Beispiel: In der ersten Wand des Prüfprojekts ist P2 1.0 m
      breit und bekommt die Querlast von 2.1 m. Vorschlag: so lassen.
      Vorläufig: so.
- [ ] **Mauerwerk: das waagrechte Gewölbe.** Ein Bogen mit drei Gelenken,
      an jedem über t_w/2 mit f_yd gedrückt: p_Rd,h = 2 · f_yd · t_w²/L².
      Es zählt nur in einer Wand ohne Öffnung und nur, wo Gl. (19) und
      (20) mit der Spannweite L gelten, L ≤ 15 · t_w und w_d ≤ 0.002 · L;
      die Norm nennt dort die Höhe h_w und h_cr. Beispiel: eine Wand
      2.4 × 2.7 m aus 175 mm Kalksandstein trägt waagrecht 14.46 kN/m²,
      lotrecht 2.33 kN/m². Vorschlag: so lassen; Gewölbe zwischen
      Öffnungen kämen in einem eigenen Schritt. Vorläufig: so.
- [ ] **Mauerwerk: das stärkere Gewölbe, nicht beide zusammen.** Ob sich
      die beiden Gewölbe die Last teilen dürfen, sagt die Norm nicht; es
      zählt das stärkere. Im Beispiel oben gäbe die Summe 16.79 statt
      14.46 kN/m². Vorschlag: so lassen, auf der sicheren Seite.
      Vorläufig: so.
- [ ] **Mauerwerk: das lotrechte Gewölbe immer nach Theorie 2. Ordnung.**
      Gl. (19) und (20) erlaubten, die Effekte 2. Ordnung wegzulassen, wenn
      h_w ≤ 15 · t_w und w_d ≤ 0.002 · h_cr. Das Werkzeug rechnet sie immer
      mit, wie beim Knicken, auf der sicheren Seite. Vorschlag: so lassen.
      Vorläufig: so.
- [ ] **Mauerwerk: Erdbeben quer zur Wand – T_a und z_a.** Die Wand
      schwingt wie das Gebäude, T_a = T_1, wie im Plan beschlossen, auch
      eine tragende; die untere Grenze der Gl. (49) gilt damit nie. Die
      Höhe z_a misst die Maske bis zur Mitte der Wand, wo die Kraft
      angreift; bis wohin im Bauteil, sagt die Norm nicht. Beispiel: eine
      Wand im Erdgeschoss, 2.7 m hoch, Gebäude 6 m: mit z_a = 1.35 m ist
      die Klammer 3.18, bis zum Kopf der Wand (2.7 m) wäre sie 3.85, 21 %
      mehr. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: Gl. (27) nur mit einer Querlast des Erdbebens.** Das q
      des Gebäudes stellt man bei der Querlast des Erdbebens ein; Gl. (27)
      prüft das Werkzeug in jeder Kombination, die eine solche Querlast mit
      q = 2.0 enthält. Trägt eine Wand das Erdbeben nur in ihrer Ebene,
      als Punktlast mit H, prüft es Gl. (27) nicht. Vorschlag: so lassen,
      bis Mauerwerkswände im Gebäude des Erdbebens stehen (später, nicht
      in diesem Plan). Vorläufig: so.
- [ ] **Mauerwerk: Querlast ohne Druck.** Trägt eine Wand nur Querlast,
      ohne lotrechte Last, trägt das lotrechte Gewölbe nichts. Ohne
      waagrechtes Gewölbe steht die Querlast dann rot «nicht erfüllt»: Das
      ist kein fehlender Wert, die Wand trägt nicht. Mit gehaltenen Rändern
      trägt das waagrechte Gewölbe auch ohne Druck. Vorschlag: so lassen.
      Vorläufig: so.
- [ ] **Zur Kenntnis – Mauerwerk:** Im Prüfprojekt rechnet das Gebäude der
      ersten Wand mit q = 2.0. P2 und P3 verfehlen damit Gl. (27),
      Erfüllungsgrad 0.91 und 0.94: Dort dürfte das Gebäude nur mit
      q = 1.5 rechnen. Das bleibt so, das Prüfprojekt zeigt auch diesen
      Fall.
- [ ] **Mauerwerk: die Art einer Kombination.** Jede Kombination der Wand
      gilt der Tragsicherheit oder dem Gebrauch, ein Schalter in ihrer
      Zeile. Die Tragsicherheit rechnet Normalkraft, Teilflächen, Schub,
      Querlast und Erdbeben, der Gebrauch Rissbreite und Verformungen.
      Vorschlag: so lassen; ein Schalter auch in Balkensystem und Decke,
      sobald sie den Gebrauch prüfen. Vorläufig: nur in der Wand.
- [ ] **Mauerwerk: ψ_2 = 0.3 in «GZG quasi-ständig».** Eine frische Wand
      bekommt 1.0 · g + 1.0 · Auflast + 0.3 · Nutzlast, ψ_2 der Wohn- und
      Büroflächen (SIA 260:2013, Tabelle 2). Für Verkaufs- oder
      Lagerflächen (0.6, 0.8) ändert man den Beiwert. Vorschlag: so
      lassen. Vorläufig: so.
- [ ] **Mauerwerk: die Höhe einer Lage h_0 = 200 mm.** Über sie summiert
      sich die Dehnung zur Rissbreite (Gl. (21)); 200 mm sind ein Stein
      von 190 mm und eine Fuge von 10 mm – nach Vorgabe, nicht
      nachgeschlagen. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: 0.85 im Verband auch für E_xk und G_k.** 4.2.1.1 nennt
      nur die Bemessungswerte; die Wand nimmt den Faktor auch für die
      Moduln des Gebrauchs, wie für E_xd und G_d (nach Vorgabe).
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: das Kriechen in der verformten Wand.** 4.2.2.1
      vergrössert die mit E_xk und G_k gerechneten Verformungen mit
      (1 + φ). Das Werkzeug tut das mit r, v und ε; die Verformung der Wand
      nach Theorie 2. Ordnung, aus der e_z kommt, rechnet es ohne Kriechen.
      Mit E_xk/(1 + φ) auch dort wüchse h_w/h_E um √(1 + φ), bei φ = 1.5 um
      58 %: In der Kellerwand des Prüfprojekts von 0.11 auf 0.18, kaum
      mehr Riss. Schlanker zählt es: an beiden Enden 0.25 · t_w
      ausmittig und h_w/h_E = 0.15 gibt k_r = 1.61, mit Kriechen 2.53; ab
      h_w/h_E = 0.20 fände die Wand mit Kriechen kein Gleichgewicht mehr.
      Vorschlag: so lassen, Figur 12 rechnet mit h_E aus E_xk. Vorläufig:
      so.
- [ ] **Mauerwerk: die Rissbreite mit N_m über die ganze Höhe.** Wie das
      lotrechte Gewölbe rechnet die verformte Wand mit der Normalkraft in
      halber Höhe; Figur 12 hält die Kraft über die Höhe gleich. Vorschlag:
      so lassen. Vorläufig: so.
- [ ] **Mauerwerk: Pfeiler in Gl. (22) und (23).** Je Pfeiler gilt seine
      Breite als l_w und seine Höhe bis zum starren Teil über den
      Öffnungen als h; die Stockwerksverschiebung misst sich an der Höhe
      der Wand h_w. Stockwerksverschiebung und Randdehnung stehen nur, wo
      eine Kombination des Gebrauchs die Wand in ihrer Ebene schiebt.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: die Drehung durch eine Decke.** Die unteren Bilder der
      Figur 12 geben k_r, wenn eine Decke den Kopf der Wand um ϑ dreht
      (4.4.1.2). Das Werkzeug rechnet sie nicht; dazu bräuchte die Wand ein
      Feld ϑ. Vorschlag: später, in einem eigenen Schritt. Vorläufig: ohne.
- [ ] **Mauerwerk: die Rissbreite über 0.375 · t_w.** Dort endet Figur 3;
      die Rissbreite steht grau «nicht führbar», die Normalkraft sagt rot,
      ob die Wand trägt. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Zur Kenntnis – Mauerwerk:** Die Kellerwand des Prüfprojekts
      verfehlt den Schub (0.59) und knapp die Rissbreite (0.93). Das bleibt
      so, das Prüfprojekt zeigt auch diese Fälle. Wände, die schon im
      Speicher stehen, haben keine Kombination des Gebrauchs; die Kachel
      «Gebrauch» sagt es grau.
- [ ] **Mauerwerk: «tragend» folgt aus den Lasten.** Eine Wand ist
      tragend, sobald einer ihrer Lastfälle eine lotrechte oder eine
      waagrechte Last in ihrer Ebene hat; eine Querlast allein, etwa Wind,
      macht sie nicht tragend. Das wählt die Mindestdicke (5.1.3.1) und die
      Zeile R/REI oder EI der Tabelle 10. Beispiel: eine Trennwand ohne
      Last mit EI 60 gegen dieselbe mit 5 kN/m Auflast, dann REI 60.
      Vorschlag: so lassen, die Kachel «Brand» nennt die Zeile und warum.
      Sonst ein Schalter. Vorläufig: aus den Lasten.
- [ ] **Mauerwerk: die Stockwerkshöhe ist h_w.** 5.1.3.1 misst die
      Mindestdicke an der Stockwerkshöhe; das Werkzeug nimmt die Höhe der
      gezeichneten Wand. Bei einer Wand, die nur einen Teil des Geschosses
      zeigt, wäre das zu wenig. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: die Lasten im Brand aus dem Gebrauch.** E_d/R_d
      (4.6.2.2) rechnet das Werkzeug je Pfeiler mit der Normalkraft einer
      Kombination des Gebrauchs – quasi-ständig, dieselben Lasten wie in
      SIA 260:2013, Gl. (17), ohne den Brand – und R_d bei Normaltemperatur,
      wie im Nachweis der Normalkraft. Eine tragende Wand ohne Kombination
      des Gebrauchs führt keinen Brandnachweis; die Kachel sagt es grau.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: über 0.6 das Kleinere.** 4.6.2.2 lässt die Wahl
      zwischen der nächsthöheren Klasse und 25 mm mehr; das Werkzeug nimmt
      das Kleinere, in der höchsten Klasse 25 mm. Beispiel R 60 aus MB:
      min(175; 125 + 25) = 150 mm. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: schmale Pfeiler im Brand.** Ein Pfeiler unter 1 m Breite
      gilt als Pfeiler nach 4.6.1.3, Zeile R, auch in einer
      raumabschliessenden Wand, mit Gl. (25) und (26) und dem t_F nach
      4.6.2.2; ein beidseitig verputzter gilt als allseitig verputzt. Im
      Prüfprojekt: P1 einer REI-60-Wand mit 0.8 m rechnet mit R 60.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: Verputz ohne vollfugige Stossfugen.** Die Werte mit
      Verputz setzen vollfugige Wände voraus (4.6.2.4); ist die Wand nicht
      vollfugig, nimmt das Werkzeug die Werte ohne Verputz und sagt es
      grau. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Mauerwerk: Lage und Decke als ein Schalter.** «Innenwand»,
      «aussen, ganz» und «aussen, teilweise» mit Einbindetiefe a_D – ein
      Schalter statt zweier, weil 5.1.3.4 nur Aussenwände regelt. Eine
      Aussenwand ohne Decke steht unter «aussen, ganz». Vorschlag: so
      lassen. Vorläufig: so.
- [ ] **Mauerwerk: Stein und Überbindemass vorgegeben.** Eine frische Wand
      hat Steine von 300 mm mit ü = 150 mm und im Verband ü_q = 60 mm,
      a_D = 120 mm – nach Vorgabe, nicht nachgeschlagen. Vorschlag: so
      lassen. Vorläufig: so.
- [ ] **Mauerwerk: was nicht gerechnet wird.** Zweischalenmauerwerk im
      Brand (4.6.2.6); die Pfeilermasse aus ganzen Steinen (5.1.3.2); die
      Bemessung einer Lagerfugenbewehrung (5.2.2) – sie gehört zum
      bewehrten Mauerwerk, später; die Stückliste zählt sie nur.
      Vorschlag: später. Vorläufig: ohne.
- [ ] **Mauerwerk: wo die Lagerfugenbewehrung liegt.** In der Lagerfuge
      unter jeder Brüstung, 0.5 m beidseitig über die Öffnung hinaus;
      Brüstungen gleicher Höhe bekommen einen Zug, die Stäbe zu 3.05 m
      stossen ohne Übergreifen. Beispiel: zwei Fenster mit Brüstung 0.9 m
      von 2.8 bis 4.0 und 4.9 bis 5.5 m – ein Zug von 2.3 bis 6.0 m, also
      3.70 m und 2 Stäbe Murfor 5/100. Nach Vorgabe, nicht nachgeschlagen.
      Vorschlag: so lassen, bis du eine andere übliche Anordnung nennst,
      etwa eine Lage auch über dem Sturz. Vorläufig: so.
- [ ] **Mauerwerk: Edelstahl bei hoher Anforderung.** Ist die Anforderung
      im Gebrauch «hoch» – das Bild zeigt die Wand im Regen –, nimmt das
      Werkzeug Murinox aus Edelstahl statt Murfor; SIA 266, 5.2.2.2 rät
      bei bewittertem Sichtmauerwerk dazu. Für Murinox ist kein Gewicht
      veröffentlicht: die Zeile zeigt «–». Vorschlag: so lassen.
      Vorläufig: so.
- [ ] **Mauerwerk: die Anker.** Drei je gehaltenem Rand – das Handbuch
      verlangt mindestens drei je Geschoss, die Wand gilt als eines –,
      180 mm lang wie der längere Typ. Ob AM, AB oder AS, hängt am
      Nachbarn, den das Werkzeug nicht kennt: die Zeile nennt alle drei.
      Ihre zulässigen Lasten (V = 1.0 kN, Z = 0.5 oder 1.0 kN) gelten im
      Gebrauch; nachgewiesen werden die Anker nicht. Vorschlag: so lassen,
      einen Nachweis erst mit Bemessungswerten eines Herstellers.
      Vorläufig: so.
- [ ] **Mauerwerk: zwei Sturzbretter ab 200 mm.** Statt eines Bretts von
      200 oder 250 mm nimmt das Werkzeug zwei schmale (Handbuch, S. 21),
      bei gleicher Deckung zwei gleiche: 240 mm → 125 + 100, 250 mm →
      125 + 125. Deckt das beste Paar mehr als 25 mm der Wand nicht, sagt
      es ein grauer Hinweis. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Zur Kenntnis – Mauerwerk:** Die Typen und Gewichte von Murfor
      stammen aus dem Mauerwerkshandbuch (S. 34), nicht von Bekaert
      selbst: dessen Seite nennt sie nicht ohne Produktblatt als PDF.
- [ ] **Böschung: γ_g statt γ_r.** Der Plan nannte die Raumlast unter
      Wasser γ_r. Das Werkzeug nennt sie γ_g, gesättigt, wie das Buch
      (Kap. 1.4); unter dem Wasser zählt γ' = γ_g − γ_w. Vorschlag: so
      lassen. Vorläufig: γ_g.
- [ ] **Böschung: die Vorgaben einer Schicht.** Eine neue Schicht hat
      γ = 20 und γ_g = 21 kN/m³, drainiert φ'_k = 30° und c'_k = 0,
      undrainiert s_u,k = 50 kPa – wie beim Pfahl, γ_g eins darüber. Nach
      Vorgabe, nicht nachgeschlagen. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Böschung: jede Linie über die ganze Breite.** Schicht und
      Grundwasserspiegel müssen von einem Rand des Schnitts zum anderen
      reichen, sonst sagt es eine rote Meldung; die Breite geben die
      Schichten zusammen. Eine Schicht, die auskeilt, zeichnet man, indem
      ihre Linie auf die der nächsten trifft und mit ihr weiterläuft.
      Vorschlag: so lassen – so ist an jeder Stelle klar, welcher Boden
      dort liegt. Vorläufig: so.
- [ ] **Böschung: die Annahmen am Gleitkreis.** Alle nach Vorgabe, nicht
      nachgeschlagen (`boeschung/lamellen.py`, `verfahren.py`):
      - keine Lamelle breiter als ein Zwanzigstel des Gleitkörpers, eine
        Grenze an jedem Knick, jeder Schichtgrenze und am Spiegel; Grenzen
        näher als ein Zehntel davon werden eine – ausser wo die
        Gleitfläche selbst knickt oder eine Linie schneidet. Beispiel
        17.12: 21 Lamellen und F = 1.644, mit 200 Lamellen 1.650, das Buch
        1.66;
      - der Porenwasserdruck aus der lotrechten Tiefe unter dem Spiegel,
        ohne Strömung – auf der sicheren Seite;
      - Wasser über dem Gelände liegt als Last auf den Lamellen und drückt
        an den Enden waagrecht;
      - Bishop rechnet, bis sich F um weniger als 0.0001 ändert, höchstens
        100 Schritte; wo die Sohle steil ansteigt, zählt m_α mindestens
        mit 0.2;
      - drückt das Porenwasser die Normalkraft unter null, zählt dort nur
        die Kohäsion;
      - der Gleitkörper liegt ganz unter dem Mittelpunkt: ein Kreis, der
        höher austräte, sagt rot, warum er nicht zählt;
      - ein neuer Gleitkreis hat r = 10 m.
      Vorschlag: so lassen. Vorläufig: so.
- [ ] **Böschung: γ_cu auch ohne undrainierte Schicht.** Die Kachel
      «Nachweis» zeigt immer alle vier Zahlen, γ_φ, γ_c, γ_cu und γ_R –
      auch wo keine Schicht undrainiert ist und γ_cu nichts bewirkt. Sein
      Titel sagt, wofür es gilt. Vorschlag: so lassen; eine Böschung hat
      oft beides. Sonst grau, solange keine Schicht es liest. Vorläufig:
      immer offen.
- [ ] **Zur Kenntnis – Böschung:** Das Prüfprojekt «Jeder Nachweis» hat
      eine zweite Böschung, Beispiel 17.12 des Buchs, nach Fellenius: so
      steht auch dessen Formel in der Formelsammlung, und die Zahl des
      Buchs lässt sich am Bericht nachprüfen (F = 1.64 mit
      charakteristischen Werten, im Buch 1.66 aus gerundeten Summen).
- [ ] **Böschung: was ein ausgeschlossener Kreis ausschliesst.** Der Plan
      sagte: alle Gleitkörper, die ganz in ihm liegen. So gebaut, kam nach
      dem Ausschliessen gleich daneben fast derselbe Kreis wieder, 2 cm
      verschoben und ein paar Zentimeter länger, mit fast demselben F –
      viermal hintereinander (Hang des Buchs, Raster 10 × 10). Vorläufig:
      es fällt weg, wer mit der Hälfte seiner Fläche oder mehr im
      ausgeschlossenen liegt; was ganz in ihm liegt, also auch. Dann kommt
      jedes Mal ein anderer: F = 1.15, 1.27, 1.54, 2.06, danach zählt keiner
      mehr. Der nächste liegt meist knapp unter der Hälfte im
      ausgeschlossenen: die Suche drängt an die Schwelle. Nach Vorgabe,
      nicht nachgeschlagen (`ANTEIL` in `boeschung/suche.py`). Vorschlag: so
      lassen. Sonst eine andere Schwelle oder ein Feld dafür.
- [ ] **Böschung: die Suche darf das Raster verlassen.** Vom ungünstigsten
      Kreis des Rasters aus sucht ein Simplex nach Nelder und Mead weiter:
      Mittelpunkt und Radius ändern sich gemeinsam, bis die Kreise weniger
      als 5 mm auseinander liegen oder 400 gerechnet sind – nach Vorgabe,
      nicht nachgeschlagen. Eine Suche Richtung um Richtung blieb am Hang
      des Buchs bei F = 1.159 stehen: der ungünstigste Kreis geht durch den
      Fuss, und dort hat F einen Knick. Der Simplex findet 1.147, aus
      jedem Raster. Er bleibt nicht im Viereck: ein Raster links neben dem
      Hang hatte am Rand F = 1.34, die Suche fand ausserhalb 1.15. Lag der
      Kreis des Rasters am Rand, sagt es ein grauer Hinweis. Vorschlag: so
      lassen; das Raster zeigt, wo man sucht, die Suche findet die Mulde.
      Sonst im Viereck halten.
- [ ] **Böschung: die Vorgaben eines Suchrasters.** 10 × 10 Mittelpunkte,
      je 11 Radien von 5 bis 15 m, also 1100 Kreise; ein Gleitkörper zählt
      erst ab 0.5 m Tiefe (t_min), gemessen in der Mitte seiner tiefsten
      Lamelle; höchstens 30 je Feld. Alles nach Vorgabe, nicht
      nachgeschlagen. Ohne t_min wäre der ungünstigste Körper in Sand ohne
      Kohäsion beliebig flach. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Böschung: die Farben des Suchrasters.** Je Mittelpunkt das kleinste
      F seiner Radien, orange beim kleinsten F aller Raster, weiss ab dem
      Doppelten davon – kein Rot, denn ein kleines F ist noch kein Fehler.
      Dazu Linien gleichen F auf runden Stufen. Vorschlag: so lassen.
      Vorläufig: so.
- [ ] **Zur Kenntnis – Böschung:** Der Knopf «Diesen Kreis ausschliessen»
      legt einen Gleitkreis mit Mittelpunkt und Radius auf den Zentimeter
      gerundet an. Reicht der gefundene Körper bis an den Rand des
      Schnitts, ragte der gerundete vielleicht darüber hinaus: dann ist er
      einen, notfalls zwei Zentimeter kleiner. Ein Raster ist ein
      beliebiges Viereck: wer eine Ecke verschiebt, bekommt ein schiefes
      Raster, die Mittelpunkte dazwischen gleichmässig verteilt.
- [ ] **Böschung: das Beispiel «Hang» reicht an den Rand.** Der Körper,
      den sein Suchraster findet (F = 1.49), beginnt genau am linken Ende
      des Schnitts bei x = 0; ein grauer Hinweis sagt, dass dahinter ein
      ungünstigerer liegen kann. Verbreitert auf −10 bis 40 m, mit Radien
      bis 22 m, fände es 1.489 ohne Hinweis – auf dem undrainierten Ton
      wird der Körper gross. Vorläufig: so gelassen. Vorschlag: so lassen;
      das Prüfprojekt zeigt so auch diesen Hinweis, das Beispiel 17.12
      rechnet ohne.
- [ ] **Böschung: Janbu ohne den Korrekturfaktor f_0.** Das Buch hebt F
      nach Janbu mit f_0 aus Bild 9.1.16 um einige Prozent, weil das
      vereinfachte Verfahren Kräfte zwischen den Lamellen weglässt. Das
      Werkzeug setzt f_0 nicht ein (nach Vorgabe, nicht nachgeschlagen):
      am Hang ist F nach Janbu auf fast derselben Fläche gut 10 % kleiner
      als nach Bishop (1.33 statt 1.49). Die Folge (Durchsicht vom
      2026-12-02): das Polygon der Suche ist fast immer massgebend, auch im
      gleichförmigen Hang, wo Kreise genügen (SIA 267, 14.4.3.4) – dort
      liegt es am Verfahren, nicht an einer ungünstigeren Fläche.
      Beispiel, drainierter Hang: Kreis nach Bishop 1.147, derselbe Kreis
      als Zug nach Janbu 1.08, das gefundene Polygon 1.05. Der Bericht sagt
      bei jedem Polygon, dass f_0 fehlt. Vorläufig: ohne f_0, die Suche
      für jedes neue Raster an. Vorschlag: so lassen – f_0 ist aus einem
      Diagramm abgelesen, ohne ihn liegt F sicher. Sonst: die Polygonsuche
      für neue Raster aus, oder f_0 einsetzen.
- [ ] **Böschung: Janbu, wo die Gleitfläche oben steil abfällt.** Dort
      geht n_α gegen null, und in einem Boden mit Kohäsion zöge eine
      schmale Lamelle rechnerisch an der Gleitfläche und trüge fast alles:
      im Ton (s_u = 40 kPa) gab ein Ende 0.2 m neben einem senkrechten Riss
      F = 6.71 statt 3.30. Vorläufig (nach Vorgabe, nicht nachgeschlagen):
      wo n_α oben unter 0.2 fiele, hält die Lamelle höchstens, was ihr
      Gewicht trägt, R_i = F · (G + V) / (sin α · cos α), mit † in der
      Tabelle und einem grauen Hinweis – jetzt 3.30. Nur dort, damit ein
      Keil auf einer Ebene genau im Gleichgewicht bleibt; Bishop rechnet
      wie das Buch. Vorschlag: so lassen. Sonst n_α oben wie am Fuss
      mindestens 0.2 – einfacher, aber dann drückt die schmale Lamelle
      wie Wasser mit dem Gewicht des Bodens, und F fiele 13 % unter das
      des Risses.
- [ ] **Böschung: die Polygonsuche.** Jedes neue Suchraster sucht vom
      gefundenen Kreis aus ein Gleitpolygon (Schalter «Polygon», Vorgabe
      ja): 6 Punkte auf dem Bogen, die Enden wandern längs des Geländes
      (Schritt L/10), die Punkte lotrecht (L/20), der Zug bleibt nach
      unten gewölbt, höchstens 1500 Züge – am Hang ein halbes Prozent über
      dem, wo sie von selbst anhielte; dann sagt es die Herleitung grau.
      Alles nach Vorgabe, nicht nachgeschlagen. Beispiel 17.12 schaltet sie
      ab. Vorläufig: so. Vorschlag: so lassen; Flächen mit einem Knick nach
      oben zeichnet man von Hand.
- [ ] **Zur Kenntnis – Böschung, Gleitpolygone:** Ein Gleitpolygon lässt
      sich nicht ausschliessen – das der Polygonsuche hängt am gefundenen
      Kreis, und wer diesen ausschliesst, bekommt auch ein anderes Polygon.
      Reicht das gefundene Polygon an den Rand des Schnitts, sagt es kein
      Hinweis eigens; der des Kreises steht schon da. n_α zählt am Fuss wie
      m_α bei Bishop mindestens mit 0.2 (nach Vorgabe). Jeder Knick und
      jeder Schichtwechsel der Gleitfläche ist eine Lamellengrenze, auch
      wo dabei eine Lamelle nur wenige Zentimeter breit wird. Ein Polygon
      von Hand muss nicht nach unten gewölbt sein, nur von links nach
      rechts laufen.
- [ ] **Böschung: was ein Anker hält** (Schritt 15e). Nach Vorgabe, nicht
      nachgeschlagen: nur seine Kraft am Kopf zählt, beim Kreis als Moment
      um den Mittelpunkt, nach Janbu waagrecht und lotrecht mal tan α. Die
      Reibung, die sie quer zur Gleitfläche weckt, zählt nicht; das Buch
      führt die lotrechte Komponente als Last der Lamelle, mit ihrer
      Reibung (Kap. 14.4, Tabelle 14.26). Ohne sie liegt ΔR_d auf der
      sicheren Seite. Vorschlag: so lassen. Vorläufig: so.
- [ ] **Böschung: was eine Wand hält** (Schritt 15e). Nach Vorgabe, nicht
      nachgeschlagen: der Erdwiderstand vor ihr nach Rankine, ohne
      Wandreibung, aus der Säule auf der Seite, auf die der Körper rutscht
      – an einer Baugrube die tiefere; die Wand gilt dabei als lotrecht,
      die Tiefen zählen lotrecht ab dem Gelände dort; frei drehbar an der
      Gleitfläche; beim Kreis zählt S_d ganz, nach Janbu waagrecht, wie im
      Buch. Ihr Gewicht zählt wie Boden. Den Bruch sucht sie in Schritten
      von 5 cm: kurz 41.43 statt 41.42 kN/m. Vorschlag: so lassen.
      Vorläufig: so.
- [ ] **Böschung: die veränderlichen Lasten alle oder keine** (Schritt
      15e). Zwei Lastfälle: alle veränderlichen γ_Q-fach oder keine. Liegt
      eine auf dem Fuss und eine auf der Krone, zählt nicht die auf der
      Krone allein. Nach Vorgabe, nicht nachgeschlagen. Vorschlag: so
      lassen; wer sie trennen will, macht die am Fuss ständig oder lässt
      sie weg. Sonst je Last ein- und ausschalten, 2^n Fälle je Gleitkörper.
- [ ] **Böschung: ΔR_d nicht durch γ_R** (Schritt 15e). Mit γ_R > 1 teilt
      das Werkzeug nur Σ R_i der Lamellen durch γ_R; was Wände und Anker
      halten, ist schon ein Bemessungswert, mit ihrem eigenen γ_M. Mit
      charakteristischen Werten, zur Auskunft, halten sie gleich viel wie
      im Nachweis. Nach Vorgabe, nicht nachgeschlagen. Vorschlag: so
      lassen. Vorläufig: so.
- [ ] **Böschung: die Vorgaben von Last, Wand und Anker** (Schritt 15e).
      Eine neue Last hat q = 10 kPa, veränderlich; eine Wand ist gerechnet
      mit M_Rd = 300 kNm/m und V_Rd = 500 kN/m, von Hand R_d = 100 kN/m;
      ein Anker hat P_0 = 300 kN, γ_A = 1.0, R_k = 600 kN, γ_M = 1.35,
      s = 2 m und l_v = 5 m. Nach Vorgabe, nicht nachgeschlagen; γ_A liegt
      in dem, was Gl. (59) in der Regel zulässt, 0.8 bis 1.1, γ_M ist die
      Untergrenze aus Gl. (57). Vorschlag: so lassen. Vorläufig: so.
- [ ] **Böschung: eine Last über das Gelände hinaus** (Schritt 15e,
      nachgetragen). Reicht eine Last über das Ende des Geländes hinaus,
      zählt sie, so weit Gelände ist, und sagt es rot an ihr: gezeichnet
      ist mehr, als gerechnet wird. Vorläufig: so. Vorschlag: so lassen.
- [ ] **Böschung: die Polygonsuche an einem senkrechten Sprung** (Schritt
      15e). An der Baugrube des Prüfprojekts ohne ihre Wand findet die
      Polygonsuche nichts Brauchbares: ihr Polygon geht 0.7 m vor der
      Kante hinab, 2.5 m tief, und fast senkrecht zurück auf die Kante,
      statt in der Wand des Sprungs auszutreten. So treibt der Körper
      nicht, und es steht «Keine Einwirkung → kein Nachweis.»; der Kreis
      dort hat F = 0.31 und zählt. Die Raster der Baugrube rechnen darum
      ohne Polygonsuche. Vorläufig: so. Vorschlag: in einem späteren
      Schritt die Enden des Polygons auch eine senkrechte Wand des
      Geländes hinab wandern lassen; bis dahin dort die Polygonsuche aus.
- [ ] **Zur Kenntnis – Böschung, Tasten:** Im Zeichenfenster ist L die
      Last, B die Wand (W ist das Grundwasser), A der Anker und N die
      Absenkung (A ist schon der Anker).
- [ ] **Böschung: die rasche Absenkung** (Schritt 15f). Nach Vorgabe,
      nicht nachgeschlagen: Nach der Absenkung hat der Boden noch nicht
      entwässert. Wo das Gelände zwischen dem alten und dem neuen Spiegel
      liegt, drückt sein Porenwasser, als stünde der Spiegel am Gelände;
      wo es tiefer liegt, gilt der neue Spiegel, wo höher, der alte. Freies
      Wasser über dem Gelände steht nur noch bis zum neuen Spiegel.
      Gerechnet ist nur der Zustand danach. Das Buch nennt die rasche
      Absenkung nur als eine Ursache von Porenwasserüberdrücken (am
      Schluss von Kap. 9.1.4), ohne Verfahren. Im Prüfprojekt das Ufer
      1 : 3, der See von 7 m auf 1 m abgesenkt: F = 1.22, ohne Absenkung
      2.18. Vorläufig: so. Vorschlag: so lassen.
- [ ] **Böschung: Absenkung und Erdbeben zugleich** (Schritt 15f). Hat
      eine Böschung beides, rechnet auch der Lastfall im Erdbeben mit dem
      Wasser nach der Absenkung – eine strenge Annahme. Getrennt rechnet
      man sie mit einer Kopie der Böschung: in der einen die Absenkung, in
      der anderen das Erdbeben. Vorläufig: so. Vorschlag: so lassen.
- [ ] **Böschung: q_a nach Tabelle 2** (Schritt 15f). Die Tabelle der
      SIA 267 setzt bei den Böschungen zweimal «≤»: s_zul ≤ 300 · a_gd/g ·
      S mm gibt q_a = 2.0, s_zul ≤ 200 · a_gd/g · S mm gibt 1.5. Wörtlich
      gälten beide Zeilen für jede kleine Verschiebung. Das Werkzeug liest
      sie wie die der verankerten Wände: wer 300 zulässt, nimmt 2.0, wer
      nur 200, 1.5. Vorläufig: so, Vorgabe 1.5. Vorschlag: so lassen.
- [ ] **Böschung: die Vorgaben des Erdbebens** (Schritt 15f). Eine neue
      Böschung rechnet ohne Erdbeben. Schaltet man es ein: Zone Z1b,
      Baugrund C, Bauwerksklasse I, q_a = 1.5, q_h = 1.5 (Tabelle 3,
      übliche Gleitkreise) und ψ_2 = 0.6 (SIA 260, Anhang A, Tabelle 2:
      Fahrzeuge unter 3.5 t). Nach Vorgabe, nicht nachgeschlagen.
      Vorläufig: so. Vorschlag: so lassen.
- [ ] **Böschung: worauf die Ersatzkraft wirkt** (Schritt 15f). Nach
      Vorgabe, nicht nachgeschlagen: A = k_h · G_k wirkt waagrecht auf den
      Boden jeder Lamelle, in seinem Schwerpunkt, unter dem Grundwasser
      gesättigt – sein Porenwasser schwingt mit, wie 7.5.2.8 es für
      k < 5·10⁻⁴ m/s sagt –, und auf die Lasten auf ihr, am Gelände. Das
      Wasser über dem Gelände schwingt nicht mit; seinen dynamischen Druck
      rechnet das Werkzeug nicht. Vorläufig: so. Vorschlag: so lassen.
- [ ] **Böschung: der Erdwiderstand vor einer Wand im Erdbeben** (Schritt
      15f). Das Erdbeben mindert ihn (7.5.3.4); das Werkzeug rechnet ihn
      wie ohne Erdbeben und sagt es grau an jeder Wand mit gerechnetem
      Widerstand. Wo es zählt, gibt man den Widerstand von Hand ein.
      Vorläufig: so. Vorschlag: so lassen; ihn im Erdbeben zu rechnen, wäre
      ein eigener Schritt.
- [ ] **Zur Kenntnis – Böschung, Erdbeben nach der Norm:** Den lotrechten
      Anteil lässt das Werkzeug weg, wie 7.5.2.1 es in der Regel erlaubt;
      Partialfaktoren und γ_R gelten wie ohne Erdbeben (7.5.3.1); die
      undrainierte Festigkeit, die 7.5.3.2 für gesättigte feinkörnige
      Böden verlangt, wählt man an der Schicht. Der Plan nannte für die
      Ersatzkraft Ziffer 7.2.3; sie steht in 7.5.2. Im Prüfprojekt stehen
      neu das Ufer und ein Hang im Erdbeben – Z2, Baugrund C,
      Bauwerksklasse II, k_h = 0.077, 10 kPa Verkehr auf der Krone: der
      Kreis fällt von F = 1.51 auf 1.30, das Polygon von 1.40 auf 1.20.
- [ ] **Böschung: was der unendlich lange Hang nicht hat** (Schritt 15g).
      Nach Vorgabe, nicht nachgeschlagen: keine Lasten, Wände und Anker –
      eines davon an einer Stelle störte die Gleichheit, auf der die eine
      Lamelle ruht –, und Wasser nur hangparallel strömend, wie im Buch
      (Kap. 9.1.8). Wo es anders ist, zeichnet man die Böschung.
      Vorläufig: so. Vorschlag: so lassen.
- [ ] **Böschung: die Tiefen des Hangs lotrecht** (Schritt 15g). t und t_w
      gelten lotrecht unter dem Gelände, wie z_1 und z_2 im Buch;
      senkrecht zum Hang gemessen wären sie um den Faktor cos α kürzer.
      Die Skizze und der Titel des Fensters sagen es. Vorläufig: lotrecht.
      Vorschlag: so lassen.
- [ ] **Böschung: N am Hang nie unter null** (Schritt 15g). Hebt das
      Erdbeben die Lamelle stärker, als sie auf die Gleitfläche drückt,
      zählt keine Reibung, nur die Kohäsion – wie in der gezeichneten
      Böschung, nach Vorgabe, nicht nachgeschlagen; ein Hinweis unter der
      Tabelle sagt es. Vorläufig: so. Vorschlag: so lassen.
- [ ] **Böschung: die Vorgaben des Hangs** (Schritt 15g). α = 20°,
      t = 3 m, kein Wasser – und wo es hangparallel strömt, t_w = 1 m –,
      der Boden wie eine neue Schicht. Nach Vorgabe, nicht nachgeschlagen.
      Vorläufig: so. Vorschlag: so lassen.
- [ ] **Zur Kenntnis – Böschung, Hang:** Seine Kachel «Nachweis» hat kein
      Verfahren – eine Lamelle gäbe nach jedem dasselbe – und weder γ_Q
      noch ψ_2: er hat keine Lasten. Ein Spiegel, der nicht über der
      Gleitfläche liegt, zählt nicht und sagt es grau. Im Prüfprojekt
      stehen der Hang aus Kap. 9.1.8 des Buchs (F = 0.83 mit
      charakteristischen Werten, wie im Buch; 0.69 mit Bemessungswerten,
      nicht erfüllt) und einer im Erdbeben (1.51 ohne, 1.19 im Erdbeben).
- [ ] **Zur Kenntnis – Haftung:** Der Text steht an einer Stelle,
      `opencivil/haftung.py`; die Brücke schreibt ihn in die Seite. Ändert
      sich ein Wort, fragt die Seite beim nächsten Öffnen wieder, ebenso
      nach «Alles zurücksetzen». Deine Adresse steht damit öffentlich auf
      der Seite und im Repo; das zieht erfahrungsgemäss Werbepost an. Der
      Satz «Was man eingibt, verlässt den eigenen Rechner nicht» ist am
      Code geprüft, und ein Test schlägt an, sobald die Seite eine fremde
      Adresse anspricht. Rechtsberatung ist der Text nicht: Absicht und
      grobe Fahrlässigkeit lassen sich nicht wegbedingen (Art. 100 Abs. 1
      OR).
- [ ] **Zahlen genau auf der Hälfte.** 26.45 kN steht im Bericht als 26.4:
      gerundet wird die Zahl, wie der Rechner sie hält, und das ist
      26.4499…; 20.25 hält er genau, dort geht es zur geraden Ziffer, 20.2.
      Bis 2026-12-03 stand 26.5 und 20.3, weil die Rechnung ein wenig
      darüber lag; seit dem Gleichungslöser mit `math.sumprod` liegt sie
      genauer (Lagerkräfte im Prüfprojekt). Von Hand schreibt man 26.5 und
      20.3. Gerundet wird an vielen Stellen (`:.1f` und ähnlich), nicht an
      einer. Vorschlag: eine Funktion, die wie von Hand rundet – die Hälfte
      nach oben, von der kürzesten Schreibweise der Zahl aus –, überall
      genommen, als eigener Schritt. Vorläufig: wie bisher. Am
      2026-12-03 zur Wahl gestellt und nicht gewählt.

## Wünsche vom 2026-11-20

Sechzehn Wünsche des Benutzers, geplant am 2026-11-20: kleines Sichtbares
zuerst, ein Commit je Punkt. Seine Entscheidungen: Sandbox in jedem Projekt
und in jeder App ausser Materialien; «Öffnen» ersetzt alles oder fügt hinzu;
offline nach dem ersten Besuch; MCP mit Projektdateien; Erdbeben mit
Kräften je Geschoss und Wand, ohne Verbindung ins Balkensystem.

- [ ] Startzeiten auf GitHub Pages messen, sobald die Commits vom
      2026-11-20 veröffentlicht sind: erster und erneuter Besuch, ohne Netz.
      Dazu in Chrome prüfen, ob sich die Seite als App installieren lässt;
      verlangt Chrome ein PNG als Zeichen, schreibt ein kleines Skript ohne
      Fremdpakete die Bilder.

## Offen

- [ ] **Programm: ein Test endete einmal mit einem Abbruch.**
      `tests/test_programm.py` › `test_eine_neue_fassung_loest_es_ab`: das
      erste Programm endete nach dem Anklopfen mit −6 (SIGABRT) statt 0,
      am 2026-12-18 in `tests.alle`, während drei Subagents gleichzeitig
      ihre Tests rechneten. Danach allein dreimal grün und nachgestellt
      90-mal, sechs Läufe nebeneinander, ohne Fehler. Vermutlich ein Rennen
      beim Beenden unter Last, etwa ein Faden, der noch schreibt, während
      Python endet. Vorschlag: beobachten; kommt es wieder, die Ausgabe des
      Programms in der Meldung des Tests zeigen. Vorläufig: so.
- [x] **Aufbau: eine Analyse aus dem System rechnet bei jeder Anfrage
      vor.** Nimmt eine Querschnittsanalyse ihre Nachweise aus einem
      Balkensystem, rechnet der Aufbau dessen Befund samt den
      Querschnittswerten, die es braucht, ohne Herleitung vorab – bei jeder
      Anfrage, auch wenn sich nichts geändert hat. Im Prüfprojekt «jeder
      Nachweis» 118 ms von 296 ms des Aufbaus, auf der Seite etwa dreimal
      so viel. Das System selbst löst sich seit 2026-12-03 nur noch einmal
      je Aufbau (11 ms). Vorschlag: den Befund über Anfragen hinweg merken,
      unter dem Abdruck des Systems, wie `SPEICHER` in `web/dienst.py` –
      der Aufbau bekäme ihn vom Dienst. Vorläufig: wie es ist.
      Erledigt (2026-12-03), so gewünscht: `BEFUNDE` im Dienst, der Aufbau
      fragt ihn über `Aufbau.vorrat`. Der Aufbau von «jeder Nachweis»
      dauert warm 178 statt 297 ms.
- [x] **Zwischenspeicher: 32 Plätze, und ein grosses Projekt trifft nie.**
      Der Dienst merkt sich je Bauteil seine Lösung (`SPEICHER` in
      `web/dienst.py`), höchstens 32, und wirft den ältesten hinaus. Hat
      ein Projekt mehr Bauteile – «Jeder Nachweis einmal» hat 63, die
      Sandboxen eingerechnet –, verdrängt bei jeder Rechnung eines das
      nächste: kein Treffer, jede Rechnung rechnet alles neu. Gemessen am
      2026-12-03: warm 12.3 s statt 0.33 s mit 128 Plätzen; auf der Seite
      etwa dreimal so viel. Vorschlag: so viele Plätze, wie das Projekt
      Bauteile hat – die gelöschten räumt der Speicher schon weg. Frage an
      den Benutzer: so ändern?
      Erledigt (2026-12-03), so gewünscht: so viele Plätze wie Bauteile,
      nie weniger als 32. Warm 0.4 statt 12.6 s, auf der Seite 3.6 statt
      25 s; der Speicher hält dafür 29 statt 6.5 MB.
- [x] **Bericht: die Baustoffe stehen verstreut.** Ein Baustoff steht im
      Bericht dort, wo eine Rechnung ihn zum ersten Mal braucht. Im
      Startbeispiel kommen «Beton: C30/37» und «Betonstahl: B500B» nach
      der Platte, vor der Querschnittsanalyse. In «Jeder Nachweis einmal»
      stehen die Baustoffe über den ganzen Bericht verteilt, der Spannstahl
      und der Baustahl etwa erst nach mehreren Querschnittsanalysen.
      Vorschlag: Alle Baustoffe, die der Bericht braucht, kommen nach vorn,
      vor das erste Bauteil – wie in einer statischen Berechnung von Hand.
      Frage an den Benutzer: so umstellen?
      Erledigt (2026-12-03), so gewünscht: der Bericht stellt alle
      Baustoffe, die er braucht, vor das erste Bauteil, in der Folge der
      Arten – Beton, Betonstahl, Baustahl, Spannstahl, Holz, Profilblech,
      Flüssigkeit, Mauerwerk.
- [x] **Meldungen als Hinweise: vier Kopien.** Seit 2026-11-27 macht
      `meldungshinweise` in `web/js/bausteine.js` aus den Meldungen des
      Kerns die Hinweise einer Karte (das Fachwerkmodell nimmt es). Dieselben
      Zeilen standen noch in `balkensystem.js`, zweimal in `bs_diagramme.js`
      und zweimal in `decke.js` (`meldungszeilen`, `fallmeldungen`).
      Erledigt (2026-12-03): alle auf `meldungshinweise`; die eigene
      `meldungszeilen` der Decke, die neben der gleichnamigen des
      Zeichenfensters stand, ist weg.
- [ ] **Erdbeben: der Name eines neuen Geschosses.** «+ Geschoss» nennt es
      «Geschoss n» mit der ersten freien Zahl, wie einen Lastfall. Heissen
      die übrigen «1. OG» bis «8. OG», heisst das neunte darum
      «Geschoss 1». Besser die Zahl seiner Stelle, «Geschoss 9»
      (`aufstocken` in `web/js/erdbeben.js`). Gesehen am 2026-11-27.
- [ ] **Decke: «Der Durchlaufträger steht nicht im Gleichgewicht».** In der Konsole
      des Browsers stand am 2026-11-27 aus einem älteren Test ein Abbruch
      der Rechnung `decke.e2.rechnung`: am Ende eines Streifens blieben
      V = 6.0 N und M = 12.0 Nm übrig (`statik` in `decke/durchlauftraeger.py`,
      Schranke 10⁻⁶ der Lastsumme). Nicht nachgestellt; das Projekt des
      Benutzers rechnet fehlerfrei. Kommt es wieder: den Stand sichern und
      die Lasten am Ende des Streifens prüfen, etwa eine, die nur um die
      Rundung `GLEICH` neben dem Ende liegt.
- [ ] Kurzform hinter dem Auge: weitere Nachweise kennzeichnen. Heute die
      Platte – Biegung bei N = 0, Querkraft mit und ohne Bügel – und seit
      2026-11-18 die Querkraft im Bohrpfahl (Wendel, Druckdiagonalen, das
      Minimum im Erfüllungsgrad). Der Mikropfahl bleibt ohne: sein
      Widerstand ist schon zwei kurze Zeilen. Welche weiter, entscheidet der
      Benutzer.
- [ ] Decken: die Knoten der Lasten anderer Lastfälle bleiben in der
      Zeichnung als Punkte stehen, ohne ihre Last. Prüfen, ob sie mit ihr
      verschwinden sollen.
- [ ] Decken: eine schräge Richtung heisst nach ihrem Winkel, ihre
      Streifen «71.57° 1 … 71.57° 8», und der Bericht nennt den Winkel
      daneben noch einmal. Mit den Ergebnisbildern besser benennen –
      der Benutzer spricht von m_η.
- [ ] Decken: «Knoten einfügen» auf einer Kante, die zwei Platten
      teilen, setzt den Knoten nur in die gewählte Platte; die andere
      behält ihre Kante ohne ihn. Prüfen, ob beide ihn bekommen sollen.
- [ ] Decken: ein Klick auf «40 Streifen tragen nicht …» wählt nichts aus –
      Streifen sind keine Teile der Zeichnung. Die Platten darunter wären
      die Wahl; dafür müsste der Kern wissen, auf welcher Platte ein Träger
      liegt. Gefunden bei der Durchsicht vom 2026-11-19. Seit 2026-11-26
      steht daneben an jeder Platte, wo bei ihr Last ausfällt und warum –
      ein Klick darauf wählt sie; die Meldung je Fall wählt weiter nichts.
- [ ] Zeichenfenster: während eines Befehls heissen P und S «parallel»
      und «senkrecht», nicht Platte und Stütze. Erst Esc, dann die Taste.
- [ ] Decken, nach Vorgabe (`opencivil/decke/`): die automatische
      Aufteilung, wo Folie 31 nichts sagt (die Spannweite eines Kragarms
      zählt doppelt, entschieden wird im Schwerpunkt jeder Zelle; die Mitte
      eines Felds teilt geradlinig bis ganz in die kürzere Spannweite ab
      dem Verhältnis 1.5 – so gewählt vom Benutzer am 2026-11-25, statt
      «innerhalb 1 % je zur Hälfte, sonst ganz»); die Grösse des
      Stützenbereichs, wenn sie fehlt (ein Quadrat, so breit wie die Stütze
      oder der breiteste Träger über ihr – Folie 39 lässt sie offen);
      die Richtungen, die eine Platte selbst wählt (parallel zu den meisten
      Metern Rand, ein Rand quer dazu zählt mit; aneinanderstossende
      gemeinsam – seit 2026-11-26, `decke/richtungen.py`);
      Streifen in zwei Richtungen, die nicht rechtwinklig aufeinander stehen;
      die Linienlast als Band von 1 mm, die Einzellast über 1 × 1 m verteilt;
      ein Wechsel der Steifigkeit eines Streifens, näher als 1 cm an einem
      Lager oder einem anderen Wechsel, gilt dort (seit 2026-11-26,
      `decke/durchlauftraeger.py`, `WECHSEL`); die Bänder, die die Rechnung bei
      automatischer Aufteilung legt (seit 2026-11-26, `decke/baender.py`):
      durch jede Stütze in den Richtungen ihrer Platte, von Lager zu Lager,
      an einer Stütze am Rand ganz in der Platte,
      und innen an offenen Rändern, nur wo die Streifen quer dazu schon ein
      Lager haben; 1 m breit, als Vorgabe im Feld der Decke; auf zwei
      Lagern oder mehr, nie als Kragarm; nie längs über einer Wand; unter
      jedem Träger des Benutzers, die am Rand unter denen über Stützen;
      ein Rand bis 1e-3 rad neben einer Richtung der Platte legt das Band
      in diese Richtung.
      Die Norm sagt zu keinem etwas (geprüft am 2026-11-14): nach der
      statischen Methode gilt jede Aufteilung, die im Gleichgewicht ist
      (SIA 262:2025, 4.1.4.2.2), wenn das Verformungsvermögen gesichert ist
      (4.1.4.2.4); quer braucht es trotzdem mindestens 20 % der
      Hauptbewehrung (5.5.3.2). Die Einzellast selbst steht nach SIA 261:2020,
      Tabelle 8 auf 50 × 50 mm.
- [ ] Decken: B-B des Kolloquiums 4 weicht von der Musterlösung ab
      (−60.1 statt −58.5 kNm/m, Stützen 115.0/276.4 statt 115.5/275.1 kN),
      weil die App die Last aus C-C dort ablegt, wo sie aufliegt, statt mit
      dem Faktor 8.0 über die ganze Länge. Dem Benutzer so vorlegen.
- [x] **Konstruktive Regeln der Bewehrungssuche.** Erledigt (2026-12-03),
      siehe [[Entwicklung]]. Entschieden (Benutzer, 2026-12-03): «drei fest,
      zwei als Hinweis» – Teilung (5.5.3.1), lichter Abstand (5.2.3.2) und
      Mindestbügel nach (116) (5.5.3.4) hält die Suche ein, eingegebene
      Bewehrung, die sie verletzt, ist rot; Stäbe über ⌀30 (5.2.1) und
      Querbewehrung unter 20 % (5.5.3.2) sagt ein grauer Hinweis. Vorher:
      bei h = 200 mm fand die Suche eine Teilung von 250 mm, erlaubt sind
      240 mm.
- [ ] **Konstruktive Regeln: nach Vorgabe, nicht nachgeschlagen.**
      - Grund und Zulage einer Lage liegen abwechselnd: jeder Stab der
        weiter geteilten Reihe mitten zwischen zwei Stäben der enger
        geteilten (`lagenabstaende` in `nachweis/konstruktive_regeln.py`).
        Daraus Achsabstand und lichter Abstand der Lage; ohne eine Annahme
        liesse sich keines von beiden prüfen.
      - Der Querschnitt der Platte gilt als Bereich der grössten
        Beanspruchung (5.5.3.1). Wo er es nicht ist, schaltet man die
        Regeln aus; der Schalter steht nach Vorgabe auf ein.
      - Die Suche prüft den lichten Abstand nur in den x-Lagen: die y-Lagen
        folgen der x-Lage oder bekommen den Mindestdurchmesser in der
        gesuchten Teilung. Eine y-Zulage des Benutzers bei «y wie x» könnte
        so zu eng liegen; der Nachweis zeigt es dann rot.
- [ ] **Meldungen von etwas Falschem: gelb statt rot.** Unter der
      Bewehrung der Platte, in der Decke, im Balkensystem und anderswo
      steht eine Meldung von etwas Falschem gelb (`hinweis-warnung`), obwohl
      die Regel «rot ist, was falsch ist» sagt und `meldungshinweise` in
      `bausteine.js` «rot» verspricht; rot sind nur die Zeilen der
      Zusammenfassung. Gesehen am 2026-12-03 an «1. Lage: lichter Abstand
      28 mm < a_min = 32 mm». Vorschlag: eine eigene rote Art für Falsches
      (`meldungshinweise`, `unfertigHinweis`); gelb bleibt für Warnungen,
      die nichts Falsches melden, etwa «keine Schnittgrössen». Entscheid des
      Benutzers.
- [ ] **Verbundstütze: Kriechzahl 0 nach Vorgabe.** Das Knicken im
      Stahlbeton kriecht seit 2026-12-03 nach Vorgabe mit φ = 2; die
      Verbundstütze der Querschnittsanalyse (SIA 264, `stuetze_kriechzahl`)
      steht weiter auf 0. Vorschlag: die Stelle in SIA 264 nachschlagen,
      dann gleich behandeln. Entscheid des Benutzers.
- [ ] **Startbeispiel: ein grauer Mangel.** Unter der Zusammenfassung des
      Beispiels steht «Sprödes Versagen unter Zug – 3. Lage: nicht erfüllt
      (α_eff = 0.87), ausgeschaltet». Vorschlag: so lassen – das Beispiel
      zeigt damit, wie ein ausgeschalteter Nachweis sich meldet.
- [x] **Bügel und Längsbewehrung in einem Zug suchen.** Erledigt
      (2026-11-19), siehe [[Entwicklung]]. Vorher: mit «Bügel
      mitsuchen» sucht die Platte erst die Längsbewehrung, mit den alten
      Bügeln, dann die Bügel. Bei V_Ed = 400 kN/m und Bügeln ⌀10@200
      scheitert darum die Längssuche an der Querkraft, die Bügelsuche findet
      ⌀12@200, und erst ein zweiter Klick findet die Längsbewehrung (gesehen
      am 2026-11-19). Vorschlag: mit «Bügel mitsuchen» prüft die Längssuche
      die Querkraft mit Bügeln nicht, die Bügelsuche danach schon.
      Entschieden (Benutzer, 2026-11-19): so. Umgesetzt ohne jede Querkraft
      in der Längssuche, auch ohne Bügel vorher: sonst brauchte es dort
      weiter zwei Klicks (h = 300 mm, V_Ed = 250 kN/m).
- [ ] **Mehr Längsbewehrung statt Bügel?** Mit «Bügel mitsuchen» legt die
      Suche die kleinste Längsbewehrung und dann Bügel, wo nötig: bei
      h = 300 mm und V_Ed = 200 kN/m 3896 mm² und ⌀8@200. Mit 4419 mm² ginge
      es ohne Bügel – so sucht sie, wenn der Schalter aus ist. Möglich wäre,
      mit dem Schalter zuerst ohne Bügel zu suchen und nur, wo das nicht
      geht, mit; das kostet dann eine zweite Suche. Vorschlag: lassen, der
      Schalter sagt, wer die Querkraft trägt. Entscheid des Benutzers.
- [x] **Zu dünne Platte: obere und untere Lagen kreuzen sich.** Erledigt
      (2026-11-19), siehe [[Entwicklung]]. Vorher prüfte die Platte
      nur, dass die Überdeckungen zusammen kleiner sind als h
      (`QuerschnittEintrag.regeln`). Bei h = 80 mm und überall ⌀12 liegt die
      3. Lage 32 mm über der Unterkante, die 2. bei 48 mm: «Höhe der
      Distanzhalter −28 mm», und M_Rd wird gerechnet (Durchsicht vom
      2026-11-19). Vorschlag: sind Überdeckungen und Lagen zusammen höher als
      h, rechnet die Platte nicht und sagt es, wie heute bei den
      Überdeckungen; die Bewehrungssuche prüft vorab nur Dicke und
      Überdeckungen, damit sie eine zu dicke Bewehrung ersetzen kann.
      Entschieden (Benutzer, 2026-11-19): so.
- [x] **Doppelte Namen von Fällen schon am Feld abweisen.** Erledigt
      (2026-11-19): `opencivil/projekt/fallnamen.py`, siehe [[Entwicklung]].
      Vorher hielt ein doppelter Name nur seine Platte oder Analyse an, und
      sie sagte es oben im Fenster. Die sechs Fenster der Spannung-Dehnung-Analysen teilen sich
      aber eine Namensliste: der Doppelgänger kann in einem Fenster stehen,
      das man nicht offen hat. Vorschlag: das Namensfeld weist einen
      vergebenen Namen ab und sagt, wo er steht. Entschieden (Benutzer,
      2026-11-19): so.
      Strenger noch ein leerer Name: die Oberfläche lässt ihn nicht zu, aus
      einer bearbeiteten Datei aber hält er beim Lesen das ganze Projekt an
      («Platte 'Decke über EG', kombinationen 1: 'name' darf nicht leer
      sein.»), statt nur seine Platte (Durchsicht vom 2026-11-19).
      Entschieden (Benutzer, 2026-11-19): nur seine Platte oder Analyse
      rechnet nicht und sagt am Ort, was fehlt. Erledigt (2026-11-19),
      siehe [[Entwicklung]].
- [x] **α_min über α_max schon am Feld abweisen.** Erledigt (2026-11-19):
      `bereich(..., bis_feld="alpha_max")`, siehe [[Entwicklung]]. Vorher
      nahm das Feld α_min = 50° bei α_max = 40° an; die Analyse oder Platte
      hielt an und sagte es oben im Fenster (`neigungen_ordnen`). Ein Feld, dessen Grenze
      ein anderes Feld ist, kennt der Katalog nicht: `bereich` hat nur feste
      Grenzen. Vorschlag: `bereich(..., hoechstens="alpha_max")`, daraus die
      Regel im Kern und die Grenze am Feld, an einer Stelle (Durchsicht vom
      2026-11-19). Entschieden (Benutzer, 2026-11-19): so.
- [ ] **Dichten aus SIA 261.** 2400 und 2500 kg/m³ für Beton und Stahlbeton,
      7850 kg/m³ für Stahl stehen so in SIA 261:2020, Anhang A, Tabelle 28
      (mit g = 10 m/s²); SIA 262 nennt keine. Ob der Verweis eingetragen wird,
      entscheidet der Benutzer – bis dahin «nach Vorgabe».
- [ ] **Kriechzahl bei hoher Spannung.** Über 0.4·f_cm kriecht der Beton
      stärker, und die Norm erhöht φ (SIA 262:2025, 3.1.2.6.3, (14)). φ ist
      eine Eingabe; das Werkzeug prüft das nicht. Zur Kenntnis.
- [ ] Verformung und «Plattendicke optimieren»: **entschieden, noch nicht
      umsetzen** (Benutzer, 2026-10-16). Bei der Dickensuche wird der
      Verformungsnachweis ignoriert, denn w hängt von der Plattendicke ab: es
      gehört zur eingegebenen Dicke und wächst bei gleicher Last mit 1/h³.
      Kein Umrechnen mit (h₀/h)³. Erst umsetzen, wenn der Benutzer es sagt;
      bis dahin hält die Suche w fest wie eine Einwirkung.
- [ ] **Grenzwert der Durchbiegung wählbar?** L/350 steht in SIA 260:2013,
      Anhang A, Tabelle 3: häufige Last, Funktionstüchtigkeit und Komfort.
      Dieselbe Tabelle nennt L/500 (seltene Last, spröde Einbauten) und
      L/300 (quasi-ständige Last, Aussehen); welches Kriterium gilt, legt das
      Projekt fest (SIA 262:2025, 4.4.3.2.1). Die Tabelle meint je Zeile nur
      einen Teil der Durchbiegung – was nach dem Einbau dazukommt, was die
      veränderlichen Lasten bewirken, oder alles abzüglich Überhöhung; das
      Werkzeug hält die ganze samt Kriechen gegen L/350, strenger als jede
      Zeile ausser L/500. Vorschlag: ein Schalter 500 / 350 / 300, Vorgabe
      350. Entscheid des Benutzers.
- [x] **Grundbruch: ein Widerstandsbeiwert γ_R?** Erledigt (2026-12-03),
      siehe [[Entwicklung]]. SIA 267:2013 teilt Grundbruch- und
      Gleitwiderstand durch γ_R, in der Regel 1.0 bis 1.2, 1.0 nur bei
      bewährten, zuverlässigen Verfahren (8.5.2.1, (29), (30)). Das Werkzeug
      setzte 1.0; das Buch nennt die Tragfähigkeitsformel selbst eine
      Näherung (Kap. 9.2.9), sein N_γ liegt eher hoch (9.2.6). Entschieden
      (Benutzer, 2026-12-03): ein Feld γ_R, Vorgabe 1.2 – N_Rd und T_Rd
      sinken damit um 17 %.
- [ ] **Grundbruch: die Raumlast unter Wasser.** Das Buch bildet γ' aus
      der gesättigten Raumlast, γ' = γ_g − γ_w (Kap. 1.4); das Werkzeug hat
      nur ein γ und nimmt es auch unter dem Wasser. Mit γ = 21 statt
      γ_g = 22 kN/m³ wird γ' 11 statt 12, gut 8 % kleiner – sicher, denn
      γ' hält den Gleitkörper nieder; die Hilfe sagt es. Empfehlung: ein
      eigenes Feld γ_g für den Boden unter dem Wasser, Vorgabe 22 kN/m³.
      Entscheid des Benutzers.
- [ ] **Grundbruch: φ_k über 45°?** Das Feld nimmt bis unter 90°; die
      Tabellen des Buches enden bei 45°, eine Grenze nennt es nicht.
      Empfehlung: ab 45° ein Hinweis «ausserhalb der Tabellen des Buches»,
      keine Sperre. Entscheid des Benutzers.
- [ ] Grundbruch, ohne Stelle in der Quelle: Liegt das Grundwasser im
      Gleitkörper (T < H), verlangt das Buch eine Stabilitätsberechnung
      (Kap. 9.2.8, 9.2.10); gerechnet wird mit γ' wie in Lage 2. Bei
      ruhendem Wasser liegt das sicher, eine Strömung fehlt (SIA 267:2013,
      8.4.4.4 verlangt sie). Eine Klammer der Lastneigung unter null gilt
      null; das wird erst ab δ_R > 55° wirksam, wo das Gleiten längst nicht
      mehr erfüllt ist. Ein negatives σ_f gibt N_Rd = 0, die Formel zeigt es
      mit max[0; σ_f] (seit 2026-11-19). Bestätigt sind dagegen: b_γ mit tan φ (Tabelle
      9.2.18 lässt sich nur so nachrechnen) und die Partialfaktoren statt
      F_stat (SIA 267:2013, 5.3.2.1, 5.3.2.2, Tabelle 1).
- [ ] **Grundbruch und Gleiten, nicht gebaut** – SIA 267:2013 verlangt
      es, wo massgebend: die Ausmitte der Last mit der wirksamen Fläche
      A' = a'·b' (8.4.4.4, Figur 4; im Buch Kap. 9.2.11), bis dahin sagt
      die Hilfe, b und L als wirksame Masse einzugeben; das Kippen
      (8.5.3.6, (38)–(40)) und im Gebrauch die Ausmitte bis zur einfachen
      Kernweite (8.5.4.7); der Erdwiderstand vor dem Fundament (8.4.3,
      8.5.2.3, γ_M = 1.4) – ihn wegzulassen ist sicher; der Geländebruch
      (8.5.3.3, Kap. 14 der Norm); benachbarte Fundamente (8.4.4.3).
      Der Gleitkörper im Bild gilt für waagrechte Sohle und waagrechtes
      Gelände, wie die Formeln für L_Gl und H_Gl.
- [ ] **Setzung: die Startwerte einer neuen Berechnung.** Keine steht in
      einer Quelle. s_zul = 20 mm: die zulässige Setzung ist je Bauwerk
      festzulegen (SIA 267:2013, 8.5.4.1; Kap. 8.12), das Beispiel in
      Kap. 8.8 nimmt 2 cm. Δz_max = 0.5 m: das Buch schweigt, sein
      Beispiel teilt in 1 m. M'_E = 60 MN/m² bei M_E = 20: das Buch nimmt
      grob M'_E ≈ 8 bis 10 · M_E an (Kap. 5.3) – 3 · M_E ist weicher als
      jede Angabe. Wirkt nur, solange q_W > 0. Empfehlung: M'_E = 160
      (8 · M_E). Bestätigt: MN/m² statt kN/m² (nur die Anzeige, Tabelle
      8.4 trifft) und «starr» als Vorgabe (das Beispiel in Kap. 8.3 rechnet
      so). Entscheid des Benutzers.
- [ ] Setzung, nicht gebaut: Setzungsdifferenzen und Verkippung
      (Kap. 8.11 bis 8.13; SIA 267:2013, 8.5.1.2, 8.5.4.4), der zeitliche
      Verlauf (Konsolidation; 8.5.4.3), die Einflusstiefe als Abbruch
      (Kap. 8.4) – gerechnet wird bis zur untersten Schicht, und unter der
      Tabelle steht, wie viel J dort noch ist. Liegen darunter weichere
      Schichten, mahnt das Buch zur Vorsicht.
- [x] Der Dienst «bericht» und das PDF des lokalen Servers haben seit dem
      Wegfall des Knopfs «Bericht» keinen Weg mehr aus der Oberfläche.
      Entfernen, oder wieder erreichbar machen. (2026-12-10: das PDF ist
      weg, nach Wahl des Benutzers; den Dienst braucht der Zugang für Claude.)
- [ ] Obsidian: einmal im Tresor prüfen, ob Seiten mit Punkt im Namen
      (`opencivil.core.protokoll`) sauber verlinken. Sonst die Namen ohne
      Punkt schreiben.
- [ ] Keine Testumgebung für das JavaScript. Eine erste Brücke steht:
      `tests/test_markdown_js.py` gibt ein Modul ohne Imports node als
      `data:`-Adresse. Für die übrigen fehlt sie noch: `stabstellen`, `besterVersatz`,
      `naechsteStufe` und `beschriftungenEntzerren` sind rein und wären in
      wenigen Zeilen abgedeckt; geprüft wird bisher von Hand im Browser.
      Dazu jetzt das Modell des Zeichenfensters (`cad_modell.js`: Knoten
      anlegen, löschen, kopieren, je Element verschieben, zusammenführen),
      das Fangen und welche Ecke ein Klick nimmt.
- [ ] Keine Testumgebung für die Zeichenhilfen des Balkensystems
      (`bs_symbole.js`, die verbundene Zeichnung in `cad_modell.js`) –
      geprüft von Hand im Browser.

## Entschieden: Durchsicht der Fenster vom 2026-11-19

Was die Durchsicht «Die Bedienung erklärt sich selbst» gefunden, aber nicht
von sich aus entschieden hat. Der Benutzer hat am 2026-11-19 bei jedem Punkt
die Empfehlung gewählt, bei den Bildern alle Gruppen. Ein Punkt wird
abgehakt, wenn er gebaut ist. Was die Durchsicht selbst behoben hat, steht
in [[Entwicklung]] (Schritte 1 bis 13 und der Nachtrag zur Karte
«Schubfluss»).

- [x] **Ein fehlendes Material: grau oder rot?** Die Querschnittsanalyse
      zeigt «Linie 1: das Material … gibt es nicht mehr – eines wählen.»
      grau, weil nur etwas fehlt. Decke und Balkensystem zeigen denselben
      Satz rot, und die ganze Decke bzw. das ganze System rechnet nicht:
      dort hält eine Meldung die Rechnung nur an, wenn sie ein Fehler ist
      (`Meldung.fehler` heisst beides). Empfehlung: grau für ein fehlendes
      oder gelöschtes Material, rot nur für die falsche Art (ein Stahl als
      Beton); dafür «hält an» und «ist falsch» trennen.
- [x] **Die Meldung nennt die interne Kennung.** «das Material 'b9' gibt es
      nicht mehr»: 'b9' sieht der Benutzer nirgends, die Listen zeigen
      Namen. Empfehlung: «das gewählte Material gibt es nicht mehr – eines
      wählen.» Der Satz steht an einer Stelle (`materialgrund` in
      `opencivil/projekt/aufbau/kern.py`).
- [x] **«erfüllt, ∞» ohne Last.** Ein frisches Durchstanzen (V_d = 0) und
      eine frische Setzung (ohne Last, s = 0) stehen in der Zusammenfassung
      als «erfüllt» mit dem Grad ∞. Die Querschnittsanalyse sagt in
      derselben Lage «Keine Einwirkung → kein Nachweis.». Empfehlung:
      dasselbe hier; der Satz käme dann an eine
      Stelle für alle Nachweise (heute `OHNE_EINWIRKUNG` in
      `opencivil/nachweis/schiefe_biegung.py`).
- [x] **Durchstanzen: der Schalter Decke ↔ Bodenplatte lässt die Zahlen
      stehen.** c, c_v, q_d und die Biegebewehrung behalten ihren Wert, nur
      die Beschriftung wechselt: etwa q_d = 10 kN/m² «Eigengewicht und
      Nutzlast» heisst danach «Bodenpressung». Jede Zahl behält ihre Rolle im
      Nachweis, und 10 kN/m² als Bodenpressung liegt auf der sicheren
      Seite, ist aber kaum gemeint. Die Vorgaben sind für beide Arten
      dieselben, «die Vorgabe der neuen Art» gibt es also nicht. Empfehlung:
      die Zahlen lassen und nach dem Umschalten am Schalter sagen, was
      jetzt für die andere Seite gilt – «c, c_v, q_d und die
      Biegebewehrung gelten jetzt für die Bodenplatte: prüfen». Sonst: alles
      auf die Vorgaben zurück.
- [x] **Bilder an Schaltern**, wo Wörter nicht reichen (`wahlSchalter` kann
      Bilder zeigen), das stärkste zuerst. Entschieden (Benutzer,
      2026-11-19): alle. Erledigt am 2026-11-19, alle Gruppen, siehe
      [[Entwicklung]].
      - Durchstanzen «Lage» (`durchstanzen.js`): wo der Plattenrand liegt,
        steht heute erst in der Hilfe – je Stellung die Stütze mit dem Rand;
      - Pfahl «Kopf frei / eingespannt» und «Tragglied Rohr / Stab»;
      - Durchstanzen «Form»; Setzung «starr / schlaff» (Setzung im Punkt K
        oder in der Mitte);
      - Platte «ungünstig / günstig» (zwei Stäbe, oben bzw. unten bündig),
        «Zug oben / unten» im Verformungsfall, «Einlage, grösstes Mass»;
      - Querschnittsanalyse: die Linienart (verschmiert, Anzahl, Teilung),
        Start- und Endeisen; «nur einachsig» als Schalter mit zwei Bildern,
        Nulllinie waagrecht oder schief, statt Häkchen und Satz.
- [x] **Häkchen statt Schalter**: «überschreiben» beim eigenen Material
      (`material.js`) und «mit Bewehrung», «mit Schubwänden» in der Vorlage
      der Querschnittsanalyse (`qa_vorlagen.js`). Sonst ist jede feste Wahl
      ein Schalter. Empfehlung: Schalter.
- [x] **Zwei Striche in sichtbaren Texten**: Meldungen und Hinweise
      schreiben teils «--» («noch keine Kombination – unter «Einwirkungen»
      eine anlegen»), teils «–». Empfehlung: in allem, was der Benutzer
      liest, «–»; im Code darf «--» bleiben.

## Umbau: Befunde der Strukturdurchsicht vom 2026-11-19

Neun Durchsichten über das ganze Repo – Fundament und Ausgabe;
Querschnitt, Spannungsanalyse und Suche; Nachweise; Balkensystem und
Decke; Durchstanzen, Pfahl und Boden; Projekt und Dienst; die Apps mit
Zeichenfenster; die übrigen Fachfenster und Bilder; Rahmen und Stilblatt.
Die tragenden Punkte sind am Code nachgeprüft. Urteil: gutheissen mit
Änderungen. Das Fundament trägt (ein Rechenwerk, ein Weg zur Formel samt
Herleitung, `Art` im Balkensystem, `achsenkreuz`, der Steckbrief
`BAUTEILE` mit seinen Wächtern, kein Code mehr für alte Speicherstände).
Die Kosten liegen an drei Stellen, die durch alle Bereiche gehen: Zahl und
Herleitung kommen an einigen Stellen aus getrennten Rechnungen (1); die
Beschreibung eines Feldes steht nur halb im Katalog, den Rest schreibt die
Oberfläche ab (2); die Platte rechnet als Sonderfall neben dem gezeichneten
Querschnitt (3, 4). Empfohlene Reihenfolge: 1 und 6 (klein, still falsch
oder still leer), 7 (aus der Arbeit vom 2026-11-19), 2 vor der nächsten
Maske, 5 mit der Querschnittsanalyse in der Durchsicht der Fenster; 3 und
4 sind der grosse Umbau. Entschieden (Benutzer, 2026-11-19): alles, in der
empfohlenen Reihenfolge, 3 und 4 nach den kleinen.

- [x] **1. Zahl und Herleitung aus getrennten Rechnungen.** Erledigt
      (2026-11-20), alle fünf Stellen. Wo eine Zahl
      stumm gerechnet und daneben für die Herleitung ein zweites Mal
      zusammengestellt wird, kann der Bericht eine Rechnung zeigen, mit der
      nicht gerechnet ist.
      - Erledigt (2026-11-19): Grundbruch, die Formel in vier Formen. Jetzt
        `Spalte(N, s, d, g, b)` mit `produkt()` und `vorlage()`; `z`,
        `_produkt` und `Faktoren` sind weg, d_γ ist ein Wert.
      - Erledigt (2026-11-20): Durchstanzen, k_e. Die Wahl Näherung oder
        (57) stand viermal; jetzt `KeRegel` mit `KeNaeherung` und
        `KeExzentrizitaet` in `pruefung.py`, einmal gebaut in `pruefe`.
        `Schnittpruefung.k_e` fragt sie, `herleitung.k_e` schreibt nur.
      - Erledigt (2026-11-20): Kennzahlen der Platte. Der Querkraftnachweis
        löst seine Eingänge (`kurvenbeiwerte`, `buegelwerte`) und rechnet je
        Zugseite (`Kurvenbeiwerte.widerstand`, `Buegelwerte.suche`); Fall,
        Kurve, Bild und Kennzahl rufen dieselbe Rechnung. Die Kennzahlen lesen
        `bezuege_ohne_faelle` statt alle Eingänge mit einem Filter auf `m_Rd_`
        und wählen den Ansatz einmal.
      - Erledigt (2026-11-20): Decke. `traeger.statik` rechnet über
        `ebener_verlauf(…, EI=∞)`, ihre Stücke sind `EbenesIntervall`;
        `Stueck` und `traeger.extreme` sind weg. `vorderste_extreme` steht
        in `verlauf.py` und ist die Regel von `extremwerte`, für Stäbe und
        Decke, ebenso über alle Stäbe (`grenzwerte`, `massgebender` statt
        `nach_betrag`) – das erledigt Punkt 10 vom 2026-11-15.
      - Erledigt (2026-11-20): Knicken und Kennzahlen. Ob sie die Linie der
        Tragsicherheit teilen, entscheidet die `Linienquelle` neben
        `resistenzlinie`; Eingänge, Befund und Linie folgen ihr. Die
        Gleichheit ist `Rechenwahl.gleiche_linie` und vergleicht den Modul,
        wo ein Gesetz an ihm hängt.
- [ ] **2. Die Beschreibung eines Feldes steht nur halb im Katalog.**
      Wo ein Feld seinen `bereich` hat, ist der Katalog die eine Quelle für
      Einheit, Grenze und Satz. Daneben:
      - Erledigt (2026-11-20): jedes Zahlfeld hat seinen `bereich` oder ist
        eine Wahl, `TestJedesZahlfeld` wacht darüber; die Masken nehmen die
        Grenzen aus dem Katalog statt eigener `min`. Weg sind
        `PostenEintrag.regeln`, `QuerkraftbewehrungEintrag.regeln`, beide
        `EINHEIT_DER_FEDER` und `federeinheiten`; Platte, Knicken und
        Querschnittsanalyse nehmen die Einheit vom Feld (`als_groesse`).
        Ohne Einheit am Feld bleibt der Wert einer Last im Balkensystem:
        seine hängt an der Art (`EINHEIT_DER_LAST`). Die Masse der Vorlagen
        und die Kennwerte von Hand sind Zuordnungen, keine Felder – sie
        gehören zum letzten Punkt hier. Die Prüfungen in `Zeichnung._stab`,
        `_linie` und `_wand` bleiben: das Zeichenfenster liest die Elemente
        ohne die Prüfung der Felder, und eine Teilung null teilte dort
        durch null.
      - Vier Masken schreiben die Eingabetabellen des Kerns ab
        (`durchstanzen.js` `MASSE` und `ROTATION`, `grundbruch.js`,
        `setzung.js`, `pfahl.js`): Gruppen, Reihenfolge, Zeichen,
        Normstellen. `ROTATION.filter(([k]) => felder.has(k))` verschluckt
        ein neues Feld des Kerns still, bei Grundbruch und Setzung erscheint
        es nie. Die Zeichen laufen schon auseinander (k_δ im Kern, δ_k/φ_k in
        `grundbruch.js`), a_x hat drei Namen. Umbau: der Katalog liefert je
        Art die Gruppen `{titel, felder: [{feld, zeichen, beschreibung,
        referenz}]}` aus denselben Tabellen, ein Baustein
        `eingabekarten(art, eintrag, gelesen)` baut die Karten. Entschieden
        (Benutzer, 2026-11-19): die Masken holen Felder und Zeichen aus dem
        Kern; das ersetzt «Das Zeichen bleibt in der Maske» vom 2026-10-16.
        Wo Kern und Maske heute verschieden schreiben, bekommt der Benutzer
        die Liste. Erweitert Punkt 3c vom 2026-11-15. Erledigt für den
        Grundbruch (2026-11-20): die Tafel steht in `fundament.VORGABEN`
        (Bausteine `opencivil/core/vorgaben.py`), mit der kurzen Beschriftung
        der Maske neben der Beschreibung; `eingabekarten` baut die Karten,
        `tests/test_vorgaben.py` vergleicht Maske und Herleitung. Erledigt
        für die Setzung (2026-11-20): `setzung.VORGABEN` und `JE_SCHICHT`,
        die Schichten je mit ihrer Nummer (`Feld.nummeriert`); auch die
        Spalten der Schichten kommen aus dem Kern. Erledigt für den Pfahl
        (2026-11-20): `pfahl.VORGABEN` und `JE_SCHICHT`; der Spitzendruck hat
        eine eigene Gruppe «Fuss», damit sein Schalter vor ihm steht, und
        `Pfahlschicht.kurznamen` ist weg. Erledigt für das Durchstanzen
        (2026-11-20): `stelle.VORGABEN`; die Maske verteilt die Gruppen auf
        ihre Tafeln (`eingabegruppen`) und meldet eine, die keinen Platz hat.
        `MASSE` und `ROTATION` sind weg, a_x heisst überall «vom linken
        (Platten)rand». Damit erledigt. Seit 2026-11-26 wird jede Gruppe
        eine Kachel (`gruppenkapitel` in `kapitel.js`); `eingabekarten` ist
        weg.
      - Bilder tippen Einheiten: `GROESSEN` in `pf_verlauf.js` spiegelt
        `VERLAEUFE` samt Grenzschlüsseln (eine umbenannte Grösse
        verschwindet still), `platte_bilder.js` rund 35 Einheiten, die
        Pfahlskizze kN/m² neben kPa in der Maske. Umbau: die Grössen
        (`Anzeigegroesse`) kommen mit den Daten. Erledigt (2026-11-20):
        Verläufe, Diagramme der Platte und Pfahlskizze nehmen Zeichen,
        Einheit und Stellen aus den Daten (`achsentitel`, `masszahl` in
        `achsen.js`), die Skizze die Kennwerte der Schichten aus dem Feld.
        Noch selbst geschrieben, heute gleich wie im Kern: `GROESSE` in
        `qa_diagramme.js` (N, M_y, M_z), die Achsen von `spannungsbild.js`
        (ε, σ, z) und die Kennwerte in den Skizzen von Grundbruch und
        Setzung – derselbe Schritt, falls gewünscht. Der Hinweis «unter Zug
        mindestens 40°» unter der Neigungskurve steht als Text im JS.
        `GROESSE` ist erledigt (2026-12-11, Umbau 5.4: `INTERAKTION` im
        Kern); der Rest steht noch.
      - Knotenlasten: Art und Einheit von Hand, mit widersprüchlichen
        Rückfällen (`lastFelder` kNm für alles ausser «kraft», Zeichnung
        und Liste kN für alles ausser «moment»). Erledigt (2026-11-20): die
        Art ist eine Wahl im Kern (`Knotenlastart`), mit der Einheit
        derselben Last auf einem Stab; der Katalog gibt `knotenlastarten`
        wie die Stablasten, und Feld, Liste, Titel und Zeichnung lesen dort.
      - Dieselbe Grenze hinter dem Feld noch einmal. Erledigt (2026-11-20):
        `streifen.pruefen` (acht Prüfungen, die nie griffen), die Teilungen
        im Dienst der Suche, `katalog.duktilitaet`; eine Liste von Zahlen
        mit Bereich ist nie leer, das sagt ihr Feld. Der `Bereich` steht
        jetzt im Kern (`opencivil/core/bereich.py`): ein `Mass` für beide
        Arten von Vorlagen samt Achsabstand, die Kennwerte von Hand und
        jedes Feld prüfen mit ihm und geben der Maske dieselbe Angabe.
- [x] **3. «Welche Seite zieht» in fünf Formen.** Erledigt (2026-11-20):
      `Zugseite` ist die einzige Form. Die Lage der Platte sagt ihre Seite
      an einer Stelle (`Bewehrungslage.seite`), die Stahllage trägt sie
      (`Stahllage.seite`), `je_seite`, `zugposten`, `statische_hoehen` und
      die Kurvenbeiwerte der Querkraft gehen nach ihr. «Ein positives
      Moment zieht unten» steht nur in `Zugseite.aus_moment`, das
      Vorzeichen in `Zugseite.vorzeichen`. Bewusst geblieben: `positiv` an
      der Resistenzlinie (`kante`, `moment_bei`) ist ein Vorzeichen auf
      einer Achse, auch der Normalkraft, keine Seite; die Bewehrungssuche
      fragt nach der Tragrichtung x oder y, nicht nach der Seite. Siehe
      [[Entwicklung]].
- [ ] **4. Die Platte rechnet sich als Rechteck ein zweites Mal.** Zum
      grössten Teil erledigt (2026-11-20).
      - Erledigt (2026-11-20): die Platte baut ihren Querschnitt als
        `interaktion.Querschnitt` (`Gesetze.querschnitt`: Rechteck b×h, je
        Lage ein Stab), ihre Löser und die genaue Linie rechnen damit, und
        ihre Grenzen heissen wie beim gezeichneten Querschnitt. Weg sind
        `dehnungsfaecher.py`, `plattenfasern` und `Querschnittsloeser`.
        Siehe [[Entwicklung]].
      - Erledigt (2026-11-21): der Riss der Spannung-Dehnung-Analyse an
        einer Stelle (`spannungsanalyse/riss.py`, `Bruttoriss`), vom
        Benutzer gewählt. Die Platte reisst am Rechteck b×h als
        Bruttoquerschnitt, wie der gezeichnete Querschnitt:
        `M_Riss(N) = (f_ct,eff − N/A)·W` statt `M_Riss − N·h/6`; unter Zug
        t = h, am gezeichneten Querschnitt t = min(h; b). Dieselben Zahlen
        (vorher und nachher verglichen), nur die Herleitung der Platte ist
        neu; die des gezeichneten Querschnitts steht Wort für Wort wie
        vorher. Siehe [[Entwicklung]].
      - Offen: die Nachweise der Platte (sprödes Versagen, Zwängung auf
        Biegung) rechnen ihr Rissmoment weiter mit `rissmoment_rechteck`,
        die des gezeichneten Querschnitts am Bruttoquerschnitt – dieselben
        Zahlen, zwei Herleitungen. Und es bleiben zwei Paare,
        `Loeserpaar` und `Schnittpaar`: sie unterscheiden sich noch in der
        Tiefe (bei der Platte ein Wert, beim gezeichneten Querschnitt aus
        der Zeichnung), in der Dehnung am Ende und darin, dass die
        Nulllinie der Platte nie kippt.
      - Offen, verwandt, je ein eigener Umbau:
        - Erledigt (2026-11-21): Platte und Analyse teilen, was gleich ist
          – den Anfang der Knicknachweise (`Knickverfahren.__init__`),
          Thema und Namen der Rissnormalkraft (`Normalzwang`), Anlegen und
          Belegen der Kennzahlen (`Kennzahlprozedur`, auch für den Pfahl).
          Siehe [[Entwicklung]].
        - Erledigt (2026-11-21): das Fachwerk an einer Stelle.
          `fachwerk.py` besitzt die Druckfeldregeln (`ALPHA_MIN`,
          `ALPHA_MAX`, `ALPHA_ZUG`, `K_C`, `druckfeldgrenzen`) und die
          Suche `guenstigste(…)`; die Bügel der Platte, die Schubwände und
          die Wendel des Pfahls rufen sie. `Wandwiderstand` ist weg, eine
          Wand gibt einen `Buegelpunkt`. Siehe [[Entwicklung]].
        - Erledigt (2026-11-21): ein Urteil je Teil. `Fallausgang` führt
          Ausgang und Begründung; `Teilnachweis.je_teil` hat die Schleife
          einmal – für die Lagen der Platte, die Seiten des gezeichneten
          Querschnitts (`Richtungsnachweis`), die Fälle von Knicken,
          Spannungsbegrenzung, Verformung und Querkraft und die
          Kombinationen des Fundaments. Eigene Schleifen behalten mit
          Absicht: die Biegung mit Normalkraft (ihr Befund sammelt
          Auswertungen und je Fall M_Rd), die schiefe Biegung und die
          Schubwand (auch ein übersprungener Fall gibt Werte aus), der
          Pfahl quer und innen quer und das Erdbeben (mehrere Urteile je
          Fall) und die fehlende Bewehrung (sie rechnet nichts, jedes
          Urteil hat seine eigene Art). Siehe [[Entwicklung]].
- [x] **5. Nach dem Klick baut jede App mit Zeichenfenster selbst.**
      Erledigt (2026-11-20): `cad_app.js` fragt den Kern, baut die Liste
      unter der Zeichnung und das schwebende Fenster zur Auswahl für alle
      vier Apps mit Zeichenfenster, das Durchstanzen eingeschlossen; was
      ein Klick wählt, sagt `waehlbarVon` an einer Stelle. Siehe
      [[Entwicklung]].
- [x] **6. Still leer statt laut.** Erledigt (2026-11-20), alle fünf
      Stellen.
      - Erledigt (2026-11-20): `sinnbild` wirft für einen unbekannten
        Namen; «Ergebnisse» der Decke hat sein Bild, und der Test findet
        auch die Kapitel und die Knöpfe des Zeichenfensters.
      - Erledigt (2026-11-20): «⇒ erfüllt» steht immer hinter dem Grad;
        der Schalter `mit_urteil` ist weg, «Sprödes Versagen je Richtung»
        hat sein Urteil.
      - Erledigt (2026-11-20): eine Diagrammkarte nennt ihr Bild
        (`karte(titel, inhalt, {bild})`, gelesen mit `bildDer`); der
        Bericht sucht kein SVG mehr in der ganzen Karte.
      - Erledigt (2026-11-20): kein «Anlass» mehr. Ob gerechnet wird, sagt
        `rechnet: false` in der Zeile der App (die Skripte); «nur die Mitte
        neu zeichnen» ist `mitteAendern`.
      - Erledigt (2026-11-20): `nurStriche` wirkt; ohne `plt.grid()` steht
        kein Gitter, nur Striche am Rand, wie bei matplotlib.
- [x] **7. Aus der Arbeit vom 2026-11-19.** Erledigt (2026-11-20), alle
      vier Punkte.
      - Erledigt (2026-11-20): die Normalkraft der M-V-Kurve ist ein Feld
        der Platte, `querkraftkurve_normalkraft`, gespeichert mit dem
        Projekt; das Bild liest es über `Bauteil.eintrag`. Weg sind `n_ed`,
        die Anfrage `querkraftkurven`, `_normalkraefte`,
        `kurvenNormalkraft` und der Wächter gegen überholte Antworten.
      - Erledigt (2026-11-20): «unfertig» entsteht auf einem Weg. Ein
        `ProjektFehler` trägt Grund und Ort getrennt (`wo=`), jede
        Baufunktion wirft, auch was nur fehlt, und `aufbauen` nimmt
        `fehler.grund_bei(wo)`. Weg sind `ohne_ort` und das `Optional` der
        Baufunktionen; was dem Pfahl an Boden fehlt, steht bei seinen
        Regeln. Eine Querschnittsanalyse heisst in jeder Meldung so, nie mehr
        «Querschnitt». Der Ort in den Worten der Maske, offen seit
        2026-10-16, ist erledigt (2026-11-20): ein Element ohne Namen heisst
        mit dem Wort seiner Klasse und seiner Nummer (`IM_ORT`: «Lage 2»,
        «Linie 3»), sonst mit seiner Kennung («A1»). Seit 2026-11-21 auch
        jedes Feld und jede Liste: «Lage 2, Grund» statt «Lage 2, grund»,
        «Kombination 'K'» statt «kombinationen 'K'», siehe [[Entwicklung]].
      - Erledigt (2026-11-20): der Stabquerschnitt hat je Art ein eigenes
        Feld – `masse`, `kennwerte`, `profil`, `platte`, `analyse` –, und
        umschalten ist `setzen('art')`. Nach dem Zurückschalten stehen die
        alten Zahlen wieder da (Benutzer, 2026-11-19), auch die Wahl E₀ oder
        E_eq: bei einer Form wartet sie, statt dass der Querschnitt nicht
        rechnet.
      - Erledigt (2026-11-20): `tests/test_balkensystem.py` (1146 Zeilen)
        ist geteilt – Querschnitte und Materialien stehen in
        `test_balkensystem_querschnitte.py` –, ebenso `test_nachweis_mn.py`
        (1006): der Plattenquerschnitt steht in `test_plattenquerschnitt.py`.
        Eine Naht Ebene/Raum gab es in beiden nicht. Den Träger und die
        Platten der Tests haben `tests/traeger.py` und `tests/platten.py`.
- [x] **8. Dateien nahe oder über 1000 Zeilen.** Erledigt (2026-11-20).
      - Erledigt (2026-11-20): `tests/test_querschnittsanalyse.py`, 1076
        Zeilen – die Vorlagen, die leere Analyse und die verschmierten
        Stäbe stehen in `test_qa_vorlagen.py`; 819 Zeilen bleiben.
      - Erledigt (2026-11-20): `stil.css`, 2597 Zeilen, steht in neun
        Blättern unter `web/css/`, nach Bausteinen statt je App (Grundlage,
        Seite, Eingaben, Berechnung, schmale Geräte, Zeichenfenster,
        Notizbuch, Skizzen, Python). Geschnitten an den Abschnitten, die es
        schon gab: keine Regel hat ihren Platz gewechselt, die Brücke bindet
        die Blätter in der Reihenfolge ihrer Nummern ein. Fünf Regeln
        `[hidden]` sind eine, die 25 Farbregeln der Verläufe eine Variable je
        Grösse (`--verlauf`), fünf Klassen für leere Listen eine
        (`.leer-zeile`); das «…» der Vorschau bleibt, es ist ein Platzhalter.
      - Erledigt (2026-11-19): `grundbruch.py`, 996 Zeilen, ist geteilt in
        `fundament.py` mit dem gemeinsamen `Fundamentnachweis`,
        `grundbruch.py` (639 Zeilen), `gleiten.py` und `tragfaehigkeit.py`.
      - Erledigt (2026-11-20): `platte_bilder.js`, 936 Zeilen – der
        Bemessungspunkt, das Farbpaar erfüllt/nicht erfüllt und die Legende
        stehen als `bemessungspunkt`, `urteilsfarbe` und `legende` in
        `achsen.js`, für alle Bilder; `platte_bilder.js` hat noch 873.
      - Erledigt (2026-11-20): `interaktion.py`, 922 Zeilen – die Fläche
        der Widerstände, die nur ein Bild liest, steht in
        `querschnitt/widerstandsflaeche.py`; `interaktion.py` hat noch 815.
      - Erledigt (2026-11-20): `eintraege.py`, 910 Zeilen – Posten, Lage,
        Obergrenze und Bügel, die nur die Platte braucht, stehen in
        `projekt/platte.py`; `eintraege.py` hat noch 750.
- [ ] **9. Kleiner.**
      - Drainiert und undrainiert: im Pfahl ein Schalter, zwölfmal
        abgefragt; im Grundbruch heisst φ = 0 undrainiert. Der Erdwiderstand
        vor dem Fundament bräuchte eine dritte Form. Umbau: `Drainiert(φ, c)`
        und `Undrainiert(s_u)` als Typen. Entschieden (Benutzer, 2026-11-19):
        der Grundbruch bekommt den Schalter des Pfahls, «drainiert» mit φ
        und c, «undrainiert» mit s_u. Erledigt (2026-11-19), siehe
        [[Entwicklung]]; die Typen bleiben offen.
      - Durchstanzen: der `Ort` der Leisten führt fünf Werte der Herleitung
        als `None`; `_leisten_schreiben` hat 150 Zeilen. Erledigt
        (2026-12-11, Umbau 3.14): `_leisten_schreiben` schreibt die Nachweise
        in vier Teilen. Offen: die fünf Werte als `None` – die Durchsicht
        vom 2026-12-10 fand sie nicht wieder.
      - Der Bericht baut die Angaben der Platte selbst; die Schreibweise
        einer Lage steht dreimal (`menge_text`, `zusammenfassung.py`,
        `lagenaufbau.py`).
      - Was eine Art des Balkensystems zeigt (Achsen, Zeichen, Einheiten),
        steht in acht Tabellen der Herleitungen und in `EBEN`/`RAUM` von
        Hand. Welches I die Ebene nimmt, entscheiden drei Mechanismen.
      - Was auf null rundet, hat kein Vorzeichen – in `fest` und
        `einheiten.py`, nicht in `zusammenfassung._groesse` und
        `Kennzahl.text` («-0.0»). Zwei Markdown-Maskierungen
        (`bibliothek._maskieren`, `bericht/markdown.text_markdown`).
        Erledigt (2026-12-10): `fest` steht in `einheiten.py`, alle vier
        runden darüber; beide Maskierungen haben einen Kern,
        `ohne_auszeichnung`. Siehe [[Entwicklung]].
      - Schalter fünfmal gebaut (`richtungsWahl` hat einen Nutzer und eine
        tote Stellung «beide»); `zahlfeld` und `namensfeld` weisen mit zwei
        Wortlauten ab. `richtungsWahl` ist weg (2026-12-10): die
        Tragrichtung ist ein `zweiSchalter`. Die zwei Wortlaute: 5.1.
      - Versalien über Formelzeichen: 12-mal `uppercase`, 11-mal wieder
        aufgehoben, 14-mal `ist-wortlaut`. Entschieden (Benutzer,
        2026-11-19): Schalter ohne Versalien.
      - In den Zeilen von `apps.js` steht Ableitbares doppelt (`fehlt` neben
        `braucht`, `einrichten` dreimal gleich). Erledigt, gesehen am
        2026-12-10: die Zeilen baut `bauteil()` aus ARTEN; `braucht`
        bleibt bis 5.2: es nennt die Arten, ohne die «+» nicht anlegt, und
        das ändert sich erst, wenn «+» anlegt und grau meldet, was fehlt
        (Benutzer, 2026-12-10). Die Arten selbst kommen seit 3.8 vom Feld.
      - Ungenutzt: `betonstahl_frei`; nur in Tests: `beton_frei`,
        `formeln_sammeln` und `Formeleintrag`; der Alias `text_maskieren`.
        Erledigt (2026-12-10): alle weg.
      - Erledigt (2026-11-19): `naechsteKennung` vergab die
        grösste plus eins – LK3 löschen, die nächste hiess wieder LK3, und
        eine Diagrammzeile, die auf die gelöschte zeigte, zeigte still die
        neue. Dieselbe Regel in `cad_modell.js` 144. Entschieden (Benutzer,
        2026-11-19): eine Kennung wird nie wieder vergeben, und wer auf eine
        gelöschte zeigt, sagt es am Ort. Siehe [[Entwicklung]].

**Stand früherer Befunde:**
- Gewachsen: «Name oder Sorte» (18 Stellen, die Materialliste wird an 7
  Orten gebaut); Kern-Wissen in Hilfetexten; Proben gerade verbinden (neu
  `dk_schnitt.js` 127); der Adapter des Zeichenfensters (das Werkzeug
  «Schnitt» der Decke brauchte sieben Einträge in zwei Dateien); `schnell`
  (fünf Verhalten, zwei Nutzer); «Welche Seite x-Bewehrung hat» (siehe 3);
  «Teilung oder Stabzahl» (eine Kopie im Bericht); `systemart(` 13 Aufrufe.
- Geschrumpft oder erledigt: «Einheiten nicht an jedem Feld» (es bleiben
  Schnittgrössen, Lasten, Koordinaten, Federn); die Masken von Verformung
  und Knicken lesen `feldangabe`; Karten und Übersichten des Berichts hängen
  an der Zeile der App; eine fehlende Bauteilart meldet sich beim Laden;
  `querschnittsloeser.py` 914 → 827 Zeilen; `linie._grenze` ist weg (von
  Hand halbiert wird noch an vier Stellen); Punkt 4c vom 2026-11-15 («quer»
  am Knoten).
- Unverändert: 2, 3d, 4a, 4b (43 Stellen), 5, 6, 8, 9 und 10 vom
  2026-11-15; die Varianten im Kern; die dritte Zusammenfassung der
  Konsole (erledigt am 2026-12-11 mit 4.1: dieselben Karten wie Seite und
  Bericht); «Kennung statt Name»; `namensraum` und `mitIndex` im JS.

## Umbau: Befunde der Strukturdurchsicht vom 2026-11-15

Drei Durchsichten: der Rechenkern der Balkensysteme in 2D und 3D, die
Pfähle, die Oberfläche beider Balkensysteme – jeder Punkt am Code
nachgeprüft. Urteil: umbauen, bevor weiter darauf gebaut wird. Gerechnet
wird richtig, aber den gebetteten Stab lösen drei Programme, und Regeln des
Kerns stehen ein zweites Mal im JS. Empfohlene Reihenfolge: 1, dann 3a und
3b, dann 2 – vor Knicken oder 2. Ordnung am Pfahl; der Rest, wenn dort
ohnehin gearbeitet wird. Die Punkte 1, 3a und 3b und der kleine Umbau aus
Punkt 2 sind erledigt (unten unter «Erledigt zuletzt»); von Punkt 2 bleibt
der grosse.

- [ ] **2. Rest: der Pfahl liest am Raster ab und baut sein System
      selbst.** Seit dem kleinen Umbau rechnet er mit den Elementen und dem
      Verlauf des Balkensystems, nummeriert und baut aber selbst zusammen.
      Seine Nachweise lesen M, V und den Bodendruck an den Knoten ab; darum
      teilen Pfahl und Balkensystem gebettete Stäbe in Stücke von 1/(5β),
      wo für die Lösung 1/(2β) genügte. Kosten: Knicken oder 2. Ordnung am Pfahl zweimal
      zusammenbauen; rund 15 % Rechenzeit im Balkensystem. Umbau, gross:
      der Pfahl als lotrechter Stab eines ebenen Systems – dann fände er
      seine grössten Werte genau wie das Balkensystem, und beide könnten
      wieder gröber teilen.
- [ ] **3c. Die Eingabe der Pfähle entscheidet selbst, welche Felder
      gelten** – drainiert, Mantel eingegeben, Bohrpfahl, Kopf frei –,
      obwohl der Kern es weiss (`Pfahlschicht.kurznamen`, die Gruppen in
      `pfahl.py`); Durchstanzen und Spannungsanalyse holen das schon aus dem
      Kern. Die Texte laufen auseinander: «Durchmesser der Längsstäbe» im
      Kern, «Durchmesser der Stäbe» im JS. Umbau: `pfahldaten` liefert je
      Pfahl die Felder, die gelten. Teil erledigt (2026-12-11, 3.8): ob der
      Beton gilt, sagt der Kern an seinem Feld, wie beim Wasser von
      Grundbruch und Böschung; die Seite fragt `materialwahl`. Teil
      erledigt (2026-12-11, 3.11): welche Kennwerte einer Schicht die
      Zeichnung des Pfahls nennt, sagt ihr Verhalten im Kern
      (`Verhalten.festigkeiten`, im Katalog unter `verhalten`), ihr Zeichen
      ihr Feld; die Felder einer Schicht kamen schon aus den Gruppen des
      Kerns, die beiden Texte der Stäbe stehen am Feld. Offen: das
      Tragglied nur am Mikropfahl, das Abscheren nur mit gerechnetem Fuss
      und M_Ed nur am frei drehbaren Kopf entscheidet die Maske noch selbst
      (`pfahl.js`) – mit Phase 5 des Umbaus.
- [x] **3d. Von Hand abgeschrieben:** `HALT` in `bs_eigenschaften.js` (der
      Katalog schickt `halt`, und niemand liest es), die Vorgabe einer neuen
      Last (`vorgabenNeu`), die Vorsilben L, A und P, das Vorzeichenbild im
      Raum mit den Zahlen der Startansicht (`bs_texte.js` gegen `ANSICHTEN`
      in `cad_raum.js`). Erledigt am 2026-12-11 mit 5.7, das Vorzeichenbild
      rechnet seine Achsen aus der Startansicht.
- [ ] **4a. Die Pfahlart als Weiche:** rund 30 Abfragen im Kern, einige im
      JS; `Masse` hat Nullen als Vorgabe, «je Pfahlart ein Teil davon», und
      `innen.querschnitt` erkennt den Bohrpfahl an der Zahl der Werkstoffe.
      Umbau: ein Pfahlquerschnitt mit zwei Formen, einmal gebaut, mit EA,
      EI, Interaktion, Schub, Feldern und Bild.
- [x] **4b. «Im Raum?» gut zwei Dutzend Mal gefragt,** in vier Formen
      (`a.bs.raum`, `a.raum`, `v.basis`, die Zahl der Achsen);
      `cad_fenster.js` hatte vor der 3D-App keine solche Frage, jetzt
      sechs. `systemart` sucht die Art zwölfmal in allen Listen, obwohl
      `apps.js` sie kennt. Umbau: je Art ein Objekt, einmal gebaut, an
      `a.bs`; die Ansicht als Objekt, eben in `cad_ansicht.js`, im Raum in
      `cad_raum.js`; die Ebene immer mit Basis statt `null`.
      Erledigt am 2026-12-11 mit 5.7, anders als damals gedacht: was eine
      Art anders hat, sagt jetzt ihr Katalog (Lasten, Halt, Teile,
      Schrittweiten) oder ein Feld ihrer Klassen (β der Linie); `a.bs.raum`
      ist weg, das Lagerzeichen fragt das Fenster. Nicht umgebaut, nach
      Durchsicht: die Ebene mit Basis -- die Frage zöge nur um, nach
      `bs_symbole.js` (`zuMir`), `bs_diagramme.js` (Achsenkreuz) und
      `qa_skizze.js` --; die sechs Fragen in `cad_fenster.js` gelten dem
      Drehen und der Arbeitsebene, die es nur im Raum gibt; `systemart`
      bleibt, weil die Kapitel nur das System bekommen und ein Parameter
      `art` mehr die Stellen vermehrte, statt sie zu sparen.
- [ ] **4c. Still umgedeutet:** eine Last «quer» aus der Palette wird an
      einem Knoten senkrecht (`bs_zeichnung.js` 281); die massgebende Tiefe
      quer fällt ohne Stelle auf den Kopf zurück (`pfahl/quer.py` 318).
- [x] **5. Rest: feste Zahlen in der Hilfe der Pfähle.** Die Herleitungen
      nehmen 0.42, 4.5, γ_E = 1.5, b' = 3·D und γ_M,a = 1.4 seit 2026-12-10
      aus ihren Konstanten (Punkt 3.4); die Hilfe seit 2026-12-11 auch
      (5.9, `opencivil/pfahl/hilfe.py`).
- [ ] **6. Doppelte Bausteine.** Die Schichten des Pfahls zweimal
      (`boden.Profil`, `steifigkeit.Baugrund`), `lagen` zeichengleich in
      `pf_zeichnung.js` und `sz_zeichnung.js`; `lagerSymbol` und
      `raumlagerSymbol` mit gleichen Teilen. Teil erledigt (2026-12-11,
      3.11): `lagen` steht einmal in `gb_skizze.js`, die Grenzen der
      Schichten des Pfahls zählt `boden.grenzen` für Profil und Bettung.
      Profil und Baugrund bleiben zwei: das eine trägt die Spannungen, das
      andere die Federn. Offen: die Lagersymbole. Die Anbindung an den Kern steht
      seit 2026-11-20 einmal (`kernFragen` in `cad_app.js`).
- [ ] **7. `cad_fenster.js` hat 899 Zeilen**, 101 bis zur Grenze. Nähte:
      die Aktionen der Auswahl nach `cad_auswahl.js` – dann fällt der Haken
      `a.aktionen` weg –, die Bedienung im Raum in die Ansicht aus 4b, die
      Eingabe mit Maus und Tasten (rund 260 Zeilen) in eine eigene Datei.
- [x] **8. Klein.** `stahlprofile/formen.py` schreibt `_flaeche`, `_iy`, `_iz`
      und `_it` aus `querschnitte.py` ab, nur in cm, obwohl `_in_cm` genau
      das tut. (`nur_drehung` und `transponiert_mal` sind mit Punkt 1
      weggefallen.) Erledigt (2026-12-10): die Profile nehmen
      `formel_a`, `formel_iy`, `formel_iz` und `formel_it` der Vorlagen
      und rechnen sie mit `_in_cm` um.
- [x] **9. Die Geometrie des Raums gehört jetzt beiden Arten.** Seit Punkt
      1 rechnet auch die Ebene mit `stabwerk3d/raum.py` und
      `stabwerk3d/stab.py`, und `stabwerk/stab.py` ist nur noch der ebene
      Teil, aus dem der Stab im Raum besteht. Die Pakete trennen damit nicht
      mehr Ebene und Raum. Umbau, wenn dort ohnehin gearbeitet wird: beide
      Dateien nach `stabwerk/`, `stabwerk3d/` behält Modell, Rechnung und
      Herleitung des 3D-Balkensystems. Erledigt (2026-12-11, Umbau 3.13),
      weiter als gedacht: `stabwerk3d/` gibt es nicht mehr, und beide
      Systeme haben eine Herleitung. Siehe [[Entwicklung]].
- [x] **10. Extremwert null an zufälliger Stelle.** Erledigt
      (2026-11-20) mit Punkt 1 vom 2026-11-19: `extremwerte` nimmt bei
      gleichen Werten die vorderste Stelle. Ist die Durchbiegung
      eines Stabs überall null – etwa bei einem, der nur Normalkraft trägt –,
      nennt die Tabelle der Extremwerte für 0.00 mm eine Stelle x, die nur
      vom Rundungsrauschen abhängt; seit Punkt 1 an sechs Stellen der
      Beispiele eine andere als vorher. Umbau: Werte, die sich bis auf
      Rundung gleichen, nehmen die erste Stelle.

## Umbau: Befunde der Strukturdurchsicht vom 2026-11-09

Vier Durchsichten über das ganze Repo (Rechenkern; Projekt, Dienst und
Fachmodule; Oberfläche; Durchstanzen), jeder Punkt am Code nachgeprüft.
Urteil: gutheissen mit Änderungen. Im Kern ist nichts verheddert, und die
Schichten sind sauber. Vor der nächsten Bauteilart und vor dem nächsten
Schritt beim Durchstanzen braucht es aber einen Umbau: drei Muster stehen
schon dreifach da. 1 und 2 sind am 2026-11-09 erledigt, 3 bis 12 am
2026-11-10 (siehe [[Entwicklung]]). Offen ist nur, was darunter steht.

**Im übrigen Repo, neu gefunden:**

- **cad_fenster.js hatte 1138 Zeilen** – am 2026-11-15 entlang dieser
      Nähte geteilt, jetzt 899; was noch hinausgehört, steht in der
      Durchsicht vom 2026-11-15, Punkt 7.

**Stand der früheren Befunde:** fast alle offen. Teilweise behoben: die
Grenze x/d kommt aus dem Katalog (nachweise.js), editor.js nennt keine
Normstelle mehr, Meldungen nennen das Feld, `print(ergebnis)` nutzt
`zusammenfassen`. Behoben: die d_v-Regel steht einmal
(`Kurvenbeiwerte.hoehen`). Gewachsen: die Halbierungen (dazu dicke.py und
qa_gebrauch.py), die Materiallisten im JS (dazu durchstanzen.js), die
Grundlage der Zeichenfenster (siehe 3) und das Kern-Wissen im JS (dazu
durchstanzen.js).

## Umbau: Befunde der Strukturdurchsicht vom 2026-10-25

Vier Durchsichten über das ganze Repo, jeder Punkt am Code nachgeprüft.
Die Punkte im Rechenkern sind am 2026-10-25 behoben, siehe [[Entwicklung]]
– bis auf zwei, die auch die Oberfläche betreffen: die Stablinie vor dem
Bauen und die Einheiten am Feld. Offen sind sonst die Punkte der
Oberfläche. Was in den Abschnitten darunter schon steht, steht hier nicht
noch einmal: die Grundlage der Apps mit Zeichenfenster, die
`Fallauswertung`, die Dateien über 1000 Zeilen.

- [ ] **Sechs eigene Zwischenspeicher für Nebenanfragen** (`qa_zeichnung.js`,
      `bs_zeichnung.js`, `qa_diagramme.js`, `bs_diagramme.js`, `app.js`,
      `bericht.js`) mit drei Regeln für Fehler: ohne Antwort des Kerns
      bleibt die Querschnittsanalyse still ohne Geometrie, das
      Balkensystem zeigt den Fehler. Besser `nachgefragt(schluessel,
      abdruck, holen)` mit `{daten, alt, fehler}` – gehört zur Grundlage
      der Apps mit Zeichenfenster unten.
- [ ] **Der Adapter des Zeichenfensters ist ein Sammelsurium:** 32 Glieder,
      14 davon braucht nur eine App. Das Fenster gibt den Namen des
      Werkzeugs weiter, und die App verzweigt danach erneut. Besser: das
      Verhalten an die Tabellen der Werkzeuge und Arten hängen, die das
      Fenster ohnehin durchläuft; ebenfalls Teil von `cadApp`.
- [ ] **Arten als Text oder Schalter statt als eigener Typ** (die Art des
      Stabquerschnitts, die Querkraft, «einachsig», die Bewehrung der
      Querschnittsanalyse und M–χ oder N–ε sind seit 2026-10-25 behoben):
      Die Beschreibung einer Stablinie fragen vor dem Bauen noch die Prüfung
      der Zeichnung, `geometrie.linienflaeche` und die Liste unter der
      Zeichnung (`zeichengeometrie.geometrie`) je nach Art ab – dort ist
      der Stahl noch eine Kennung, kein Baustoff.
- [ ] **Die Oberfläche wiederholt Kern-Wissen, neu dazugekommen** (zum
      Punkt «Keine Rechnung und keine Norm in der Oberfläche» unten):
      `bs_zeichnung.js` kopiert die Lastrichtungen aus dem Kern; Einheiten
      und Stellen der Diagramme stehen in `bs_diagramme.js` neben
      `balkendaten.py`; `plattenkapitel.js` wiederholt «x/d ≤ 0.35», «L/350»
      und eine Normstelle.
- [ ] **Eine fehlende Bauteilart fällt in der Oberfläche still weg**
      (`bericht.js`). Im Kern führt der Aufbau seit 2026-10-25 nur noch
      die Bauteile; Objekte und Nachweise je Art und Feld sind Sichten
      darauf, und Zuordnung und Angaben laufen über die Bauteile.
- [ ] **Einheiten nicht an jedem Feld.** Der Katalog bringt seit 2026-10-25
      die Feldangaben jeder Klasse von Einträgen, aus einem Durchgang über
      den Baum der Beschreibung. Viele Felder tragen ihre Einheit aber
      nicht – `KombinationEintrag.M_Ed` und Co. –, und die Oberfläche
      schreibt sie darum selbst («M_Ed [kNm]» in `plattenkapitel.js`).
      Besser: die Einheit ans Feld (`bereich(einheit=…)`), dann liest die
      Maske sie aus dem Katalog – zusammen mit «Einheiten der Platte beim
      Bauen ein zweites Mal» unten.
- [ ] **Kleineres:** sieben Helfer bauen SVG-Pfade, und die Diagramme
      kennen zwei Regime für Farben.

## Umbau: liegen geblieben bei der Durchsicht vom 2026-10-18

Vier Durchsichten (Wiederverwendung, Vereinfachung, Effizienz, Wurzel) über
die Phasen 4 und 5; was sich ohne Umbau ausserhalb dieser Arbeit beheben
liess, ist behoben (siehe [[Entwicklung]]). Liegen blieb:

- [ ] **Einheiten der Platte beim Bauen ein zweites Mal:** `Groesse(eintrag.h,
      MM)` und Co. für h, b, Überdeckungen, D_max, Einlagenhöhe, w, L und die
      Knicklängen, obwohl die Felder ihre Einheit tragen. Besser
      `eintrag.si(…)` wie die Analyse. Die Masken von Verformung und Knicken
      schreiben ihre Einheiten und `min: 0` noch selbst; der Katalog hätte
      sie (`feldangaben(VerformungsfallEintrag)`, `KnickEintrag`).
- [ ] **Der Rand des Gleichgewichts wird viermal von Hand halbiert**
      (`linie._grenze`, N_Rd beim Knicken, `gebrauchsebene._rand`,
      `Faserloeser._rand`), mit vier Abbruchregeln; `core/suche.py` kennt
      diese Suchform nicht.
- [ ] **Teilung oder Stabzahl** steht als `art`/`abstand`/`anzahl` und als
      `art_y`/`abstand_y`/`anzahl_y` da; die Rechenobjekte wandeln es zurück
      in «eine Zahl ist None». Besser ein gemeinsamer Eintrag für beide.
- [ ] **Die Grössen einer Linie** (Zeichen, Einheit, Stellen) stehen in den
      Diagrammdaten (`_LINIENGROESSEN`) und in der Herleitung je für sich;
      das JS zerlegt die Zeichen mit einem regulären Ausdruck (`mitIndex`).
- [ ] **Material in der Oberfläche:** «Name oder Sorte» steht 14-mal im JS,
      im Kern als `anzeigename`; `materialwahl` ist privat in
      `qa_zeichnung.js`, die Platte baut ihre Auswahl selbst; «Beton» und
      «Betonstahl» stehen in drei JS-Tabellen neben `Baustoffart.beschriftung`.
- [ ] **Kleineres:** Welche Seite x-Bewehrung hat, fragen Kennzahlen,
      Verformung und Querkraft je für sich · `Aufbau.kennzahlen` lesen nur
      noch Tests · `protokoll_mit_buegeln` nimmt `seite` als Text an und
      bekommt eine Zugseite · zwei kleine Einsparungen im Löser (−4 % der
      Faserdurchläufe, Zeit im Rauschen) sind nicht gemacht.

## Umbau: Befunde der Durchsicht vom 2026-10-16

Sechs Durchsichten über die Arbeit vom 15. und 16. Oktober (42 Commits);
jeder Punkt ist am Code nachgeprüft. Umgesetzt ist der ganze Plan: die vier
Fehler mit Folge, Phase 2, Prüfen und Wahlfelder, Phase 3, Platte und
Querschnitt als ein Nachweis (beide 2026-10-17), Phase 4, Löser und
Kennzahlen, und Phase 5, die Oberfläche (beide 2026-10-18, siehe
[[Entwicklung]]). Hier steht, was dabei liegen blieb oder neu auffiel.

- [ ] **Die Karten des Berichts je Bauteilart** stehen noch neben den Zeilen
      von `apps.js`: `UEBERSICHTEN` und `DIAGRAMME` in `bericht.js`. In die
      Zeilen ziehen sie erst, wenn `plattenkarten` und `spannungskarten` aus
      `bericht.js` ausziehen – sonst importierten sich `apps.js` und
      `bericht.js` gegenseitig.
- [ ] **Kern-Wissen im JS, neu dazugekommen:**
      - Das Querschnittsbild einer Analyse (Punkt aus N und M oder aus
        Randdehnungen) beschriftet seine Zahlen selbst mit kN, kNm, ‰, 1/m
        und mm – wie seine Zeichendaten sie liefern (`_bild_dict`). Die
        Linien bringen ihre Grössen seit 2026-10-18 mit.
      - Die Situationszeichnung des Grundbruchs (`gb_zeichnung.js`)
        beschriftet b, t, t₁, α, β und q_Ed selbst mit m, ° und kPa; ihre
        Geometrie rechnet ohnehin in m und Grad. Ganz aus dem JS gehen diese
        Einheiten erst mit Situationsdaten des Kerns in SI.

      Besser: Der Katalog liefert je Feld Einheit, Bereich und Wahl
      (`katalog.felder`, seit 2026-10-18 beim Grundbruch und bei den
      Neigungen); die übrigen Masken folgen. Das Zeichen bleibt in der Maske:
      im Kern steht es an der Rechnung, nicht am Feld.
- [ ] **Kleineres:**
      - Aus dem früheren Punkt C2 ist «je Rechenart eine Tabellenzeile»
        nicht gemacht.
      - Grundbruch: Das Nachweisgerüst steht zweimal, und im Zweig «zu
        schräg» steht im Befund N_Rd = 0 aus den Vorgaben der Datenklasse
        (das Urteil zeigt dort seit 2026-10-25 Striche und den Hinweis).
      - Die Summe von Grundbewehrung und Zulage hat zwei Formelseiten:
        [[Bewehrung der Lage]] (`protokoll_lage`, auch die Verformung) und
        [[Bewehrungsquerschnitt der zusammengefassten Lage]] (Handrechnung).
        Zusammenlegen hiesse, eine Seite umzubenennen.
      - Die leere Lage bekommt still den ersten Stahl.
      - Die Pakete laden über vier Schichten, obwohl Pyodide es selbst kann
        (`loadPackagesFromImports`). Das ändert eine mitgelieferte Datei.
      - Eine Meldung nennt ihren Ort mit den Feldern der Datei («Platte
        'Decke', lagen 2, grund: …»), nicht mit den Wörtern der Maske
        («2. Lage, Grundbewehrung»). Gehen könnte das mit einer Bezeichnung
        je Feld, wie sie der Katalog in Phase 5 ohnehin bekommt.

## Umbau: Befunde der Strukturdurchsicht (2026-10-12)

Neun Durchsichten haben je einen Bereich ganz gelesen; jeder Punkt ist am
Code nachgeprüft. Reihenfolge nach Empfehlung. Ziel jedes Punkts ist, dass
etwas wegfällt, nicht dass es umzieht. Behoben sind der dringendste
Befund, die gemischten Stahlsorten, dazu «Ergebnisse in den Rechenlauf»,
«Ein Steckbrief je Bauteilart», «Eingaben an einer Stelle prüfen» und
«Ein Modell der Werkstoffgesetze» (siehe [[Entwicklung]]).

- [ ] **Eine Grundlage für die Nebenanfragen.** Die Zeichenfenster haben
      seit 2026-11-10 eine (`cadApp` in `cad_app.js`: Lesen, Schreiben,
      Fenster, Liste, Markierung, Vergessen). Offen ist der zweite Teil:
      selbstgebaute Zwischenspeicher für Nebenanfragen mit eigenen
      Fehlerregeln (`bs_diagramme.js`, `qa_diagramme.js`, `app.js`,
      `bericht.js`). Die beiden Diagramme hängen seit 2026-11-10 an der
      Fassung des Projekts und an `ansichtVon`, ihre Anfrage mit Uhr und
      Verzug steht aber noch zweimal da; die Geometrie der Analyse und die
      Übersicht des Systems fragen je auf ihre Art. Besser:
      `nachgefragt(schluessel, holen)` merkt sich Antworten bis zur
      nächsten Fassung.
- [ ] **Keine Rechnung und keine Norm in der Oberfläche.** Beim
      Darüberfahren verbindet `bs_diagramme.js` zwei Proben gerade, obwohl
      der Kern den Wert genau kennt; Grenzwerte und grösste Durchbiegung
      wählt das JS selbst (dieselbe Regel in `stabwerk/herleitung.py`).
      Hilfetexte wiederholen Regeln des Kerns – «x/d ≤ 0.35»
      steht neben einem Feld bis 0.5 (`nachweise.js`) –, eine Normstelle
      steht in `editor.js`, Wert-IDs werden aus Text nachgebaut
      (`zustand.js` `namensraum`). Besser: eine `Fallauswertung` im
      Stabwerk für Herleitung und Bildschirm – für die Lagerkräfte gibt es
      sie schon (`Systembefund.lagerkraefte`) –, Anzeige auf der nächsten
      Probe, Hilfetexte und Formeln aus denselben Konstanten über den
      Katalog.
- [ ] **Balkensystem: Kennung statt Name.** Ein Fall wird an seinem Namen
      erkannt, gleiche Namen sind darum verboten – seit 2026-10-15 als
      Meldung am System, nicht mehr als Fehler des ganzen Projekts. Stäbe
      und Lasten werden in vier Durchgängen aufgelöst, mit einem Schalter
      `melden`. Besser: LF1/LK1 als Identität, Lasten einmal je Fall
      auflösen. («Fest» als `math.inf` ist seit 2026-10-25 ein `Halt`.)
- [ ] **Varianten im Kern – deine Entscheidung.** `prioritaet`,
      `bedingung`, `anwendbar`, `verworfene_varianten` benutzt ausserhalb des
      Kerns niemand. Wer zwei Berechnungen für denselben Wert anmeldet
      (kopierter Namensraum), bekommt keinen Fehler, sondern still eine
      Variante; die zuerst angemeldete gewinnt. Empfehlung: ein Erzeuger je
      Wert, `registriere` wirft beim zweiten. War eine Gründungsentscheidung.
- [ ] **Dateien über 1000 Zeilen**, je entlang einer Naht, die schon da ist:
      `cad_fenster.js` (Bedienung, Rückgängig, Punkteingabe auslagern; die
      Befehle stehen in vier Listen, Knöpfe täuschen Tastendrücke vor),
      `stil.css` – geteilt am 2026-11-20, nach Bausteinen statt je App;
      `cad_fenster.js` 1138 – geteilt am 2026-11-15, jetzt 902.
      `querkraft.py` und `querschnitt/platte.py` sind
      geteilt (2026-10-25); die Regel für d_v steht in Kurve und Nachweis
      ohne Bügel noch je einmal.
      `nachweise.js`, `spannungsanalyse.py` und `aufbau.py` sind geteilt,
      `querschnittsloeser.py` liegt bei 743.
- [ ] **Kleineres:** ~~`print(ergebnis)` hat eine
      dritte, abweichende Zusammenfassung (`konsole.py`)~~ – erledigt am
      2026-12-11 (4.1), sie zeigt dieselben Karten · die Herleitung am
      Bildschirm lässt unbekannte Blockarten still weg (`bericht.js`) ·
      `BEREICHE.get(…, "")` legt eine neue Art
      still unter «Weitere» · der Schalter `schnell` bündelt vier Verhalten
      für zwei Nutzer.

## Offene Normfragen — deine Fragen, unbeantwortet

Diese Punkte sind **nicht** entschieden. Eingebaut ist je eine Annahme; wo die
Prüfung vom 2026-11-14 den Bereich schon erreicht hat, steht dabei, was die
Norm dazu sagt.

- [ ] **Vorlage Trapez: Dicke der Schubwand nach Vorgabe**
      (`opencivil/querschnitt/vorlagen.py`, `_trapez`, seit 2026-11-27).
      Die Vorlage gibt der Wand die engste Breite zwischen den beiden
      Stablagen: bei b oben 400 und b unten 300 mm die Breite auf der Höhe
      der unteren Stäbe, etwa 309 mm. Die kleinere Breite gibt den kleineren
      Widerstand der Druckstrebe (Gl. (47)); nicht nachgeschlagen, ob
      SIA 262:2025 für einen Steg mit veränderlicher Breite etwas sagt. Die
      Dicke lässt sich nach dem Einsetzen an der Wand ändern.
- [ ] **Spannstahl gedrückt** (`opencivil/querschnitt/werkstoffgesetz.py`,
      `Spannstahlgesetz`, seit 2026-11-26). Figur 17 der SIA 262:2025
      idealisiert nur den Zug (4.2.3.3); nach Vorgabe, nicht nachgeschlagen,
      trägt der Spannstahl gedrückt nichts. Ein vorgespanntes Glied kommt
      nie dorthin – seine Vordehnung ist grösser als jede Stauchung des
      Betons –, ein schlaffes ohne Vorspannung schon. Bestätigen oder sagen,
      ob er gedrückt wie der Betonstahl tragen soll.
- [ ] **Baustahl, Grenzdehnung nach Vorgabe**
      (`opencivil/material/baustahl.py`, `DUKTILITAET`). Die Linie des
      Baustahls endet bei ε_ud = 15·ε_y, für S355 bei 25.4 ‰. SIA 263:2013
      nennt keine Grenzdehnung; 15 ist das kleinste Verhältnis von Bruch-
      zu Fliessdehnung, das 3.2.2.4 für die plastischen Verfahren verlangt.
      Bestätigen oder eine andere Zahl nennen. Wirkt seit 2026-11-26 in den
      Spannung-Dehnung-Analysen: dort endet die Linie eines Stahlquerschnitts.
- [ ] **Wasser, 1000 kg/m³ nach Vorgabe** (`opencivil/material/fluessigkeit.py`,
      seit 2026-11-27). SIA 261:2020 rechnet den Wasserdruck mit der
      Raumlast γ_w,k (4.4.2.1, Gl. (8)), nennt aber keine Zahl; die
      Flüssigkeiten in Anhang A, Tabelle 30, sind Lagergüter, das Wasser
      steht nicht darunter. Mit g = 10 m/s² gibt das γ_w = 10 kN/m³, die
      Vorgabe des Feldes γ_w von früher. Bestätigen oder eine Normstelle
      nennen.
- [ ] **Profilblechstahl, nach Vorgabe** (`opencivil/material/profilblech.py`,
      seit 2026-11-27).
      - Die Linie endet wie beim Baustahl bei ε_ud = 15·ε_yp, für SE 350 G
        bei 25 ‰. Weder SIA 264 noch SIA 263 nennen eine Grenzdehnung.
      - Ein neuer Profilblechstahl beginnt mit SE 350 G; 3.3.1 nennt
        SE 320 G und SE 350 G als üblich, aber keine zuerst.

      Bestätigen oder eine andere Zahl und Sorte nennen.
- [ ] **Blechverbunddecke, nach Vorgabe eingebaut**
      (`opencivil/verbund/blechdecke.py`, `opencivil/nachweis/qa_blechverbund.py`,
      seit 2026-11-27). Jede Annahme steht auch in der Herleitung.
      - Das Blech ist gleich dick, seine Fläche gleichmässig über die
        Abwicklung verteilt; Sicken und Ausrundungen zählen nicht.
      - Gedrückt trägt das Blech nichts: es beult. Ohne Moment zählt es
        gezogen, unter negativem Moment nicht (5.4.3.2).
      - Mit zwei Einzellasten bleibt der Abstand a, wie eingegeben, auch im
        End- oder Innenfeld: die Norm sagt nicht, ob er im gleichwertigen
        Einfeld kürzer wird.
      - L/d_p rechnet mit der eingegebenen Spannweite, nicht mit der des
        gleichwertigen Einfelds.
      - τ_cd in (26) und γ_v = 1.25 in (28) bleiben, auch wo die
        Tragsicherheit charakteristisch rechnet.
      - Eine Analyse rechnet eine Decke; eine Decke hat höchstens 100 Rippen.
      - Wo bei einer Normalkraft selbst das grösste Moment dieser Zugseite
        in die Gegenrichtung zeigt, ist der Widerstand null.

      Vorschlag: so lassen. Entscheid des Benutzers.
- [ ] **Holz, Grenzstauchung nach Vorgabe** (`opencivil/material/holz.py`,
      `STAUCHBARKEIT`, seit 2026-11-26). Elastisch-plastisch geht der Druck
      bis ε_cu = 3·ε_c,0,d, bei C24 bis 3.27 ‰. SIA 265:2012, 3.1.2.2 lässt
      das Fliessen zu, wo ein Bauteil plastisch stauchen kann, und nennt
      keine Grenze. Bestätigen oder eine andere Zahl nennen. Wirkt seit
      2026-11-26 in den Spannung-Dehnung-Analysen, wo das Holz
      «elastisch-plastisch» rechnet.
- [ ] **Holz: wo die Linie der Biegung endet – zu entscheiden**
      (`opencivil/spannungsanalyse/rissfrei.py`, seit 2026-11-26). Das
      Gesetz des Holzes bricht auf Zug bei f_t,0,d; so endet die M-χ-Linie,
      wo der gezogene Rand f_t,0,d erreicht – beim Rechteck 200 × 400 mm aus
      C24 bei 8 · W = 42.7 kNm. Der Nachweis der Biegung nach SIA 265 rechnet
      mit f_m,d und gibt seit Schritt 13 in der Kachel «Tragsicherheit»
      14 · W = 74.7 kNm. Ein Gesetz kann nicht beides: mit f_m,d trüge der
      reine Zug zu viel. Empfehlung: so lassen – die Linie zeigt das
      Gesetz, die Tragsicherheit den Nachweis nach (14) und (21); die
      Legende sagt, dass eine Faser ihre Grenzdehnung erreicht.
- [ ] **Erdbeben, nach Vorgabe eingebaut** (`opencivil/erdbeben/ersatzkraft.py`,
      `kern.py`). Getrennte Teile eines Kerns – Polygone, die kein Stück
      Kante teilen – zählen je um ihren eigenen Schwerpunkt, ohne
      Steiner-Anteil zwischen ihnen (Benutzer, 2026-11-27), und tragen am
      Fuss nach ihrem Anteil an I; eine Aussparung trennt ein Polygon nie,
      auch wo sie es ganz durchschneidet. Verformt wird der Kern nur durch
      Biegung, weder durch Schub noch im Fundament; η_EI = 0.5 als Anteil
      der ungerissenen Steifigkeit –
      16.5.5.2 verlangt eine mittlere Steifigkeit bis zum Fliessbeginn;
      g = 10 m/s² wie beim Eigengewicht. Nicht gerechnet, und das Ergebnis
      sagt es grau: die Torsion (16.5.2.7), die vertikale Komponente
      (16.5.4), sekundäre Bauteile (16.7) und, wo q über 2.0 liegt, die
      Bemessungswerte duktiler Tragwände (SIA 262:2025, 4.3.9.4).
      Entschieden (Benutzer, 2026-11-21): der Anteil heisst η_EI, nicht κ –
      κ ist in der Querschnittsanalyse die Krümmung und in SIA 262:2025 die
      Vergrösserung der Querkraft für höhere Eigenformen (4.3.9.4.4, (97)).
- [ ] **Pfähle, nach Vorgabe eingebaut** (`opencivil/pfahl/`). Beim
      örtlichen Abscheren gelten η_a und γ_M,a trotzdem, obwohl das Buch
      danach keine weitere Sicherheit vorsieht (Kap. 12.5); X wird dabei mit
      φ'_k abgelesen, nicht mit 2/3 davon. Ausserhalb der Bilder 12.4 und
      12.5 gilt der Wert am Rand. Der Fuss im undrainierten Ton rechnet ohne
      die Überlagerung, das Gewicht des Pfahls steht ebenso wenig in der
      Einwirkung. Auf Zug dieselbe Mantelreibung wie auf Druck. δ/φ'_k und α
      höchstens 1. Der Mörtel im Rohr eines Mikropfahls zählt nicht, obwohl
      SIA 267:2013, 9.5.2.4.8 ihn zuliesse – nach SIA 262 endete der ganze
      Querschnitt sonst bei −ε_c1d. Das Tragglied rechnet als Betonstahl nach
      SIA 262 mit γ_s; SIA 263:2013 liegt im Ordner der Normen und ist nur
      für die Querkraft eingearbeitet. Vorschlag: so lassen, jede Annahme steht in der
      Herleitung. Entscheid des Benutzers.
- [ ] **Pfähle, Steifigkeit nach Vorgabe eingebaut**
      (`opencivil/pfahl/steifigkeit.py`). Die Bettung quer wächst vom
      Terrain linear bis t_red, vorgegeben 2 m – 9.5.4.5 verlangt nur, sie
      nahe der Oberfläche abzumindern. Der Mikropfahl rechnet mit Cassans
      Federn für Bohrpfähle. Der Querschnitt ungerissen und ohne Bewehrung,
      beim Bohrpfahl mit E_cm, beim Mikropfahl nur das Tragglied. γ_E = 1.5,
      der kleinste Wert nach 5.3.2.5. Längs und quer getrennt, ohne Theorie
      zweiter Ordnung (9.5.3.4.3 verlangt dafür eine eigene Untersuchung).
      Keine Feder am Mantel, wo q_s,k null eingegeben ist; eine Feder am
      Fuss, wo R_a,k aus einem Versuch kommt. Vorgabe für E_s,k: 30 MN/m²,
      das Beispiel des Buches. Vorschlag: so lassen, jede Annahme steht in
      der Herleitung. Entscheid des Benutzers.
- [ ] **Pfähle, Widerstand quer nach Vorgabe eingebaut**
      (`opencivil/pfahl/quer.py`, `erdwiderstand.py`). Die Norm verlangt
      R_tr,k aus Erdwiderstand und innerem Widerstand (9.4.4.2.2), sagt aber
      nicht wie. Eingebaut: Rankine ohne Wandreibung (Kap. 9.3.5, 9.3.6),
      vorne passiv und hinten aktiv, beide auf der Breite 3·D (das Buch nennt
      die dreifache Breite nur für vorne, Kap. 10.8). Die Brüche als Familie
      von Mechanismen: frei drehbar Drehung, ein Gelenk oder Verschiebung,
      eingespannt Gelenk am Kopf mit Drehung, zwei Gelenke oder
      Verschiebung. Der Biegewiderstand mit f_ck und f_yk mal η_i, der
      kleinere an Kopf und Fuss. γ_M,a = 1.4, nach (49) in der Regel der
      kleinste Wert. Die Bettungskraft gegen η_a,tr · p_E,k / γ_M,a, mit
      denselben Beiwerten wie R_tr (9.5.4.5 nennt keine). Nur ein Moment am
      Kopf, ohne Querkraft, gibt keinen Nachweis R_tr – geprüft wird dann nur die
      Bettungskraft. Vorschlag: so lassen, jede Annahme steht in der
      Herleitung. Entscheid des Benutzers.
- [ ] **Pfähle, innerer Widerstand quer nach Vorgabe eingebaut**
      (`opencivil/pfahl/innen_quer.py`). Bohrpfahl: d reicht bis zum
      Schwerpunkt der halben Bewehrung, als ob die Stäbe gleichmässig auf dem
      Kreis lägen; b_w ist die Sehne auf der Höhe des Druckgurts – für den
      Kreis nennt SIA 262:2025 keine Breite; α_min = 30° auch unter Druck, wo
      4.3.3.3.3 bei bedeutendem Druck 25° zuliesse; die Wendel ist aus dem
      Stahl der Längsbewehrung; die Längszugkraft F_tVd (4.3.3.4.11) wirkt in
      der Achse statt je zur Hälfte an den Gurten, auf der sicheren Seite;
      die Querkraft zählt auch nahe dem Kopf, wo 4.3.3.4.1 sie im Abstand
      z · cot α nähme. Mikropfahl: A_v = 2·A/π für Rohr und Vollstab –
      SIA 263:2013, 5.1.4.1 verweist für runde Querschnitte auf
      SN EN 1993-1-1, die nicht vorliegt; f_yd nach SIA 262 (γ_s = 1.15) statt
      f_y/γ_M1 (1.05, SIA 263:2013, 4.1.3); dass die Querkraft über der
      Hälfte ihres Widerstands den Biegewiderstand mindert (5.1.5.1), steht
      nur als Hinweis. Vorschlag: so lassen, jede Annahme steht in der
      Herleitung. Entscheid des Benutzers.
- [ ] **Pfähle quer: die dreifache Breite.** Das Buch nennt sie eine grobe
      Näherung (Kap. 10.8) und daneben den Weg nach Weissenbach: ein
      räumlicher Gleitkeil, die resultierende Kraft bis in die Tiefe t aus
      Tabelle 10.21 (mit δ = 27.5°), und eine Abminderung, wo die Fläche
      schmaler ist als etwa 0.3 · t. Die eingebaute Näherung – Rankine ohne
      Wandreibung, hinten aktiv abgezogen – bleibt darunter: ⌀ 900 mm in
      Kies mit φ' = 35°, bis 3 m Tiefe 60 %, bis 6 m 43 % der Kraft nach
      Weissenbach. Nur sehr nahe am Terrain und bei kleinem φ' kommt sie an
      die Tabelle heran. Die Abminderung gehört zum Weg nach Weissenbach und
      ist nicht eingebaut. Vorschlag: so lassen. Entscheid des Benutzers.
- [ ] **Pfähle quer: undrainiert 12 · s_u · D.** Aus Rankine auf 3·D folgt
      in der Tiefe 12 · s_u · D je Meter. In der Literatur (Broms; das Buch
      nennt ihn nur im Literaturverzeichnis) ist 9 · s_u · D üblich, in den
      obersten 1.5·D null. Das Werkzeug gibt im Ton also bis ein Drittel
      mehr Widerstand. Vorschlag: so lassen, solange keine Quelle vorliegt,
      die man nachschlagen kann. Entscheid des Benutzers.
- [ ] **Pfähle, nicht nachgewiesen:** die konstruktiven Regeln des
      Bohrpfahls (SIA 267:2013, 9.6.3.2.3 bis 9.6.3.2.6: Mindestbewehrung,
      Zahl und Abstand der Stäbe, Überdeckung), der Kopf auf 1.2·R_i,k
      (9.6.1.2.3) und das Knicken (9.5.1.1, nur ein Hinweis). Negative
      Mantelreibung und Gruppenwirkung (9.4.3.1, 9.4.4.1.7) fehlen ganz.

- [x] **Durchstanzen gegen das Skript geprüft (2026-11-26).** Jede Formel
      des Moduls gegen das Skript «Stahlbeton II, 7.4 Platten» (Kaufmann,
      FS 2026) und SIA 262:2025, 4.3.6 gelegt. Offen war nur, welches V_d in
      m_sd (62) bis (65) gilt: jetzt die ganze Auflagerkraft, wie im Modell
      des Skripts (Folie 28; Entscheid des Benutzers, 2026-11-26). Das Skript
      weicht an zwei Stellen von der Norm 2025 ab, das Werkzeug folgt der
      Norm: k_g nach (37) mit der Untergrenze 1.2 und D_max · (60/f_ck)²
      über 60 MPa (Skript: ohne Untergrenze, mit dem Exponenten 4 des neuen
      Eurocode 2); in (69) f_ctm, das die Norm als Bemessungswert der
      Verbundspannung bezeichnet (Skript: f_bd wie SIA 262:2013). Nicht
      abgebildet: Vorspannung (m_Dd, 4.3.6.4.3) und Leitungen (Figur 23e).
- [ ] **Durchstanzen, Einzellasten nahe am Nachweisschnitt (4.3.6.2.3).**
      Greifen Einzellasten über 0.2·V_d näher als 3·d_v am Schnitt an, ist
      die ungleichmässige Querkraft zu berücksichtigen. Das Werkzeug kennt
      solche Lasten nicht; jede Herleitung sagt es grau (Benutzer,
      2026-11-26). Offen: eine Eingabe dafür, falls gewünscht.
- [ ] **Durchstanzen, Begrenzung auf 1.5·d_v (Figur 23a bis c).** Eingebaut:
      eine gerade Strecke des Nachweisschnitts zählt 1.5·d_v von jeder Ecke
      der gestützten Fläche und entlang einer Wand von ihrem Ende her; eine
      Strecke, die von einer Ecke zum freien Plattenrand läuft (Figur 22d),
      zählt ganz. Geprüft (2026-11-14): Ecken und Wände wie 4.3.6.2.3 und
      Figur 23a bis c. Zur Strecke bis zum freien Rand sagt die Norm nichts;
      vorsichtiger wäre, auch dort nur 1.5·d_v ab der Ecke zu zählen.
      Entscheid des Benutzers.
- [ ] **Durchstanzen, l_min in (61).** Das Werkzeug nimmt die kleinere der
      beiden eingegebenen Spannweiten, je die grössere der angrenzenden
      (4.3.6.4.4); gemeint ist in (61) die kleinste Spannweite. Selten
      massgebend, weil b_s = 1.5·0.22·l ≈ 0.33·l meist kleiner ist; in Stufe 3
      mit grossem r_s möglich, und die Herleitung sagt es, wo l_min greift.
      Vorschlag: ein eigenes Feld für die kleinste Spannweite, oder so lassen.
      Entscheid des Benutzers.
- [ ] **Durchstanzen, Rundstütze am Rand (Figur 25).** b_sr rechnet mit dem
      Durchmesser für beide Abmessungen der Stütze; die Figur zeigt nur
      Rechtecke, die Norm sagt nichts. Vorsichtiger wäre das einbeschriebene
      Quadrat, Seite D/√2. Entscheid des Benutzers.
- [ ] **Durchstanzen, «grosse Aussparungen» für k_e = 0.7 (4.3.6.2.5).**
      Eingebaut: eine Innenstütze bekommt 0.7, sobald eine Aussparung den
      Nachweisschnitt mindert (Figur 23d) – wie gross sie ist, zählt nicht.
      Geprüft (2026-11-14): die Norm nennt keine Grösse; die Annahme ist
      strenger als nötig, nicht falsch.
- [ ] **Durchstanzen, Ovalstütze.** Eingebaut: ihre geraden Seiten zählen wie
      die einer Rechteckstütze 1.5·d_v von jedem Ende her. Der Name kommt aus
      der Software von Leviat. Die Norm kennt die Form nicht (Figur 22 zeigt
      Kreis und Rechteck); die Regel für gerade Abschnitte (Figur 23a) ist
      folgerichtig übertragen. Offen: ob du diese Form gemeint hast.
- [ ] **Durchstanzbewehrung: die Regeln von ancoPLUS.** Eingebaut nach dem
      Gutachten Muttoni / Fernández Ruiz 2007 (zu SIA 262:2003):
      Abstände 0.375·d / 0.60·d bis zum dritten Anker / danach 0.75·d,
      ⌀ je nach d (Tabelle 1), k_sys = 3.0 bei c_v ≤ d/10 und 2.0 bei
      c_v ≥ d/6 (dazwischen linear) für Innenstützen und Wandenden, 2.0 am
      Rand und an der Ecke, Obergrenze 3.5. Die Höhe h_A = h − c_nom − c_v
      auf …5 mm abgerundet stammt aus der Zulassung ETA-13/0196 und zwei
      Beispielen. Nach der Norm geprüft (2026-11-14): Leisten beim zweiten
      Anker höchstens 1.5·d_v auseinander (5.5.3.9), Anker aus B500B mit
      eigenem f_yd (4.3.6.5.4), −30 % auf (68) und (70) bei c_v > d_v/6
      (5.5.3.11). **Zu entscheiden:** Tabelle 21 (5.5.3.12) lässt bei
      d ≤ 180 mm und d > 340 mm engere Reihen zu, als das Produkt stellt
      (bei d = 404 mm 267 statt 300 mm). Heute steht nur ein Hinweis in der
      Herleitung. Empfehlung: auf Tabelle 21 begrenzen, ausser das Gutachten
      deckt die Abstände (4.3.6.5.6).
- [ ] **Durchstanzbewehrung: die Regeln der Bügel (2026-11-26).** Nach der
      Norm: mindestens zwei Reihen zwischen 0.35·d_v und d_v, s_0 kleiner
      als s_1, s_1 und ⌀ höchstens nach Tabelle 21 (5.5.3.8, 5.5.3.12), beim
      zweiten Schenkel höchstens 1.5·d_v auseinander (5.5.3.9), in (70) die
      2 der Norm (4.3.6.5.9). Nach Vorgabe, nicht nachgeschlagen: der erste
      Schenkel 0.35·d_v vom Rand, auf 5 mm aufgerundet; der zweite bei d_v,
      abgerundet, höchstens s_1 weiter; danach s_1; ⌀8 bis ⌀26 (die Liste
      der Bügelsuche) bis zur Grenze der Tabelle 21, aus B500B; zwei bis neun
      Reihen; die Höhe h − c − c_v. Offen: c misst bis zur Biegebewehrung –
      umfasst ein Bügel sie, liegt er um seinen Durchmesser näher an der
      Oberfläche. Die Höhe geht in keinen Widerstand ein, nur in Text und
      Bild.
- [ ] **Durchstanzbewehrung HALFEN HDB: der Faktor 3.5.** Eingebaut am
      2026-11-27 nach der Produktinformation Technik von Leviat (09/2026):
      Doppelkopfanker aus B500, ⌀12, 14, 16, 20 und 25. Die Unterlage nennt
      in (70) den Faktor 3.5 anstelle der 2, nach einem Gutachten (Kenel),
      das nicht vorliegt; ohne dessen Regeln für die Anordnung lässt
      4.3.6.5.9 nicht mehr als die 2 zu. Nach Vorgabe, nicht nachgeschlagen:
      die Anker stehen wie die Bügel nach der Norm (0.35·d_v, d_v, danach
      s_1 nach Tabelle 21), die Durchmesser bis zur Grenze der Tabelle 21, in
      (70) die 2, die Höhe h − c − c_v auf 5 mm abgerundet, der Stahl B500B.
      Offen: das Gutachten oder eine technische Dokumentation mit Abständen
      und Faktor – dann gälte 3.5 mit den Regeln des Herstellers. Holen nur
      mit deinem Ja, Datei für Datei. Entschieden (Benutzer, 2026-11-27):
      bis diese Regeln vorliegen, bleibt die 2.
- [ ] **Durchstanzbewehrung an Aussparungen.** Eingebaut: eine Leiste hält
      zur Aussparung die Überdeckung c_nom, wie zum Plattenrand (nach Vorgabe,
      nicht nachgeschlagen), und im Schatten einer Aussparung nach Figur 23d
      liegt keine Leiste (gelesen: dort zählt der Schnitt nicht, also auch
      keine Bewehrung, die ihn quert). Geprüft (2026-11-14): 4.3.6 und 5.5.3
      sagen zu beidem nichts; die Leiste im Schatten folgt Figur 23d.
- [ ] **Stahlpilz: die Masse des Herstellers.** Geprüft (2026-11-14): die
      gestützte Fläche reicht bis an die äussersten Stege, ausserhalb gilt
      4.3.6.3 bis 4.3.6.5 (4.3.6.6.2), den Widerstand des Pilzes bestätigt der
      Hersteller (4.3.6.6.1), und d_v reicht bis zur Höhe der gestützten
      Fläche (Figur 21). Nach Vorgabe von AncoTech, die Norm sagt nichts:
      20 mm Beton unter und 50 mm über dem Pilz, 50 mm Überstand über die
      Stütze. Wo an den Stegen gemessen wird, zeigt Figur 21 nicht.
- [ ] **Durchstanzen: was das Werkzeug nicht abbildet** (zur Kenntnis):
      Einzellasten über 0.2·V_d näher als 3·d_v am Schnitt (4.3.6.2.3);
      einbetonierte Leitungen (Figur 23e); bei Plattenbereichen mit eigener
      Dicke (4.3.6.2.7, Figur 24) keine eigenen Leisten an Stufen der
      Gegenseite und am Schnitt durch verschiedene Dicken, kein Stahlpilz
      und keine Bereiche an Wänden; Vorspannung
      (4.3.6.4.3); an Rand- und Eckstützen die untere Bewehrung als
      gezogene (4.3.6.4.7); die Verankerung der Biegebewehrung (5.5.3.7);
      ein Schnitt, der an einer Aussparung nahe der Stütze endet
      (4.3.6.2.2). Die Bedingung 0.5 ≤ l_x/l_y ≤ 2 für Stufe 1 und 2
      (4.3.6.4.2) prüft das Werkzeug nicht, die Sicherung gegen
      Totaleinsturz (4.3.6.7) steht nur als Hinweis.
- [x] **Sprödes Versagen unter Zug fehlte.** Erledigt (2026-12-03), siehe
      [[Entwicklung]]. Wo ein Querschnitt für die Tragsicherheit zählt, muss
      sein Widerstand die Rissbeanspruchung übertreffen, auch die auf
      Normalkraft (SIA 262:2025, 4.3.1.2, mit `f_ct,eff` nach 4.4.1.3; ebenso
      4.1.4.2.4). Entschieden (Benutzer, 2026-12-03): ein eigener Nachweis
      mit eigenem Schalter, nach Vorgabe aus. Er hält `A_s·f_yd ≥ N_Riss`, an
      der Platte je Lage gegen die Risskraft ihrer Hälfte, am gezeichneten
      Querschnitt alle Stäbe gegen die des ganzen Querschnitts, immer über
      die ganze Dicke. Beispiel: Platte h = 250 mm, C30/37, `N_Riss` = 322 kN
      je Lage und Meter – der Zwängung bei normaler Anforderung genügen
      644 mm²/m, hier braucht es 741 mm²/m (+15 %).
- [ ] **Sprödes Versagen unter Zug: Spannglieder zählen nicht mit,** weder
      ihre Vorspannung in `N_Riss` noch ihr Widerstand; ein grauer Hinweis in
      der Herleitung sagt es. SIA 262:2025, 4.3.1.2 liesse die Vorspannung
      zu, Spannglieder ohne Verbund nach 4.1.5.1.6. Offen, ob und wie.
- [ ] **Gebrauch mit Mittelwerten.** Gebrauchsnachweise rechnen mit den
      Mittelwerten der Baustoffe (SIA 262:2025, 4.4.1.2). Die Stahlspannung
      nimmt als Grenze des Betons `f_ck` statt `f_cm = f_ck + 8 N/mm²`
      (C30/37: 30 statt 38 N/mm²); im elastischen Bereich zählen nur `E_s`
      und `E_cm`, die schon Mittelwerte sind. Einen Mittelwert der
      Fliessgrenze kennt die Norm nicht, beim Stahl bleibt `f_yk`. Die Grenze
      gegen Fliessen ist `f_yd − 80 N/mm²`, so nennt sie Tabelle 17.
      Empfehlung: lassen – `f_ck` liegt auf der sicheren Seite. Entscheid
      des Benutzers.
- [ ] **Welcher Durchmesser bestimmt `σ_s,adm` unter quasi-ständiger Last?**
      Eingebaut: der dickste Stab der Tragrichtung; er gibt die kleinste
      Grenze. Die Norm sagt dazu nichts, (102) kennt nur den Durchmesser
      eines Stabs (geprüft am 2026-11-14). Ebenso eigene Festlegung: der
      fiktive Durchmesser einer verschmierten Linie im gezeichneten
      Querschnitt bei 150 mm Teilung (`nachweis/stabgrenzen.py`). Beides
      bestätigen lassen.
- [x] **60 % und 70 % liegen teils auf der unsicheren Seite.** Erledigt
      (2026-12-03), siehe [[Entwicklung]]. Entschieden (Benutzer,
      2026-12-03): die Anteile bleiben, die Herleitung nennt sie als
      Annahme, wo Fälle aus der Tragsicherheit laut mitrechnen. Die Gebrauchs-
      fälle aus der Tragsicherheit nehmen 70 % (häufig) und 60 %
      (quasi-ständig) ihrer Last. Mit den Kombinationen nach SIA 260:2013,
      4.4.4.4, den Beiwerten ψ aus Anhang A, Tabelle 2, sowie γ_G = 1.35
      und γ_Q = 1.5 aus Tabelle 1 wären es (häufig / quasi-ständig):
      - Wohnen, g = 5 und q = 2 kN/m²: 62 % / 57 %
      - Wohnen, g = 8 und q = 2 kN/m²: 65 % / 62 %
      - Verkauf, g = 5 und q = 4 kN/m²: 61 % / 58 %
      - Lager, g = 5 und q = 4 kN/m²: 68 % / 64 %
      - nur Eigenlast: 74 % / 74 %

      Bei schwerer Eigenlast und bei Lagern sind 60 % zu wenig, bei
      überwiegender Eigenlast auch 70 %. Vorschlag: die Anteile im Bericht
      als Annahme ausweisen, oder die Kombination aus g, q und ψ anbieten.
      Entscheid des Benutzers.
- [ ] **Was macht der Eurocode?** Nicht verglichen. EC2 7.3.2 hat
      `A_s,min·σ_s = k_c·k·f_ct,eff·A_ct` — formal dieselbe Gestalt wie
      SIA 262:2025, Tabelle 17, aber mit `k_c` und `k` statt `k_t`, und mit
      einer anderen Begründung für die wirksame Zugzone. Ein Vergleich würde
      zeigen, ob die Zahlen zusammenpassen.
- [x] **Kriechen beim Knicken – Entscheid des Benutzers.** Erledigt
      (2026-12-03), siehe [[Entwicklung]]. Die Vorgabe φ = 0 lag auf der
      unsicheren Seite: SIA 262:2025, 4.3.7.2 verlangt beim Druckglied das
      Kriechen. Die Norm setzt es über die Krümmung an – (78) enthält es,
      sonst eine Vorkrümmung nach (80) –, das Werkzeug über den Modul der
      Parabel, `E_c/(1+φ)`. Entschieden (Benutzer, 2026-12-03): Vorgabe
      φ = 2, und ein Satz sagt immer, was zum Kriechen gilt – mit φ > 0,
      dass φ eine Annahme ist, mit φ = 0, dass die Last nur kurz wirkt.
      Offen bleibt das Schwinden: das Werkzeug rechnet es nicht, die
      Vorkrümmung nach (80) wäre der Weg dazu.
- [ ] **Die Handrechnung als Rechenart im Löser.** Bei der Stahlspannung
      rechnet «Handrechnung» wie die Resistenzlinie aus Handrechnung
      (Knicken und Analysen bieten sie seit 2026-10-12 nicht mehr an):
      Spannungsblock, gedrückter Stahl weggelassen, je Seite eine Lage im
      Schwerpunkt, der Beton auch dort gezählt, wo der Stahl liegt. Nach
      Vorgabe: den Block lässt SIA 262:2025, 4.2.1.5 für den Bruch zu,
      Spannungen rechnet 4.1.4.1.4 ungerissen linear elastisch und gerissen
      ohne Zug im Beton – dort ist er ein Modell, keine Normregel. Das Druckplateau `f_y,druck` des Stahls
      im Löser deckt 4.2.2.2: Figur 16 gilt für Zug und Druck.
- [ ] **Rechnet die Tragsicherheit charakteristisch,** nehmen drei
      Nachweise charakteristische Werte, wo die Norm Bemessungswerte meint:
      - Sprödes Versagen hält `M_Rk` statt `M_Rd` gegen das Rissmoment; die
        Bedingung steht bei der Tragsicherheit (SIA 262:2025, 4.3.1.2). Es
        genügt damit rund 13 % weniger Bewehrung (`f_yk/f_yd` = 1.15).
      - Die Querkraft ohne Bügel nimmt ihr `m_Rk(N_Ed)` aus derselben Linie,
        ihr eigenes `τ_cd` und `f_yd` bleiben Bemessungswerte. Die Norm setzt
        in die Dehnung `m_Rd` (4.3.3.2.2, (39)); mit `m_Rk` wird sie um etwa
        1/1.15 zu klein und `v_Rd` im Beispiel um 3.4 % zu gross.
      - Die Schubwände der Querschnittsanalyse tragen mit `f_yk` und `f_ck`,
        heissen aber weiter `v_Rd`. Die Platte nimmt immer Bemessungswerte.

      Vorschlag: alle drei immer mit Bemessungswerten, gleich, wie der
      M-N-Nachweis rechnet. Entscheid des Benutzers. Seit 2026-11-20 gilt
      dasselbe, wenn nur ein Baustoff charakteristisch rechnet.
- [ ] **Wie heisst ein Widerstand mit gemischten Werten?** Seit 2026-11-20
      wählt jedes Modul seine Werte je Material. Rechnet etwa der Beton
      charakteristisch und der Stahl mit Bemessungswerten, heisst der
      Widerstand R, weder Rd noch Rk (nach Vorgabe, nicht nachgeschlagen;
      `Wertesaetze.index`). Entscheid des Benutzers.
- [ ] Die Querschnittsanalyse nennt ihre Widerstände in vier Dateien fest
      «Rd», auch wenn sie charakteristisch oder gemischt rechnet:
      `schiefe_biegung.py`, `richtungsnachweise.py`, `qa_kennzahlen.py`,
      `schubwandnachweis.py`. Die Platte nennt sie nach der Wahl.
- [ ] **Durchbiegung nach (103) oder (104)?** Gerechnet wird immer der
      gerissene Zustand, (104). Ungerissen gilt `w = w_c·(1 + φ)`, (103); die
      wahre Durchbiegung liegt dazwischen (SIA 262:2025, 4.4.3.2.4 bis
      4.4.3.2.6). Bei φ = 2, h/d = 1.2 und ohne Gegenbewehrung gibt (104) ab
      etwa ρ = 1.6 % weniger als (103). Und die Normalkraft fehlt: Druck
      verkleinert die Durchbiegung, Zug vergrössert sie (4.4.3.2.5).
      Vorschlag: das Grössere von (103) und (104), und ein Hinweis, wenn die
      Platte eine Normalkraft hat. Entscheid des Benutzers.
- [ ] **Fussnote 1 zu Tabelle 17 je Fall erkennen?** Liegt die
      quasi-ständige Beanspruchung über dem Rissniveau, reicht die Grenze aus
      (102) für die verlangte Rissbreite nicht, und wie viel mehr Stahl es
      braucht, sagt die Norm nicht. Seit 2026-11-14 steht dazu ein Hinweis bei
      jedem Nachweis mit verlangter Rissbreite. Vorschlag: je Fall
      vergleichen, ob das quasi-ständige Moment über `M_Riss` liegt, und den
      Hinweis nur dann geben. Ein Modell für die Rissbreite darüber wäre ein
      eigener Entscheid.
- [ ] **Hohe Zugfestigkeit, wo sie ungünstig wirkt.** Wo ein hohes `f_ct`
      oder der ungerissene Zustand den Nachbarn schadet, etwa an
      Diskontinuitäten, gilt `f_ct,eff = k_t·f_ctk0.95` = 1.3·`k_t·f_ctm`
      (SIA 262:2025, 4.4.1.4, (101); 4.4.2.3.9). Das Werkzeug rechnet die
      Zwängung immer mit `f_ctm`. Vorschlag: zur Kenntnis, oder ein Schalter
      an der Zwängung. Entscheid des Benutzers.
- [ ] **Wann reisst der Querschnitt in der Spannung-Dehnung-Analyse?**
      Eingebaut: sobald der Beton ohne Stahl `k_t·f_ctm` erreicht, mit `k_t`
      für `h/3` beim Moment und für `h` bei der Normalkraft. Die Norm nimmt
      `f_ctm` oder eine Fraktile, 0.7 oder 1.3·`f_ctm`, ohne `k_t`
      (SIA 262:2025, 4.2.1.14; 3.1.2.2.5, (7) und (8)), und rechnet den
      ungerissenen Querschnitt mit dem Stahl (4.1.4.1.4). Beispiel Platte
      h = 300 mm: das Rissmoment liegt 5 % tiefer als mit `f_ctm`, die
      Rissnormalkraft 13 %; ohne Stahl kommen bei ρ = 0.5 % je Seite rund
      5 % dazu. Für Durchbiegungen ist das die sichere Seite, für Zwangkräfte
      nicht. Wegen der zwei `k_t` reissen die M-χ- und die N-ε-Linie beim
      selben N und M auch nicht am selben Punkt: die M-χ-Linie bei
      N = 300 kN bei 26.4 kNm, die N-ε-Linie bei M = 26.4 kNm schon bei
      228 kN. Vorschlag: `f_ctm`, wahlweise 0.7·`f_ctm` oder 1.3·`f_ctm`, am
      Querschnitt mit Stahl – dann reissen beide Linien am selben Punkt.
      Entscheid des Benutzers.
- [ ] **Der äquivalente E-Modul** (Spannung-Dehnung-Analyse, M–E_eq und
      N–E_eq) zählt die Verformung ab dem Zustand ohne laufende Kraft (deine
      Wahl, 2026-10-11): `E_eq = M/(I_c·(χ − χ_0))`. Ein Modell mit dem
      ungerissenen Betonquerschnitt gibt damit die Verformung aus der
      laufenden Kraft wieder, nicht, was die feste allein verformt. Er gilt
      für den Querschnitt, ohne Zugversteifung – für eine Durchbiegung liegt
      er damit tief (sicher), für Zwangkräfte nicht. SIA 262:2025 kennt
      keinen solchen Modul (geprüft am 2026-11-14); bestätigen lassen.
- [ ] **Der kürzeste Abstand bei der genauen Linie** misst zum gezeichneten
      Polygon des Fächers (80 Schritte je Abschnitt), nicht zum genau
      gesuchten Rand wie Normalkraft und Moment konstant.

### Querschnittsanalyse

Je eine Annahme eingebaut, im Code mit «nach Vorgabe, nicht nachgeschlagen».

- [ ] **Schubfluss, nach Vorgabe eingebaut** (`opencivil/nachweis/qa_schubfluss.py`,
      seit 2026-11-27). Die SIA 262 nennt die einwirkende Kraft in einer
      Fuge nicht; der Eurocode nimmt β·V/z (EN 1992-1-1, 6.2.5 – liegt nicht
      vor, nicht nachgeschlagen). Eingebaut ist v = ΔF′/Δx aus zwei
      Dehnungsebenen des ganzen Querschnitts, gerissen, mit der Rechenwahl
      des Falls; elastisch gibt das V·S′/I, gerissen mit festem Hebelarm
      β·V/z. Dazu Δx = 10 mm, ΔM im Vorzeichen von M, ohne
      Gleichgewichtslage bei M + ΔM der Schritt zurück, und τ = v/b_i als
      Mittel über die Länge, auf der der Schnitt Material von Material
      trennt.

- [ ] **Stahlquerschnitt, nach Vorgabe eingebaut** (`opencivil/stahlbau/`,
      `opencivil/nachweis/qa_stahl_kennzahlen.py`, seit 2026-11-26). Jede
      Annahme steht auch in der Herleitung.
      - Die Dicke, nach der Tabelle 1 die Fliessgrenze wählt: ein Profil
        rechnet ganz mit der seines dicksten Blechs, eine frei gezeichnete
        Fläche mit ihrer kleinsten Breite. Über 100 mm gilt weiter die
        rechte Spalte, wo die Tabelle endet. Seit 2026-12-10 gilt dieselbe
        Regel in der Querschnittsanalyse (`Flaechenteil.dicke`): in der
        Interaktion, den Spannungen und beim Knicken.
      - Die Schubflächen: (41a) gilt für das I in Stegrichtung; für die
        anderen verweist 5.1.4.1 auf SN EN 1993-1-1, die nicht vorliegt.
        Eingebaut wie in den Excel-Dateien des Benutzers: das U in
        Stegrichtung A − 2 b t_f + (t_w + r) t_f, I und U quer dazu
        2 b t_f, das Rundrohr 2 t (D − t), das Rechteckrohr je Wand nach
        (13) mit b = h − t.
      - Das Schubbeulen mit k_τ = 5.34, dem langen Feld ohne Quersteifen;
        Flansche und Rundrohre beulen nicht.
      - Beulwerte ausserhalb ihrer Formeln: unter ψ = −3 (k₁ und (70)),
        −1 (k₂) und −1.2 (beidseitig gestützt) gilt der Wert am Rand. Für
        die mitwirkende Breite eines einseitig gestützten Blechs k₁ oder
        k₂ der Tabelle 5b statt der drei Werte der Tabelle 9 (auf 1 %
        gleich).
      - Der wirksame Querschnitt in einem Schritt, aus den Spannungen des
        Bruttoquerschnitts. Beim einseitig gestützten Blech fällt der
        Streifen am freien Ende weg, auch unter einem Gefälle der
        Spannung; Tabelle 10 zeigt nur den gleichmässigen Druck.
      - Das UNP mit t_f in der Mitte des geneigten Flanschs und r_1 als
        Ausrundung.
      - Ein Rundrohr der Klasse 4 trägt nichts: SIA 263 nennt dafür keine
        mitwirkende Breite.
      - Den Nettoquerschnitt nach (39) prüft das Werkzeug nicht.
      - y und z gelten als Hauptachsen, wie im Balkensystem.
      - Frei gezeichnete Flächen: höchstens Klasse 3, ihr Beulen nicht
        geprüft, und sie tragen keine Querkraft.

      Vorschlag: so lassen. Entscheid des Benutzers.

- [ ] **Stahlquerschnitt je Lastfall, nach Vorgabe eingebaut**
      (`opencivil/stahlbau/widerstand.py`, `opencivil/nachweis/qa_stahl.py`,
      seit 2026-11-26). Jede Annahme steht auch in der Herleitung.
      - Die Klasse im Lastfall: α an der plastischen Nulllinie bei N_Ed, ψ
        an den elastischen Spannungen, bei denen (54) gerade aufgeht. Ein
        ROR 323.9 x 5 mit N = +500 kN und M = 30 kNm ist so in Klasse 4 und
        nicht nachweisbar, obwohl es unter der Einwirkung ganz gezogen ist:
        im Versagen ist ein Teil gedrückt.
      - Klasse 1 und 2 genau plastisch (5.1.1.2, 5.1.8) statt nach (44) wie
        die Excel-Dateien: beim HEB 300 aus S355 12 bis 16 % mehr.
      - Querkraft über 0.5 V_Rd: die Bleche, in denen sie steht, tragen mit
        1 − (V_Ed/V_Rd)² – für jedes Profil und jede Richtung, auch für die
        Normalkraft, und in den Klassen 3 und 4 statt der
        Vergleichsspannung. Zwei Richtungen im selben Blech zählen
        zusammen, höchstens bis zum ganzen Blech. Beim Rundrohr der ganze
        Ring mit A_v/A.
      - Im Rundrohr die Resultierende √(V_y² + V_z²), wie in den
        Excel-Dateien.
      - (54) und (60) mit e·N, wo der Schwerpunkt neben dem Bezugspunkt
        liegt; bei Zug zählt in (60) der ganze Querschnitt. Mit mehreren
        Baustählen zählt je Glied der, der zuerst fliesst.
      - Mit charakteristischen Werten heissen die Widerstände weiter «Rd»,
        wie beim Stahlbeton der Querschnittsanalyse.
      - Torsion nicht nachgewiesen: SIA 263 nennt in 5.1 bis 5.3 keinen
        Torsionswiderstand des Querschnitts. Ein grauer Hinweis nennt den
        Lastfall.
      - Für Stahl kein Interaktionsdiagramm.

      Vorschlag: so lassen. Entscheid des Benutzers.

- [ ] **Knicken und Kippen, nach Vorgabe eingebaut**
      (`opencivil/stahlbau/stabilitaet.py`,
      `opencivil/nachweis/qa_stahl_stabilitaet.py`, seit 2026-11-26). Jede
      Annahme steht auch in der Herleitung.
      - Das Rundrohr gilt als warmgefertigt, Kurve a – wie in den
        Excel-Dateien. Für ein kaltgefertigtes wählt man c.
      - Die Kurve gilt je Achse für alle Fälle der Analyse. Ohne einzelnes
        Profil kennt das Werkzeug sie nicht; dann wählt man sie.
      - Die Klasse im Fall bei N_Ed und den Momenten 1. Ordnung, nach
        derselben Regel wie im Lastfall der Tragsicherheit.
      - ψ gilt für ω (5.1.9.1) und für η (B.6). Mit Querlast oder
        verschieblich ψ = 1: ω = 1 verlangt 5.1.10.3, η = 1 liegt auf der
        sicheren Seite. Unter ψ = −0.5 bleibt η bei 2.35.
      - Der Druckgurt ohne Ausrundungen, als gedrückter Steg die Hälfte der
        Höhe zwischen den Flanschen (Biegung allein); im Rechteckrohr beide
        Stege. In Klasse 4 der ganze Druckgurt, obwohl B.5 und 5.6.2.3 nur
        die mitwirkenden Teile zulassen – auf der sicheren Seite.
      - σ_Dv = 0, sobald der Fall in Klasse 4 ist (B.4), auch wo die
        Klasse 4 aus dem Druck kommt – auf der sicheren Seite, bei einem
        geschlossenen Rohr sehr.
      - Rohre kippen mit α_D = 0.21 der Walzprofile.
      - Mit mehreren Baustählen λ̄_K = √(Σ f_y A/N_cr).
      - w_0 nach Figur 3 mit der Knicklänge als Stablänge; in Klasse 4
        mindert χ_D in (62) und (63) den Widerstand um die starke Achse.
      - (51) nur, wo L_D und die Knicklänge um die schwache Achse beide
        über null sind; es gilt die günstigere von (50) und (51). Wo
        gekippt wird, gilt (9) immer auch allein.
      - Eine Schlankheit über 200 (4.5.1.7) ist nur ein Hinweis.
      - Nicht gerechnet: Biegedrillknicken (4.5.1.2), die Vergrösserung ξ
        (5.1.9.2), die kritischen Kipplängen der Tabelle 6, das Kippen
        geschweisster I und frei gezeichneter Querschnitte, (51) für das
        gewalzte Rechteckrohr – die Reihe RRW fehlt noch.
      - Anders als die Excel-Datei «Stabilitätsnachweise»: sie vergrössert
        in (50) mit N_K,Rd statt mit N_cr, etwas auf der sicheren Seite;
        das Werkzeug folgt (50).

      Vorschlag: so lassen. Entscheid des Benutzers.

- [ ] **Holzquerschnitt, nach Vorgabe eingebaut** (`opencivil/holzbau/`,
      `opencivil/nachweis/qa_holz.py`, `qa_holz_stabilitaet.py`,
      `qa_holz_werte.py`, seit 2026-11-26). Jede Annahme steht auch in der
      Herleitung.
      - Die Biegespannung je Achse an der weitesten Faser, M/W mit
        W = I/e_max: beim Rechteck genau, bei einem T auf der sicheren
        Seite.
      - Brettschichtholz hat seine Lamellen parallel zu y: k_h nach (5)
        gilt für die Biegung um y, mit der Höhe in z, und auch in (37) und
        (38). Um z gilt es nicht.
      - Den Systembeiwert k_sys (5.7.2.2) nimmt das Werkzeug nicht.
      - Querkraft in y und in z: τ_d = √(τ_y² + τ_z²), als lägen beide
        grössten Schubspannungen an derselben Stelle – auf der sicheren
        Seite.
      - Torsion nur im Rechteck mit Seiten parallel zu y und z, mit
        W_T = k_2·h·b² nach Saint-Venant; Kippen nur im Rechteck, mit (41)
        und der Kipplänge L_D als Abstand der seitlichen Halterungen. Bei
        einem anderen Querschnitt steht der Fall grau.
      - Die relative Schlankheit beim Knicken und Kippen mit f_c,0,k,
        f_m,k und E_0,05 aus Anhang B, ohne η_w.
      - Die Feuchteklasse gilt für die ganze Analyse; die
        Spannung-Dehnung-Analysen rechnen ohne η_w.
      - «Stossartig» gilt für den ganzen Fall: η_t = 1.4 vergrössert alle
        Festigkeiten des Falls. Die Kennzahlen rechnen ohne.
      - Ein Querschnitt aus mehreren Hölzern hat keinen Nachweis (grau):
        er bräuchte einen nach den Steifigkeiten gewichteten Querschnitt.

      Vorschlag: so lassen. Entscheid des Benutzers.

- [ ] **Verbundquerschnitt, nach Vorgabe eingebaut** (`opencivil/verbund/`,
      `opencivil/nachweis/qa_verbund.py`, `qa_verbund_kennzahlen.py`,
      `qa_verbund_werte.py`, seit 2026-11-26). Jede Annahme steht auch in
      der Herleitung.
      - Voll verdübelt angenommen (5.1.2.1), wo die Kachel «Verdübelung»
        nicht Kopfbolzendübel wählt; mit Dübeln siehe den nächsten Punkt.
      - Ein Stab ist ein Quadrat seiner Fläche, eine verschmierte Linie ein
        Rechteck; beide verdrängen den Beton, in dem sie liegen.
      - Die Klasse an der plastischen Nulllinie des Lastfalls. Nur die
        Klassen 1 und 2 rechnen; darüber steht der Fall grau («über 2»),
        denn elastisch nach 5.1.2.4 und 5.1.2.5 rechnet das Werkzeug noch
        nicht.
      - Kammerbeton: erkannt an fünf Punkten einen Millimeter neben dem
        Blech – beim Flansch innen bis 0.4 b von der Mitte des Stegs, wie
        im Bild der Tabelle 3 mit b_c/b ≥ 0.8, beim Steg auf beiden Seiten.
        Breiterer Beton zählt mit. Der Steg rechnet nach 5.2.1.3 mit 42ε,
        der kleinsten Grenze der Klasse 3 (bei reinem Druck), als Grenze
        der Klasse 2 – auf der sicheren Seite, weil ψ elastisch nicht
        gerechnet wird. Die Verbindung von Steg und Kammerbeton (5.2.1.2)
        nimmt es an; dass die Dübel einen Druckflansch nach 4.2.2.3 in die
        Klasse 1 heben, prüft es nicht.
      - 5.1.2.3 für jedes Moment, das Betonstahl zieht, nicht nur über der
        Stütze: ist er nicht in der Duktilitätsklasse B oder C, steht der
        Fall grau.
      - β (5.1.2.2) für jeden Baustahl mit f_y ≥ 420 N/mm²; x_p senkrecht
        zur Nulllinie ab dem gedrücktesten Punkt des Betons, h quer zu ihr
        über den ganzen Querschnitt – auch bei schiefer Biegung und bei
        negativem Moment, wo der Kammerbeton gedrückt ist. Über
        x_p/h = 0.4, wo Figur 1 endet, steht der Fall grau. Beim HEA 300
        aus S460 unter einer Platte 1500 × 120 mm ist darum die Biegung
        um z grau: die Druckzone reicht über 0.4 der Breite.
      - Der Beton mit 0.85·f_cd überall, auch im gefüllten Rohr; nur die
        Verbundstütze rechnet ihn dort mit 1.0 (5.3.2.5, 5.3.4.4), seit
        2026-11-27. γ_a ist γ_M1 des Baustahls.
      - Ein Rohr im Verbundquerschnitt mit den Grenzen der SIA 263; die
        Tabelle 6 gilt der Verbundstütze, und dort prüft das Werkzeug sie.
      - Die Querkraft trägt der Stahl allein; einen Anteil des Betons nach
        5.2.2.2 rechnet das Werkzeug nicht.
      - Torsion nicht nachgewiesen; ein Hinweis nennt den Lastfall.
      - Nicht geprüft: f_ck zwischen 20 und 50 N/mm² (3.5.1).
      - Für den Verbund keine Spannung-Dehnung-Analysen und kein
        Interaktionsdiagramm.

      Vorschlag: so lassen. Entscheid des Benutzers.

- [ ] **Verdübelung, nach Vorgabe eingebaut** (`opencivil/verbund/duebel.py`,
      `opencivil/verbund/querschnitt.py`, `opencivil/nachweis/qa_verbund.py`,
      seit 2026-11-27). Jede Annahme steht auch in der Herleitung.
      - Die N Dübel zwischen dem Schnitt und dem Momentennullpunkt tragen
        die Kraft, die Beton und Betonstahl ausserhalb der Profile im
        Schnitt zusammen haben; am Momentennullpunkt ist sie null, auch mit
        einer Normalkraft. 6.1.1.2 verlangt, die Normalkräfte zwischen den
        kritischen Schnitten zu berücksichtigen.
      - Kammerbeton zählt zum Stahl: Beton und Betonstahl in der konvexen
        Hülle eines Profils hängen am Steg (5.2.1.2), nicht an den Dübeln.
        Eine Platte, die nur auf dem Profil aufliegt, zählt ganz zum Beton.
      - Den Bereich negativer Momente erkennt das Werkzeug am Querschnitt:
        Beton und Betonstahl ausserhalb der Profile sind bei voller
        Verdübelung zusammen gezogen, oder die plastische Nulllinie zieht
        die Seite, auf der der Beton liegt. Dort verlangt es volle
        Verdübelung (6.1.1.6).
      - (29) nur für ein einziges Profil mit zwei Symmetrieachsen, erkannt
        an seiner Form (I-Profil, Rohr); sonst verlangt das Werkzeug η ≥ 1.
      - (30) mit dem schwächsten Beton des Querschnitts.
      - γ_v = 1.25 auch, wo die Tragsicherheit charakteristisch rechnet.
      - Mit Teilverdübelung gelten die Klassen an der Nulllinie des
        Baustahls, 5.1.2.3 und β an der des Betons.
      - Ohne Moment prüft das Werkzeug die Dübel nicht.

      Vorschlag: so lassen. Entscheid des Benutzers.

- [ ] **Verdübelung, noch nicht nachgewiesen** (seit 2026-11-27):
      - die konstruktive Durchbildung (SIA 264, 7.1);
      - der Längsschub in der Platte mit ihrer Querbewehrung (5.1.4,
        (4) bis (12));
      - Dübel unter Zug (6.1.2.2) und das Abheben der Platte (6.1.1.5);
      - die Abminderung im Profilblech (6.1.3, (32) und (33)): die
        Blechverbunddecke gibt es seit 2026-11-27, einen Verbundträger mit
        Dübeln durch ihr Blech noch nicht;
      - wie die Dübel bis zum Momentennullpunkt verteilt sind: gleichmässig
        nur unter den Bedingungen von 6.1.2.3; das Werkzeug fragt nur ihre
        Zahl.

- [ ] **Verbundstütze, nach Vorgabe eingebaut** (`opencivil/verbund/stuetze.py`,
      `opencivil/nachweis/qa_verbund_stuetze.py`, seit 2026-11-27). Jede
      Annahme steht auch in der Herleitung.
      - Doppelsymmetrisch heisst: je Werkstoff liegt der Schwerpunkt
        höchstens 1 mm neben der Mitte des Profils, und |I_yz| erreicht
        höchstens 1 % von √(I_y I_z).
      - Die Art nach Tabelle 7 liest das Werkzeug an der Zeichnung: ganz
        einbetoniert, wenn acht Punkte 1 mm ausserhalb des umschreibenden
        Rechtecks des Profils – Ecken und Mitten der Seiten – im Beton
        liegen; kammerbetoniert, wenn Beton den Steg beidseits und jeden
        Flansch innen deckt und ausserhalb des Profils nichts liegt;
        gefüllt, wenn in der Mitte des Rohrs Beton liegt und ausserhalb
        nichts. Nur ein einziges Profil aus der Tabelle.
      - Der Betonstahl über 6 % der Betonfläche zählt in jedem Stab
        gleichmässig weniger, auch in M_pl und in der Steifigkeit; 5.3.2.2
        sagt es für den Widerstand.
      - Ein Rohr mit mehr als 6 % Betonstahl rechnet mit Kurve b: Tabelle 7
        endet bei 6 %.
      - Die Ersatzimperfektion wächst mit k_0 = 1/(1 − N_Ed/N_cr,eff), also
        mit ω = 1 wie unter einer Querlast; zweiachsig wirkt sie in beiden
        Achsen zugleich.
      - Zweiachsig: Σ M_Ed,II/(μ_d M_pl,Rd) ≤ 0.9, bei S420 und S460 0.8.
        5.3.5 nennt die lineare Interaktion, aber keine Grenze.
      - μ_d höchstens 1: ob das Moment aus der Normalkraft selbst entsteht,
        weiss das Werkzeug nicht (5.3.4.6).
      - Die Theorie 2. Ordnung immer, auch wo (21) sie erliesse.
      - Eine Achse mit Moment rechnet immer nach 5.3.4; 5.3.2.2 liesse den
        zentrischen Nachweis bis zu einer Endexzentrizität von 0.1 h zu.
      - Eine Knicklänge null heisst gehalten: um diese Achse knickt die
        Stütze nicht, und ein Moment um sie wächst nicht.
      - E_s ist der Wert des Betonstahls; 3.6.2 liesse vereinfacht
        210 kN/mm² zu.

      Vorschlag: so lassen. Entscheid des Benutzers.

- [ ] **Verbundstütze, noch nicht nachgewiesen** (seit 2026-11-27):
      - die Querkraft im Profil: ab V_a,Ed ≥ 0.5 V_pla,Rd mindert sie den
        Biegewiderstand (5.3.4.5);
      - die Einleitung der Lasten und der Schub zwischen Stahl und Beton
        (5.3.6);
      - die Steifigkeit aus Moment und Krümmung (18);
      - ein Querschnitt ausserhalb der Tabelle 7 (5.3.5 verweist dafür auf
        SN EN 1994-1-1).
      Idee: die Kachel könnte die Art des Querschnitts schon nennen, bevor
      ein Fall rechnet; heute steht sie in der Herleitung und, wo sie
      fehlt, grau am Fall.

- [ ] **Ein Rohr füllen – zu entscheiden** (seit 2026-11-27). Beton, der
      ein Rohr füllt, muss ganz in seinem Loch liegen; das Loch eines RRK
      hat runde Ecken, ein Rechteck mit den Innenmassen liegt darum auf dem
      Stahl, und die Zeichnung meldet es rot. Von Hand geht es nur mit einem
      Vieleck, das den Ecken ausweicht. Vorschlag: am Profil ein Feld
      «Füllung» mit dem Beton – das Loch wird dann selbst zur Fläche aus
      diesem Beton, genau, ohne Zeichnen. Entscheid des Benutzers.

- [ ] **Holz: C16 unter Zug – zu entscheiden** (`opencivil/material/holz.py`,
      `zugglied_grund`, seit 2026-11-26). SIA 265 lässt C16 nicht als
      Zugglied zu (Tabelle 6, Fussnote 2). Heute steht das als Hinweis in
      der Herleitung, und der Nachweis rechnet weiter: ein Rechteck aus C16
      unter Zug ist «erfüllt», wenn die Spannung reicht. Empfehlung: rot am
      Lastfall, als nicht erfüllt, mit dem Grund – das ist falsch, nicht
      bloss unfertig.

- [ ] **Der Bezug des äquivalenten Moduls ohne Beton**
      (`opencivil/spannungsanalyse/rissfrei.py`, seit 2026-11-26). Hat ein
      Querschnitt aus Holz oder Baustahl zwei Sorten derselben Art, misst
      sich E_eq am Modul der grössten Fläche. Bestätigen oder einen anderen
      Bezug nennen, etwa den nach Fläche gemittelten.

- [ ] **Spannglieder: die Vorgabe der Spannung bei Y1100 und Y1030 – zu
      entscheiden** (`opencivil/querschnitt/spannglieder.py`, `vorspannung`,
      seit 2026-11-26). Ein neues Glied beginnt mit den Faktoren 0.70 und
      0.85, σ_p0 = 0.70·f_pk und σ_p∞ = 0.85·σ_p0, so gewählt vom Benutzer am
      2026-11-25, nach Vorgabe, nicht nachgeschlagen: die Verluste hängen am
      Bauwerk (SIA 262:2025, 4.1.5.3). Bei den Stäben Y1100 und Y1030 liegt
      schon die Vorgabe über der Grenze nach Gleichung (22): 770 über 765 und
      721 über 705.5 N/mm²; dort steht sie rot am Glied, und ein kleinerer
      Faktor, etwa 0.65, hält sie. Bei allen anderen Sorten hält sie, bei
      Y1570 knapp (1099 unter 1105). Seit 2026-11-27 ist die Vorgabe ein
      Faktor am Glied, nicht an der Sorte: ihn beim Wechsel des Stahls von
      selbst zu senken, deutete die Zahl des Benutzers um. Empfehlung: so
      lassen.
- [ ] **Spannglieder: Vordehnung ohne die Stauchung des Betons.** Eingebaut:
      ε_p = σ_p∞/E_p. Die Stauchung, die die Vorspannung im Beton an der
      Stelle des Glieds weckt, fehlt; ohne Last trägt ein Glied darum etwas
      weniger als σ_p∞ – im Rechteck 300 × 600 mm des Tests 1055 statt
      1107 N/mm². Bestätigen oder die Stauchung dazunehmen.
- [ ] **Spannglieder: Duktilität.** Mit Spannstahl in der Zugzone führt die
      Duktilität keinen Nachweis über x/d: 4.1.4.2.5 nennt Betonstahl der
      Klassen B und C, und der Nachweis sagt es grau. Umlagern ginge nur mit
      einem Nachweis des Verformungsvermögens (4.1.4.2.6). Bestätigen.
- [ ] **Spannglieder: Zwängung auf Normalkraft.** N_Riss gilt ohne
      Vorspannung, N_s,adm nur mit dem Betonstahl; ein Hinweis sagt es. Den
      Spannstahl mitzuzählen liesse 4.4.2.3.10 zu. Sprödes Versagen und
      Zwängung auf Biegung zählen die Vorspannung im Rissmoment schon mit
      (4.3.1.2; 4.4.3.2.4). Entscheiden, ob die Normalkraft nachzieht.
- [ ] **Spannglieder: Spannungszuwachs im Gebrauch (4.4.2.3.10) ungeprüft.**
      Die Stahlspannungen im Gebrauch begrenzen nur den Betonstahl; ohne ihn
      steht «Ohne Betonstahl → kein Nachweis.».
- [ ] **Geneigte Spannglieder: die grösste Kraft bei ungünstiger Neigung.**
      4.3.3.4.9 verlangt dann die grösste Kraft im Spannstahl, ohne zu
      sagen, welche.
      Eingebaut (`opencivil/nachweis/schubwandnachweis.py`, seit
      2026-11-26): mit Verbund A_p mal die Fliessgrenze des Wertesatzes
      (f_pd), ohne Verbund A_p·σ_p0. Bei vier Litzen ⌀15.7 aus Y1860 834.8
      statt 664 kN. Bestätigen – oder etwa P0 = A_p·σ_p0 für alle.
- [ ] **Geneigte Spannglieder: der Anteil mindert die Einwirkung.** Gl. (50)
      legt P∞·sin β_p zum Widerstand; das Werkzeug zieht ihn von V_z ab,
      bevor die Kraft auf die Wände verteilt wird: nur so findet er bei
      mehreren Wänden seinen Platz. An der Grenze gleich, der Erfüllungsgrad
      aber V_Rd/(V_Ed − V_p) statt (V_Rd + V_p)/V_Ed – bei 300 kN, 57.9 kN
      und V_Rd = 394.3 kN 1.63 statt 1.51. Bestätigen.
- [ ] **Geneigte Spannglieder: längs, und höchstens 20°.** Im Biegewiderstand
      und im Gebrauch zählt ein geneigtes Glied, als läge es längs
      (cos β_p ≈ 1, bei 20° 0.94); das Feld lässt darum höchstens ±20° zu.
      Das Moment der lotrechten Kraft um den Schwerpunkt geht in die Torsion
      der Wände. Nur die Neigung in der lotrechten Ebene, für V_z. Bestätigen.

- [ ] **C-Punkt bei beliebiger Form.** Eingebaut: ganz gedrückt darf der
      Beton am Punkt im Abstand `(1 − ε_c1d/ε_c2d)·h` vom gedrücktesten Rand
      nicht über `ε_c1d` gestaucht werden, mit `h` als Ausdehnung des Betons
      senkrecht zur Nulllinie. SIA 262:2025 regelt den Punkt nicht, auch bei
      der Platte nicht (gesucht in 4.2.1, 4.3.2, 4.3.7); er ist strenger als
      die Norm und liegt damit sicher. Vom Benutzer bestätigen lassen.
- [ ] **Federmodell und Bredt.** Eingebaut: die Querkraft verteilt sich nach
      der Steifigkeit `k = b_w·l` (reine Verschiebung), das Versatzmoment
      tragen die Zellen nach Bredt, mehrzellig mit gleicher Verdrillung. Ohne
      Zelle tragen die Federn die Torsion mit Drehung. Bredt für eine Zelle
      steht in der Norm (SIA 262:2025, 4.3.5.2, (55), Figur 20), das
      Zusammenzählen mit der Querkraft deckt 4.3.5.5. Das Federmodell, die
      Aufteilung auf mehrere Zellen und die Torsion ohne Zelle stehen nicht
      darin: nach Vorgabe eingebaut, in SIA 262:2025 nicht gefunden. Einen
      Vollquerschnitt rechnet die Norm als Zelle (4.3.5.1). Seit 2026-11-18
      ist eine gezeichnete Wand an ihren Knoten geteilt, jedes Teil eine
      eigene Schubwand (Benutzer), und je Wand gilt die ganze Kraft,
      V_Ed = |q|·l, gegen V_Rd mit der Wandlänge als Hebelarm. Für eine
      Zelle ist das die Norm: (55) gibt die Torsion als Kraft je Wand,
      V_d,i = T_d·z_i/(2·A_k), und 4.3.5.5 zählt sie mit der Querkraft
      zusammen (nachgeschlagen, S. 59).
- [ ] **Längszugkraft aus Querkraft und Torsion.** Die Formel ist bestätigt
      (SIA 262:2025, 4.3.3.4.11, (51); 4.3.5.4): je Wand
      `ΔN = |q|·l·cot α`, halb in jedem Gurt. Die Norm verlangt sie immer;
      das Werkzeug rechnet sie in der Querschnittsanalyse nur auf Wunsch
      (Vorgabe aus) und bei der Platte mit Bügeln gar nicht. Vorschlag: in
      der Analyse Vorgabe ein, bei der Platte im Bericht als nicht
      nachgewiesen ausweisen. Entscheid des Benutzers.
- [ ] **k_t bei beliebiger Form.** Eingebaut: beim Moment `t` = ein Drittel
      der Ausdehnung des Betons in Biegerichtung (z für M_y, y für M_z), unter
      Zug die kleinere Seite des umschreibenden Rechtecks. Die Norm nimmt die
      kleinste Abmessung des gezogenen Teils, ein Drittel der Höhe nur bei
      Biegung von Platten und Rechtecken (SIA 262:2025, 4.4.1.3). Bei Steg,
      Flansch oder Hohlkasten liegt `k_t` darum zu tief, auf der unsicheren
      Seite. Beispiel Plattenbalken, Steg 200 × 800 mm unter einer Platte
      600 × 200 mm, Zug unten: heute t = 333 mm und `k_t` = 0.857, nach der
      Norm zählt der Steg, t = 200 mm und `k_t` = 0.909 – Rissmoment und
      Mindestbewehrung rund 6 % zu klein. Unter Zug heute `k_t` = 0.769
      (t = 600 mm) statt 0.909 – das gilt für die Zwängung und seit
      2026-12-03 auch für das spröde Versagen unter Zug. Vorschlag: `t` aus der Dicke des gezogenen
      Teils (Steg- oder Plattendicke); einfach und sicher wäre die dünnste
      Wand des Querschnitts. Entscheid des Benutzers.
- [ ] **Wanddicke im vollen Querschnitt.** Für die Torsion zählt eine Wand
      eines Vollquerschnitts höchstens `d_k/8` dick, `d_k` der grösste Kreis
      in `A_k` (SIA 262:2025, 4.3.5.3, (56)); für die Querkraft allein zählt
      die Stegbreite. Das Beispiel «Unterzug» 300 × 600 nimmt 100 mm, für die
      Torsion wären höchstens 25 mm erlaubt – es rechnet sie viermal zu
      dick. Vorschlag: Hinweis am Feld «Dicke» mit beiden Regeln, im
      Beispiel 25 mm oder Torsion und Querkraft getrennt. Entscheid des
      Benutzers.
- [ ] **Querkraft: Eingabegrenzen.** Die Neigung der Druckdiagonalen darf
      1° bis 89° sein, `k_c` beliebig gross. Die Norm erlaubt höchstens 45°
      (SIA 262:2025, 4.3.3.3.2, (42)), mit festem `k_c` mindestens 30°, bei
      bedeutendem Normaldruck 25° (4.3.3.3.3), und `k_c` höchstens 1
      (4.2.1.7). Vorschlag: Feldgrenzen 25° bis 45° und `k_c ≤ 1`, mit Hinweis
      auf 30°. Entscheid des Benutzers.
- [ ] **Querkraft: Regeln, die das Werkzeug nicht prüft.** Der grösste
      Bügelabstand (SIA 262:2025, 5.5.3.4) – die Mindestbügel nach (116)
      prüfen seit 2026-12-03 die konstruktiven Regeln der Platte; die
      feste Dehnung `1.5·f_yd/E_s`, wo die Biegebewehrung plastisch werden
      kann, etwa nach der Streifenmethode (4.3.3.2.3, (41)) – das Werkzeug
      nimmt sie erst über `m_Rd`; dort auch `α_min = 40°` und `k_c = 0.4`
      (4.3.3.3.3, 4.2.1.7); abgestufte Längsbewehrung, schiefe Querkraft,
      Einzellast nahe am Auflager (4.3.3.2.4, 4.3.3.2.5, 4.3.3.2.8); wo der
      Schnitt für `V_Ed` liegt (4.3.3.2.1, 4.3.3.4.1). Zur Kenntnis; was
      davon das Werkzeug prüfen oder am Feld sagen soll, entscheidet der
      Benutzer.
- [ ] **Spannung-Dehnung-Analyse je Zugseite.** Eingebaut
      (`spannungsanalyse/schnitt.py`): unter reiner Biegung kippt die
      Nulllinie, bis kein Moment um die andere Achse bleibt, «einachsig»
      bleibt sie parallel zur Achse (Benutzer, 2026-10-17). Der Riss am
      ungerissenen Bruttoquerschnitt (`nachweis/rissgroessen.py`, für die
      Analyse in `spannungsanalyse/riss.py`, seit 2026-11-21 auch für die
      Platte):
      `M_Riss(N) = (f_ct,eff − N/A)·W` mit W zur Ecke, die unter reiner
      Biegung zuerst reisst, und `N_Riss(M) = (f_ct,eff,t − σ_M)·A` an der
      Ecke, an der das am wenigsten Zug braucht; `k_t` für ein Drittel der
      Tiefe bzw. für `min(h; b)`, die Regeln der Platte, übertragen (siehe
      «k_t bei beliebiger Form» und «Wann reisst der Querschnitt …»); `f_ctm`
      vom Beton der Ecke. Der äquivalente Modul am Bruttoquerschnitt (`I`,
      `A`), gekippt mit `I_y − I_yz²/I_z`.
- [ ] **Gebrauchsnachweise.** Eingebaut (`nachweis/qa_gebrauch.py`), je auf
      Vorgabe des Benutzers vom 2026-10-15: die Zwängung auf Normalkraft am
      ganzen Querschnitt, `N_Riss = Σ A_c·k_t·f_ctm` mit `t` als kleinerer
      Seite des umschreibenden Rechtecks (siehe «k_t bei beliebiger Form»),
      gegen `Σ A_s·σ_s,adm` aller Stäbe. Mit dem Schalter «500 mm» zählt bei
      massigen Bauteilen nur der Beton bis 250 mm vom Rand, und `k_t` gilt
      für 500 mm (SIA 262:2025, 4.4.2.3.7) – seit 2026-11-14, vorher
      begrenzte der Schalter nur `t`. Die Zwängung auf Biegung je Richtung
      mit dem Rissmoment des spröden Versagens gegen das Moment, bei dem der
      erste gezogene Stab `σ_s,adm` erreicht – gerissen, ohne Zug im Beton
      wie in 4.1.4.1.4, präzise mit der Parabel (bis 2026-11-25 linear);
      ohne N, mit eigenem φ und mit der gedrückten Bewehrung (die
      Platte lässt sie weg), dazu sagt die Norm nichts. `σ_s,adm` je Stab mit
      seinem Durchmesser und dem `f_ctm` seines Betons, wie (102) es will;
      eine verschmierte Linie mit einem fiktiven Durchmesser (siehe «Welcher
      Durchmesser …»).
- [ ] **Knicken je Richtung.** Eingebaut (`nachweis/qa_knicken.py`): je Fall
      zu einer Zugseite, die Nulllinie parallel zur Achse wie einachsig –
      ein unsymmetrischer Querschnitt, der um beide Achsen zugleich knickt,
      wird nicht erfasst; SIA 262:2025, 4.3.7 regelt das nicht. `d` für die
      Mindestausmitte `d/30` (4.3.7.5) reicht bis zum entferntesten Stab in
      Zugrichtung statt bis zum Schwerpunkt der Zugbewehrung: `e_0d` wird
      etwas grösser, das liegt sicher.

### Balkensysteme

- [ ] **Durchbiegung gegenüber den Auflagern.** Das Balkensystem misst w je
      Stab gegen die Gerade zwischen seinen Enden; die Norm misst gegenüber
      den Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm über die doppelte
      Länge (SIA 260:2013, 1.2.2). Beispiel mit EI = 22 693 kNm² und
      q = 10 kN/m: einfacher Balken 6 m, w = 7.44 mm (L/w = 807) – liegt ein
      Knoten in Feldmitte, zeigt die App 1.60 mm. Kragarm 2 m: die Spitze
      senkt sich 0.88 mm, die App zeigt 0.14 mm. Seit 2026-11-14 sagt der
      Bericht das, und L/w steht nicht mehr da. Vorschlag: w je Feld gegen
      die Verbindung seiner Auflager messen, mit L/w; ein Feld reicht über
      Knoten ohne Lager, an denen zwei Stäbe in einer Flucht stossen, und am
      Kragarm gilt die doppelte Länge. Offen bliebe der Abfangträger: eine
      Stütze, die auf ihm steht, sieht aus wie eine, die ihn trägt.
      Entscheid des Benutzers.

- [ ] **Stahlprofile nach Vorgabe, nicht nachgeschlagen.** Masse und
      Formeln kommen aus der Tabelle des Benutzers («Festigkeitsnachweise
      I-Standardprofile Stahl», 2019-04-15), mit den Beiwerten der Zwickel
      gerundet wie dort (0.2146, 0.2234, 0.00755). Die RRK-Radien aus der
      Wanddicke wie in der Tabelle (bis 6 mm 2t/t, bis 10 mm 2.5t/1.5t,
      darüber 3t/2t). Beim UNP hat die Tabelle keine Formeln: gerechnet mit
      8 % Neigung und t_f bei b/2 bis h = 300 mm, darüber 5 % und t_f in der
      Mitte des Flanschs – so gewählt, dass die Werte der Tabelle getroffen
      werden (A, I_y auf 0.6 %, e_y 1 %, I_z 1.4 %); I_T des UNP wie beim
      UPE, mit t_f und r_1. Gegen eine Profiltabelle prüfen, etwa die
      Stahlbautabellen des SZS.
      Die warmgefertigten Rechteckrohre (RRW, seit 2026-11-27): ihre Grössen
      aus dem Katalog von ArcelorMittal, Radien nennt er keine. Gerechnet
      mit r_o = 1.5 t und r_i = t, wie für warmgefertigte Rohre üblich – EN
      10210-2 liegt nicht vor. Das RRW 200 × 100 × 8 hat damit A = 44.75 cm²,
      I_y = 2234 cm⁴ und I_z = 739 cm⁴.
      Vollstahl (VKT, RND, FL, seit 2026-11-27): ohne Bleche in Klasse 1, und
      die Querkraft trägt der ganze Querschnitt, A_v = A – SIA 263 verweist
      für A_v auf SN EN 1993-1-1, die nicht vorliegt, und die Tabellen 5a
      und 5b kennen nur Bleche und Rohre. Elastisch wären es beim Rechteck
      zwei Drittel davon. Der Flachstahl liegt: FL 100 x 10 ist 100 mm breit
      und 10 mm dick; hochkant steht er um 90° gedreht oder, im
      Balkensystem, «um z» gebogen. Prüfen, ob A_v = A bleiben soll.

### 3D-Balkensysteme

- [ ] **Ein Gelenk löst im Raum alle drei Momente, nach Vorgabe**
      (`stabwerk3d/system.py`). Biegung um beide Achsen und Torsion, wie ein
      Kugelgelenk; ein Stab mit Gelenken an beiden Enden trägt darum keine
      Torsion, und ein Moment um seine Achse ist ein Fehler. So rechnet ein
      Fachwerk aus Gelenkstäben wie in der Ebene. Hielte das Gelenk die
      Torsion, wäre jedes solche Fachwerk beweglich: seine Knoten drehten
      sich ohne Widerstand. Ein Anschluss mit Fahnenblech hält die Torsion
      aber oft fest, er wirkt als Gabel. Dafür bräuchte es ein Gelenk, das
      nur die Biegung löst. Entscheid des Benutzers: so lassen, oder die Art
      je Gelenk wählbar machen.
- [ ] **Die Achsen des Stabs und das Vorzeichen von M_z, nach Vorgabe**
      (`stabwerk3d/stab.py`, `stabwerk3d/verlauf.py`). Die z-Achse des Stabs
      zeigt nach unten, in der lotrechten Ebene durch ihn; bei einem
      lotrechten Stab ist y die Achse -y des Systems. M_y und M_z ziehen
      beide an der positiven Seite ihrer Achse, wie das Moment des
      2D-Balkensystems an der gestrichelten Faser: σ = N/A + M_y·z/I_y +
      M_z·y/I_z. Nach der Rechtsschraube hätte M_z das andere Vorzeichen;
      manche Programme rechnen so. Prüfen, ob es so bleiben soll.
- [ ] **Torsion nur nach St. Venant, nach Vorgabe.** Die Wölbkrafttorsion
      fehlt (I_w), und der Schubmittelpunkt liegt auf der Stabachse. Beim
      U-Profil liegt er in Wirklichkeit neben dem Steg: eine Last durch den
      Schwerpunkt verdreht es. Gerechnet wird, als täte sie das nicht.
- [ ] **Ein Lager hält nur in den Achsen des Systems.** Ein einfacher
      Balken auf zwei gelenkigen Lagern braucht eine Gabel, ein Lager, das
      die Drehung um seine Achse festhält. Sonst ist er beweglich, und die
      Meldung sagt es. Liegt der Balken schief im Grundriss, hält eine Gabel
      um x oder y auch einen Teil seiner Biegung fest. Schiefe Lager fehlen,
      wie in der Ebene.
- [ ] **I_T der Querschnittsvorlagen, nach Vorgabe**
      (`stabwerk/querschnitte.py`). Rechteck, T und Doppel-T zerfallen in
      Rechtecke, je mit der Näherung von Roark: s · t³ · (1/3 − 0.21 · t/s ·
      (1 − t⁴/(12 · s⁴))), t die kürzere Seite. Beim Rechteck trifft das die
      Tafel von Timoshenko auf ein Prozent; bei T und Doppel-T fehlt der
      Knoten zwischen Steg und Flansch, der etwas dazugibt (die Walzprofile
      rechnen ihn mit d_K). Das Trapez rechnet als Rechteck seiner
      mittleren Breite, das Rechteckrohr als dünne Wand nach Bredt, Kreis
      und Kreisring mit 2 · I_y. Ein Betonquerschnitt reisst unter Torsion,
      und seine Torsionssteifigkeit fällt dann stark ab; gerechnet wird
      ungerissen. Die Norm erlaubt, die Steifigkeit für Risse und Kriechen
      abzumindern, und sagt dazu, dass das günstig oder ungünstig wirken
      kann (SIA 262:2025, 4.1.4.1.3). Prüfen, ob die Formeln so bleiben
      sollen.
- [ ] **Die Vorwahlen der Lager im Raum, nach Vorgabe**
      (`projekt/balkensystem3d.py`). «Gelenkig» hält die drei
      Verschiebungen, «verschieblich» nur die lotrechte, «eingespannt» alle
      sechs Richtungen. Danach lässt sich jede Richtung für sich frei, fest
      oder federnd stellen, wie in der Ebene.
- [ ] **Ein eigenes Material hat G = 80 000 N/mm², nach Vorgabe** – wie
      E = 200 000 N/mm² und ρ = 7850 kg/m³ ungefähr ein Stahl. Wer ein
      eigenes Material nimmt, gibt G selbst ein.
- [ ] **Im Raum fehlt ein Diagramm der Verdrehung.** Ein Knoten dreht sich
      dort um drei Achsen; welches Bild es zeigen soll, ist offen. Die
      Zahlen stehen in der Herleitung.
- [ ] **Lager, die im Bild aufeinanderfallen.** In den Ansichten x-z und
      y-z liegen zwei Lager, die sich nur in der Tiefe unterscheiden, auf
      demselben Punkt; ihre Lagerkräfte drängen sich dann, und die Zahlen
      können sich trotz `freistellen` decken. Schräg von oben stehen sie
      getrennt. Offen, ob es mehr braucht.
- [ ] **Ein Knoten, der sich um eine Achse frei dreht, zeigt keine
      Drehung.** Im Raum zählt ein Knoten als «nicht bestimmbar», sobald ihn
      um eine Achse nichts hält – etwa mit einer Drehfeder um eine Achse,
      wo sonst nur Gelenke hängen. Beim Darüberfahren steht dann der Satz
      statt aller drei Drehungen, auch der bestimmten; die Herleitung nennt
      den Knoten (`web/balkendaten.py`). Besser wäre je Achse.

## Ideen für weitere Apps (2026-12-20)

Gesammelt am 2026-12-20, auf die Frage des Benutzers, welche Apps
Bauingenieuren in der Schweiz noch fehlen. Er wollte sie aufgeschrieben
haben und zuerst anderes machen; entschieden ist noch nichts. Geordnet nach
meiner Einschätzung, wie oft man sie braucht. Empfohlen habe ich zuerst
«Schnee und Wind», dann die «Stützmauer», je mit einem Plan vorab wie bei
den letzten Apps. Die Normen dazu liegen im Normenordner.

- [ ] **Schnee und Wind (SIA 261:2020).** Damit beginnt fast jedes
      Projekt. Eingabe: der Ort (Höhe, Windzone), die Dachform und die
      Gebäudehöhe; heraus kommen Schneelast und Winddruck mit Herleitung,
      übernehmbar als Lastfall ins Balkensystem und in die Decke. Klein
      bis mittel. Vor dem Plan nachschlagen, welche Werte die Norm je Ort
      gibt und wie man sie eingibt; mit dem Plan klären, ob auch die
      Nutzlasten nach Kategorie und die Beiwerte ψ der Kombinationen
      dazugehören.
- [ ] **Stützmauer.** Eine Winkelstützmauer aus Stahlbeton, wahlweise
      eine Schwergewichtsmauer. Ein Eintrag rechnet Erddruck, Gleiten,
      Kippen, Grundbruch und die Bewehrung der Wand. Er setzt fast nur
      zusammen, was es seit Fassung 1.4 gibt: Erddruck, Streifenfundament,
      Grundbruch. Mittel. SIA 267, SIA 262 und das Buch.
- [ ] **Verbindungen.** Im Holzbau nach SIA 265 Stabdübel, Schrauben und
      Nägel; im Stahlbau nach SIA 263 Schrauben, Schweissnähte,
      Stirnplatten und Fussplatten. Heute prüft das Werkzeug Träger und
      Stützen, nicht aber, wie sie verbunden sind – oft der massgebende
      Punkt. Gross; mit einer Art anfangen.
- [ ] **Untergeschoss im Grundwasser.** Die Auftriebssicherheit und die
      Bodenplatte unter Wasserdruck. Klein. SIA 260 und SIA 267.
- [ ] **Bestehende Bauten (SIA 269).** Etwa die Betonfestigkeit aus
      Bohrkernen aktualisieren (SIA 269/2). Im Normenordner liegt dazu die
      Tabelle «Aktualisierung Betonfestigkeiten.xlsx» des Benutzers – dem
      Namen nach die einzige seiner Tabellen dort ohne App; geöffnet habe
      ich sie nicht. Klein bis mittel.
- [ ] **Baugrubenwand.** Eine Spund- oder Rühlwand, mit oder ohne Anker:
      Einbindetiefe, Ankerkraft und Moment in der Wand, aus dem Erddruck
      und dem Erdwiderstand, den der Pfahl schon rechnet. Für den Tiefbau.
      Gross.
- [ ] **Seltener gebraucht, aber denkbar:** Wanderlasten und
      Einflusslinien für Brücken und Kranbahnen (SIA 261); der Lastabtrag
      über die Geschosse für die Vorbemessung; der Feuerwiderstand von
      Stahlbeton (R 60, R 90) – ob die Normen im Ordner dafür reichen,
      vorher nachschlagen.
- [ ] **Nebenbei gefunden: «Noch offen» im README ist teils veraltet.**
      Dort stehen die ausmittige Last im Grundbruch und die Übergabe der
      Schnittkräfte vom Balkensystem an die Querschnittsanalyse noch als
      offen; beides ist gebaut (`geotechnik/ausmitte.py`,
      `projekt/aus_system.py`). Ebenso hier unter «Noch nicht gebaut» die
      Zeile «Balkensysteme, nächste Schritte»: die Querschnittsanalyse
      nimmt die Schnittkräfte schon, offen ist die Platte. Nachführen,
      wenn der Benutzer es will.

## Noch nicht gebaut

- [ ] **Stahlprofile, was fehlt:** L, INP, T und HEAA – die Tabelle des
      Benutzers hat sie nicht. Das Verkaufsprogramm von ArcelorMittal dafür
      hat er am 2026-11-27 nicht holen lassen: «weglassen». Die RRW sind seit
      dem Tag drin, aus dem Rohrkatalog derselben Firma, dazu Vierkant-,
      Rund- und Flachstahl mit freien Massen. Ein Flachstahl kippt im
      Werkzeug nicht: den Druckgurt nach Figur 40 kennt es nur beim I und
      beim Rechteckrohr. Für das Kippen
      fehlt noch I_w (Schritt 12d); W_el, W_pl und A_v rechnet seit
      2026-11-26 die Querschnittsanalyse am Umriss, die Bleche für die
      Querschnittsklasse liefert jede Form (`stahlprofile/bleche.py`).

- [ ] **Holz, was nach Schritt 13 fehlt:** der Querdruck f_c,90,d, mit
      Vorholz oder am Endauflager samt den Klammerwerten der Tabellen 6 und
      7 – er braucht ein Auflager, das die Querschnittsanalyse nicht kennt;
      die Kriechzahlen (Tabelle 5); k_sys (5.7.2.2); ein Querschnitt aus
      mehreren Hölzern; Torsion und Kippen ausser im Rechteck; Nachweise
      für einen Holzstab im Balkensystem. Holzwerkstoffe nach SIA 265/1
      kennt das Werkzeug nicht.

- [ ] **Spannglieder, nächste Schritte:** das Hüllrohr Ø_H und die Minderung
      der Stegbreite nach Gleichung (44) (4.3.3.3.5); eine Neigung in der
      waagrechten Ebene, für V_y. Die Neigung in der lotrechten steht seit
      2026-11-26.

- [ ] **Durchstanzen, nächste Schritte:** Stahlpilze an Rand und Ecke
      (der Katalog hat nur ganze Pilze); Durchstanzbewehrung an Wandende und
      Wandecke; weitere Produkte (DURA-Körbe und S-Elemente, FIDECA – Bügel
      gibt es seit 2026-11-26, HALFEN HDB seit 2026-11-27);
      Sicherung gegen Totaleinsturz (4.3.6.7).

- [ ] **Balkensysteme, nächste Schritte:** Umhüllende der Kombinationen,
      Theorie 2. Ordnung, Schubverformung, schiefe Lager, und die
      Schnittgrössen eines Stabs als Einwirkung einer Platte oder
      Querschnittsanalyse.

- [ ] **Querschnittsanalyse, nächste Schritte:** Stahl (SIA 263) und Holz
      (SIA 265) haben seit 2026-11-26 ihre Nachweise, mit Knicken und
      Kippen, der Verbund (SIA 264) die Tragsicherheit des Querschnitts.
      Seit 2026-11-27 auch die Verdübelung (6.1) und die Verbundstützen
      (5.3), die Blechverbunddecken (5.4). Beim Verbund fehlen noch
      das Kippen (5.1.2.6), der elastische Widerstand der Klasse 3
      (5.1.2.4, 5.1.2.5) und die Spannung-Dehnung-Analysen: sein Riss
      braucht den ideellen Querschnitt. Ein E_eq im Balkensystem gibt es
      bis dahin nur beim Stahlbeton. Dazu weitere Nachweise (Wände ohne
      Bügel).
- [ ] **Blechverbunddecke, noch nicht nachgewiesen** (seit 2026-11-27; die
      Herleitung der Kennzahlen nennt das meiste):
      - das Durchstanzen unter Einzellasten (5.4.3.4, (27));
      - die Querkraft bei d_p über 150 mm nach SIA 262 – bis dahin steht das
        Urteil mit Erfüllungsgrad null und einem Hinweis da;
      - die Endverankerung (5.4.3.6) und, statt der m-k-Methode, die
        Teilverdübelung nach SN EN 1994-1-1;
      - andere Lasten als gleichmässig oder zwei symmetrische Einzellasten
        für die Schublänge (5.4.3.5);
      - die Durchbiegung, wo L/d_p über 26 liegt (5.4.4.2);
      - der Bauzustand (5.4.4.4) und die Schwingungen (5.4.4.7);
      - die Mindestbewehrung über den Stützen (5.4.4.6), mit der Kette von
        Einfeldern nach 5.4.2.3;
      - M_z, V_y und T: die Decke trägt in einer Richtung (5.4.1.1);
      - die Spannung-Dehnung-Analysen, wie beim Verbund.
- [ ] **Baustahl: die Wärmedehnzahl** α_T = 10·10⁻⁶/°C (SIA 263:2013,
      3.2.2.2) fehlt – es gibt keine Temperatur als Einheit, und keine
      Rechnung braucht sie. Kommt mit der ersten, die sie braucht.
- [ ] **Kriechzahl φ an den Flächen der Querschnittsanalyse.** Die
      Stahlspannungen und die Zwängung auf Biegung rechnen mit dem φ ihres
      Kapitels, wie bei der Platte – für jeden Beton dasselbe. Ein φ je
      Fläche bräuchte es erst, wenn zwei Betone verschieden kriechen sollen.
      Die Eigenschaften einer Fläche stehen in der Seitenleiste des
      Zeichenfensters; φ käme dort ohne Umbau dazu.
- [ ] **Ein Kreis ist ein 48-Eck.** Die Ecken liegen auf dem Kreis, die
      Fläche ist darum 0.3 % kleiner als π·D²/4. Steht so in der Zeichnung;
      wer es genauer will, zeichnet mehr Ecken.

- [ ] **Neu gerechnet wird je Bauteil, nicht je Wert.** Eine Platte, deren
      Beschreibung sich nicht geändert hat, kommt aus dem Zwischenspeicher –
      das war das Ziel und es steht. Innerhalb einer Platte wird aber weiter
      alles gerechnet: ein umgelegter Duktilitätsschalter rechnet den
      Knicknachweis derselben Platte mit, obwohl der nichts davon weiss. Feiner
      ginge es erst, wenn die Nachweise ihre Lastfälle nicht mehr im Bauch
      trügen, sondern über Bezüge – heute hätte ein Knickfall mit geänderter
      Normalkraft denselben Bezugsgraphen wie vorher, und ein feiner Abdruck
      sähe den Unterschied nicht. Das wäre ein Umbau an jedem Nachweis, und der
      Fehlerfall wäre eine stillschweigend falsche Zahl.
- [ ] **Die M-χ- und die N-ε-Linie zeigen den Querschnitt, ohne
      Zugversteifung.** Ungerissen bis zum Riss, dort der Sprung, darüber
      gerissen. Für die Durchbiegung eines Bauteils fehlt die
      Mitwirkung des Betons zwischen den Rissen. Bis 2026-10-06 stand sie als
      `ζ = 1 − β·(M_Riss/M)²` mit β = 1.0 drin (üblich: 1.0 kurzzeitig, 0.5
      dauernd oder wiederholt) – dafür war der Sprung nicht zu sehen. Ob eine
      Linie des Bauteils dazukommt, mit welcher Regel und welchem Beiwert nach
      SIA 262, ist nicht nachgeschlagen. Für eine Durchbiegung ist der
      kleinere Beiwert (weicher) der ungünstige, für eine Zwängung der
      grössere.
- [ ] **k_σ der Parabel nie unter 1.** Mit dem kriechweichen Modul
      `E_cm/(1+φ)` und charakteristischen Werten wird `E_c/(400·f_c)` kleiner
      als 1 (C30/37, φ = 2: 0.93); dann hätte der Nenner der Parabel im
      ansteigenden Ast eine Nullstelle. Angesetzt wird `max(1; E_c/(400·f_c))`:
      der Beton ist dann bis f_c bei ε_c1d linear – nach Vorgabe;
      SIA 262:2025, 4.2.1.6 nennt keine Untergrenze. Das Kriechen über den
      Modul der Parabel ist ebenfalls Vorgabe; beim Druckglied setzt es die
      Norm über die Krümmung an (siehe «Kriechen beim Knicken»).
- [ ] **Das Ende der Linien** liegt an den Grenzen des Dehnungsfächers:
      Betonrand −ε_c2d (Tabelle 8), Stahllagen ±ε_ud (Tabelle 9), Punkt C
      −ε_c1d bei `z_C = h·(1 − ε_c1d/ε_c2d)` – dieselben Grenzen wie
      überall, gezogen in `querschnitt/interaktion.py`; Punkt C nach Vorgabe
      (siehe oben).

## Erledigt zuletzt

Die genaue Linie der Platte läuft den Fächer der Interaktion ab, über
dieselben Streifen wie der gezeichnete Querschnitt (Punkt 4 der Durchsicht
vom 2026-11-19) · der Hinweis auf die Hauptachsen kommt weiter ab 5 % von
min(I_y; I_z) (Benutzer, 2026-11-19: «5 % lassen»; steht jetzt in
[[Arbeitsweise]]) ·
der Schalter «E-Modul» eines Querschnitts schreibt E_cm und E_eq, wie sie
heissen, statt E_CM und E_EQ ·

Aus der Strukturdurchsicht vom 2026-11-15, Punkt 2, der kleine Umbau: der
Pfahl rechnet N, M und V mit `ebener_verlauf`, das dafür linear wachsende
Bettung kennt · weg: `_schnittkraefte`, N nach der Trapezregel, das
nachgeschobene Kopfmoment · eine Teilungsregel für Balkensystem und Pfahl
(`stab.schritt`, `stab.stuecke`, `bettung.elementlaenge`), die feinere des
Pfahls · `SCHRITT_LAMBDA` ist weg ·

Aus der Strukturdurchsicht vom 2026-11-15, Punkt 3b: die Achsen jeder
Linie kommen eben wie im Raum aus dem Kern (`stabachsen`) · die Oberfläche
legt keine Faser mehr selbst: `linienachsen` und die Regel in `zugseite`
sind weg · wohin eine neue Linie läuft, sagt das System
(`LAUFRICHTUNGEN`), mit einem Test gegen die Achsen des Kerns ·

Aus der Strukturdurchsicht vom 2026-11-15, Punkt 3a: die Grenzwerte über
alle Stäbe, die massgebende Durchbiegung und die grösste Verschiebung kommen
aus dem Kern (`grenzwerte`, `Extrem.massgebend`,
`Stabverlauf.groesste_verschiebung`) · eine Regel für «massgebend» in
Bericht und Bildschirm (`nach_betrag`) · die grösste Verschiebung genau
statt aus den Proben des Bilds ·

Aus der Strukturdurchsicht vom 2026-11-15, Punkt 1: ein Rechenkern für
Ebene und Raum (`stabwerk/system.py`); was die Ebene anders macht, steht in
`stabwerk/art.py` · ein Verlauf längs der Stäbe für beide · eine Rechnung
mit zwei statt fünf Weichen · die Darstellung am Bildschirm nach der Art
der Rechnung, die Lage eines Stabs einmal · weg: `stabwerk3d/system.py`,
`stabwerk3d/verlauf.py`, der ebene Kern und sein Verlauf, der Befund des
Raums, `_lage_eben`, `Lastrichtung.vektor`, `drehung`, `transponiert_mal` ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 12 zu Ende: der Stahl nur
auf Zug als eigene Art (`StahlNurZug`) · eine Grundlage der Rechenobjekte
(`Rechenobjekt`: `id_von`, `ins_rechenwerk`) · der Vertrag der Bauteile
(`BauteilEintrag`: `materialien`, `bezuege`), mit einem Test ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 12 zum Teil: Totes und
nur Geschriebenes weg, im Kern, im JS und im Stilblatt · der Dienst fängt
nicht mehr, was `bearbeite` schon fängt ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 10: die Einheiten der
Anzeige an einer Stelle (`web/anzeige.py`), mit den Einheiten des Kerns
statt nackter Faktoren · die Legenden der Situationsbilder von Grundbruch,
Setzung und Durchstanzen aus dem Kern, als Zeilen aus Text und Formeln ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 9: je Seite eine Lage im
Schwerpunkt nach einer Regel (`je_seite`), für den Löser in der
Handrechnung und die Resistenzlinie aus Handrechnung · der Schwerpunkt
mehrerer Flächen an einer Stelle (`schwerpunkt`) ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 8: die vier Nachweise je
Lage der Platte auf einer Schablone (`Lagennachweis`) – Lagenwahl, Grade,
Bezüge und Schleife einmal; eine leere Lage, wo keine hingehört, meldet
sich ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 5: die Zeichendaten aller
Bauteile unter einem Schlüssel, je Art an einer Stelle · Kennzahlen für
jedes Bauteil · die Vorlagen des Katalogs im selben Durchgang wie die
Feldangaben, unter denselben Namen, und je Liste die Vorlage eines neuen
Eintrags · die Karten und die Übersicht einer Art als Felder ihrer Zeile in
apps.js · ein Test, der jede Art in jedem Verzeichnis und jedes Sinnbild
findet ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 11: der Nachweis in
core/nachweis.py · die Prüfprojekte in projekt/beispiele.py · das Modell
des Balkensystems in aufbau/balkensystem.py · die Bilder der Platte und
ihre Karten in platte_bilder.js ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 3: eine Grundlage für die
Apps mit Zeichenfenster (`cad_app.js`) – Lesen, Schreiben, Fenster je
Kennung, Wählen von aussen, Vergessen, die Liste darunter, Lagefelder,
Umriss, Knotennamen ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 7: der Katalog über
`katalog(…)`, das einen fehlenden Schlüssel mit seinem Pfad meldet, und ein
Test, der jeden Pfad der Oberfläche im Kern nachschlägt · eine Fassung des
Projekts statt dreier Abdrücke von Hand, und der Kern merkt sich die
Diagramme einer Analyse unter ihrem Abdruck · ein Speicher der Ansichten je
Kennung, geleert beim Anlegen, Kopieren, Löschen und Öffnen ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 6: ein Eintrag wird über
seine Kennung gefunden und geändert (`eintragVon`, `eintragAendern`),
gleich in welcher Liste – ohne Listennamen, ohne `anBauteil` und ohne
acht eigene Leser ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkt 4: Lage und Form der
gestützten Fläche als Art, die weiss, was der Nachweis braucht · die Maske
zeigt die Felder, die der Katalog je Wahl nennt ·

Aus der Strukturdurchsicht vom 2026-11-09, Punkte 1 und 2: ein
Schnittnachweis für Stütze, Anker und Pilz, jede Bedingung einmal gerechnet
und einmal geschrieben · ein Grad ohne Urteil ist unbeschränkt, das setzt
der Kern für jeden Nachweis · Leisten und Pilz getrennt im Befund, ohne
Platzhalter ·

Vier Fehler der Durchsicht (2026-10-17): ein unlesbarer Stand im Browser
bleibt erhalten · die Konsole hängt nicht mehr bei NaN, ein Umschlag für
alle Antworten · Löschen fragt den Kern, auch nach dem Bügelstahl · gleiche
und fast gleiche Namen melden sich vor dem Rechnen, in allen Listen ·
Werteabdruck als Netz für die Umbauten ·

Ein Modell der Werkstoffgesetze (C2, 2026-10-16): jedes Gesetz rechnet und
schreibt sich selbst, aus denselben Ästen · jenseits der Grenze null, auf
ihr um eine Rundung · die Querschnittsanalyse baut ihren Beton wie die
Platte und ihre Werkstoffe an einer Stelle · Punkt C an einer Stelle · der
Hinweis zu Randdehnungen misst Druck und Zug je für sich ·

Eingaben an einer Stelle geprüft (C1, 2026-10-16): ein Leser aus den Feldern
der Datenklassen, streng, und dieselbe Prüfung vor jedem Rechnen – die
Fassade geht durch dieselbe Tür wie eine Datei · alte Formate weg · die
Rissanforderung in einer Tabelle statt in vier · was beim Rechnen still einen
Ersatz nahm, meldet sich: ein Posten ohne Teilung, eine Knicklänge null, Stäbe
und Bügel ohne Stahl, ein Kennwert «fck», zwei gleiche Kennungen, ein Mass
«B» am Stabquerschnitt, eine leere Teilungsliste der Suche ·

Vom Benutzer entschieden (2026-10-16): die Kennzahlen der Platte bleiben, wie
sie sind – x/d je Seite, mit Bügeln das Kleinere beider Seiten, von Hand mit
Bemessungswerten · eigener Betonstahl heisst S1, S2 … statt BS1 ·

Vier sichtbare Punkte: eine Bügelteilung von null wird gemeldet statt still
zu 200 mm · gleiche Fallnamen im Balkensystem halten nur das System auf ·
die Lagerkräfte am Bildschirm mit den Summen von Linienlager und Bettung,
dieselben Zeilen wie in der Herleitung · «kNm» in der Herleitung der Platte
ist richtig, M und N gelten je Streifen b (siehe [[Arbeitsweise]]) ·

Ein Steckbrief je Bauteilart: `BAUTEILE` im Kern und `ARTEN` in der
Oberfläche, ein Test hält beide gleich · je Bauteil ein Datensatz mit
Nachweisen, Zielen und Bezügen statt Kennungen wie «q1.x» zu zerlegen ·
die Bewehrungssuche rechnet nur ihr Bauteil ·

Ergebnisse in den Rechenlauf: Urteile und Befunde kommen mit der Ausführung,
kein Nachweis legt mehr etwas auf sich ab · der Speicher legt je Bauteil
seine Lösung ab · ein Ziel darf eine Berechnung sein – die Zahl der
Unbekannten, die Zeilenzahl des Blatts und der Querkraft-Nullfall sind fort ·

Gemischte Stahlsorten: Stahlspannung, Knicken, Querkraft und Analyse
nahmen den Stahl der ersten Lage für alle Lagen – jetzt trägt jede Lage
ihren Stahl, gebaut an einer Stelle (`stahllagen`) · Stahlspannung je Stahl
mit eigener Grenze, massgebend der kleinste Erfüllungsgrad · Querkraft mit
dem Stahl der gezogenen Seite · Fliessbeginn der Analyse je Lage ·

2D Balkensysteme: ebener Rahmen nach der Steifigkeitsmethode im eigenen
Kern `stabwerk/` · Gelenke, Federn, Bettung, feste Linienlager, Knoten auf
Stäben, Kombinationen · bewegliches System als Meldung, gestrichene
Drehung ohne Steifigkeit · Querschnitte nach Vorlage, von Hand, aus Platte
oder Analyse · Herleitung mit Matrizen und Gleichgewichtsprobe ·
Zeichenfenster verbunden, Teilen und Umkehren im Kern · Bilder mit Werten
beim Darüberfahren ·


Platte geprüft ([[Prüfung M_Rd der Platte]]): im M-χ-Bild heisst der
Fliessbeginn M_y und das Ende M_Rd, wie der Tragwiderstand · Rechenarten
heissen Handrechnung, 0.85·x-Vereinfachung und Präzise ohne Vereinfachung ·
Handrechnung nur noch in Tragsicherheit und Stahlspannungen · Linie
«ungerissen» nur bis zum Riss · E_eq-Ecken mit Vielfachem von E_cm ·

Rechenwahl je Kapitel: Tragsicherheit, beide Stahlspannungen, Knicken
(Verformung und Widerstand), Zwängung auf Biegung und jede Analyse wählen φ,
Werte und Rechenart selbst, φ = 0 als Vorgabe · Die Tragsicherheit hält mit
Block oder Parabel gegen den Rand des Dehnungsfächers, den Widerstand bei N_Ed
genau gesucht, mit der Probe in der Herleitung; charakteristisch heissen die
Widerstände M_Rk und N_Rk · Querkraft und sprödes Versagen lesen aus
derselben Linie · Das Knicken teilt sie bei gleicher Wahl, sonst baut es eine
eigene, die im Diagramm daneben steht · Der Vergrösserungsfaktor w/w_c je
gezogene Seite, mit dem φ der Platte · k_σ nie unter 1 · Das Fenster des
Knickens stand als −3.0 ‰ da, gerechnet wird mit −3.5 ‰ ·

Stahlspannung unter quasi-ständiger Einwirkung: dieselbe Rechnung wie gegen
Fliessen, mit 60 % statt 70 % und gegen `σ_s,adm` aus der Rissanforderung
(`f_yk` bei normaler, die Wurzelformel mit `w_nom` bei erhöhter und hoher) —
geführt bei jeder Anforderung · Eine Klasse, zwei Grenzen
(`GrenzeGegenFliessen`, `GrenzeAusRissbreite`) statt eines kopierten Kerns ·
Beide Anteile je Platte einstellbar, 60 und 70 als Vorgabe · Die
Werkstoffgesetze im Gebrauchszustand charakteristisch: Plateau bei `f_yk`
statt `f_yd`, Beton gedeckelt bei `f_ck` (`Werkstoffsatz` im Löser) ·
Fliesst der Stahl, wird an der Dehnung gemessen — sonst stünde bei normaler
Anforderung `f_yk` gegen `f_yk` mit «erfüllt» da · Im schnellen Aufbau der
Suche entstehen ganz stille Nachweise nicht: 29 → 2.5 ms je Bewertung bei
erhöhter Anforderung · Fallnamen stehen als `\text{…}` in den Symbolen —
`Feld__60___` war ein doppelter Index, und KaTeX brach daran ab ·
Fallnamen, die auf dieselbe Wert-ID fallen («Feld A», «Feld-A»), werden
gemeldet ·

Nachgewiesen wird nur noch die Tragrichtung x; die y-Lagen bleiben im
Querschnitt, weil sie die statische Höhe von x bestimmen und zum
Bewehrungsgehalt zählen · Vorgabe ist x auf der 2. und 3. Lage, also innen ·
Ein Schalter je Nachweis statt einer je Lage, angezeigt wird die ungünstigere
der beiden x-Lagen · Gesammelt wird in der Darstellung, nicht in der Prüfung –
die Suche zählt weiterhin jede Lage, sonst wäre die Ebene zurück, an der sie
einmal stehenblieb ·

Schmale Fenster: unter 900 px steht eine Tafel allein, ein Umschalter am
unteren Rand wechselt · Fingerziele ab 34 px, Erklärungen auf Tipp statt nur
auf Hover, `100dvh` gegen die Adressleiste · `.feld` und `.zweispaltig` auf
`minmax(0, 1fr)`, sonst nimmt ein Gitter die Mindestbreite seines Inhalts ·

Ausgeschaltete Nachweise rechnen still mit und melden sich unter der
Zusammenfassung, wenn sie nicht aufgehen · Die Plattenvorlage steht im Kern
(`QuerschnittEintrag.neu()`), nicht mehr in der Oberfläche · Doppelte
Lastfallnamen werden gemeldet, statt sich still zu überschreiben ·

Querschnittslöser für Dehnungsebenen (zwei geschachtelte Bisektionen, ohne
fremde Pakete) · Sprödes Versagen und Zwängung auf Biegung als zwei getrennte
Nachweise, je Lage einschaltbar · Stahlspannung unter häufiger Einwirkung gegen
`f_yd − 80 MPa` · Knicknachweis am verformten System (nur x-Richtung) ·
Ein/Aus-Schalter an jedem Tragsicherheitsfall · Panel «Spannung-Dehnung»
(leer) ·

Sprödes Versagen unter Biegung: `M_s,adm = σ_s,adm·A_s·z ≥ M_Riss`, der
Hebelarm aus dem gerissenen Querschnitt (Zustand II) statt aus einem
plastischen Ansatz — dort hängt `x` nicht von der Last ab, ist also eine reine
Querschnittseigenschaft. Kriechen über `n = (E_s/E_cm)·(1+φ)` mit φ als
Eingabe; dass ein grösseres φ immer konservativ ist, ist bewiesen und nicht
vermutet · Der gerissene Querschnitt als eigener Baustein
(`nachweis/zustand2.py`), damit die spätere Spannungsbegrenzung dieselbe
Nulllinie benutzt ·

Sprödes Versagen unter Normalkraft-Zwängung: `N_s,adm = A_s·σ_s,adm ≥ N_Riss`,
je Tragrichtung für die untere und die obere Lage, mit `σ_s,adm` aus der
Rissanforderung (Normal/Erhöht/Hoch) · Eingaben für die Mindestbewehrung
(Rissanforderung, Zwängung, häufige Lastfälle, 70-%-Ableitung) · Der
Haken/Kreuz-Schalter steht nicht mehr schief ·

Die Bewehrungsübersicht läuft von oben nach unten, wie die Eingabemaske und wie
der Schnitt durch die Platte; die Bügelzeile zeigt nur noch `⌀6@200@200` statt
der halben Herleitung · Das Gradzeichen hatte keine Basis (`\,^{\circ}`) — KaTeX brach daran ab und
zeigte den rohen Quelltext des ganzen Kastens · Der Kasten der Bügelangaben war
zerrissen, weil die Flächenformel zwischen den Vorgaben lief: die Reihenfolge
der Eingänge ist die Reihenfolge der Blöcke · Eine Tragrichtung ohne Bewehrung
stand nicht mehr in der Zusammenfassung, obwohl Einwirkungen angegeben waren;
jetzt gibt es dort Zeilen mit Widerstand und Erfüllungsgrad null samt Grund,
für M-N wie für Querkraft ·

Duktilitätsnachweis je Bewehrungslage: `x/d ≤ 0.35` mit `x` aus dem
Kräftegleichgewicht bei reiner Biegung, `d` ab der gedrückten Randfaser, Lage
für Lage einschaltbar (Vorgabe: die beiden äusseren). Eine eingeschaltete, aber
unbewehrte Lage meldet sich mit einem Satz statt mit einer erfundenen Null —
dafür trägt das Urteil jetzt ein eigenes Feld `hinweis`, statt dass die
Schnittstelle es aus einem Widerstand von null errät · Kreuze an den
Bewehrungsposten als runde Knöpfe mit hellrotem Grund · Tragrichtung einer
Einwirkung als Schalter x/y/x+y in den Farben der Lagen ·

Querkraftbewehrung: Bügelraster mit eigenem Stahl, Teilung je Richtung (in y
wahlweise als Stabzahl), Grenzwinkel der Druckdiagonalen und `k_c`. Mit Bügeln
gilt das Fachwerkmodell statt des Betonanteils, gesucht über die günstigste
Neigung; an die Stelle der M-V-Kurve tritt der Verlauf über α. Ein Widerstand
von null trägt jetzt überall seinen Grund sichtbar in der Zusammenfassung ·

Nicht rechnen, was schon dasteht: bei `N_Ed = 0` stand ein Bruch mit null im
Zähler, jetzt steht der getroffene Eckpunkt da — dasselbe bei `M_Ed = 0` und
Normaldruck · Der Massstab des Erfüllungsgrads wird nicht mehr über eine
Schwelle geraten: beide Wege werden gerechnet, es gilt der kleinere · Die
Zusammenfassung ist schlanker (`M-N: Feld`, keine Spalte *Urteil*, der
Erfüllungsgrad weich hinterlegt) und trägt darüber Beton, Dicke, Breite sowie
die Bewehrung von unten nach oben · `v_Rd` durchgehend gross, `V_Ed` ohne
Betragsstriche · blauer Akzent an allen Zahlenfeldern · × vor jedem
Bewehrungsposten · neue Platten mit `D_max = 32 mm` und Bewehrung nur in der
1. und 4. Lage · Eine Änderung während des Rechnens fiel unter den Tisch: der Riegel gegen
doppeltes Rechnen verwarf den zweiten Wunsch, statt ihn aufzuheben — angezeigt
wurde danach das Urteil zur vorherigen Zahl. Dazu: der Riegel stand ausserhalb
von `finally` und hätte nach einem Zeichenfehler jede weitere Rechnung für
immer gesperrt; während des verzögerten Durchgangs stand weiter «geändert …»
statt «rechnet …»; und zwei rasch aufeinander gestellte Normalkräfte unter dem
Diagramm konnten einander überholen · Der zusammengelegte Kasten ist eine gewöhnliche Gleichung mit Word/TeX-Knöpfen; Tabellen haben dieselben Knöpfe, und die Zusammenfassungstabelle kommt samt LaTeX aus dem Kern statt zweimal gebaut zu werden · Plattenangaben in zwei Kästen statt vier Zeilen, je Angabe ein eigener Block — damit bleibt die Rückverfolgung Wert für Wert auflösbar · Sortenindex an den Symbolen der Plattennachweise (f_cd, τ_cd, f_yd …), sobald mehrere Betone oder Stähle vorkommen · Angaben zur Platte über der Nachweistabelle · Schalter günstig/ungünstig in den Lagenkopf, links vom Stahl · rohe ValueError aus `querkraftkurven` abgefangen · Das Handpolygon kreuzte sich selbst, sobald der Eckpunkt x = h/2 im Zug lag (dünne, stark bewehrte Platte) — die Eckpunkte werden jetzt je Seite nach der Normalkraft geordnet · Ein Widerstand aus dem Nichts: ohne obere Bewehrung wies das Polygon ein
negatives Moment von 220 kNm nach, und der Querkraftnachweis rechnete mit einer
statischen Höhe von 39 mm · M-V-Kurve je Tragrichtung, beide Momentenvorzeichen
in einem Bild, mit einstellbarer Normalkraft und drei Marken · Eingaben werden
geprüft: eine eingegebene Null wurde stillschweigend durch die
Vorgabe ersetzt (`h = 0` rechnete mit 300 mm und meldete «alle Nachweise
erfüllt»), unmögliche Abmessungen liefen durch, und `γ_c = 0` kam als
`ZeroDivisionError` beim Benutzer an · Überschriften der Herleitung: fett mit blauem Akzent nur noch dort, wo ein
Bestandteil beginnt; innerhalb Zwischenüberschriften mit gedämpftem Akzent.
Entschieden wird nach dem Namensraum des Blocks, nicht mehr nach der
Schriftebene · `m_Rd(N_Ed)` wird auch beim Querkraftnachweis hergeleitet — dieselbe
Interpolation wie beim M-N-Nachweis, geschrieben von derselben Funktion; dazu
die Betragsstriche in der Dehnungsformel, damit sie ihr eigenes Ergebnis
liefert · erklärende Vorrede zur Lagentabelle entfällt · feste Stellenzahl in
den Tabellenspalten · Querkraftnachweis auch bei
Normalzug (m_Dd wird über `min(N_Ed; 0)` von selbst null) · Durchmesser und
Teilung nicht mehr als eigene Blöcke in der Herleitung, Grösstkorn und
Einlagenhöhe dafür beim Querkraftnachweis · jeder Nachweis trägt den Abschnitt
seiner Platte, statt ihn von der Rechenreihenfolge zu erben · Spaltengriffe
bewegen je eine Grenze · Ziffern liefen unter die Pfeile der Zahlenfelder ·
Pfeiltasten hielten bei null, obwohl Schnittgrössen negativ sein dürfen ·
Schliessen-Knopf im Berichtsdialog war weiss auf weiss, jetzt ein × ·
Zeichen für den Browsertab (`web/favicon.svg`).

## Davor

Durchsicht der laufenden Seite: leerer Index bei den Stahlflächen der
Handrechnung (`A_{s,}`) samt der nie geschriebenen Schwerpunktformel für `d` ·
Einheiten als `N/mm^2` statt `N/mm²` in Werteliste, Kennzahlen und
Eingabemaske · jede Abschnittsüberschrift stand mehrfach, weil die
Rechenreihenfolge zwischen den Bauteilen springt · `Nachweis(e)`.

Davor, zwei gemeldete Fehler: die Zusammenfassung packte die Nachweise mehrerer
Platten in dieselbe Tabelle (sie schloss aus dem Anzeigetext auf die Platte —
jetzt trägt jedes Urteil den Namensraum seines Nachweises) · eine noch leere
Zulage stand auf «Anzahl» statt auf «Teilung».

## Erledigt in der Runde davor

Querkraft vollständig nachrechenbar, je Fall ein eigener Nachweis,
`V_Rd(M_Ed, N_Ed)`, `m_Dd = |min(N_Ed;0)|·h/6`, `k_g` mit Riegel · Abschnitte
in der Herleitung · Lagentabelle mit Teilung, Stahlsorte und Fläche statt fünf
gleicher Formeln · eindeutige Indizes · Zusammenfassung je Platte mit
Bewehrungsmass und Distanzhalterhöhe · Umfangsschalter steuert Zusammenfassung
und Herleitung · Schrittweiten der Pfeile · Schalter günstige/ungünstige Lage ·
y-Bewehrung im Querschnittsbild als Rechteck.
