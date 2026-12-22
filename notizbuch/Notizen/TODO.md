# Was noch offen ist

Nur, was noch zu tun oder zu entscheiden ist (aufgeräumt am 2026-12-22).
Erledigtes wandert raus; was dabei gelernt wurde, steht in [[Entwicklung]].

- [[Annahmen]] – was nach Vorgabe eingebaut ist, ohne Stelle in der Norm, je
  mit dem Vorschlag, es so zu lassen.
- [[Gegenlesen]] – Fragen an den, der die Übersetzungen liest.
- [[Umbau]] – Aufräumen im Code, ohne dass sich ein Ergebnis ändert.
- [[Entscheide]] – was der Benutzer zu den grossen Plänen festgelegt hat.

Die alte Liste mit allem Erledigten steht in git:
`git show 8cd40a02:notizbuch/Notizen/TODO.md`.

---

## Entscheide, die eine Zahl oder ein Urteil ändern

- [ ] **Platte mit Bügeln: die Längszugkraft nachweisen.** Bisher sagt sie
      nur, dass F_tVd = V_Ed · cot α fehlt (SIA 262:2025, 4.3.3.4.11, (51)).
      Vorschlag: die Hälfte davon bei Biegung und Normalkraft auf die Zugseite
      legen, wie die Querschnittsanalyse.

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

- [ ] **Fussnote 1 zu Tabelle 17 je Fall erkennen?** Liegt die
      quasi-ständige Beanspruchung über dem Rissniveau, reicht die Grenze aus
      (102) für die verlangte Rissbreite nicht, und wie viel mehr Stahl es
      braucht, sagt die Norm nicht. Seit 2026-11-14 steht dazu ein Hinweis bei
      jedem Nachweis mit verlangter Rissbreite. Vorschlag: je Fall
      vergleichen, ob das quasi-ständige Moment über `M_Riss` liegt, und den
      Hinweis nur dann geben. Ein Modell für die Rissbreite darüber wäre ein
      eigener Entscheid.

- [ ] **Durchbiegung nach (103) oder (104)?** Gerechnet wird immer der
      gerissene Zustand, (104). Ungerissen gilt `w = w_c·(1 + φ)`, (103); die
      wahre Durchbiegung liegt dazwischen (SIA 262:2025, 4.4.3.2.4 bis
      4.4.3.2.6). Bei φ = 2, h/d = 1.2 und ohne Gegenbewehrung gibt (104) ab
      etwa ρ = 1.6 % weniger als (103). Und die Normalkraft fehlt: Druck
      verkleinert die Durchbiegung, Zug vergrössert sie (4.4.3.2.5).
      Vorschlag: das Grössere von (103) und (104), und ein Hinweis, wenn die
      Platte eine Normalkraft hat. Entscheid des Benutzers.

- [ ] **Durchstanzen, l_min in (61).** Das Werkzeug nimmt die kleinere der
      beiden eingegebenen Spannweiten, je die grössere der angrenzenden
      (4.3.6.4.4); gemeint ist in (61) die kleinste Spannweite. Selten
      massgebend, weil b_s = 1.5·0.22·l ≈ 0.33·l meist kleiner ist; in Stufe 3
      mit grossem r_s möglich, und die Herleitung sagt es, wo l_min greift.
      Vorschlag: ein eigenes Feld für die kleinste Spannweite, oder so lassen.
      Entscheid des Benutzers.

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

---

## Übrige Entscheide

- [ ] **Ein Rohr füllen – zu entscheiden** (seit 2026-11-27). Beton, der
      ein Rohr füllt, muss ganz in seinem Loch liegen; das Loch eines RRK
      hat runde Ecken, ein Rechteck mit den Innenmassen liegt darum auf dem
      Stahl, und die Zeichnung meldet es rot. Von Hand geht es nur mit einem
      Vieleck, das den Ecken ausweicht. Vorschlag: am Profil ein Feld
      «Füllung» mit dem Beton – das Loch wird dann selbst zur Fläche aus
      diesem Beton, genau, ohne Zeichnen. Entscheid des Benutzers.

- [ ] **Wanddicke im vollen Querschnitt.** Für die Torsion zählt eine Wand
      eines Vollquerschnitts höchstens `d_k/8` dick, `d_k` der grösste Kreis
      in `A_k` (SIA 262:2025, 4.3.5.3, (56)); für die Querkraft allein zählt
      die Stegbreite. Das Beispiel «Unterzug» 300 × 600 nimmt 100 mm, für die
      Torsion wären höchstens 25 mm erlaubt – es rechnet sie viermal zu
      dick. Vorschlag: Hinweis am Feld «Dicke» mit beiden Regeln, im
      Beispiel 25 mm oder Torsion und Querkraft getrennt. Entscheid des
      Benutzers.

- [ ] **Spannglieder: Zwängung auf Normalkraft.** N_Riss gilt ohne
      Vorspannung, N_s,adm nur mit dem Betonstahl; ein Hinweis sagt es. Den
      Spannstahl mitzuzählen liesse 4.4.2.3.10 zu. Sprödes Versagen und
      Zwängung auf Biegung zählen die Vorspannung im Rissmoment schon mit
      (4.3.1.2; 4.4.3.2.4). Entscheiden, ob die Normalkraft nachzieht.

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

- [ ] **Der Bezug des äquivalenten Moduls ohne Beton**
      (`opencivil/spannungsanalyse/rissfrei.py`, seit 2026-11-26). Hat ein
      Querschnitt aus Holz oder Baustahl zwei Sorten derselben Art, misst
      sich E_eq am Modul der grössten Fläche. Bestätigen oder einen anderen
      Bezug nennen, etwa den nach Fläche gemittelten.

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

- [ ] **Grundbruch: φ_k über 45°?** Das Feld nimmt bis unter 90°; die
      Tabellen des Buches enden bei 45°, eine Grenze nennt es nicht.
      Empfehlung: ab 45° ein Hinweis «ausserhalb der Tabellen des Buches»,
      keine Sperre. Entscheid des Benutzers.

- [ ] **Verbundstütze: Kriechzahl 0 nach Vorgabe.** Das Knicken im
      Stahlbeton kriecht seit 2026-12-03 nach Vorgabe mit φ = 2; die
      Verbundstütze der Querschnittsanalyse (SIA 264, `stuetze_kriechzahl`)
      steht weiter auf 0. Vorschlag: die Stelle in SIA 264 nachschlagen,
      dann gleich behandeln. Entscheid des Benutzers.

- [ ] **Dichten aus SIA 261.** 2400 und 2500 kg/m³ für Beton und Stahlbeton,
      7850 kg/m³ für Stahl stehen so in SIA 261:2020, Anhang A, Tabelle 28
      (mit g = 10 m/s²); SIA 262 nennt keine. Ob der Verweis eingetragen wird,
      entscheidet der Benutzer – bis dahin «nach Vorgabe».

- [ ] **Wie heisst ein Widerstand mit gemischten Werten?** Seit 2026-11-20
      wählt jedes Modul seine Werte je Material. Rechnet etwa der Beton
      charakteristisch und der Stahl mit Bemessungswerten, heisst der
      Widerstand R, weder Rd noch Rk (nach Vorgabe, nicht nachgeschlagen;
      `Wertesaetze.index`). Entscheid des Benutzers.

- [ ] **Mehr Längsbewehrung statt Bügel?** Mit «Bügel mitsuchen» legt die
      Suche die kleinste Längsbewehrung und dann Bügel, wo nötig: bei
      h = 300 mm und V_Ed = 200 kN/m 3896 mm² und ⌀8@200. Mit 4419 mm² ginge
      es ohne Bügel – so sucht sie, wenn der Schalter aus ist. Möglich wäre,
      mit dem Schalter zuerst ohne Bügel zu suchen und nur, wo das nicht
      geht, mit; das kostet dann eine zweite Suche. Vorschlag: lassen, der
      Schalter sagt, wer die Querkraft trägt. Entscheid des Benutzers.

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

- [ ] **Was ein neues Fundament sonst rot zeigt:** der Streifen mit den
      Stäben des Kerns, quer ⌀12 @ 150 und längs ⌀10 @ 200 bei
      h = 0.5 m, verfehlt die Mindestbewehrung gegen Risse (4.4.2.3),
      quer 0.73, längs 0.38; ⌀14 @ 125 gäbe 1.18.
      Der gebundene Grundbruch: 0.81 beim Einzelfundament, 0.49 beim
      Streifen – mit dem Grundwasser am Terrain und dem Boden
      «Lockergestein» eines neuen Projekts, wie die Sandbox des
      Grundbruchs selbst (0.01). Vorläufig so gelassen.

---

## Nur von Hand (Benutzer)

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

- [ ] Startzeiten auf GitHub Pages messen, sobald die Commits vom
      2026-11-20 veröffentlicht sind: erster und erneuter Besuch, ohne Netz.
      Dazu in Chrome prüfen, ob sich die Seite als App installieren lässt;
      verlangt Chrome ein PNG als Zeichen, schreibt ein kleines Skript ohne
      Fremdpakete die Bilder.

- [ ] **Französisch und Italienisch gegenlesen lassen**, von jemandem vom
      Fach: [[Gegenlesen]] und das [[Lexikon]].

---

## Als Nächstes: neue Apps

Je App zuerst ein Plan, den der Benutzer freigibt (2026-12-22).

- [ ] **Kombinationen, die sich aus den ψ selbst bilden,** und dazu die
      Nutzlasten nach Kategorie (SIA 260:2013, Tabelle 2; SIA 261:2020,
      Kap. 8). Heute legt man Lastfälle und Kombinationen von Hand an; die
      ψ des Schnees stehen schon in der App «Schnee und Wind».

- [ ] **Stützmauer, zweiter und dritter Teil.** Der erste, die
      Winkelstützmauer am Baugrund, ist gebaut (2026-12-22). Es fehlen die
      Bewehrung von Wand und Fussplatte und die Schwergewichtsmauer; der
      Plan ist freigegeben, siehe [[Entscheide]].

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

---

## Noch nicht gebaut

- [ ] **Stützmauer, was der Plan weglässt:** der Geländebruch mit der Mauer
      (heute ein Hinweis auf die App «Böschung»), Anker, ein Zahn unter der
      Sohle, das Erdbeben, eine abgestufte Bewehrung, die Ausbildung der
      Ecke, Gelände, das hinter der Mauer fällt, und die Setzung aus der
      Hinterfüllung neben der Fussplatte.

- [ ] **Wind auf offene Hallen, Vordächer, Sheddächer und Hochhäuser**
      (SIA 261:2020, Anhang C, übrige Tabellen) und die Reibung längs
      grosser Flächen. Die App «Schnee und Wind» sagt, dass sie fehlen.

- [ ] **Das Dreieck am Höhensprung als Last wählen.** Ein Balkensystem nimmt
      aus «Schnee und Wind» nur gleichmässige Lasten; das Dreieck gibt man
      als Trapezlast von Hand ein, seine Werte stehen in der App.

- [ ] **Schnee auf Shed- und Tonnendächern** (SIA 261:2020, Figur 3: μ_2
      und μ_3). Die App «Schnee und Wind» sagt, dass sie fehlen.

- [ ] **Nur als Hinweis, nicht gerechnet:** Verdichtungsdruck, Umlagerung
      nach SIA 261:2020, Tabelle 2, die Verschiebung, die der
      Erdwiderstand braucht, die lotrechten Kräfte bei δ < 0, die tiefere
      Sohle Δa (SIA 267:2013, 12.4.2.1) und der Erddruck unter der
      Aushubkote ohne Lastbeiwert (SIA 267:2013, Gl. (78)).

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

- [ ] 9 Formelsammlung und Dokumentation auf Englisch – vorgesehen für
      Fassung 1.3, die dann anderes brachte

- [ ] 10 Claude live im offenen Fenster – vorgesehen für Fassung 1.4, die
      dann anderes brachte

- [ ] **Mauerwerk: die Drehung durch eine Decke.** Die unteren Bilder der
      Figur 12 geben k_r, wenn eine Decke den Kopf der Wand um ϑ dreht
      (4.4.1.2). Das Werkzeug rechnet sie nicht; dazu bräuchte die Wand ein
      Feld ϑ. Vorschlag: später, in einem eigenen Schritt. Vorläufig: ohne.

- [ ] **Mauerwerk: was nicht gerechnet wird.** Zweischalenmauerwerk im
      Brand (4.6.2.6); die Pfeilermasse aus ganzen Steinen (5.1.3.2); die
      Bemessung einer Lagerfugenbewehrung (5.2.2) – sie gehört zum
      bewehrten Mauerwerk, später; die Stückliste zählt sie nur.
      Vorschlag: später. Vorläufig: ohne.

- [ ] Verformung und «Plattendicke optimieren»: **entschieden, noch nicht
      umsetzen** (Benutzer, 2026-10-16). Bei der Dickensuche wird der
      Verformungsnachweis ignoriert, denn w hängt von der Plattendicke ab: es
      gehört zur eingegebenen Dicke und wächst bei gleicher Last mit 1/h³.
      Kein Umrechnen mit (h₀/h)³. Erst umsetzen, wenn der Benutzer es sagt;
      bis dahin hält die Suche w fest wie eine Einwirkung.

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

- [ ] Setzung, nicht gebaut: Setzungsdifferenzen und Verkippung
      (Kap. 8.11 bis 8.13; SIA 267:2013, 8.5.1.2, 8.5.4.4), der zeitliche
      Verlauf (Konsolidation; 8.5.4.3), die Einflusstiefe als Abbruch
      (Kap. 8.4) – gerechnet wird bis zur untersten Schicht, und unter der
      Tabelle steht, wie viel J dort noch ist. Liegen darunter weichere
      Schichten, mahnt das Buch zur Vorsicht.

- [ ] **Pfähle, nicht nachgewiesen:** die konstruktiven Regeln des
      Bohrpfahls (SIA 267:2013, 9.6.3.2.3 bis 9.6.3.2.6: Mindestbewehrung,
      Zahl und Abstand der Stäbe, Überdeckung), der Kopf auf 1.2·R_i,k
      (9.6.1.2.3) und das Knicken (9.5.1.1, nur ein Hinweis). Negative
      Mantelreibung und Gruppenwirkung (9.4.3.1, 9.4.4.1.7) fehlen ganz.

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

- [ ] **Spannglieder: Spannungszuwachs im Gebrauch (4.4.2.3.10) ungeprüft.**
      Die Stahlspannungen im Gebrauch begrenzen nur den Betonstahl; ohne ihn
      steht «Ohne Betonstahl → kein Nachweis.».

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

- [ ] **Torsion nur nach St. Venant, nach Vorgabe.** Die Wölbkrafttorsion
      fehlt (I_w), und der Schubmittelpunkt liegt auf der Stabachse. Beim
      U-Profil liegt er in Wirklichkeit neben dem Steg: eine Last durch den
      Schwerpunkt verdreht es. Gerechnet wird, als täte sie das nicht.

- [ ] **Im Raum fehlt ein Diagramm der Verdrehung.** Ein Knoten dreht sich
      dort um drei Achsen; welches Bild es zeigen soll, ist offen. Die
      Zahlen stehen in der Herleitung.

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

---

## Kleine Fehler und Beobachtungen

- [ ] **Programm: ein Test endete einmal mit einem Abbruch.**
      `tests/test_programm.py` › `test_eine_neue_fassung_loest_es_ab`: das
      erste Programm endete nach dem Anklopfen mit −6 (SIGABRT) statt 0,
      am 2026-12-18 in `tests.alle`, während drei Subagents gleichzeitig
      ihre Tests rechneten. Danach allein dreimal grün und nachgestellt
      90-mal, sechs Läufe nebeneinander, ohne Fehler. Vermutlich ein Rennen
      beim Beenden unter Last, etwa ein Faden, der noch schreibt, während
      Python endet. Vorschlag: beobachten; kommt es wieder, die Ausgabe des
      Programms in der Meldung des Tests zeigen. Vorläufig: so.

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

- [ ] **Lager, die im Bild aufeinanderfallen.** In den Ansichten x-z und
      y-z liegen zwei Lager, die sich nur in der Tiefe unterscheiden, auf
      demselben Punkt; ihre Lagerkräfte drängen sich dann, und die Zahlen
      können sich trotz `freistellen` decken. Schräg von oben stehen sie
      getrennt. Offen, ob es mehr braucht.
