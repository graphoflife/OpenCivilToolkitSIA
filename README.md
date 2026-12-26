# OpenCivilToolkit

Nachvollziehbare Bemessung nach SIA – ohne Black Box.

Jeder Rechenschritt ist ein Objekt, das weiss, welche Werte es braucht, welche es
liefert, wie gerechnet wird und wie das Ergebnis aufzuschreiben ist. Aus dieser
einen Quelle entstehen Zahlenwert *und* LaTeX-Herleitung – sie können nicht
auseinanderlaufen.

## Im Browser, ohne Installation

**<https://graphoflife.github.io/OpenCivilToolkitSIA/>**

Die Seite zeigt nur freigegebene Fassungen; was auf `main` dazukommt,
erscheint dort mit der nächsten Freigabe. «Über» nennt die Fassung. Alle
Fassungen, je mit dem, was sie neu bringt, und dem Programm zum
Herunterladen: <https://github.com/graphoflife/OpenCivilToolkitSIA/releases>.

Dort rechnet **Python**, nicht JavaScript: die Seite startet Pyodide und lädt
genau die `.py`-Dateien aus `opencivil/`, die auf dem Rechner auch laufen – in
einem Stück, `web/kern/quellen.json`. Keine
Formel ist in JavaScript nachgebaut — das wäre ein zweiter Rechenweg, der
irgendwann vom ersten abweicht, und dann wüsste niemand mehr, welcher stimmt.

Der erste Aufruf lädt einmalig ≈13 MB Python-Laufzeit; danach liegt alles im
Speicher des Browsers, auch was Python vom Kern übersetzt hat, und die Seite
geht auch ohne Netz auf. Installieren
lässt sie sich als App mit eigenem Fenster, in Chrome über das Zeichen am
rechten Ende der Adresszeile. Ein Durchgang des Beispielprojekts braucht in
CPython rund 25 ms; im Browser ist es etwa das Anderthalbfache.

## Auf dem eigenen Rechner

Als Programm mit allem, was es braucht, oder aus dem Quellcode – je System
Schritt für Schritt: [Installation](notizbuch/Anleitungen/Installation.md).
Aus dem Quellcode genügt ein Python ab 3.11:

```bash
python3 start_ui.py          # Oberfläche auf http://127.0.0.1:8080
python3 demo_material.py     # Kern allein: Kennwerte, Rückverfolgung, Überschreiben
python3 demo_nachweis.py     # Kern allein: Platte beschreiben, rechnen, Bericht
python3 -m tests.alle        # alle Tests, verteilt auf die Kerne des Rechners
```

Der lokale Server startet ohne Ladezeit. Sonst ist er dasselbe: beide Wege rufen
`opencivil/web/dienst.py` auf. Welcher gerade gilt, steht unten links im Fenster.

Kein Fremdpaket, nirgends — es genügt ein `python3`. KaTeX, Pyodide und die
Schrift JetBrains Mono liegen unter `web/vendor/` bei, damit die Seite
ohne fremden Dienst auskommt; dazu numpy und pandas für die App «Python».

## Ohne Gewähr

Ein Prototyp von Stefan Beeler, beelerst@pm.me, ohne Gewähr: die
Verantwortung für die Ergebnisse trägt, wer sie verwendet. Den ganzen
Haftungsausschluss zeigt die Seite beim ersten Öffnen und unter «Über»;
er steht an einer Stelle, `opencivil/haftung.py`.

## Lizenz

Der Code steht unter der MIT-Lizenz, `LICENSE`: jeder darf ihn verwenden,
ändern und weitergeben, wenn der Hinweis auf Urheber und Lizenz mitgeht;
eine Gewährleistung gibt es nicht. Der Text der Lizenz bleibt englisch –
nur so ist er der bekannte, den auch GitHub erkennt. Was unter
`web/vendor/` beiliegt – KaTeX, Pyodide mit numpy und pandas, JetBrains
Mono – behält seine eigene Lizenz.

## In Python, ohne Oberfläche

```python
from opencivil import Projekt

p = Projekt("Decke über EG")
p.beton("C30/37")                             # b1: Normsorten nach SIA, nicht änderbar
p.stahl("B500B")                              # s1
be = p.eigener_beton("C30/37")                # b2, «BE1»: die Sorte als Vorlage, änderbar
be.abweichungen["f_ck"] = 35.0                # N/mm²

# Masse in mm; je Richtung zwei Durchmesser, unten und oben. x liegt innen
# (2. und 3. Lage), y aussen. Bei zwei Betonen sagt beton=, welcher.
q = p.platte("Decke", beton="b1", h=300, x=[18, 12], x_zulage=[12, 0], y=[12, 12],
             teilung=150, rissanforderung="erhoeht")
q.einwirkung("Feld", M_Ed=150, V_Ed=80)       # kNm, kN, kN/m; Zug positiv
q.quasistaendig.lastfall("Dauerlast", M_Ed=80)
q.duktilitaet = True                          # alles Weitere am Eintrag selbst
q.spannungsfall("Biegung", art="moment_kruemmung", N_Ed=0)          # M-χ-Linie
q.spannungsfall("Zug", art="normalkraft_dehnung", M_Ed=20,          # N-ε-Linie,
                kriechzahl=1.0, rechenarten={"b1": "block"})        # eigene Wahl
q.spannungsfall("Steifigkeit", art="moment_emodul",                 # E_eq über M
                werkstoffsaetze={"b1": "charakteristisch", "s1": "charakteristisch"})

# Jedes Kapitel wählt, womit es rechnet: die Kriechzahl, je Material die
# Werte und je Beton die Rechenart, unter der Kennung des Materials.
from opencivil.projekt import KnickWiderstandswahl, RechenwahlEintrag
q.tragsicherheit_wahl = RechenwahlEintrag(rechenarten={"b1": "parabel"})   # genaue Linie
q.quasistaendig.wahl.kriechzahl = 2.0                               # φ der Stahlspannung
q.knicken_wahl_widerstand = KnickWiderstandswahl(werkstoffsaetze={"b1": "charakteristisch"},
                                                 rechenarten={"b1": "parabel"})

# Verformung: w mit E_cm ermittelt, in mm; die Spannweite in m. Gehalten
# wird ω_w · w gegen L/350, ω_w je gezogene Seite.
q.verformungsfall("Feld", w=3.5, laenge=6.0)
q.verformungsfall("Kragarm", w=1.0, laenge=2.5, zugseite="oben")
q.verformung.kriechzahl = 2.0                 # φ von ω_w, Vorgabe 2

ergebnis = p.rechnen()
print(ergebnis.zusammenfassung())             # je Platte eine Tabelle
ergebnis.erfuellt                             # True / False
ergebnis.bericht()                            # der ganze Bericht mit Herleitung
ergebnis.latex("ausgabe/decke")               # .tex, mit pdf=True auch PDF
ergebnis.markdown("ausgabe/decke")            # .md, Formeln als LaTeX-Mathe
ergebnis.analysen()                           # Spannungsbilder, M-χ- und N-ε-Linien
p.speichern("decke.json")                     # lässt sich in der Oberfläche öffnen
```

Ein gezeichneter Querschnitt geht genauso -- Masse in mm, y nach rechts, z
nach oben:

```python
u = p.analyse("Unterzug", beton="b1")         # Rechteck 300 × 600, 3 ⌀20 unten, 2 ⌀12 oben
ecken = [[50, 50], [250, 50], [250, 550], [50, 550]]
for i in range(4):                            # vier Wände: eine Zelle, sie trägt Torsion
    u.schubwand(ecken[i], ecken[(i + 1) % 4], dicke=100, durchmesser=10,
                teilung=150, schnitte=1, stahl="s1")
u.stab(150, 300, durchmesser=16, stahl="s1")  # ein Einzelstab bei y = 150, z = 300
u.lastfall("Feld", M_y_Ed=150, V_z_Ed=150, T_Ed=15)   # kN, kNm
u.einachsig = False                           # N, M_y, M_z zusammen, Nulllinie schräg
```

Gezeichnet wird mit Knoten: gleiche Koordinaten sind ein Knoten, und die
Wände oben teilen ihre Ecken mit der Bewehrungslinie unten. Dasselbe tut
das Zeichenfenster -- verschoben wird dort aber nur, was gewählt ist: Wer
die Bewehrungslinie verschiebt, nimmt die Wände nicht mit. Ein Klick wählt
eine Ecke, wo mehrere aufeinander liegen, ein Rahmen alle. Eine Vorlage
kommt dazu, wo man will:
`u.vorlage_einsetzen("kreis", material="b1", stahl="s1", masse={"D": 400,
"d": 20}, ursprung=(600, 0))` -- Rechteck, T-Balken, Doppel-T, Trapez,
Hohlkasten, Platte mit Aufbeton oder Kreis. Die Bewehrung kommt je Lage
mit Durchmesser und Teilung, etwa `"d_u": 20, "s_u": 100` unten, und hält
die Überdeckung `"c_nom"` (Vorgabe 35 mm) bis zum äussersten Stab.

Ein ebener Rahmen ebenso -- Koordinaten in m, x nach rechts, z nach oben:

```python
r = p.balkensystem("Rahmen")                  # leer; gezeichnet wird wie beim Querschnitt
beton = r.beton("b1")                         # ein Beton des Projekts: E_cm und ρ von ihm
stahl = r.eigenes_material("Stahl", E=200000, rho=7850)       # E in N/mm², ρ in kg/m³
stuetze = r.querschnitt("Stütze", "rechteck", b=300, h=300)   # Masse in mm
riegel = r.querschnitt_aus("Unterzug", "analyse", u)          # A und I_y der Analyse
links = r.linie((0, 0), (0, 4), querschnitt=stuetze, material=beton)
balken = r.linie((0, 4), (6, 4), querschnitt=riegel, material=beton)
r.linie((6, 4), (6, 0), querschnitt=stuetze, material=beton, gelenk_anfang=True)
r.lager_an((0, 0), "eingespannt")             # gelenkig, verschieblich oder je Richtung
r.lager_an((6, 0), "gelenkig")
g = r.lastfall("Eigengewicht", eigengewicht=True)  # ρ · g · A je Stab, von selbst
a = r.lastfall("Auflast")
w = r.lastfall("Wind")
r.stablast(a, balken, wert=25.0)              # kN/m, senkrecht nach unten positiv
r.stablast(w, links, wert=3.0, richtung="waagrecht")
r.knotenlast(w, (0, 4), 10.0, richtung="waagrecht")          # kN
r.kombination("GZT", (g, 1.35), (a, 1.35), (w, 1.5))

system = p.rechnen().balkensystem("Rahmen")
system.ergebnis.meldungen                     # leer -- oder warum nicht gerechnet wird
system.verlaeufe("GZT")["L2"].extrem("M_y")   # in SI: Stelle, Wert
```

Ein Flachfundament mit Grundbruch und Gleiten -- Winkel in Grad, Masse in m,
Spannungen in kPa, Kräfte in kN. Das Grundwasser ist eine Flüssigkeit des
Projekts, wie ein Beton: ohne Angabe die erste, hier das Wasser mit 10 kN/m³.
Der Baugrund ist ein Boden, ebenso ein Material: Raumlasten in kN/m³,
Kohäsion und Scherfestigkeit in kPa, Moduln in MN/m²; was ein eigener Boden
nicht nennt, hat er vom Lockergestein. Ob er drainiert oder undrainiert
trägt, wählt, wer ihn wählt:

```python
p.fluessigkeit()                    # fl1, das Wasser; eine andere: eigene_fluessigkeit()
p.boden()                           # bo1, das Lockergestein: γ = 20, γ_g = 21, φ'_k = 30°
kies = p.eigener_boden(name="Kies, sandig", gamma=21, gamma_g=22, phi_k=32,
                       M_E=60, M_E_strich=180, E_s=60)     # bo2; dazu c_k, s_u
f = p.grundbruch("Fundament Stütze", boden=kies.kennung, b=2.0, L=2.5, t=1.2, t1=5.0,
                 alpha=0, beta=0, q_Ed=0)    # verhalten="undrainiert", gamma_phi, gamma_c, ...
f.kombination("Tragsicherheit", N_Ed=1500, T_Ed=150)  # N normal zur Sohle, T in ihr
f.kombination("Ausmittig", N_Ed=1500, T_Ed=150, M_b=200, M_L=300)  # kNm an der Sohle
w = p.grundbruch("Wand", boden=kies.kennung, form="streifen", abscheren="oertlich",
                 b=1.0, t=0.8)              # je Meter: N, T in kN/m, M in kNm/m
w.kombination("Tragsicherheit", N_Ed=250, T_Ed=20, M_b=15)
```

Seine Setzung -- Masse in m, Pressungen in kN/m², die Schichten von der
Sohle an nach unten, je mit ihrem Boden: an ihm stehen die M_E-Werte:

```python
s = p.setzung("Fundament Stütze", B=2.0, L=2.5, q_W=24, q_E=196, s_zul=25,
              steifigkeit="starr")           # starr: Punkt K, schlaff: Mitte
                                             # form="streifen": ohne L, L → ∞
silt = p.eigener_boden(name="Silt, tonig", M_E=15, M_E_strich=45)
s.schicht("Kies, sandig", d=2.0, boden=kies.kennung)
s.schicht("Silt, tonig", d=3.0, boden=silt.kennung)
```

Ein Pfahl -- Querschnitt in mm, Tiefen ab Terrain in m, Spannungen in kPa,
Kräfte in kN; die Schichten vom Terrain an nach unten, je mit ihrem Boden --
unter dem Grundwasser zählt γ_g − γ_w --, N_Ed am Kopf, Druck positiv:

```python
t = p.pfahl("Pfahl Stütze", stahl="s1", beton="b1", D=900, L=12, t_K=1.5,
            t_w=3.0)       # wasser="fl1", art="mikropfahl", kopf="eingespannt", t_red=2.0, ...
auffuellung = p.eigener_boden(name="Auffüllung", gamma=19, gamma_g=20, E_s=10)
ton = p.eigener_boden(name="Ton", gamma=19, gamma_g=20, s_u=80, E_s=40)
t.schicht("Auffüllung", d=2.0, boden=auffuellung.kennung, mantel="eingeben", q_s=0)  # trägt nicht
t.schicht("Kies, sandig", d=6.0, boden=kies.kennung, K=0.44)        # K·σ'_v·tan δ
t.schicht("Ton", d=15.0, boden=ton.kennung, verhalten="undrainiert", alpha=0.6)
t.kombination("Tragsicherheit", N_Ed=800, H_Ed=100)   # gezogen: N_Ed negativ; M_Ed
```

Eine Böschung im Schnitt -- Koordinaten in m, x nach rechts, y nach oben;
je Schicht die Linie ihrer Oberkante von Rand zu Rand und ihr Boden,
Punkte, die aufeinander liegen, teilen einen Knoten. Das Wasser ist die
erste Flüssigkeit des Projekts:

```python
b = p.boeschung("Hang")      # verfahren="fellenius", gamma_R=1.1, wasser="fl2"; im Erdbeben
                             # erdbeben="mit", zone="Z2", baugrund="C", bauwerksklasse="II", q_a="2.0"
sand = p.eigener_boden(name="Sand, siltig", gamma=19, gamma_g=20, phi_k=32, c_k=5)
b.schicht([(0, 10), (10, 10), (20, 5), (30, 5)], boden=sand.kennung)
b.schicht([(0, 4), (30, 2)], boden=ton.kennung, verhalten="undrainiert")   # bis ganz unten
b.grundwasserspiegel([(0, 6), (15, 5), (30, 5)])  # rasch abgesenkt: b.absenkungsspiegel([(0, 4), (30, 4)])
b.gleitkreis((16, 15), r=12.5)  # Mittelpunkt und Radius in m; ausschliessen=True begrenzt die Suche
b.gleitpolygon([(5, 11), (8, 3.25), (20, 2.45), (27, 6)])  # eine Gleitfläche, nach Janbu
b.suchraster([(10, 12), (24, 20)], r_min=6, r_max=16)  # n_x=10, n_y=10, n_r=11, t_min=0.5,
                                                       # suchen=False, polygon=False
b.last((0, 10), (8, 10), q=10)         # kPa, lotrecht auf dem Gelände; art="staendig"
b.wand((20, 5), (20, -4))              # Kopf, Fuss; M_Rd=300, V_Rd=500 oder widerstand="von_hand", R_d=100
b.vorgespannter_anker((20, 4), (10, -1), P_0=300, R_k=600)  # gamma_A=1.0, gamma_M=1.35, abstand=2, l_v=5
```

Oder als unendlich lange Böschung, ohne Zeichnung -- Tiefen lotrecht unter
dem Gelände, der Boden wie bei einer Schicht; was gezeichnet ist, bleibt und
rechnet wieder mit `b.art = "beliebig"`:

```python
b = p.boeschung("Hang ohne Ende")
b.unendlich_lang(alpha=20, t=3, boden="bo1", grundwasser="hangparallel", t_w=0)  # γ' / γ_g · tan φ / tan α
```

Schnee und Wind auf einem Gebäude -- Längen und Höhen in m, Neigungen in Grad:

```python
p.lastgebaeude("Halle", H_M=600, zuschlag="0", windlage="normal",  # "ausgesetzt", "geschuetzt"
               b=30, d=15, dachform="sattel", alpha_1=20, alpha_2=45,  # "flach", "pult" mit alpha
               schneefang="ohne", hoehensprung="mit", delta_h=3,
               h=10, wind="mit", staudruck="0.9",  # "1.1", "1.3", "eigen" mit q_p0 in kN/m²
               gelaende="III",              # "II", "IIa", "IV"
               undichtheit="glm",           # "A" links, "B" rechts, "C" vorn, "D" hinten
               beiwerte="naechste", c_d=1)  # "31" bis "41": die Tabelle im Anhang C
```

Eine Last eines Balkensystems oder einer Decke nimmt ihren Wert daraus: `aus`
statt `wert`. Am Stab gilt Flächenlast mal Einflussbreite, in m; auf einer Decke
stehen nur die Dachflächen E bis H zur Wahl:

```python
halle = p.lastgebaeude("Halle", H_M=600, b=30, d=15, h=10, alpha_1=20, alpha_2=45)
r.stablast(a, balken, aus={"quelle": "schnee", "gebaeude": halle.kennung, "breite": 5,
                           "seite": "links", "lastbild": "gleich"})  # verweht: "links", "rechts"
r.stablast(w, links, aus={"quelle": "wind", "gebaeude": halle.kennung, "breite": 5,
                          "phi": "0", "flaeche": "A", "druck": "groesst"})  # "kleinst"; "umgekehrt": True
```

Ein Gebäude im Erdbeben -- Höhen in m, Lasten in kN, die Geschosse von der
Einspannung an nach oben. Jedes Geschoss nimmt seinen Kern aus einer
Querschnittsanalyse: den ganzen Kern mit allen Wänden, in mm gezeichnet, wie
er im Grundriss liegt -- y der Analyse ist x des Gebäudes. `leer=True`
lässt das Rechteck weg, mit dem `p.analyse` sonst beginnt:

```python
k = p.analyse("Kern", leer=True)
k.polygon([[0, 0], [4000, 0], [4000, 3000], [3750, 3000], [3750, 250],
           [250, 250], [250, 3000], [0, 3000]], material="b1")   # ein U, Wände 250 mm
h = p.gebaeude("Wohnhaus", zone="Z1b", baugrund="C", bauwerksklasse="I",
               q_x=1.5, q_y=1.5)         # schwingzeit="hand", T1_x=0.4, T1_y=0.5
h.geschoss("EG", h=3.0, G_k=2500, Q_k=800, psi_2=0.3, kern=k.kennung)  # eta_EI=0.5
h.geschoss("Dach", h=3.0, G_k=2000, kern=k.kennung)  # oben dünner: eine eigene Analyse
```

Linien- und Dreieckslasten (`wert_b`), Einzellasten, Momente und verteilte
Momente gehen mit `art=`; Federn, Bettung und feste Linienlager mit den
Feldern der Linie (`quer`, `k_quer`, `laengs`, `k_laengs`). `r.teilen("L2",
2.5)` teilt eine Linie samt ihren Lasten, `r.umkehren("L2")` kehrt sie um.

Es ist dieselbe Beschreibung, die die Oberfläche speichert, und dieselbe
Rechnung: `p.rechnen()` liefert dieselben Urteile wie die Maske, und
`Projekt.beispiel()` ist selbst so gebaut. Ein vertipptes Feld
(`riss_anforderung=...`) wird gemeldet, nicht still übergangen, und vor dem
Rechnen geht das ganze Projekt durch dieselbe Prüfung wie eine Datei: ein
`quer="festt"` meldet sich mit Ort und Wert, statt still zur Feder zu werden.

## Speichern

Jede Eingabe liegt sofort im Browser; ein geschlossenes Fenster kostet nichts.
*Speichern* legt das Projekt als `.json` auf die Platte, *Öffnen* liest es
zurück. Gelesen wird die Datei im Kern, streng und mit denselben Prüfungen wie
alles andere: ein Feld, das es nicht gibt, ein Text statt einer Zahl, eine
Wahl, die es nicht gibt -- jedes wird mit seinem Ort genannt, etwa «Platte
'Decke', lagen 2, grund: 'abstand' muss eine Zahl sein». Was fehlt, bekommt
die Vorgabe. Dateien aus älteren Fassungen werden nicht mehr umgerechnet.

Das Zahnrad oben rechts öffnet die Einstellungen. Dort setzt *Alles
zurücksetzen* nach einer Rückfrage alles zurück, was die Seite im Browser
abgelegt hat – die Projekte, aufbewahrte Stände und die Einstellungen der
Oberfläche –, und die Seite beginnt wie beim ersten Besuch mit dem Beispiel.
Was sie für den Betrieb ohne Netz geladen hat, bleibt.

## Für eine KI: der MCP-Zugang

Eine KI – Claude Code oder ein anderes Programm, das das Model Context
Protocol spricht – arbeitet mit dem Werkzeug wie jemand an der Seite: sie
öffnet eine Projektdatei, legt Einträge an und ändert sie, rechnet und holt
den Bericht. Der Server ist reines Python, ohne Fremdpaket:

```bash
python3 -m opencivil.mcp
```

Claude Code findet ihn über `.mcp.json` im Repo und fragt beim ersten Mal,
ob es ihn starten darf. Ein anderes Programm startet denselben Befehl im
Verzeichnis des Repos und spricht mit ihm über stdin und stdout, eine
JSON-RPC-Nachricht je Zeile.

Die Werkzeuge: `datei_oeffnen`, `datei_neu`, `datei_speichern`; `projekte`,
`projekt_waehlen`, `projekt_anlegen`; `arten`, `felder`, `eintraege`;
`eintrag_lesen`, `eintrag_setzen`, `eintrag_aendern` – über Pfade wie
`/kombinationen/0/M_Ed` –, `eintrag_anlegen`, `material_anlegen`,
`eintrag_kopieren`, `eintrag_loeschen`, `sandbox_zuruecksetzen`; `rechnen`,
`herleitung`, `bericht`. Gerechnet wird mit demselben Dienst wie in der
Seite. Jede Änderung prüft der Kern sofort: was er nicht lesen kann, ändert
nichts, und seine Meldung kommt unverändert zurück. Eine Datei, die es schon
gibt, überschreibt der Zugang nur auf Wunsch, und ungespeicherte Änderungen
verwirft er nicht still. Python-Skripte der App «Python» führt er nicht aus.

Schritt für Schritt – für Claude Code, die Claude-App und andere Programme –
steht es im Notizbuch, [Anleitungen/KI-Agenten](notizbuch/Anleitungen/KI-Agenten.md).
Auf der Seite öffnet es der Knopf «KI-Agenten» oben rechts, der Roboter.

## Notizbuch und Obsidian

Wie gerechnet wird, wie die Bibliothek gebaut ist und was beim Bauen gelernt
wurde, steht als Markdown im Ordner [`notizbuch/`](notizbuch/Start.md):
die [Entwicklung](notizbuch/Notizen/Entwicklung.md), was noch
[offen](notizbuch/Notizen/TODO.md) ist, und die
[Arbeitsweise](notizbuch/Notizen/Arbeitsweise.md) von Claude. Der Ordner ist
ein Obsidian-Tresor: in Obsidian «Ordner als Tresor öffnen» und `notizbuch`
wählen – ohne Plugin. Auf der Seite zeigt ihn der Knopf *Dokumentation*
neben *Rechnen*, auf dem Telefon die Wahl *Doku* unten.

Jede Formel steht dort auf einer eigenen Seite – mit Normstelle, Grössen,
Zahlenbeispiel, der Stelle im Code und der Theorie. Diese Seiten schreibt
`python3 -m opencivil.web.bruecke` aus dem Code; was unter ihrer Linie von
Hand steht, bleibt dabei erhalten.

## Stand

Fertig und getestet (am 2026-11-21: 2145 Tests):

| Baustein | Inhalt |
|---|---|
| `core/einheiten` | `Groesse` mit Dimensionsprüfung, Einheitenkatalog, `empirisch()` |
| `core/wert` | Trennung von Definition und Belegung, Quelle eines Wertes |
| `core/berechnung` | `Formel`, `Vorgabe`, `Prozedur`, `Nachweis` |
| `core/latex` | Platzhalter-Einsetzung, `Formelzeile`, Tabellen aus Text- und Formelzellen, Fallunterscheidung |
| `core/protokoll` | Mitschrift als Datenstruktur, `Zwischenwerte` für Vorlagen, ein Durchlauf mit einer Tafel je Darstellung, `StillesProtokoll` |
| `core/rechenwerk` | Rückwärtsauflösung, Variantenwahl, fehlende Eingaben, Zyklen |
| `core/suche` | Nullstellen: Halbieren, Illinois, Eingrenzen mit wachsenden Schritten, die Neigung der Nulllinie (`winkel_suchen`) – im Beton wie im Stahl |
| `material/` | Beton, Betonstahl und Spannstahl nach SIA 262:2025, Baustahl nach SIA 263:2013, Profilblechstahl nach SIA 264:2014, Holz nach SIA 265:2012, Mauerwerk nach SIA 266:2015, Flüssigkeiten (das Wasser), Böden (das Lockergestein); das Register der Arten (`arten`) |
| `querschnitt/` | Plattenquerschnitt, Lagenaufbau, Werkstoffgesetze (dazu der Spannungsblock als Gesetz) |
| `querschnitt/geometrie` | Polygone, Verschachtelung, Stablinien, Prüfungen der Zeichnung |
| `querschnitt/fasern` | Fasern und Dehnungsgrenzen -- auch der Löser der Platte rechnet darüber |
| `querschnitt/interaktion` | der Dehnungsfächer für jede Form, schiefe Biegung, Widerstand in Momentenrichtung |
| `querschnitt/schubwaende` | Querkraft und Torsion auf die Wände: Federn, Zellen, Bredt, Fachwerk, Längszugkraft |
| `querschnitt/analyse` | die Querschnittsanalyse als Bauteil: Zeichnung, Werte, Werkstoffwahl |
| `querschnitt/vorlagen` | sieben Querschnitte zum Anfangen, die Bewehrung je Lage, das Rechteck der Skripte |
| `stabwerk/matrix` | Gleichungslöser im Profil (LDLᵀ), Nummerierung nach Cuthill-McKee, die freie Bewegung eines beweglichen Systems |
| `stabwerk/stab`, `raumstab` | der ebene Stab: Steifigkeit, Drehung, Bettung, arbeitsgleiche Lasten; der Stab im Raum als drei ebene, mit seinen Achsen |
| `stabwerk/modell`, `eben`, `raum` | das Stabwerk in SI, im Raum; ein ebenes System und wie es eines im Raum wird; Vektoren |
| `stabwerk/art` | eben oder im Raum: Achsen, Namen der Grössen und was die Herleitung anders sagt |
| `stabwerk/system` | das ganze System, eben und im Raum mit sechs Unbekannten je Knoten: Unbekannte, Gelenke, Federn, Linienlager, Knoten auf Stäben, Kombinationen, Lagerkräfte, Gleichgewichtsprobe |
| `stabwerk/verlauf` | N, V, M und Biegelinie längs der Stäbe als Polynome, mit Extremwerten |
| `stabwerk/stabende` | je Kombination N, V und M an einem Stabende, vom Knoten in den Stab geschaut, für eine Verbindung |
| `stabwerk/querschnitte` | die Querschnitte der Stäbe nach Vorlage, mit ihren Formeln |
| `stahlprofile/` | die Stahlprofile, für Balkensystem und Querschnittsanalyse: je Form (I, U, Rechteck- und Rundrohr) die Masse und die Formeln für A, I_y, I_z und I_T (`formen`), welche Grössen es gibt (`tabelle`), und wie ein Profil im gezeichneten Querschnitt liegt – sein Umriss aus Mitte, Drehung und Spiegeln (`lage`); seine Bleche für die Querschnittsklasse, mit Breite, Dicke und Halterung (`bleche`) |
| `stahlbau/` | ein Querschnitt aus Baustahl nach SIA 263:2013: die Grenzen der Querschnittsklasse, Beulwerte und mitwirkende Breite (`klasse`), der Querkraftwiderstand je Profil mit dem Schubbeulen (`schub`), der gezeichnete Querschnitt nach Stahl und Dicke, plastisch, elastisch und wirksam (`querschnitt`), der Widerstand je Lastfall: die Klasse im Lastfall, plastisch, nach (54) oder (60), mit dem, was eine grosse Querkraft den Blechen nimmt (`widerstand`) |
| `stabwerk/rechnung`, `herleitung` | beide Balkensysteme im Rechenwerk und wie sie ihre Rechnung aufschreiben – eine Herleitung für beide |
| `algebra/` | genaue Rechnung ohne fremde Pakete: Zahlen aus Brüchen und Quadratwurzeln (`zahl`), Polynome in mehreren Veränderlichen mit ggT (`polynom`), gekürzte Brüche von Polynomen mit Grenzwert und sicherem Vorzeichen (`quotient`), Nullstellen genau oder genähert (`nullstellen`), Gleichungssysteme genau gelöst (`gauss`), eine getippte Zahl als Bruch gelesen (`text`) |
| `analytisch/` | das Balkensystem analytisch: das genaue Modell (`modell`), die Rechnung ohne Einheiten mit L = 1 und EI = 1 (`rechnung`), die Verläufe je Stab (`verlauf`), die Formeln mit Einheiten zurück, in LaTeX und als Klartext (`darstellung`), die Stellen der Extremwerte, nur wo sie feststehen (`extremwerte`), im Rechenwerk (`werk`) und wie es seine Rechnung aufschreibt (`herleitung`) |
| `decke/` | eine Decke nach der Streifenmethode: die Beschreibung in SI (`modell`), die Streifen und ihre Durchlaufträger (`streifen`), wie die Last auf die Richtungen und Streifen geht (`aufteilung`, `lasten`), jeder Streifen als Durchlaufträger (`durchlauftraeger`), Fall für Fall von unten nach oben (`rechnung`), die Schnittkräfte der Platte an einer Stelle und wo Bilder und Bericht hinsehen (`feld`), im Rechenwerk (`werk`) und wie sie ihre Rechnung aufschreibt (`herleitung`) |
| `decke/fem/` | dieselbe Decke nach der Methode der finiten Elemente, linear elastisch und ungerissen: Dreiecke über Punkten (`delaunay`), das Netz, das ihren Linien folgt (`netz`), das Dreieck DKT und der Träger als Balken (`element`), Lager, Unbekannte, Steifigkeit und Zerlegung (`system`), die Lasten auf den Knoten (`belastung`), die Schnittkräfte an den Knoten (`glaetten`), je Lastfall und Kombination (`rechnung`), an einer Stelle, längs eines Schnitts und im Träger (`auswertung`) und wie sie es aufschreibt (`herleitung`); die Ergebnisse in den Formen der Streifenmethode |
| `fachwerkmodell/` | ein Fachwerkmodell einer Scheibe: Umrisse, Löcher, Lager und Lasten in SI (`modell`), was ihm fehlt oder an ihm nicht stimmt – auch, ob die Lager die Scheibe halten (`pruefen`) –, die beiden Verfahren und ihre Zahlen (`verfahren`), Ground Structure – Raster und mögliche Stäbe (`grundstruktur`), die lineare Optimierung als Innere-Punkte-Verfahren (`optimierung`), die Suche Runde um Runde mit der Nachbearbeitung (`suche`) –, SIMP – die steifste Form (`simp`), das Fachwerk aus ihr (`skelett`), die Schritte live (`form`) –, das Gleichgewicht des gefundenen Fachwerks nachgerechnet (`nachrechnung`), im Rechenwerk (`werk`) und wie es seine Rechnung aufschreibt (`herleitung`) |
| `mauerwerk/` | eine Wand aus Mauerwerk nach SIA 266:2015: Umriss, Öffnungen mit Stürzen, wie sie gemauert ist, Ränder und wo die Pfeiler stehen (`modell`), mit welchen Werten ihres Mauerwerks sie rechnet – im Verband mal 0.85, vollfugig, die Mindestwerte deklarierten Mauerwerks (`kennwerte`) –, was ihrer Zeichnung fehlt oder an ihr nicht stimmt und ob die Dicke üblich ist (`pruefen`), im Rechenwerk (`werk`) und wie sie ihre Rechnung aufschreibt (`herleitung`) |
| `boeschung/` | eine Böschung im Schnitt: ihre Schichten, je die Linie ihrer Oberkante mit ihrem Boden, ihr Grundwasserspiegel und ihr Spiegel nach einer raschen Absenkung, ihre Gleitkreise, Gleitpolygone und Suchraster, ihre Lasten, Wände und Anker, das Gelände, die Schicht an einem Punkt und die Flächen der Schichten (`modell`), was ihrer Zeichnung fehlt oder an ihr nicht stimmt (`pruefen`), der Gleitkörper eines Kreises oder Polygons in Lamellen (`lamellen`), F nach Bishop, Fellenius und Janbu (`verfahren`), was Wände und Anker einem Gleitkörper halten (`halt`), die Ersatzkraft im Erdbeben und ihr Beiwert k_h (`erdbeben`), womit jeder Gleitkörper gerechnet wird -- Wasser, Lastfälle samt Erdbeben, Halt (`rechner`), jeder Kreis eines Suchrasters und die Suche nach dem ungünstigsten (`suche`), von ihm aus die Suche nach einem ungünstigeren Gleitpolygon (`polygonsuche`), die Linien gleichen F über dem Raster (`isolinien`), der Geländebruch je Gleitfläche und Raster (`nachweis`), die unendlich lange Böschung mit ihrer einen Lamelle (`unendlich`), im Rechenwerk (`werk`) und wie sie ihre Rechnung aufschreibt (`herleitung`) |
| `geotechnik/grundbruch` | ein Flachfundament: Bemessungswerte des Bodens, Grundbruch nach der erweiterten Tragfähigkeitsformel (drainiert und undrainiert, allgemeines oder örtliches Abscheren), Gleiten in der Sohle (`gleiten`), Kippen (`kippen`), der Gleitkörper nach Prandtl; Rechteck oder Streifen je Meter (`fundamentform`), bei ausmittiger Last auf der wirksamen Fläche b' · L' |
| `geotechnik/ausmitte` | die Ausmitte an der Sohle und ihre Regeln nach SIA 267:2013 an einer Stelle: wirksame Breite (Figur 4), Kippen (8.5.3.6) und Kern (8.5.4.7) – für Grundbruch und Fundament |
| `geotechnik/wasser` | die Raumlast des Grundwassers, aus der Flüssigkeit, die Grundbruch oder Pfahl wählt |
| `geotechnik/boden`, `profil` | die Kennwerte eines Bodens, den eine App wählt, je mit einer Zeile in der Herleitung; der Baugrund in Schichten: Spannung, Porenwasserdruck und wirksame Spannung über die Tiefe |
| `geotechnik/setzung` | ein Flachfundament auf geschichtetem Baugrund, Rechteck oder Streifen: der Einflussfaktor nach Boussinesq im Punkt K oder in der Mitte – am Streifen als Grenzwert der Eckformel –, die Setzung je Teilschicht aus Wieder- und Erstbelastung, s gegen s_zul |
| `fundament/` | ein Einzel- oder Streifenfundament aus Stahlbeton nach SIA 262:2025 und SIA 267:2013: seine Form mit Stütze oder Wand und Bodenplatte (`geometrie`), die ebene Pressung unter der Sohle, auch wo die Fuge klafft (`pressung`), die Schnitte der Biegung, der Querkraft und des Durchstanzens mit ihren Widerständen (`schnitte`), die Nachweise – Kippen, Kern und Steifigkeit (`baugrund`), Biegung, Druckzonenhöhe und obere Bewehrung (`biegung`), Querkraft (`querkraft`), Durchstanzen (`durchstanzen`), örtliche Pressung, die konstruktiven Regeln und die Verankerung (`konstruktiv`) –, was sie teilen (`gemeinsam`), im Rechenwerk (`bauteil`, `nachweise`), was über seiner Nachweistabelle steht (`uebersicht`) und wie es seine Rechnung aufschreibt (`herleitung`) |
| `geotechnik/erddruck` | die Regeln des Erddrucks: K_a und K_p nach Coulomb mit den Neigungen von Wand und Gelände und der Wandreibung, K_0 nach SIA 261:2020, Gl. (5), die Neigung ϑ der Gleitfläche, Tabelle 10.6 des Buchs nach Caquot-Kérisel zum Vergleich, die Grenzen je als Satz |
| `erdbeben/ersatzkraft` | ein Gebäude im Erdbeben nach dem Ersatzkraftverfahren, SIA 261:2020, 16.5.2: je Richtung T_1 aus der Auslenkung des Kerns (40), S_d, F_d und die Kräfte je Geschoss (41), (42), die Anteile der Teile des Kerns am Fuss, dasselbe mit q = 1.0; ob das Verfahren gilt, als Urteil |
| `erdbeben/kern`, `kragarm` | der Kern eines Geschosses aus seiner Querschnittsanalyse: seine zusammenhängenden Teile, je um ihren eigenen Schwerpunkt (`kern`); der Kern als Kragarm, Querkraft und Moment unter jedem Geschoss und die Auslenkung des Dachs mit dem EI jedes Geschosses (`kragarm`) |
| `pfahl/` | ein Einzelpfahl nach SIA 267:2013, Kapitel 9: Bohr- oder Mikropfahl in seinen Schichten, der äussere Widerstand aus Mantel und Fuss oder aus Versuchen, der innere aus dem Querschnitt, je auf Druck und Zug; die Steifigkeit als gebetteter Stab (`steifigkeit`, `bettung`): Federn am Kopf und Verläufe über die Tiefe; der äussere Widerstand quer (`quer`, `erdwiderstand`): Erdwiderstand, Bruchmechanismen und die Bettungskraft |
| `erddruck/` | eine Wand und ihr Erddruck: die Schichten aus dem Profil ihrer Böden, je Ursache der Verlauf über die Tiefe und die Resultierende, die Bemessungswerte und der Gleitkeil (`wand`), im Rechenwerk mit den Bemessungswerten als Kennzahlen (`werk`), die Hilfe je Kapitel (`hilfe`) und wie sie ihre Rechnung aufschreibt (`herleitung`) |
| `stuetzmauer/` | eine Stützmauer nach SIA 267:2013 und SIA 262:2025, je Meter: die Form je Bauart – Winkelstützmauer oder Schwergewichtsmauer –, was sie wiegt und was an Boden auf ihr liegt (`geometrie`), der Erddruck auf die gedachte Ebene oder die Rückseite, Wasser und Auftrieb und die Kräfte an der Sohle je Fall mit seinen Beiwerten (`kraefte`), Kippen und Kern (`baugrund`), die Bewehrung und was in Wand und Fussplatte wirkt (`schnitte`) mit den Nachweisen im Stahlbeton (`beton`), die Fugen der Schwergewichtsmauer (`fugen`) mit den Nachweisen im unbewehrten Beton (`unbewehrt`), im Rechenwerk (`bauteil`), was über ihrer Nachweistabelle steht (`uebersicht`), die Hilfe je Kapitel (`hilfe`) und wie sie ihre Rechnung aufschreibt (`herleitung`) |
| `verbindungen/` | Verbindungen nach SIA 262:2025, SIA 263:2013 und SIA 265:2012: was eine Schraube, eine Kehlnaht und ein Stabdübel im Holz trägt (`mittel/`), die Kräfte im Schrauben- oder Stabdübelbild (`gruppe`), die Bausteine, aus denen jede Art besteht (`bausteine`), und die Nachweise, die nur diese Bausteine kennen, im Stahl (`nachweise`) und im Holz (`nachweise_holz`); je Art ihre Form, ihre Vorgaben und ihr Bild (`arten/`), bis jetzt das Fahnenblech, der Stab an einem Knotenblech, das Schlitzblech mit Stabdübeln und der Stützenfuss auf Beton (`fuss`, `nachweise_fuss`); die Formen der ebenen Bilder in mm (`zeichnung`) und die Körper der 3D-Ansicht (`raumbild`), im Rechenwerk (`bauteil`), was über der Nachweistabelle steht (`uebersicht`) und die Hilfe je Kapitel (`hilfe`) |
| `einwirkungen/` | die Schneelast eines Gebäudes nach SIA 261:2020, Kap. 5: auf dem Gelände, je Dachseite in den Lastmodellen 1 und 2, das Dreieck am Höhensprung, der Überhang am Dachrand und die ψ nach SIA 260 (`schnee`), im Rechenwerk mit den Lasten als Kennzahlen (`werk`), die Hilfe je Kapitel (`hilfe`) und die Herleitung (`herleitung`); die Windlast nach Kap. 6 und Anhang C: Staudruck, Drücke je Windrichtung und Gesamtkräfte (`wind`, `windherleitung`) mit den Tabellen 31 bis 41 (`windbeiwerte`); welche Last ein Stab oder eine Decke davon nimmt (`lastwahl`) |
| `nachweis/linie` | Geometrie einer M-N-Linie, `Achse` als Wert |
| `nachweis/handrechnung` | die von Hand nachrechenbaren Eckpunkte |
| `nachweis/resistenzlinie` | Handlinie und Ebenenlinie hinter einer Schnittstelle: Urteil, Widerstand bei N_Ed, Eckwerte, Probe |
| `nachweis/rechenwahl` | Kriechzahl, Werte, Rechenart – die eine Stelle, die daraus Gesetze, Löser und den Querschnitt der Platte baut: ein Rechteck mit je Lage einem Stab, wie beim gezeichneten Querschnitt |
| `nachweis/querschnittsloeser` | Dehnungsebene aus N und M, zwei Bisektionen (am gezeichneten Querschnitt und beim Knicken mit Illinois, von der letzten Ebene aus) |
| `nachweis/` | M-N, Querkraft (mit Bügeln), Duktilität, sprödes Versagen, Zwängung auf Normalkraft und auf Biegung, Stahlspannung unter häufiger (gegen Fliessen) und quasi-ständiger Last (aus der Rissbreite), Knicken am verformten System |
| `nachweis/schiefe_biegung`, `schubwandnachweis`, `richtungsnachweise` | die Nachweise der Querschnittsanalyse: N mit M_y und M_z, Querkraft mit Torsion, Duktilität und sprödes Versagen je Richtung |
| `nachweis/qa_gebrauch`, `stabgrenzen`, `gebrauchsebene` | ihre Gebrauchsnachweise: Zwängung auf N (ganzer Querschnitt) und auf M (je Richtung), Stahlspannung quasi-ständig und häufig; σ_s,adm je Stab; die Ebene unter Gebrauchslast, auch schief |
| `nachweis/knicken`, `qa_knicken` | Knicken am verformten System: das Verfahren (`Knickverfahren`), die Platte in x, der gezeichnete Querschnitt je Fall zu seiner Zugseite |
| `nachweis/verformung` | die Durchbiegung der Platte: ω_w · w gegen L/350; der Vergrösserungsfaktor ω_w (Zug unten) und ω_w' (Zug oben), das Grössere aus ungerissen und gerissen, gehört der Platte und rechnet immer |
| `nachweis/kennzahlen` | was eine Platte ohne Einwirkung aufnimmt: M_Rd± bei N = 0, N_Rd± bei M = 0 und x/d aus der Handrechnung, V_Rd,max und V_Rd,min ohne Bügel, V_Rd(α_opt) mit Bügeln |
| `nachweis/qa_stahl_kennzahlen` | was ein gezeichneter Stahlquerschnitt ohne Einwirkung aufnimmt: die Querschnittsklasse bei Druck und je Zugseite, N_Rd± und M_Rd je Zugseite nach der Klasse, V_Rd je Richtung |
| `nachweis/qa_stahl`, `qa_stahl_werte` | seine Lastfälle: Biegung und Normalkraft nach der Klasse im Lastfall, Querkraft je Richtung, Torsion als grauer Hinweis; was Kennzahlen und Nachweise teilen – die Kennwerte je Baustahl, die Tabellen der Klassen und der mitwirkenden Breiten |
| `konsole/` | die App «Python»: die Sitzung (`sitzung`), Diagramme ohne matplotlib (`zeichnen`), welche Fremdpakete beiliegen (`pakete`), der Dienst ihres Fadens (`dienst`) |
| `spannungsanalyse.py` | sechs Fragen an den Querschnitt: Bild aus N und M oder aus Dehnungen, M-χ- und N-ε-Linie, äquivalenter E-Modul über M und über N — kein Nachweis |
| `bewehrungssuche/` | die kleinste Bewehrung suchen, die alle Nachweise erfüllt – Längsbewehrung, dünnste Platte, Bügel |
| `bericht/` | der Bericht als Blöcke (`gliederung`), gesetzt als Konsolentext, LaTeX-Dokument (PDF, sobald eine TeX-Maschine da ist) und Markdown; die Zusammenfassung je Platte |
| `projekt/` | speicherbare Projektbeschreibung (`eintraege`, `platte`, `querschnittsanalyse`, `balkensystem`, `balkensystem3d`, `grundbruch`, `setzung`, `fundament` – mit dem Grundbruch und den Setzungen, die ein Fundament bindet –, `pfahl`, `erdbeben`, `skript`, `projekt`), was eine Datei von früher anders schreibt (`frueher`), und was daraus gebaut wird (`aufbau`) |
| `ergebnis.py` | ein gerechnetes Projekt: Zusammenfassung, Bericht, LaTeX, Markdown, Analysen |
| `haftung.py` | von wem das Werkzeug ist und der Haftungsausschluss, an einer Stelle: Seite und Ladeschirm lesen ihn hier |
| `notizbuch/` | das Notizbuch: Formel-, Themen- und Python-Seiten für Obsidian und die Dokumentation der Seite (`formelseiten`, `bibliothek`), geschrieben ohne Handgeschriebenes anzufassen (`tresor`) |
| `web/bruecke.py` | was der Browser lädt: das Verzeichnis und das Paket des Kerns, die Seiten des Notizbuchs, die Versionsmarken, der Haftungsausschluss in der Seite |
| `web/katalogdaten.py` | was fest steht, für die Masken: Sorten, Materialarten, je Eintrag Felder, Vorlage und Vorgaben, je Schalter seine Stellungen |
| `web/loesungsdaten.py` | Lösung, Mitschrift und Zusammenfassung als JSON, dazu die Einträge, die ein Fundament bindet, mit ihrer Herkunft |
| `web/diagrammdaten.py` | die Punktfolgen der Diagramme als JSON |
| `web/balkendaten.py` | was die Oberfläche von einem Balkensystem zeigt, eben oder im Raum: Übersicht und Verläufe |
| `web/analytischdaten.py` | dasselbe für ein Balkensystem analytisch: die Formeln, die Stellen und die Zahlen, mit denen die Bilder zeichnen |
| `web/systemkatalog.py` | was die Oberfläche an einem Balkensystem wählen lässt, eben und im Raum mit denselben Schlüsseln: Querschnitte, Materialien, Lasten, Lager, Diagramme |
| `web/deckendaten.py` | was die Oberfläche von einer Decke zeigt: die Übersicht beim Zeichnen und die Bilder eines Falls |
| `web/fachwerkdaten.py` | was die Oberfläche von einem Fachwerkmodell zeigt: die Meldungen, das gefundene Fachwerk nachgerechnet, seine Form bei SIMP, eine Runde der Suche, die Verfahren und wie ein Lager halten kann |
| `web/mauerwerkdaten.py` | was die Oberfläche von einer Wand aus Mauerwerk zeigt: ihre Meldungen, die Werte, mit denen sie rechnet, Pfeiler und Stürze; die Stellungen ihrer Schalter und die üblichen Dicken |
| `web/boeschungsdaten.py` | was die Oberfläche von einer Böschung zeigt: ihre Meldungen, die Flächen ihrer Schichten, je Gleitkreis und Gleitpolygon die Gleitfläche, Lamellen und F, je Suchraster das Farbfeld, die Linien gleichen F, den gefundenen Kreis, das Gleitpolygon seiner Polygonsuche und den Kreis, der ihn ausschliesst, je ausgeschlossener Kreis den Umriss seines Gleitkörpers, je Last das Gelände unter ihr, je Gleitkörper, welche Wände und Anker ihn halten und welcher Lastfall zählt; welche Werte eine Wand je Widerstand liest, welche Verfahren es für Kreise gibt und die Stellungen der Schalter von Last, Wand und Erdbeben; als unendlich lange Böschung, wie sicher ihr Hang ist, und die Stellungen ihrer Schalter |
| `web/grundbruchdaten.py` | was die Situationszeichnung eines Grundbruchs vom Kern braucht: Gleitkörper, Grundwasser, Kräfte je Kombination |
| `web/setzungsdaten.py` | was die Situationszeichnung einer Setzung vom Kern braucht: der Punkt, J über die Tiefe, die Setzung je Schicht |
| `web/fundamentdaten.py` | was die Bilder eines Fundaments vom Kern brauchen: Umriss, Stütze oder Wand und Bodenplatte im Schnitt und im Grundriss, der Baugrund, die Nachweisschnitte, je Kombination die Pressung an den Ecken und die gedrückte Fläche, die Legende |
| `web/erdbebendaten.py` | was die Ansicht eines Gebäudes im Erdbeben braucht: Gewicht und Masse jedes Geschosses, je Richtung die Kräfte, Querkräfte und Momente und was jeder Teil des Kerns am Fuss trägt; je Geschoss, warum sein Kern nicht rechnet, und je Kern sein Umriss im Grundriss |
| `web/pfahldaten.py` | was die Bilder eines Pfahls vom Kern brauchen: die Mantelreibung je Stück, den Spitzendruck, die Legende, je Kombination die Verläufe über die Tiefe, neben dem Bettungsdruck der Erdwiderstand |
| `web/erddruckdaten.py` | was das Bild einer Wand vom Kern braucht: je Strecke der Erddruck, der Anteil der veränderlichen Auflast und der Wasserdruck, die Resultierenden mit ihrem Angriffspunkt, der Gleitkeil aus seinen Ecken oder der Satz, warum es keinen gibt, die Legende |
| `web/stuetzmauerdaten.py` | was der Schnitt durch eine Stützmauer vom Kern braucht: die Gewichte mit ihrer Lage, die Stäbe, je Fall an der Sohle die Druckfigur an der gedachten Ebene oder der Rückseite, die Pressung und ihre Resultierende, die Legende |
| `web/verbindungsdaten.py` | was das Bild einer Verbindung vom Kern braucht: Ansicht und Schnitt mit ihren Massen und die Körper im Raum, auch wo ein Abstand zu klein ist und nichts rechnet, die Legende, was nicht geprüft ist und die Kräfte, die von Stabenden kommen |
| `web/schneewinddaten.py` | was das Bild eines Gebäudes in Schnee und Wind vom Kern braucht: je Lastbild die Last jeder Dachseite, das Dreieck am Höhensprung, je Windrichtung der Druck auf jede Fläche, die Legende oder der Satz, warum nicht gerechnet wird |
| `web/speicher.py` | Ergebnisse je Bauteil, damit nur Geändertes neu rechnet |
| `web/dienst.py` | der Rechendienst, unabhängig vom Transportweg |
| `web/server.py` | HTTP-Hülle darum (nur Standardbibliothek) |
| `mcp/` | der Zugang für eine KI: das Protokoll (`server`), die Werkzeuge (`werkzeuge`), die offene Datei und jede Änderung durch die Prüfung des Kerns (`sitzung`), Pfade in einen Eintrag (`zeiger`), was zurückgeht (`ausgabe`) |
| `web/uebersetzt.py` | was Python im Browser vom Kern übersetzt hat, für den nächsten Start: in einem Stück, am Inhalt der Quellen geprüft |
| `web/js/kern.js`, `kern_arbeiter.js` | Pyodide-Hülle darum, in einem eigenen Faden, für die Seite ohne Server |
| `sw.js`, `web/js/offline.js`, `web/manifest.webmanifest` | die Seite ohne Netz und als App: der Service Worker, wo er angemeldet wird, was ein installiertes Fenster zeigt |
| `web/js/` | Oberfläche in reinem JavaScript, ohne Bauschritt |
| `web/js/kapitel.js`, `fenster.js`, `sinnbilder.js`, `sinnbilder_platte.js`, `nachweise.js` | die Kapitel der Platte als Knöpfe mit Zeichen, ihre Eingaben in einem Fenster über der Tafel; in `sinnbilder.js` die Zeichen, die mehr als eine App zeigt, in `sinnbilder_<app>.js` die einer App |
| `web/js/haftung.js` | der Haftungsausschluss beim ersten Öffnen, bis «Verstanden», und unter «Über» in der Fussleiste |
| `web/js/cad_*.js` | das Zeichenfenster, allgemein: Ansicht, Knoten und Elemente, Punkteingabe, Befehle, Auswahl, die Seitenleiste neben der Zeichnung; im Raum die Ansichten, das Drehen und die Arbeitsebene (`cad_raum.js`) |
| `web/js/qa_zeichnung.js`, `qa_uebersicht.js`, `qa_vorlagen.js` | was es in der Querschnittsanalyse zeichnet, die Liste darunter und die Werkzeuge, die an einem Punkt einsetzen: Stahlprofil, Blechverbunddecke, Vorlage |
| `web/js/querschnittsanalyse.js`, `qa_diagramme.js`, `sinnbilder_querschnittsanalyse.js` | ihre übrige Eingabe, ihre Diagramme und ihre Zeichen |
| `web/js/bs_zeichnung.js`, `bs_symbole.js` | was es im Balkensystem zeichnet: Stäbe, Lager, Federn, Gelenke, Lasten |
| `web/js/bs_eigenschaften.js`, `bs_teile.js` | die Seitenleiste des Balkensystems -- die Felder des Gewählten, mehrere zugleich mit «Var» -- und was Zeichnung, Fenster und Panels gemeinsam brauchen |
| `web/js/balkensystem.js`, `bs_texte.js`, `bs_diagramme.js`, `sinnbilder_balkensystem.js` | die übrige Eingabe des Balkensystems, eben und im Raum, ihre Texte je Art, seine Ergebnisse und seine Zeichen |
| `web/js/analytisch.js`, `an_diagramme.js`, `bs_zahlen.js` | das Balkensystem analytisch: «Vereinfachen», die Diagramme mit Formeln, und wie ein Balkensystem seine Zahlen schreibt – mit Einheit oder als Bruch |
| `web/js/decke.js`, `dk_zeichnung.js`, `dk_eigenschaften.js`, `sinnbilder_decke.js` | die Eingabe einer Decke, was das Zeichenfenster von ihr zeichnet, seine Seitenleiste und ihre Zeichen |
| `web/js/dk_grundriss.js`, `dk_ergebnis.js` | ihr Grundriss mit Aufteilung und Streifen, und ihre Ergebnisbilder |
| `web/js/fachwerkmodell.js`, `fw_zeichnung.js`, `fw_bild.js`, `fw_suche.js`, `sinnbilder_fachwerkmodell.js` | die Eingabe eines Fachwerkmodells, sein Zeichenfenster mit der Seitenleiste, sein Bild mit dem Fachwerk, die Suche, die den Kern Runde um Runde fragt, und seine Zeichen |
| `web/js/mauerwerk.js`, `mw_zeichnung.js`, `mw_bild.js`, `sinnbilder_mauerwerk.js` | die Eingabe einer Wand aus Mauerwerk, ihr Zeichenfenster mit der Seitenleiste, ihr Bild mit Stürzen, Rändern und Pfeilern, und ihre Zeichen |
| `web/js/boeschung.js`, `bo_zeichnung.js`, `bo_bild.js`, `bo_hang.js`, `sinnbilder_boeschung.js` | die Eingabe einer Böschung mit den Kacheln «Nachweis» und «Erdbeben», ihr Hang als unendlich lange Böschung mit Skizze und Feldern, ihr Zeichenfenster mit dem Boden jeder Schicht, dem Radius jedes Gleitkreises, den Gleitpolygonen, den Feldern jedes Suchrasters und den Werten der Lasten, Wände und Anker in der Seitenleiste, ihr Bild mit den Schichten, dem Grundwasser vor und nach einer raschen Absenkung, Lasten, Wänden, Ankern, den Gleitflächen und den Farbfeldern, und ihre Zeichen |
| `web/js/grundbruch.js`, `gb_zeichnung.js`, `sinnbilder_grundbruch.js` | die Eingabe eines Grundbruchs, das Bild seiner Situation und seine Zeichen |
| `web/js/setzung.js`, `sz_zeichnung.js`, `gb_skizze.js`, `sinnbilder_setzung.js` | die Eingabe einer Setzung, das Bild ihrer Situation, die Bausteine, die die Bilder des Grundbaus teilen, und ihre Zeichen |
| `web/js/fundament.js`, `fu_zeichnung.js`, `sinnbilder_fundament.js` | die Eingabe eines Einzel- oder Streifenfundaments mit den Bildern seiner Formen und der Ausbildung der Stäbe am Rand, sein Schnitt und Grundriss mit der Pressung der gewählten Kombination, und seine Zeichen |
| `web/js/pfahl.js`, `pf_zeichnung.js`, `pf_verlauf.js`, `sinnbilder_pfahl.js` | die Eingabe eines Pfahls, das Bild seiner Situation, seine Verläufe über die Tiefe und seine Zeichen |
| `web/js/erddruck.js`, `ed_zeichnung.js`, `sinnbilder_erddruck.js` | die Eingabe einer Wand mit den Bildern ihrer Neigungen und der Arten des Erddrucks, das Bild ihres Erddrucks mit Druckfigur, Kräften und Gleitkeil, und ihre Zeichen |
| `web/js/stuetzmauer.js`, `sm_zeichnung.js`, `sinnbilder_stuetzmauer.js` | die Eingabe einer Stützmauer, der Schnitt durch sie mit Bewehrung, Erddruck, Gewichten und der Pressung des gewählten Falls, und ihre Zeichen |
| `web/js/verbindung.js`, `vb_aus_system.js`, `systemwahl.js`, `vb_zeichnung.js`, `vb_raum.js`, `sinnbilder_verbindung.js` | die Eingabe einer Verbindung, die Wahl eines Balkensystems und seiner Stabenden im Bild, ihre Ansicht und ihr Schnitt im gleichen Massstab, ein zu kleines Mass rot, dieselbe Verbindung in 3D zum Drehen, und ihre Zeichen |
| `web/js/schnee_wind.js`, `sw_zeichnung.js`, `sw_last.js`, `sinnbilder_schnee_wind.js` | die Eingabe von Ort, Gebäude und Dach mit den Bildern der Dachformen, der Schnitt mit den Lastbildern darüber, die Felder einer Last, die von hier kommt, und ihre Zeichen |
| `web/js/erdbeben.js`, `eb_zeichnung.js`, `eb_verlauf.js`, `sinnbilder_erdbeben.js` | die Eingabe eines Gebäudes im Erdbeben, seine Ansicht je Richtung mit den Massen und Kräften, daneben der Kern je Geschoss mit Querkraft und Moment über die Höhe, und seine Zeichen |
| `web/js/python.js`, `konsole.js`, `variablen.js`, `zeichnen.js` | die App «Python»: Code und Konsole, der Faden der Sitzung, die Variablen rechts, die Diagramme |

Wie das zusammenhängt und warum es so gebaut ist, steht in
[Entwicklung](notizbuch/Notizen/Entwicklung.md).

## Oberfläche

Drei Tafeln: links die Bestandteile des Projekts, in der Mitte die Eingaben zum
ausgewählten Bestandteil, rechts das Ergebnis. Unter 900 px Fensterbreite steht
eine Tafel allein und ein Umschalter am unteren Rand wechselt zwischen ihnen --
dieselbe Aufteilung, nur nacheinander.

Links steht zuoberst der Name des Projekts, darunter je App ein Knopf mit
Zeichen und Anzahl -- Materialien, Stahlbeton-Platten, Querschnittsanalyse,
Schnee und Wind, 2D und 3D Balkensysteme, Balkensysteme analytisch, Decken, Durchstanzen,
Verbindungen, Fachwerkmodelle, Mauerwerk,
Grundbruch, Setzung, Einzel- und Streifenfundamente, Pfähle, Böschungsstabilität, Erddruck,
Stützmauern, Erdbeben, Python -- und
unter den Knöpfen die Liste der gewählten App, mit «+» zum Anlegen.

Die Oberfläche rechnet nichts. Sie schickt die Projektbeschreibung an den Kern
und stellt dar, was zurückkommt -- fertige Zahlen und fertige LaTeX-Zeichen­ketten.
Deshalb kann am Bildschirm gar nichts anderes stehen als im Bericht.

**Materialien:** «+» fragt in einem Fenster, was angelegt wird: eine
Normsorte nach SIA -- sie heisst wie die Sorte, trägt links ein rotes «SIA»
und lässt sich nicht ändern, auch ihre Sorte nicht -- oder ein eigenes
Material mit einer Sorte als Vorlage: es heisst BE1, BE2 … (Betonstahl S1 …),
trägt «eigen», und seine Kennwerte sind änderbar. Ein neues Projekt hat von
jeder Art eine Sorte: C25/30, B500B, S235, Y1860, GL24h, SE 350 G, das
Mauerwerk MB, das Wasser und das Lockergestein. Eine Flüssigkeit hat nur ihre Dichte; Grundbruch und Pfahl nehmen
aus ihr die Raumlast des Grundwassers. Das Wasser, 1000 kg/m³, ist eine
feste Sorte, aber aus keiner Norm: es trägt «fest» statt «SIA». Ein Boden
hat seine Raumlasten über und unter dem Grundwasser, seine Scherfestigkeit
drainiert und undrainiert und seine Moduln; Grundbruch, Setzung, Pfahl und
Böschung wählen ihn je Eintrag oder Schicht. Das Lockergestein ist eine
feste Sorte wie das Wasser; einen anderen Boden legt man als eigenen an,
BO1, BO2 …, mit eigenem Namen, etwa «Kies, sandig».

**Platte:** drei Panels -- die Platte selbst mit Beton und dem einen Stahl
für Lagen und Bügel, die Bewehrung (vier Lagen mit Grund und Zulage,
darunter die Bügel) und «Nachweise und Analysen». Dort steht
jedes Kapitel als Knopf: die acht Nachweise, die sechs
Spannung-Dehnung-Analysen und die Suche nach der Bewehrung, darunter klein,
was eingestellt ist («3 Einwirkungen», «aus»). Ein Klick öffnet die Eingaben
in einem Fenster über der mittleren Tafel; Baum und Ergebnis bleiben daneben
sichtbar. Es schliesst mit ×, mit Escape oder mit einem Klick daneben. Was
nur die Querkraft braucht -- Grösstkorn, Einlagenhöhe, k_c und die Neigung
der Druckdiagonalen --, steht im Fenster der Tragsicherheit.

**Spannung-Dehnung-Analyse:** bei jeder Platte unter «Nachweise und
Analysen», je Art ein Knopf. Kein Nachweis, sondern die Frage, was im Querschnitt geschieht:
* *N, M* oder *ε oben/unten* -- Dehnung und Spannung über die Höhe;
* *M–χ* -- die Momenten-Krümmungs-Linie bei fester Normalkraft;
* *N–ε* -- die Normalkraft-Dehnungs-Linie auf Zug bei festem Moment;
* *M–E_eq* und *N–E_eq* -- dieselben Linien, umgerechnet in den
  äquivalenten E-Modul: den Modul, den ein reiner Betonquerschnitt b·h
  (ungerissen, ohne Stahl, elastisch) bräuchte, um sich gleich stark zu
  krümmen bzw. zu dehnen -- `E_eq = M/(I_c·(χ − χ_0))` mit `I_c = b·h³/12`,
  `E_eq = N/(A_c·(ε_m − ε_0))` mit `A_c = b·h`, gezählt ab dem Zustand ohne
  laufende Kraft. Ein Wert, den man in ein Modell mit ungerissenem Beton
  eingeben kann.

Eine Linie ist ungerissen bis zum Riss, springt dort und ist darüber gerissen.
Sie endet bei der ersten Grenzdehnung, wie im Dehnungsfächer. An den Ecken
stehen Riss, Fliessbeginn (M_y, N_y) und Ende (M_Rd, N_Rd), je mit Kraft und
Verformung, am Ende auch die massgebende Grenze; im E_eq-Bild an jeder Ecke
der Modul und sein Vielfaches von E_cm. Das Ende ist der Widerstand: bei
derselben Rechenwahl dieselbe Zahl wie in der Tragsicherheit. Gestrichelt
stehen zum Vergleich der ungerissene Zustand, nur bis zum Riss, und der
gerissene. Die Zugfestigkeit des Betons zählt nur für den Riss. Jede Analyse
wählt selbst, wie die Nachweiskapitel (unten), aber ohne Handrechnung; φ
wirkt dort immer auf den ungerissenen Teil.

**Rechenwahl:** Im Fenster der Tragsicherheit, der beiden Stahlspannungen
und des Knickens steht zuoberst eine Zeile «Rechenwahl», beim Knicken zwei -- «Verformung (e_2d)» und «Widerstand (N_Rd)». Gewählt werden:
* die Kriechzahl φ, Vorgabe 0 -- sie wirkt nur präzise und elastisch,
  sonst ist das Feld blass;
* die Werte: Bemessung (f_cd, f_yd → M_Rd) oder charakteristisch
  (f_ck, f_yk → M_Rk);
* die Rechenart: *Handrechnung* (Spannungsblock 0.85·x, Druckstahl
  weggelassen, je Seite eine Lage), *0.85·x-Vereinfachung* (derselbe Block,
  mit Druckstahl, über die Fasern gerechnet) oder *Präzise ohne
  Vereinfachung* (Parabel-Rechteck); bei den Stahlspannungen dazu
  *elastisch*, ihre Vorgabe. Das Knicken und die Analysen bieten keine
  Handrechnung an: dort wird die Normalkraft Ebene für Ebene genau
  gerechnet. Der Widerstand beim Knicken rechnet darum, wenn nichts anderes
  gewählt ist, mit der 0.85·x-Vereinfachung. Die Verformung beim Knicken
  rechnet immer präzise: mit dem Spannungsblock wäre die Ausmitte nahe der
  Grenzkraft nicht eindeutig.

Mit dem Spannungsblock -- Handrechnung und 0.85·x -- gibt es bei viel Druck
und wenig Moment keine Dehnungsebene: der Block liegt immer ganz an einem
Rand und gibt mehr Moment, als einwirkt. Jede Suche prüft darum am Schluss
selbst, ob ihre Ebene N und M trifft. Trifft sie nicht, steht in der
Stahlspannung statt der Probe «Mit der 0.85·x-Vereinfachung gibt es zu dieser
Einwirkung keine Dehnungsebene – präzise rechnen.», und der Fall ist nicht
erfüllt; das Bild «N, M» der Analysen sagt dasselbe. Die M-χ- und N-ε-Linien
laufen weiter durch den Sprung.

Mit 0.85·x oder präzise hält die Tragsicherheit gegen den Rand des
Dehnungsfächers; den Widerstand bei N_Ed sucht sie genau, und die Herleitung
zeigt die Probe des Bruchzustands. Querkraft und sprödes Versagen lesen ihr
m_R aus derselben Linie. Wählt das Knicken für den Widerstand dasselbe wie die
Tragsicherheit, nimmt es deren Linie, sonst eine eigene.

**Verformung:** neben «Fliessen häufig». Zuoberst die Kriechzahl φ, Vorgabe 2,
darunter die Verformungsfälle wie Lastfälle: je Fall die Durchbiegung w in mm,
mit der Steifigkeit E_cm ermittelt, die Spannweite L in m und die gezogene
Seite (Feld unten, Kragarm oben). Gehalten wird w_eff = ω_w · w gegen
w_max = L/350. Der Vergrösserungsfaktor ω_w -- in der Norm w/w_c, das Grössere
von ungerissen (103) und gerissen (104), SIA 262:2025, 4.4.3.2 -- wird je gezogene Seite einmal gerechnet, nicht je Fall,
und steht in der Zusammenfassung unter der Tabelle. Ohne x-Bewehrung auf der
gezogenen Seite gibt es keinen Faktor und keinen Nachweis. Den Grenzwert gibt
SIA 262:2025 an SIA 260 weiter (4.4.3.1.1): L/350 steht in SIA 260:2013,
Anhang A, Tabelle 3, unter häufiger Last; welches Kriterium gilt, legt das
Projekt fest.

**Querschnittsanalyse:** unter den Platten ein zweites Kapitel. Der
Querschnitt wird gezeichnet wie in einem kleinen CAD, und oben steht je Art
ein Knopf mit Zeichen:
* *Querschnitt zeichnen* P -- Ecke um Ecke eine Fläche aus Beton, Baustahl
  oder Holz, ohne Material eine Aussparung;
* *Bewehrung* B -- als Linie (nach Anzahl, Teilung oder verschmiert) oder als
  einzelner Stab, umgestellt mit dem Schalter «Linie | Punkt» in der
  Seitenleiste; die
  Fläche einer verschmierten Linie von Hand oder aus ⌀, Teilung s und Länge
  L (leer: die der Linie) als L/s · π⌀²/4 -- sie steht dann grau darunter;
* *Stahlprofil* I und *Blechverbunddecke* D -- ein Walzprofil aus dem
  Katalog oder eine Betonplatte auf einem Profilblech, an einem Punkt
  eingesetzt;
* *Spannstahl* S -- ein Spannglied je Klick: aus Drähten, Litzen oder
  Stäben nach Tabelle 7 oder mit eingegebener Fläche A_p und ihrer Art, die
  Spannungen als Faktoren -- σ_p0 = 0.70 · f_pk und σ_p∞ = 0.85 · σ_p0 nach
  Vorgabe, die Zahl steht gerechnet dahinter;
* *Schubwand* W -- eine Wand mit Bügeln;
* *Hilfspunkt* K und *Hilfslinie* H -- zum Konstruieren, sie rechnen nicht
  mit; geschlossene Hilfslinien werden auf Wunsch eine Fläche;
* *Vorlage* T -- Rechteck, T-Balken, Doppel-T, Trapez, Hohlkasten, Platte
  mit Aufbeton oder Kreis, an einem Punkt eingesetzt; die Bewehrung je Lage
  mit Durchmesser und Teilung, «→ 3 Stäbe, Abstand 95 mm» darunter.

Ein Polygon kann eine Überdeckung c tragen. Dann steht es grün gepunktet so
weit nach innen gerückt da -- eine Aussparung nach aussen --, und an seinen
Ecken fängt der Zeiger. «Überdeckung beachten» neben gewählter Bewehrung
schiebt sie so, dass sie mit ihrem Radius gerade ganz darin liegt: ein Stab
als Ganzes, eine Linie Ende für Ende. Eine verschmierte Linie gilt dafür als
Stäbe im Abstand von 150 mm mit gleicher Fläche -- eine aus ⌀ und Teilung
mit ihrem ⌀. Mitgerechnet wird c nicht.

Die Seitenleiste rechts der Zeichnung -- in einem schmalen Fenster
darunter -- zeigt immer nur eine Art: beim Zeichnen die des
Werkzeugs, bei der Auswahl die des Gewählten. Eine andere Art ist ein anderes
Werkzeug -- eine gezeichnete Linie wechselt ihre Art nicht.

Gewählt wird per Klick oder Rahmen; verschoben und kopiert mit V und C. Der
Vektor beginnt am zuletzt angeklickten Knoten, und der ist zugleich
Bezugspunkt: getippte Δy und Δz sind die Verschiebung. D wählt einen anderen
Startpunkt. Jeder Punkt fängt an Knoten, Mitten, Schnittpunkten und am Raster
-- an einem Punkt schon 12 px daneben --, beim Polygon auch an seinen schon
gesetzten Ecken. Genau setzen lässt er sich mit R
(Bezugspunkt), Y/Z (Achse), P/S (parallel, senkrecht) und M (Mitte), die
Zahlen getippt. Mit Y oder Z fängt ein Punkt in der Nähe und wird auf die
Achse projiziert: sein Fangzeichen steht an ihm, eine gestrichelte Spur führt
zur Stelle auf der Achse. Eine Linie entsteht aus zwei Punkten, danach
beginnt die nächste mit einem eigenen Anfangspunkt. Esc nimmt wie die
Rücktaste den letzten gesetzten Punkt zurück, beim Polygon wie bei der Linie;
erst ohne Punkt endet das Werkzeug. Alle Eigenschaften stehen in der
Seitenleiste. Bei Stahlprofil, Blechverbunddecke und Vorlage stehen dort
die Masse und eine Skizze, die sich beim Tippen ändert; ein Klick setzt
sie ein, Enter ohne Zahlen am Ursprung. Rückgängig mit Strg+Z, Vollbild.
Darunter eine Liste: Meldungen, Querschnittswerte, je Element eine Zeile --
je Art eine Gruppe, die auf- und zuklappt, zu Beginn zu.
Was die Rechnung braucht -- die Stäbe einer Linie samt tatsächlicher
Teilung, Schwerpunkt, Zellen, Meldungen am Element -- kommt vom Kern. Darunter
die Kapitel als Knöpfe mit Fenster, wie bei der Platte. Im Fenster der
Tragsicherheit: je Material Bemessungs- oder charakteristische Werte und beim
Beton das Gesetz, der Schalter «nur einachsig», die Lastfälle mit N, M_y,
M_z, V_y, V_z und T und die Angaben der Schubwände (Neigung, k_c,
Längszugkraft). Duktilität und sprödes Versagen rechnen am selben
Querschnitt. Wie bei der Platte gibt es Riss bei Zwang, Stahlspannung
quasi-ständig und Fliessen häufig; die Rissanforderung steht in jedem dieser
drei Fenster und gilt für alle drei. Dabei hält jeder gezogene Stab gegen seine eigene Grenze, mit
seinem Durchmesser; eine verschmierte Linie zählt, als lägen ihre Stäbe
150 mm auseinander -- eine aus ⌀ und Teilung mit ihrem ⌀. Die Zwängung auf Normalkraft rechnet am ganzen
Querschnitt, die auf Biegung je Richtung; die Lastfälle unter Gebrauchslast
tragen N, M_y und M_z, und bei schiefer Biegung dreht die Nulllinie.
Knicken rechnet wie bei der Platte, je Fall zur gewählten Zugseite: die
Nulllinie bleibt parallel zur Achse, d reicht bis zum entferntesten Stab in
Zugrichtung, und die Grenzkraft N_Rd ist an einem Rechteck dieselbe wie bei
der Platte.
Dazu die sechs Spannung-Dehnung-Analysen wie bei der Platte, je
Zugseite: unten, oben, links oder rechts -- die Seite, die ein positives
Moment zieht. Die Nulllinie bleibt dabei parallel zur Achse; ε_m gilt im
Schwerpunkt, der Riss und der äquivalente Modul am Bruttoquerschnitt. Die
Diagramme stehen im Reiter Diagramme, im Panel des Querschnitts.

Gleich nach der Tragsicherheit die Kachel «Aus dem Balkensystem»: ein
ebenes oder räumliches System des Projekts und seine Stäbe -- alle, deren
Querschnitt diese Analyse ist, oder gewählte. Je Kombination nimmt sie die
massgebenden Stellen: grösstes und kleinstes M_y, M_z und N, grösstes |V_z|,
|V_y| und |T|, je mit den übrigen Schnittgrössen dort. Jede ist ein Lastfall
der Nachweise, für die ihre Kombination gilt, neben den eigenen: GZT für die
Tragsicherheit, häufig für das Fliessen, quasi-ständig für die Stahlspannung
aus der Rissbreite. Gerechnet werden alle, gezeigt wird je Nachweis die
massgebende. Eine Stelle heisst nach Kombination,
Stab und Ort, etwa «Tragsicherheit, L7 bei x = 3.77 m», wo etwas springt
mit «links» oder «rechts»; wofür sie massgebend ist, steht daneben. Der
Querschnitt gilt vom Anfang des Stabs her gesehen: M_z und V_y kehren sich
um. Ändert sich das System, rechnen die Nachweise neu.

**2D Balkensysteme:** unter der Querschnittsanalyse ein drittes Kapitel,
ein ebener Rahmen nach der Steifigkeitsmethode. Gezeichnet wird mit
demselben Fenster, in Metern: eine Linie ist ein Stab, sobald sie einen
Querschnitt hat (dazu ihr Material und Gelenke an den Enden; eine Bettung
eingeklappt darunter), Knoten bekommen ein Lager (gelenkig, verschieblich,
eingespannt oder je Richtung frei, fest, Feder). Lasten zeichnet das
Werkzeug «Last» Q: ein Klick auf eine Linie -- verteilt über die ganze
Linie, einzeln dort, wo geklickt wurde, in % der Linie --, eine Einzellast
oder ein Moment auch an einen Knoten. Jede Last ist für sich zu wählen, an
ihrem Pfeil, Band oder ihrer Zahl, und mit Entf zu löschen. Gezeigt werden
die Lasten des Lastfalls, der in der Leiste neben «Last» gewählt ist -- zu
Beginn das Eigengewicht, «– kein Lastfall –» zeigt keine; unter der
Zeichnung stehen alle in einer Liste, je Gruppe aufklappbar, zu Beginn zu.
Darunter fünf Knöpfe wie die Kapitel einer Querschnittsanalyse -- Material,
Querschnitte, Lastfälle, Lastkombinationen und Statik-Analyse --, je mit
einem Fenster und darunter klein, wie viele es gibt. Unter «Material» die
Materialien des Systems als Tabelle: ein Beton des Projekts -- E_cm und die
Dichte des Stahlbetons, gesperrt --, ein Baustahl des Projekts -- E_a und
ρ_a, gesperrt -- oder ein eigenes Material mit E und ρ von Hand;
Betonstahl ist keines. Ein neues System bekommt den ersten Beton
des Projekts. Eine Linie nimmt eines davon oder -- kommt ihr Querschnitt
aus einer Platte oder Analyse -- deren Beton («gemäss Querschnitt»); dann
stehen an der Linie nur solche Querschnitte zur Wahl. Mit dem Material
gemäss Querschnitt rechnet ein Stab mit E₀ = E_cm oder mit E_eq bei N und
M, wie die Linie M–E_eq der Analyse oder Platte es dort hat -- bei einer
Platte immer in x-Richtung mit Zug unten --, für EA und EI; der Schalter
dafür steht am Querschnitt, sobald eine Linie ihn so nimmt. Unter
«Querschnitte» je einer eine Zeile: links sein Bild,
daneben Name, A und I und woher er kommt. Ein Klick auf das Bild -- und ein
neuer Querschnitt gleich -- öffnet sein Fenster: woher A und I kommen, die
Vorlage als Auswahlliste mit ihrem Bild und den Massen, ein Stahlprofil --
die Reihe (IPE, HEA, HEB, HEM, UPE, UNP, RRK, ROR), die Grösse als
Auswahlliste und die Achse, um die es sich biegt --, die Kennwerte, die
Platte oder Analyse und, wo nötig, das E. Dann die Lastfälle. Ein neues System bringt
die Lastfälle Eigengewicht, Auflast und Nutzlast mit und die Kombinationen
GZT (1.35 / 1.35 / 1.5) und GZG (je 1.0). Das Eigengewicht kommt von
selbst: je Stab ρ · g · A mit g = 10 m/s², beim Beton mit der Dichte des
Stahlbetons -- grau gezeichnet in seinem Lastfall. Der fünfte Knopf ist
die Statik-Analyse, wie die Spannung-Dehnung-Analyse: je Zeile ein Lastfall
oder eine Kombination und was ihr Diagramm zeigt, M, V, N, Verschiebung,
Verdrehung oder Lager; weitere mit «+ Diagramm». Ein neues System bringt M, V und N
der GZT und die Verschiebung der GZG mit.
Anders als im Querschnitt hängt ein Rahmen an seinen Knoten: ein Klick an
einem Knoten wählt ihn, ein verschobener Stab nimmt seine Knoten mit. Sind
mehrere Linien, Knoten oder Lasten gewählt, ändert das Fenster alle
zugleich: was sie gemeinsam haben, steht da, sonst «Var» -- etwa beim
Querschnitt, Material, den Gelenken (Schalter «ja | nein») oder dem Lager;
was man dann wählt oder tippt, gilt für alle.
Die Zugseite eines neuen Stabs liegt unten, bei einem senkrechten links;
der Schalter «Zugseite» im Fenster legt sie auf die andere Seite.
Teilen und Umkehren rechnet der Kern -- dabei entstehen Lastwerte. Ist das
System beweglich, sagt es eine Meldung und markiert, was sich bewegt; eine
Drehung ohne Steifigkeit, an einem Knoten, an dem nur Gelenke hängen, ist
gestrichen und trägt ein Fragezeichen. Die Querschnitte kommen aus einer
Vorlage, einem Stahlprofil, von Hand, aus einer Platte oder aus einer
Querschnittsanalyse; die Steifigkeit ist E_cm, E_a, ein E von Hand oder
E_eq als Sekantensteifigkeit
(SIA 262:2025, 4.1.4.1.2), am ungerissenen Bruttoquerschnitt (4.1.4.1.3),
ohne Bewehrung und Schubverformung; das Gleichgewicht nach Theorie
1. Ordnung, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2).

**3D Balkensysteme:** dieselbe App für einen Rahmen im Raum, mit sechs
Unbekannten je Knoten: drei Verschiebungen und drei Drehungen. Gezeichnet
wird im selben Fenster, schräg von oben, im Grundriss x-y oder in den
Ansichten x-z und y-z -- Knöpfe über der Zeichnung --, und die rechte Maustaste
dreht die Ansicht. Ein Klick trifft die Arbeitsebene: x-y in einer Höhe z,
x-z bei einem y oder y-z bei einem x, gewählt in der Seitenleiste; die
Taste E legt sie durch den Punkt unter dem Zeiger. Eine Linie hat dazu
ihren Drehwinkel β, der den Querschnitt um die Stabachse dreht. Ein Lager
hält je Verschiebung in x, y, z und je Drehung um x, y, z frei, fest oder
mit einer Feder; Lasten wirken senkrecht, in x, y, z oder in den Achsen
des Stabs, ein Moment dreht um seine Richtung. Die Materialien wie in der
Ebene, dazu mit G: G_cm = E_cm / 2.4 beim Beton, G_a beim Baustahl. Ein
Querschnitt hat A, I_y, I_z und I_T; ein Stahlprofil biegt sich um y, wie
es steht, und β dreht es. Die Diagramme zeigen N, V_y, V_z, T, M_y, M_z,
die Verschiebung und die Lagerkräfte, je mit einem Schalter für die
Ansicht. Ein Gelenk löst alle drei Momente, wie ein Kugelgelenk; die
Torsion rechnet nach St. Venant, ohne Wölbkrafttorsion.

**Balkensysteme analytisch:** das 2D-Balkensystem ohne Zahlen. Knoten
liegen auf Vielfachen von L, jeder Stab hat ein Vielfaches von EI und EA
oder ∞ (er biegt oder dehnt sich nicht), Lager halten fest, frei oder mit
einer Feder k bzw. k_φ, und Lasten sind Vielfache von q – auch als Trapez
oder Dreieck –, F und M, dazu ein Lager, das sich um c·L verschiebt oder um
c verdreht. Jede Zahl ist ein Bruch, «1/3» oder «0.25», gespeichert gekürzt
(«1/4»); ∞ tippt man auch als «inf». Die Ergebnisse sind Formeln – N, V, M,
u_x, u_z und φ je Stab –, beim einfachen Balken in der Mitte qL²/8, gerechnet
genau, mit Brüchen und Wurzeln. Die Stelle eines grössten oder kleinsten
Werts steht nur da, wo sie nicht davon abhängt, wie die Zeichen zueinander
stehen, etwa F zu qL. «Vereinfachen» drückt alle Steifigkeiten in EI oder
EA aus und alle Lasten in q, F oder M, mit festen Verhältnissen wie
EA = 1000·EI/L² – so bleiben auch grosse Systeme lesbar. Die Bilder brauchen
Zahlen: sie zeichnen mit L, EI und q gleich 1 und diesen Verhältnissen.
Ohne Bettung, Linienlager, Eigengewicht und Linienmomente.

**Decken:** eine Stahlbetondecke nach der Streifenmethode (Stahlbeton II,
7.2 Platten) oder nach der Methode der finiten Elemente. Gezeichnet wird mit demselben Fenster, in Metern: Platten als
Umriss mit Dicke und Beton -- auch schief, mit Ecken, die nicht rechtwinklig
sind --, je Platte zwei Richtungen der Streifen, Linienlager (vertikal
gehalten, eingespannt oder beides), Stützen an Knoten, Träger -- Unterzüge
oder Überzüge -- als Streifen eigener Breite, Zonen und je Lastfall die
Lasten: auf eine ganze Platte, entlang einer Linie, auf einer Fläche oder
an einem Punkt.
Darunter Knöpfe wie im Balkensystem: «Verfahren» -- ein Schalter
[Streifenmethode | FEM]; bei der Streifenmethode, wie breit die Streifen
höchstens sind und wie die Last auf die zwei Richtungen geht, automatisch
zum nahen Rand und in die kürzere Spannweite oder überall derselbe Anteil,
in einer Zone deren; bei der FEM die Netzweite, Vorgabe 0.5 m --, die
Lastfälle und Kombinationen und «Ergebnisse».
Eine neue Decke bringt die Lastfälle des Balkensystems mit, aber nur die
Kombination GZT: die Streifenmethode gilt für die Tragsicherheit. Das
Eigengewicht kommt von selbst, ρ · g · h mit g = 10 m/s².
Jeder Streifen trägt als Balken auf seinen Lagern, statisch unbestimmt
elastisch gelöst. Träger und Stützenbereiche tragen als Fläche mit
gleichmässiger Pressung, und ein Träger trägt weiter, was die Streifen
auf ihn geben: erst rechnen die Feldstreifen, dann die Träger, Stufe um
Stufe. Rechts im Reiter «Diagramme» je ein Grundriss mit der Aufteilung und
mit den Streifen, dazu je Zeile der Ergebnisse ein Bild: m_x, m_y, m_xy, v_x, v_y
oder v_0 in Farbe über dem Grundriss, mit dem grössten und dem kleinsten
Wert an seiner Stelle, oder die Lager mit dem Verlauf ihrer Kraft. Ein
schiefer Streifen gibt sein Moment in x und y umgerechnet weiter, samt
Drillmoment. Die Herleitung nennt je Fall jeden Durchlaufträger mit Last,
Lagerkräften und Momenten je Meter -- gleiche nebeneinander in einer
Zeile --, was jedes Lager trägt, die grössten Schnittkräfte der Platte, die
Biegewiderstände nach der linearisierten Fliessbedingung (SIA 262:2025,
4.3.2.6) und die Lastverteilelemente über Stützen und unter Einzellasten.
Mit FEM rechnet die ganze Platte linear elastisch und ungerissen, mit E_cm
und ν_c = 0.2 ihres Betons (SIA 262:2025, 3.1.2.3.5), als dünne Platte nach
Kirchhoff aus Dreiecken DKT, auf einem eigenen Netz, das ihren Rändern,
Lagern, Trägern und Linienlasten folgt; jede Stütze ist ein Knoten. Ein
Träger hat eine Höhe h_T über oder unter der Platte, 0 heisst in ihr; er
rechnet als Balken in der Mittelebene mit EI = E_cm·b·((h + h_T)³ − h³)/12,
ohne Torsion, und sein M und V sind die des Balkens und der Platte über
seine Breite. Die Ergebnisse sind dieselben wie in der Streifenmethode, dazu
die Durchbiegung w; was nur ein Verfahren kennt, zeigt nur dieses.

**Fachwerkmodelle:** eine Scheibe, in der ein Fachwerk aus Druckstreben
und Zuggliedern die Lasten zu den Lagern trägt – ohne Material und ohne
Dicke, denn ohne Bemessung hängen Fachwerk und Kräfte nur von Form, Lagern
und Lasten ab. Gezeichnet wird in Metern: Scheiben als Umrisse – mehrere
zusammen sind das Material –, Löcher, auf deren Rand noch Material ist,
Lager an beliebigen Knoten, fest in x und y, nur in x oder nur in y, und
Punktlasten in jeder Richtung, F_h nach rechts und F_v nach unten positiv.
Der Kern sagt am Ort, was fehlt oder nicht stimmt: eine Last neben der
Scheibe oder in einem Loch steht rot, Lager, die die Scheibe noch nicht
halten, grau mit der Bewegung, die bleibt – «sie kann sich um das Lager A2
drehen». Das Fachwerk sucht das Verfahren Ground Structure (He, Gilbert &
Song 2019): Knoten in einem Raster der Weite h, je zwei ein möglicher Stab,
wenn er ganz im Material liegt; eine lineare Optimierung wählt im
Gleichgewicht das leichteste, das mit dem kleinsten V = Σ l · (w_Z · N⁺ +
N⁻). «Fachwerk suchen» im Fenster «Verfahren» fragt den Kern Runde um
Runde und zeigt nach jeder das Fachwerk, bis keine Stäbe mehr dazukommen
oder man «Anhalten» drückt: Zug rot, Druck blau gestrichelt, je dicker,
desto grösser die Kraft. Mit dem Schalter «Zug nur waagrecht und
senkrecht» tragen geneigte Stäbe nur Druck, wie in einer Wand mit
Bewehrung in x und y; geht so kein Fachwerk auf, sagt es die Last, die
offen bleibt, rot. Das zweite Verfahren, SIMP (Andreassen et al. 2011),
verteilt den Anteil Material ρ̄ der Scheibe Schritt um Schritt zur
steifsten Form, in quadratischen Elementen der Netzweite h; das Bild zeigt
sie wachsen. Aus ihren Mittellinien liest das Werkzeug ein Fachwerk (nach
Xia, Langelaar & Hendriks 2020), dessen Kräfte dieselbe Optimierung
bestimmt – grau liegt die Form darunter. Danach ist es eine Eingabe wie
jede andere: die Rechnung rechnet sein Gleichgewicht und die Lagerkräfte
nach, und ändern sich Scheibe, Lager, Lasten oder Verfahren, sagt sie,
dass neu zu suchen ist. Beispiel «Wandscheibe mit Türe» bei h = 1 m:
37 Stäbe, V = 6985.1 kNm; mit SIMP bei h = 0.2 m 20 Stäbe, V = 7566.3 kNm.

**Mauerwerk:** eine Wand aus unbewehrtem Mauerwerk nach SIA 266:2015, in
der Ansicht gezeichnet, in Metern: ihr Umriss und Türen und Fenster, je
ein Rechteck aus zwei Ecken (mit G Ecke um Ecke). Über jeder Öffnung
liegt ein Sturz, ein Betonsturz oder ein vorfabrizierter, mit Höhe h_St
und Auflagerlänge a. Das Material ist eine eigene Art: die sieben Sorten
des Standardmauerwerks, MB bis MPL, mit den Werten der Tabellen 1 und 7
und γ_M = 2.0, oder ein eigenes – deklariertes – Mauerwerk mit den Werten
seiner Deklaration, das an den Mindestwerten nach 3.1.3.1 gemessen wird.
In der Kachel «Mauerwerk» wählt man es, die Dicke t_w – ein Schalter
bietet die üblichen Dicken der Sorte an, eine andere geht auch, mit einem
grauen Hinweis –, Einstein- oder Verbandmauerwerk (dann alle Werte mal
0.85, μ_d nicht) und ob die Stossfugen vollfugig sind. Die Kachel
«Ränder» hält Kopf und Fuss gelenkig oder eingespannt, die Seiten frei
oder gehalten. Der Kern sagt am Ort, was nicht stimmt – eine Öffnung über
den Rand, zwei, die sich überschneiden, ein Sturz, der über die Wand oder
in eine andere Öffnung reicht –, und bestimmt die Pfeiler zwischen den
Öffnungen; die Zusammenfassung zeigt die Werte des Mauerwerks neben
denen der Wand, die Öffnungen und die Pfeiler. Die Nachweise kommen
Schritt um Schritt dazu.

**Grundbruch:** ein Flachfundament auf seinem Baugrund, nach dem Kapitel 9.2
«Tragfähigkeit», das der Benutzer geliefert hat. Oben das Panel «Grundbruch
Situation» mit Boden (ein Material, wie er trägt, wie er abschert – allgemein
oder örtlich mit 2/3 von φ'_k und c'_k, Kap. 9.2.7 –, γ_φ, γ_c und das
Wasser), Fundament (Rechteck oder Streifen, b, L, t, α), Gelände und
Grundwasser (β, t_1, q_Ed) und Sohlreibung (δ*/φ), darunter die
Einwirkungen: beliebig viele Kombinationen aus N_Ed, T_Ed und den Momenten
M_b und M_L an der Sohle – am Streifen alles je Meter. Gerechnet wird
mit Bemessungswerten, φ_eff = arctan(tan φ_k / γ_φ) nach SIA 267:2013, 5.3.2.1,
und c_eff = c_k / γ_c; je Kombination der Grundbruchwiderstand N_Rd nach der
erweiterten Tragfähigkeitsformel -- mit φ = 0 nach der undrainierten --, bei
ausmittiger Last auf b' = b − 2·|e_b| und L' = L − 2·|e_L| (SIA 267:2013,
Figur 4), der Gleitwiderstand T_Rd = N_Ed · tan δ* und das Kippen,
|e| höchstens die Grenzausmitte (8.5.3.6, (38), (39)). Die Winkel wie in Bild 9.2.15: T
zeigt zur Seite, auf der das Gelände um β abfällt, und die Sohle steigt um α
in Richtung von T an. Rechts steht in der Zusammenfassung die Tabelle der
Faktoren N, s, d, i, g, b' je Anteil -- Kohäsion, seitliche Auflast, Gewicht
des Gleitkörpers -- und unter «Diagramme» das Bild der Situation: Fundament,
Gelände, Grundwasser, Kräfte der gewählten Kombination und der Gleitkörper.

**Setzung:** ein Flachfundament auf geschichtetem Baugrund, nach dem Kapitel 8
«Setzungsberechnung», das der Benutzer geliefert hat. Oben das Panel «Setzung
Situation» mit Fundament (Rechteck B × L oder ein Streifen der Breite B, und
ob es starr oder schlaff ist), Pressung in
der Sohle (aus Wiederbelastung q_W und aus Erstbelastung q_E) und Nachweis
(zulässige Setzung s_zul, Dicke der Teilschichten Δz_max), darunter die
Schichten von der Sohle an nach unten, je mit Dicke und Boden, aus dem M_E
und M'_E kommen. Jede
Schicht wird in Teilschichten geteilt; je Teilschicht der Einflussfaktor J
nach Boussinesq an Ober- und Unterkante, gemittelt, und daraus
Δs = J·q_W·Δz/M'_E + J·q_E·Δz/M_E (Kap. 8.5). Gerechnet wird beim starren
Fundament im kennzeichnenden Punkt K, 0.13 L und 0.13 B von einer Ecke
(Bild 8.15), beim schlaffen unter der Mitte; am Streifen gilt der Grenzwert
der Eckformel für L → ∞ (Kap. 3.5). Unter der untersten Schicht gilt
der Baugrund als unzusammendrückbar. Nachgewiesen wird s ≤ s_zul. Rechts
stehen die Schichten mit ihrem Anteil an der Setzung und unter «Diagramme»
der Schnitt mit den Schichten, der Linie von J über die Tiefe und dem
Grundriss mit dem Punkt.

**Einzel- und Streifenfundamente:** ein Fundament aus Stahlbeton nach
SIA 262:2025, auf seinem Baugrund nach SIA 267:2013. Das Einzelfundament trägt
eine Stütze, rechteckig oder rund; das Streifenfundament eine Wand und rechnet
je Meter. Die Form ist ein Schalter mit Bild: ein Quader, ein Trog mit
geneigten Seiten, ein Anzug mit fallender Oberseite oder eine Vertiefung in
einer Bodenplatte, deren Seiten senkrecht oder geneigt, beim Streifen mit der
Platte auf beiden Seiten oder auf einer. Dazu die Auflast über dem Fundament,
die Bewehrung unten in x und y und auf Wunsch oben, die Stäbe am Rand gerade,
mit Haken oder aufgebogen, die Beiwerte, der Baugrund mit der Tiefe der Sohle
und dem Grundwasser, die Schichten mit ihren Böden und die Kombinationen mit N,
M und V am Fuss der Stütze oder Wand, je der Tragsicherheit oder dem Gebrauch.

Im Beton zählen nur die Lasten der Stütze. Ihre Pressung ist eben: im Kern ein
Trapez, ausserhalb ein Dreieck, zweiachsig klaffend das Gleichgewicht über der
gedrückten Fläche. Nachgewiesen werden Kippen nach Typ 1 und die Resultierende
im Kern, die Steifigkeit gegenüber dem Boden, die Biegung am Anschnitt und auf
der Schräge, die Druckzonenhöhe, die obere Bewehrung, wo die Fuge klafft, die
Querkraft ohne Bügel, das Durchstanzen um die Stütze und in der Bodenplatte,
die Querkraft der Bodenplatte neben einem Streifen, die örtliche Pressung, das
spröde Versagen, die Mindestbewehrung, Stababstand, Querbewehrung, Überdeckung
und Verankerung.

Grundbruch, Gleiten und Setzung rechnet das Fundament nicht selbst: es bindet
einen Grundbruch und je Kombination des Gebrauchs eine Setzung. Sie stehen in
deren Apps, kursiv und nur zum Lesen; ändern lässt sie nur das Fundament, «⧉»
macht eine freie Kopie. Ihre Erfüllungsgrade stehen beim Fundament, mit einem
Sprung zu ihnen. Unter «Diagramme» der Schnitt mit den Schichten, dem
Grundwasser, der Pressung und den Nachweisschnitten, daneben der Grundriss mit
der gedrückten Fläche und den Rundschnitten.

**Pfähle:** ein Einzelpfahl nach SIA 267:2013, Kapitel 9, gerechnet nach
Kapitel 12 des Buches von Lang, Huder, Amann und Puzrin. Oben das Panel
«Pfahl Situation»: Bohrpfahl aus Stahlbeton oder Mikropfahl mit einem
Tragglied aus Stahl (Rohr oder Vollstab, mit Abrostung), Durchmesser, Länge
und Tiefe des Kopfs, Grundwasser mit Tiefe und Wasser, der Querschnitt mit η_i und worauf der
äussere Widerstand beruht -- Berechnung, Erfahrung oder ein Versuch, danach
richtet sich, wie gross η_a sein darf. η_a ist dieser Grenzwert («aus der
Grundlage») oder eine kleinere Zahl «von Hand». Darunter die Schichten vom
Terrain an, je mit ihrem Boden, drainiert mit φ'_k und c'_k oder undrainiert
mit s_u,k, unter dem Grundwasser mit γ_g − γ_w, die
Mantelreibung gerechnet oder eingegeben, und die Kombinationen mit N_Ed am
Kopf. Der Spitzendruck ist zu Beginn eingegeben, q_b,k = 2000 kPa, oder
gerechnet. Der äussere Widerstand ist Mantel und Fuss (41), auf Zug nur der Mantel;
R_a,d = η_a·R_a,k/γ_M,a mit 1.3 auf Druck und 1.6 auf Zug (42). Der innere
ist der Querschnitt nach SIA 262, ganz gedrückt oder ganz gezogen, mal η_i
(50). Rechts stehen die Widerstände beider Nachweise und unter «Diagramme»
der Pfahl in seinen Schichten mit der Mantelreibung je Stück und dem
Spitzendruck.

Dazu die Steifigkeit, der Pfahl als Stab auf Federn: am Mantel und am Fuss
nach Cassan (Kap. 12.8), quer k_s = E_s,k/D (SIA 267:2013, 9.5.4.5, (53)),
bis zur Tiefe t_red von null an wachsend. Jede Schicht nimmt dafür den
Steifemodul E_s,k ihres Bodens, die Karte «Querlast» den Kopf -- frei drehbar oder
eingespannt -- und t_red, die Kombination neben N_Ed auch H_Ed und am frei
drehbaren Kopf M_Ed. Die Federn am Kopf, mit E_s,k, stehen als Kennzahlen in
der Zusammenfassung: längs auf Druck und auf Zug, quer frei drehbar und die
Steifigkeitsmatrix des eingespannten Kopfs. Unter «Diagramme» je Kombination
die Verläufe über die Tiefe mit E_s,k/1.5: Normalkraft, Setzung,
Verschiebung, Verdrehung, Moment, Querkraft und Bettungsdruck.

Quer zur Achse trägt der Pfahl, bis der Boden vor ihm bricht oder er selbst
ein Gelenk bildet: R_tr,k ist der kleinste Wert mehrerer Bruchmechanismen aus
dem Erdwiderstand -- nach Rankine, auf der dreifachen Breite (Kap. 9.3.5,
9.3.6, 10.8) -- und dem Biegewiderstand des Querschnitts (9.4.4.2.2);
R_tr,d = η_a,tr·R_tr,k/1.4 (49), η_a,tr steht in der Karte «Querlast».
Zudem darf die Bettungskraft der Verläufe in keiner Tiefe den abgeminderten
Erdwiderstand übersteigen (9.5.4.5); im Bild des Bettungsdrucks steht er
gestrichelt daneben. Und der Pfahl selbst muss in jeder Tiefe Moment und
Querkraft tragen, beide mal η_i (50): das Moment mit der Normalkraft dort,
im Bohrpfahl vermindert um die Längszugkraft aus der Querkraft
(SIA 262:2025, 4.3.3.4.11); die Querkraft im Bohrpfahl ein Fachwerk aus
Druckdiagonalen und Wendel, deren Ganghöhe s_w im Querschnitt steht
(4.3.3.4), im Mikropfahl der Stahl mit A_v·f_yd/√3 (SIA 263:2013, 5.1.4.1).
In den Bildern von Moment und Querkraft steht der Widerstand gestrichelt
daneben.

**Böschungsstabilität:** eine Böschung im Schnitt quer zum Hang, in m,
gezeichnet im Zeichenfenster. Jede Schicht ist die Linie ihrer Oberkante,
ein Linienzug von einem Rand des Schnitts zum anderen (Werkzeug «Schicht»,
Enter beendet ihn); sie reicht bis zur nächsten Linie darunter, die
unterste ohne Ende, und die oberste Linie ist das Gelände. Senkrecht
springen darf eine Linie, zurück laufen nicht. Wählt man eine Linie, steht
ihr Boden in der Leiste daneben, ein Material des Projekts, und wie er
trägt: drainiert mit φ'_k und c'_k oder undrainiert mit s_u,k, dazu γ über
und γ_g unter dem Grundwasser -- die Zahlen stehen am Boden. Der
Grundwasserspiegel ist ebenso ein Linienzug (Werkzeug «Grundwasser»). Das
Bild füllt jede Schicht in ihrer Farbe. Einen Gleitkreis setzt ein Klick
mit dem Werkzeug «Gleitkreis» auf seinen Mittelpunkt, den Radius r gibt
die Leiste. Sein Gleitkörper ist der Boden zwischen dem Bogen und dem
Gelände, in Lamellen geschnitten, keine breiter als ein Zwanzigstel des
Körpers. Gerechnet wird nach Bishop, zum Vergleich nach Fellenius, mit den
Bemessungswerten der Festigkeit nach SIA 267, Tabelle 1: tan φ'_k durch
γ_φ = 1.2, c'_k und s_u,k durch 1.5. Unter dem Grundwasserspiegel wirkt der
Porenwasserdruck aus der Tiefe unter dem Spiegel, Wasser über dem Gelände
liegt als Last auf den Lamellen und drückt an den Enden. Nach einer raschen
Absenkung (Werkzeug «Absenkung», ein zweiter Linienzug, nirgends über dem
Grundwasser) hat der Boden noch nicht entwässert: wo das Gelände zwischen
den beiden Spiegeln liegt, drückt das Porenwasser wie bis zum Gelände, und
freies Wasser steht nur noch bis zum neuen Spiegel -- nach Vorgabe;
gerechnet wird nur der Zustand danach. Nachgewiesen wird
der Geländebruch im Grenzzustand Typ 3 (5.2.1, Gl. (19)), E_d ≤ R_d mit
R_d = Σ R_i / γ_R: der Erfüllungsgrad ist F / γ_R, γ_R = 1.0 als Vorgabe
(5.3.5.4). Die Herleitung zeigt die Lamellentabelle, bei Bishop die
Schritte zu F, und zur Auskunft F mit charakteristischen Werten. Im Bild
steht die Gleitfläche grün oder rot, mit den Grenzen der Lamellen und F;
ein Kreis, der das Gelände nicht oder mehr als zweimal schneidet, sagt es
rot an sich selbst. Ein Suchraster (Werkzeug «Suchraster», ein Viereck aus
zwei Ecken) legt n_x × n_y Mittelpunkte hinein, je mit n_r Radien von r_min
bis r_max; jeder Kreis wird gerechnet, ein Gleitkörper zählt ab der Tiefe
t_min (Vorgabe 0.5 m). Vom ungünstigsten aus verschiebt die Suche
Mittelpunkt und Radius gemeinsam, mit einem Simplex nach Nelder und Mead,
bis kein Kreis daneben ungünstiger ist; liegt jener am Rand des Rasters,
sagt es ein grauer Hinweis, ebenso, wenn der gefundene Gleitkörper bis an
ein Ende der Schichten reicht. Im Bild steht über dem
Raster ein Farbfeld -- je Mittelpunkt das kleinste F seiner Radien --
mit den Linien gleichen F, und der gefundene Kreis mit dem Namen des
Rasters. Ein Gleitkreis kann ausschliessen statt nachgewiesen zu werden:
jeder Gleitkörper, der zur Hälfte oder mehr in seinem liegt, fällt aus der
Suche; den gefundenen schliesst ein Knopf in der Leiste des Rasters aus,
und der nächste ungünstigste steht da. Ein Gleitpolygon (Werkzeug
«Gleitpolygon», Punkt um Punkt, Enter beendet es) ist eine Gleitfläche, die
man selbst legt, etwa längs einer weichen Schicht; beide Enden auf oder
über dem Gelände. Es rechnet nach Janbu, dem Gleichgewicht der Kräfte
waagrecht, ohne den Korrekturfaktor f_0 -- das liegt auf der sicheren Seite.
Vom gefundenen Kreis aus sucht jedes Raster auch ein ungünstigeres
Gleitpolygon, bis man den Schalter «Polygon» ausschaltet: ein Polygonzug
durch die Enden des Kreises und 6 Punkte auf seinem Bogen, dessen Enden
längs des Geländes und dessen Punkte lotrecht wandern, solange der Zug nach
unten gewölbt bleibt -- in geschichtetem Boden lässt SIA 267, 14.4.3.4
Kreise allein nicht gelten. Es steht als eigener Nachweis da, «R1,
Polygon». Eine Last (Werkzeug «Last», eine Strecke) liegt lotrecht auf dem
Gelände zwischen den x ihrer Enden, q in kPa: ständig zählt sie 1.0-fach,
veränderlich γ_Q = 1.3-fach (SIA 260, Tabelle 1); ist ein Gleitkörper ohne
die veränderlichen ungünstiger, gilt das, ein zweiter Lastfall. Eine Wand
(Werkzeug «Wand», vom Kopf zum Fuss), die eine Gleitfläche kreuzt, hält mit
ihrem Teil darunter wie ein Dübel: gerechnet wie ein Pfahl quer zu seiner
Achse, aus dem Erdwiderstand vor ihr, p_d = η · (e_p − e_a) / γ_M mit
γ_M = 1.4 (SIA 267, Gl. (13), (14)), und ihrem Biegewiderstand M_Rd,
höchstens V_Rd (5.3.5.8) -- oder von Hand mit R_d. Ein vorgespannter Anker
(Werkzeug «Anker», vom Kopf bis zum Ende seines Verankerungskörpers) hält
mit R_d = γ_A · P_0, höchstens R_k / γ_M (Gl. (58) bis (60)), je Meter
durch den Abstand s, einen Gleitkörper, an dem sein Kopf liegt und dessen
Gleitfläche ihn kreuzt -- ganz vor dem Verankerungskörper, in ihm linear
weniger (10.5.4.2). Was Wände und Anker halten, ΔR_d, zieht sich vom
Treiben ab: F = Σ R_i / (E − ΔR_d), nachgewiesen E_d − ΔR_d ≤ R_d. Im Bild
steht ein Punkt, wo eine Gleitfläche eine Wand oder einen Anker kreuzt, der
hält, mit ΔR_d. Im Erdbeben (Kachel «Erdbeben», Schalter «mit») trägt jede
Lamelle waagrecht A = k_h · G_k mit k_h = γ_f · a_gd · S / (g · q_a · q_h)
(SIA 267, 7.5.2.1, Gl. (23)): Zone, Baugrund und Bauwerksklasse wie beim
Gebäude, q_a nach Tabelle 2, q_h nach Tabelle 3. G_k ist der Boden der
Lamelle, unter dem Grundwasser gesättigt, und die Lasten auf ihr, die
veränderlichen ψ_2-fach (SIA 260, Gl. (17)). Das ist ein Lastfall mehr,
mit denselben Partialfaktoren und γ_R (7.5.3.1); das kleinste F zählt, und
die Herleitung nennt jeden Lastfall mit seinem F. Steht der Schalter oben
auf «unendlich lang», tritt an die Stelle der Zeichnung ein Hang, der sich
ohne Ende gleich fortsetzt: die Neigung α, die Gleitfläche t lotrecht unter
dem Gelände, auf Wunsch Wasser, das parallel zum Hang strömt, sein Spiegel
t_w tief, und ein Boden. Die Kräfte zwischen den Lamellen heben sich auf,
eine Lamelle genügt (Buch, Kap. 9.1.8 und 9.1.9): F = (c · Δl + (G cos α −
A sin α − U) tan φ) / (G sin α + A cos α), trocken also tan φ / tan α, mit
Wasser bis zur Oberfläche γ' / γ_g · tan φ / tan α -- nachgewiesen wie ein
Gleitkörper, auch im Erdbeben. Lasten, Wände und Anker hat der Hang keine.

**Erddruck:** eine Wand im Schnitt, je Meter, nach SIA 261:2020, 4.3.2,
und SIA 267:2013, gerechnet nach Coulomb wie im Buch, Kap. 9.3. Die
Kacheln: die Wand mit Höhe H und Neigung α, das Gelände mit Neigung β und
der Auflast, ständig und veränderlich, die Schichten vom Kopf an nach
unten, je mit Dicke und einem Boden des Projekts, drainiert oder
undrainiert, das Grundwasser mit der Tiefe seines Spiegels, die Art des
Erddrucks und die Bemessung. Die Art ist ein Schalter mit Bild – aktiv,
erhöht aktiv mit dem Anteil μ des Ruhedrucks, in Ruhe oder passiv, der
Erdwiderstand –, dazu die Wandreibung rau oder glatt und beim aktiven
Erddruck, was in der Zugzone gilt: mindestens 5 kN/m² oder c' = 0 bis zur
Tiefe, wo der Rechenwert null wird.
Rechts stehen die Bemessungswerte je Meter, beim Erddruck mit γ_G,Q = 1.35,
beim Wasser mit γ_W = 1.20, der Erdwiderstand durch γ_M = 1.4; einen
Nachweis führt die App nicht – der Erddruck wirkt auf ein anderes Bauteil.
Das Bild zeigt die Schichten in der Farbe ihres Bodens, die Druckfigur je
Strecke, die Resultierenden an ihrem Angriffspunkt und den Gleitkeil, den
man aus- und einblenden kann; beim Ruhedruck sagt es, dass es keinen gibt.

**Verbindungen:** zuerst wählt man, was verbunden wird, dann wie. Bis jetzt
gibt es das Fahnenblech, die kurze Stirnplatte, den Winkelanschluss, den Stab
an einem Knotenblech, das geschlitzte Rohr daran, den geschweissten Rahmenknoten, den Trägerstoss und den
Stützenstoss mit Laschen, dazu den Stahlknoten mit mehreren Anschlüssen an einer Stütze und den freien Knoten (Stahl–Stahl), das
Schlitzblech mit Stabdübeln, die Bleche aussen mit Bolzen und die genagelten
Lochbleche (Stahl–Holz), den
Laschenstoss, die genagelten Laschen, die gekreuzten Hölzer, die Stütze auf der Schwelle, das
Trägerauflager, den Versatz, den Nebenträger mit schrägen Schrauben, den Balkenschuh und die Winkelverbinder (Holz–Holz), den Stützenfuss, gelenkig und eingespannt,
den Träger auf Beton und die Ankerplatte (Stahl–Beton), die Holzstütze und die Schwelle auf Beton (Holz–Beton), die Betonierfuge, den Bewehrungsanschluss, die kurze Konsole, das ausgeklinkte Auflager und den Köcher (Beton–Beton).
Beim Wechsel behält jede Art ihre eigenen Masse. Unter «Diagramme» steht jede auch in 3D: ziehen dreht
sie, und «Durchsichtig» zeigt, was im Holz oder Beton steckt. Was eine Verbindung nicht prüft, steht unter dem Bild; wofür die Norm keine Formel
gibt, bleibt offen und zählt nicht als erfüllt. Die Kräfte gibt man von Hand
ein oder nimmt sie, je Kombination der Tragsicherheit, von den Stabenden eines
Balkensystems; beides steht nebeneinander. Was die Verbindung nicht aufnimmt,
etwa ein Moment, hält sie rot an.

Die kurze Stirnplatte nach SIA 263:2013: eine Platte am Ende eines Trägers, nur
an seinen Steg geschweisst, mit zwei Spalten Schrauben an einer Stütze oder einem
Hauptträger. Sie trägt Querkraft, und am Flansch einer Stütze Druck durch
Kontakt; Zug bleibt offen, weil die Norm für die Biegung der Platte keine
Formel gibt.

Der Winkelanschluss nach SIA 263:2013: ein oder zwei Winkel, an den Steg des
Trägers und an Stütze oder Hauptträger geschraubt. Er trägt Querkraft;
Normalkraft bleibt offen, weil die Norm für die Biegung und das Knicken der
Schenkel keine Formel gibt.

Bei Fahnenblech, Stirnplatte und Winkelanschluss lässt sich der Träger ausklinken, oben oder oben
und unten, damit er mit dem Hauptträger bündig ist. Dann ist auch nachgewiesen,
was von ihm übrig bleibt, und die App sagt, ob die Ausklinkung lang genug ist.

Der Stab an einem Knotenblech nach SIA 263:2013: einer oder zwei Winkel oder
Flachstähle eines Verbands, mit einer Reihe Schrauben, für Zug und Druck. Ob das
Blech unter Druck knickt, rechnet die App, wo der Stab es beidseits fasst. Die
Winkelprofile, 46 aus dem Programm von ArcelorMittal, gibt es nur hier: im
Balkensystem und in der Querschnittsanalyse knickten sie zu günstig, weil ihre
schwächste Achse schräg liegt.

Das Rohr an einem Knotenblech nach SIA 263:2013: ein Rechteck- oder Rundrohr, am
Ende geschlitzt und mit vier Nähten an das Blech geschweisst, für Zug und Druck.
Nachgewiesen sind die Nähte, das Rohr neben ihnen und am Ende des Schlitzes, das
Blech und seine Naht. Wie viel vom Rohr am Schlitz trägt, regelt die Norm ohne
Formel; der Beiwert kommt aus der amerikanischen Praxis. Sind die Nähte kürzer als
das Rohr breit, gilt er nicht, und der Nachweis bleibt offen.

Der Rahmenknoten nach SIA 263:2013: ein Träger, mit Flanschen und Steg an den
Flansch einer Stütze geschweisst, für Moment, Querkraft und Normalkraft. Die
Stütze läuft durch oder endet über dem Träger; Rippen und Stegbleche sind
wählbar. Nachgewiesen sind die Kraft der Flansche in der Stütze, ihr Schubfeld
und alle Nähte. Wie weit sich der Knoten verdreht, ist nicht gerechnet; einen
zweiten Träger auf der anderen Seite der Stütze rechnet der Stahlknoten.

Der Trägerstoss nach SIA 263:2013: zwei Stücke desselben I-Profils, mit Laschen
an beiden Flanschen und am Steg zusammengeschraubt. Moment und Normalkraft
verteilen sich nach der Steifigkeit auf Flansche und Steg, oder die Flansche
tragen das ganze Moment. Nachgewiesen sind die Schrauben, die Lochleibung, der
Riss durch die Löcher, die Spannung und das Knicken der Laschen und der
geschwächte Flansch des Trägers. Vorgespannte, gleitfeste Schrauben fehlen noch.

Der Stützenstoss ist derselbe, an einer Stütze. Ihr Druck geht durch die
Laschen, oder die Stücke stehen aufeinander und er geht durch die Fuge. Dann
halten die Laschen das ganze Moment, Zug und quer mindestens 2.5 % des Drucks.
Das ist nur neben einem Punkt erlaubt, wo die Stütze seitlich gehalten ist.

Das Schlitzblech nach SIA 265:2012 und SIA 263:2013: ein bis vier Bleche in
Schlitzen eines Holzes, mit Stabdübeln ⌀8 bis ⌀30, für Zug, Druck, Querkraft
und Moment, je Kombination auch stossartig. Die Schlitze liegen gleichmässig
oder nach eigenem Mass, die Abstände folgen der Tabelle 20 oder sind frei. Je
Stabdübel zählen sein Winkel zur Faser und die Reihe, in der er steht.
Nachgewiesen sind die Stabdübel, der Restquerschnitt des Holzes und der Block,
der ausreisst, der Querzug, die Lochleibung der Bleche, der Riss durch ihre
Löcher und die Spannung in ihnen. Reisst eine Querkraft das Holz quer zur
Faser auf, braucht es eine Verstärkung; ihren Widerstand gibt man aus dem
Datenblatt ein, mit seiner Quelle. Daneben steht das Verschiebungsmodul des
Anschlusses, für eine Feder im Balkensystem.

Die Bleche aussen nach SIA 265:2012 und SIA 263:2013: ein Holz zwischen zwei
gleichen Blechen, mit Bolzen M12 bis M24 in 4.6, 8.8 oder 10.9. Kräfte, Abstände
und Nachweise sind die des Schlitzblechs. Bolzen haben Spiel im Loch: die
Herleitung sagt, um wie viel die Verschiebung dadurch grösser wird.

Die Lochbleche nach SIA 265:2012 und SIA 263:2013: ein Holz zwischen zwei dünnen
Blechen, von beiden Seiten mit Rillennägeln ⌀ 4 oder ⌀ 6 genagelt, mit oder ohne
Vorbohrung. Nachgewiesen sind die Nägel, das Holz samt den Blöcken, die mit den
Nägeln ausreissen, der Querzug und die Bleche mit allen ihren Löchern. Das Knicken
der Bleche unter Druck bleibt offen.

Der Laschenstoss nach SIA 265:2012: ein Stab, in der Länge gestossen, mit zwei
Laschen aus Holz und Bolzen durch alle drei. V, N und M gelten in der Mitte des
Stosses. Stab und Laschen dürfen aus verschiedenem Holz sein; nachgewiesen sind
beide, die Laschen auch auf die Biegung, weil die Bolzen nur an ihrer
Innenseite ziehen.

Die genagelten Laschen nach SIA 265:2012: derselbe Stoss, von beiden Seiten mit
glatten Nägeln oder Rillennägeln ⌀ 2.8 bis ⌀ 6 genagelt, mit oder ohne Vorbohrung.
Sind die Laschen dünner als 9 Durchmesser oder stecken die Nägel weniger tief,
tragen sie im Verhältnis weniger; unter der Mindestdicke geht es nicht.

Die gekreuzten Hölzer nach SIA 265:2012: ein Stab endet unter 30° bis 150° an
einem zweiten Holz, daneben, als Zange darum oder dazwischen, mit Bolzen durch
alles. Lochleibung, Abstände und Querzug rechnen in jedem Holz mit dem Winkel
zu seiner eigenen Faser.

Die Stütze auf der Schwelle und das Trägerauflager nach SIA 265:2012: Holz auf
Holz, ohne Verbindungsmittel. Nachgewiesen ist jede Fläche, die drückt, quer zur
Faser oder an der Stirn einer Stütze; gerechnet wird mit den Tabellen 6 und 7
oder mit dem Anhang C. Der Träger liegt auf einem Unterzug oder einer Stütze und
lässt sich ausklinken, unten oder oben. Unten reisst die Ecke auf: das mindert
die Querkraft, oder eine Verstärkung aus dem Datenblatt nimmt den Querzug. Was
abhebt, bleibt offen.

Der Versatz nach SIA 265:2012: eine Strebe drückt unter 15° bis 75° in einem
Einschnitt auf einen Gurt, einfach oder doppelt. Nachgewiesen sind der Druck an
der Stirn und unter der Strebe, schräg zur Faser, das Vorholz auf Abscheren und
der Rest des Gurts neben dem Einschnitt. Zug bleibt offen.

Der Nebenträger mit schrägen Schrauben nach SIA 265:2012: Vollgewindeschrauben
⌀ 6 bis 12 gehen unter 30° bis 60° durch die Fuge, gekreuzt oder alle auf Zug.
Nachgewiesen sind das Gewinde in beiden Hölzern, der Druck in der Fuge und der
Querzug. Reissen und Knicken der Schraube brauchen ihr Datenblatt; ohne es
bleibt dieser Nachweis offen.

Der Balkenschuh: ein Nebenträger liegt in einem genagelten Blechschuh am
Hauptträger. Was der Schuh nach unten, nach oben und längs trägt, steht in seinem
Datenblatt, kennzeichnend oder als Bemessungswert; aus einem kennzeichnenden macht
die App den Bemessungswert nach SIA 265:2012. Dazu rechnet sie den Druck zwischen
den Hölzern und den Querzug, den die Nägel in beiden Trägern machen. Ohne Quelle
oder ohne Widerstand für eine Kraft, die wirkt, bleibt der Nachweis offen.

Die Winkelverbinder: ein Holz liegt quer auf einem anderen, ein oder zwei Winkel
halten es gegen Abheben und gegen eine Kraft längs, mit den Widerständen aus dem
Datenblatt. Eine Last nach unten geht von Holz zu Holz; nachgewiesen ist dort der
Druck quer zur Faser, beim Abheben der Querzug in beiden Hölzern.

Der Stützenfuss nach SIA 262:2025 und SIA 263:2013: ein I-Profil auf einer
Fussplatte, darunter Mörtel und Beton, für Druck und eine Querkraft. Die
Querkraft hält die Reibung mit dem Druck derselben Kombination, oder eine
Knagge: ein Stück I-Profil unter der Platte, im Beton vergossen. Nachgewiesen
sind der Druck unter der Fläche, die wirklich drückt – das Bild zeigt sie –,
die Querkraft und die Kehlnähte an Stütze und Knagge. Zug braucht Anker: dafür
gibt es den eingespannten Stützenfuss.

Beide nehmen ihre Kräfte auf Wunsch vom Stahlknoten über ihnen, etwa mit den Streben
eines Verbands: was unter ihm in der Stütze bleibt, kommt an der Fussplatte an.

Der eingespannte Stützenfuss nimmt auch ein Moment um die starke Achse und Zug
auf: ein Flansch drückt auf den Beton, auf der anderen Seite ziehen Anker. Sie
sind gerippte Stäbe mit Gewinde, die mit der Bewehrung des Fundaments
übergreifen, ein Produkt mit seinem Widerstand aus dem Datenblatt oder
Ankerschrauben – bei diesen ist das Gewinde geprüft, ihr Halt im Beton bleibt
offen. Nachgewiesen sind der Druck unter dem Flansch, die Anker mit ihrer Länge
im Beton, die Biegung der Fussplatte, die Querkraft und die Kehlnähte.

Der Träger auf Beton nach SIA 262:2025 und SIA 263:2013: ein I-Profil liegt mit
seinem Ende auf einer Lagerplatte und Mörtel, etwa auf einer Wand. Nachgewiesen
sind der Druck auf Mörtel und Beton unter der Fläche, die wirklich drückt, der
Steg darüber – er kann fliessen oder ausweichen – und eine Kraft längs, die nur
die Reibung hält. Hebt der Träger ab, bleibt das offen: dafür braucht es Anker.

Die Betonierfuge und der Bewehrungsanschluss nach SIA 262:2025: Beton, der an
älteren Beton betoniert ist. Die Betonierfuge trägt Querkraft, Druck und mit
Stäben auch Zug; der Bewehrungsanschluss ist eine Wand auf ihrem Fundament und
trägt auch ein Moment. Man wählt, wie rau der ältere Beton ist, und wo die Stäbe
stehen: an beiden Seiten oder in der Mitte, unten gerade oder mit Haken. Die
Kräfte gelten für einen Streifen, 1000 mm breit, wenn man nichts ändert.
Nachgewiesen sind Normalkraft und Moment in der Fuge, der Schub in ihr und die
Länge der Stäbe, unten verankert und oben mit der Bewehrung übergreifend.

Die kurze Konsole nach SIA 262:2025: eine Last steht dicht vor einer Stütze, auf
einer Lagerplatte, und mit ihr oft eine Kraft längs aus Reibung und Schwinden.
Eine schräge Strebe trägt sie nach unten in die Stütze, oben hält ein Zugband.
Nachgewiesen sind der Beton unter der Lagerplatte, die Strebe, das Zugband und
seine Verankerung vorn und hinten. Steht die Last zu weit vorn, ist es ein
Kragarm: dann bleibt der Nachweis offen.

Die Ankerplatte: eine Stahlplatte mit zwei Reihen Kopfbolzen, bündig in eine Wand
einbetoniert, daran ein stehendes Blech für Querkraft und Zug. Die eine Reihe zieht,
auf der anderen Seite drückt die Platte auf den Beton. Nachgewiesen sind das Blech
mit seiner Naht, die Biegung der Platte und der Schaft der Bolzen nach
SIA 263:2013 und SIA 264:2014; dazu der Beton: der Kegel, den die Bolzen
herausreissen, der Kopf, der sich durchzieht, der Ausbruch nach hinten und an den
Kanten. Für diese vier gibt keine Norm des SIA eine Formel; sie folgen der
SN EN 1992-4, aus zweiter Hand, und die Herleitung sagt es.

Der Köcher: eine vorgefertigte Stütze steckt in einem Becher aus Beton und ist darin
vergossen. Aus N, V und M folgt, wie stark sie oben und unten gegen die Wände drückt,
je für glatte und für raue Flächen. Nachgewiesen sind die Tiefe, der Verguss, die
liegenden Ringe, die Biegung der Wand davor, die Strebe in den Längswänden und die
senkrechten Stäbe. Die Kräfte sind nach Leonhardt und Mönnig; was der Beton und der
Stahl tragen, nach SIA 262:2025.

Der Stahlknoten nach SIA 263:2013: mehrere Verbindungen des Projekts an derselben
Stütze, links, rechts, vorn und hinten, jede auf ihrer Höhe. Jede weist sich bei sich
nach; der Knoten bringt ihre Kräfte in der Stütze zusammen, je Kombination die mit
demselben Namen. Nachgewiesen sind die Stütze über und unter jedem Anschluss unter N
und M, der Schub in ihrem Steg, auch im Schubfeld zwischen den Flanschen biegesteifer
Träger auf beiden Seiten, und der Steg, wo vorn und hinten etwas an ihm sitzt. Fehlt
einem Anschluss die Kombination, bleibt der Knoten offen und sagt, welche.

Der freie Knoten nach SIA 263:2013, für alles, was es nicht fertig gibt: Stäbe und
Bleche legt man selbst im Raum hin, mit Ort, Neigung und Drehung, und verbindet je zwei,
die sich berühren, mit Kehlnähten oder Schrauben. Ein Ende ist gehalten, an den anderen
wirken die Kräfte. Gerechnet wird ohne finite Elemente, allein mit dem Gleichgewicht:
es sagt, was durch jede Fuge und jeden Schnitt geht, solange es nur einen Weg gibt. Bei
zwei Wegen bleiben die Nachweise offen. Nachgewiesen sind die Nähte, die Schrauben, die
Lochleibung, der Riss neben den Fugen, jeder Schnitt durch einen Teil, das Knicken der
Bleche und die Wand, auf der ein Blech steht.

Das ausgeklinkte Auflager nach SIA 262:2025: ein Träger liegt nur mit einer Nase
auf, dem Stück über seiner Ausklinkung. In ihr trägt eine schräge Strebe die
Auflagerkraft nach oben und ein Zugband hält sie, wie in einer Konsole auf dem
Kopf; gleich hinter der Ausklinkung hängen Bügel die ganze Kraft auf, und unten
im Träger ziehen seine Stäbe. Nachgewiesen sind der Beton am Lager, die Strebe,
beide Lagen Stäbe mit ihrer Verankerung und die Bügel.

Holz auf Beton nach SIA 265:2012 und SIA 262:2025: eine Holzstütze steht mit
ihrer Stirn auf einer Stahlplatte, eine Schwelle liegt als Streifen auf dem
Mörtel. Querkraft hält die Reibung, mit dem Druck derselben Kombination, oder
ein Produkt; Zug nur ein Produkt. Dessen Widerstände gibt man aus dem
Datenblatt ein, mit seiner Quelle. Nachgewiesen sind der Druck im Holz, der auf
Mörtel und Beton, und Querkraft und Abheben.

Das Fahnenblech nach SIA 263:2013: ein Blech, an
den Flansch oder den Steg einer Stütze oder an einen Hauptträger geschweisst,
der Steg des Trägers einschnittig daran geschraubt. Die Kacheln: die Bauteile
mit ihrem Stahl; die Schrauben M12 bis M30 in 4.6, 8.8 oder 10.9; ihre
Abstände, als Regelabstände der Tabelle 17 oder eigene; Blech und Naht mit der
Lage des Gelenks; die Kombinationen mit V und N. Nachgewiesen sind das
Abscheren der Schrauben, die Lochleibung, der Riss durch die Löcher, die
Spannung im Blech, die Kehlnaht und, wo das Blech auf einem Steg steht, dessen
Schub.

**Stützmauern:** eine Winkelstützmauer oder eine Schwergewichtsmauer im Schnitt, je Meter, nach
SIA 267:2013, Kap. 8 und 12, und SIA 262:2025. Ein Eintrag macht, wozu es sonst drei Apps
braucht: er rechnet den Erddruck, bringt alle Kräfte an die Sohle und prüft
dort. Die Kacheln: die Form mit der Bauart, H, der Dicke der Wand oben und unten, der
Fussplatte und wie weit sie nach vorn und hinten reicht; das Gelände mit
seiner Neigung, der Auflast und der Tiefe der Sohle; die Schichten von der
Oberkante der Mauer nach unten; das Grundwasser hinten und vorn; die Last am
Kopf; der Erddruck, getrennt für die Standsicherheit und für Beton und
Gebrauch, und der Erdwiderstand vor dem Fuss, der ohne Zutun nicht zählt; die
Bewehrung in Wand und Fussplatte mit den Längseisen; die Beiwerte.
Kombinationen gibt man keine ein: die App bildet sie selbst, mit dem Gewicht
einmal ungünstig und einmal günstig.
Der Erddruck wirkt auf eine gedachte lotrechte Ebene am Ende der Fussplatte,
der Boden davor zählt als Gewicht. Nachgewiesen sind Kippen und die
Resultierende im Kern; Grundbruch, Gleiten und Setzung stehen als gebundene
Einträge in ihren Apps, wie beim Fundament, und in derselben Tabelle. Im
Beton sind es Biegung, Querkraft, Druckzonenhöhe, sprödes Versagen und die
Mindestbewehrung, je in der Wand und in der Fussplatte vorn und hinten, am
Anschnitt und an weiteren Stellen bis zum freien Ende. Ob der ganze Hang
rutscht, rechnet die App «Böschungsstabilität».
Die Schwergewichtsmauer ist unbewehrt, ein Trapez mit der Breite oben und je
einer Ausladung vorn und hinten; hinten darf sie negativ sein, dann lehnt
sich die Mauer an den Boden. Der Erddruck wirkt direkt auf ihre Rückseite.
Statt der Bewehrung prüft die App zehn waagrechte Fugen in der Mauer:
exzentrischer Druck ohne Zugfestigkeit, das Klaffen im Gebrauch und das
Abscheren, je nachdem, wie rau die Betonierfugen sind.

**Schnee und Wind:** die Lasten auf ein Gebäude, der Schnee nach
SIA 261:2020, Kap. 5, der Wind nach Kap. 6 und Anhang C. Die Kacheln: der Ort mit Meereshöhe, dem Zuschlag aus
der Karte des Anhangs D -- man liest ihn dort ab, die Karte steht nicht in
der App -- und der Lage zum Wind; das Gebäude mit b längs des Firsts und d
quer dazu; das Dach als Flach-, Sattel- oder Pultdach mit seinen Neigungen,
C_T und der Frage, ob etwas den Schnee hält; der Höhensprung zu einem
höheren Bau links. Rechts stehen s_k auf dem Gelände, q_k je Dachseite in
kN/m² Grundriss, neben dem höheren Bau die Last an seiner Wand und wie weit
das Dreieck reicht, über 800 m der Überhang am Dachrand und die ψ für die
Kombinationen. Das Bild zeigt den Schnitt und darüber jedes Lastbild:
gleichmässig, und beim Satteldach je eine Seite halb freigeblasen. Alle
Werte sind charakteristisch; einen Nachweis führt die App nicht. Über
2000 m gilt die Norm nicht, dort sagt sie es statt zu rechnen.

Für den Wind gibt man die Höhe h ein, den Staudruck aus der Karte des
Anhangs E, die Geländekategorie und wo das Gebäude undicht ist. Heraus
kommen der Staudruck q_p am höchsten Punkt und die Kräfte auf das ganze
Gebäude, quer, längs und lotrecht. Das zweite Bild zeigt für jede
Windrichtung Druck und Sog auf Wände und Dach, im Schnitt und im Grundriss;
die Herleitung hat dazu die Randstreifen und den Innendruck. Die Beiwerte
gibt die Norm nur für elf Gebäudeformen: die App nimmt die nächste, zeigt
beide Verhältnisse, und man kann eine andere wählen. Offene Hallen,
Vordächer, Sheddächer und Hochhäuser rechnet sie nicht.

Eine Linienlast im 2D- und 3D-Balkensystem und eine Flächenlast in der Decke
können ihren Wert von hier nehmen: «Woher» auf Schnee oder Wind stellen, das
Gebäude und die Fläche wählen, am Stab die Einflussbreite. Die Zahl rechnet
der Kern, und ändert sich das Gebäude, ändert sie sich mit.

**Erdbeben:** ein Gebäude nach dem Ersatzkraftverfahren, SIA 261:2020,
16.5.2. Oben der Standort -- Erdbebenzone, Baugrundklasse und
Bauwerksklasse als Schalter --, die Verhaltensbeiwerte q in x und y, woher
T₁ kommt und ob Grund- und Aufriss regelmässig sind, mit den Kriterien
darunter. Dann die Geschosse, oben das Dach wie im Gebäude, je mit Höhe,
G_k, Q_k und ψ₂, und in der Kachel «Kern» je Geschoss sein Kern: eine
Querschnittsanalyse des Projekts mit genau einem Beton, der ganze Kern mit
allen Wänden, gezeichnet, wie er im Grundriss liegt -- y der Analyse ist x
des Gebäudes --, dazu η_EI, der Anteil der ungerissenen Steifigkeit,
Vorgabe 0.5. So darf der Kern oben dünner werden; ein neues Geschoss kommt
oben dazu, mit Kern und η_EI des obersten. Getrennte Teile eines Kerns
biegen sich je um ihren eigenen Schwerpunkt. Je Richtung steht der Kern als
ein Kragarm da, in jedem Geschoss mit dessen EI; unter den Gewichten,
waagrecht auf der Höhe der Decken, gibt die Auslenkung des Dachs
T₁ = 2·√u (40), daraus S_d, F_d (41) und die Kräfte je Geschoss (42); am
Fuss trägt jeder Teil des Kerns nach seinem Anteil an EI. Dasselbe mit
q = 1.0 für Abheben und Kippen (16.5.1.9). Ob das Verfahren gilt, sagen die
Urteile: je Richtung T₁ ≤ 4·T_C (39), dazu -- rot, wo es fehlt -- die
Regelmässigkeit; nimmt das Gewicht nach oben zu, sieht es die Rechnung
selbst. Unter «Diagramme» je Richtung die Ansicht mit der Masse jedes
Geschosses als Kreis auf seiner Decke und den Kräften als Pfeilen, daneben
der Kern je Geschoss im Grundriss mit Querkraft und Moment über die Höhe,
darunter was jeder Teil des Kerns am Fuss trägt. Nicht gerechnet sind die
Torsion, die vertikale Komponente und sekundäre Bauteile; das Ergebnis
sagt es.

**Python:** die letzte App. Skripte, gespeichert mit dem Projekt; in der
Mitte der Code und darunter die Konsole, rechts statt der Berechnung die
Variablen mit Typ, Grösse und Wert -- wie in Spyder. Strg+Enter führt das
Skript aus, die Zeile der Konsole einen einzelnen Befehl (Enter; ↑ und ↓
blättern). Alle Skripte teilen eine Sitzung: was eines anlegt, sieht das
nächste. Es läuft reines Python, im Browser in einem eigenen Faden mit
Pyodide -- auch wenn der lokale Server rechnet, denn über ihn könnte sonst
jede Webseite Code auf dem Rechner ausführen. «Abbrechen» beendet eine
Endlosschleife samt Sitzung. Dabei sind die Standardbibliothek, `opencivil`,
numpy und pandas (geladen erst beim ersten `import`) und für Diagramme ein
eigenes Modul mit den Befehlen von matplotlib:

```python
import zeichnen as plt
plt.plot([0, 1, 2], [0, 1, 4], "o-", label="y = x²")   # dazu scatter, bar, axhline …
plt.xlabel("x"); plt.legend(); plt.grid()             # erscheint in der Konsole
```

**Rechte Tafel:** gebaut wie die mittlere -- je Bauteil ein graues Panel, darin
weisse Karten; ein Klick auf den Kopf klappt es zu.

* *Zusammenfassung* -- je Platte ein Panel mit den Angaben, der Bewehrung
  (je Lage mit der Höhe ihrer Stabachse über der Unterkante), den Nachweisen
  und den Kennzahlen. Die Kennzahlen stehen immer, auch ohne
  Lastfall: Bewehrungsmass, Distanzhalter, ω_w und ω_w', M_Rd⁺ und M_Rd⁻ bei
  N_Ed = 0, N_Rd⁺ und N_Rd⁻ bei M_Ed = 0 und x/d aus der Handrechnung, der
  Querkraftwiderstand bei N_Ed = 0 -- ohne Bügel V_Rd,max (bei M_Ed = 0) und
  V_Rd,min (bei M_Ed = M_Rd), je das Kleinere beider Seiten, mit Bügeln bei
  der günstigsten Neigung. Ein gezeichneter Querschnitt hat seine eigenen:
  Bewehrungsmass, je Zugseite M_Rd bei N_Ed = 0 und x/d, N_Rd⁺ und N_Rd⁻ bei
  gleichmässiger Dehnung -- mit der Rechenwahl der Tragsicherheit -- und mit
  Schubwänden V_z,Rd, V_y,Rd und T_Rd, je allein. Distanzhalter und ω_w hat
  er nicht: keine Lagen, kein Verformungsnachweis. Die Tabelle der Nachweise
  hat eine feste Breite, sie skaliert nicht mit der Tafel: Widerstand, Einwirkung und
  Erfüllungsgrad. Darunter, in gedämpftem Rot, die ausgeschalteten Nachweise,
  die mit der vorliegenden Bewehrung *nicht* aufgehen würden. Das Auge am
  Ende jeder Zeile zeigt genau diesen Nachweis: der Kern löst rückwärts auf,
  rechnet nur das Nötige, und die Herleitung zeigt nur diese Schritte
* *Diagramme* -- Plattenquerschnitt, M-N-Resistenzlinie mit den
  Bemessungspunkten (die gestrichelte Strecke zeigt den Weg, in dem der
  Erfüllungsgrad gemessen wurde) -- massgebend die Linie der Rechenwahl,
  daneben zum Vergleich präzise oder die Handrechnung, und eine eigene
  Linie des Knickens --, Querkraftkurven und die Spannung-Dehnung-Analysen
  als Diagramme wie die M-N-Linie, mit Gitter, Teilung und Legende --
  Dehnung und Spannung über die Höhe in einem Diagramm, an derselben
  Höhenachse; zuoberst eine Leiste mit einer Vorschau je Diagramm, das
  gewählte darunter gross;
  bei einer Querschnittsanalyse ein einziges Interaktionsdiagramm mit
  wählbaren Achsen (zwei von N, M_y, M_z, die dritte mit festem Wert; ein
  Klick auf einen Lastfall legt den Schnitt durch ihn), dazu je Lastfall der
  Bruchzustand im Schnitt und der Schubfluss in den Wänden; bei einem
  Balkensystem je Zeile seiner Statik-Analyse ein Diagramm -- M, V, N,
  Verschiebung, Verdrehung oder Lagerkräfte eines Lastfalls oder einer Kombination,
  im Raum N, V_y, V_z, T, M_y, M_z, Verschiebung oder Lagerkräfte aus einer
  wählbaren Ansicht; die
  Werte an den Enden und je Stab die grössten mit Punkt und Stelle; mit der
  Maus darüber (auf dem Telefon: tippen) der Wert an der Stelle, an einem
  Knoten seine Verschiebung; bei einem Grundbruch und einer Setzung die Situation
* *Herleitung* -- die Mitschrift, Formel für Formel, mit Normstelle; je
  Bestandteil ein Panel, je Kapitel eine Karte

**Kopieren nach Word, LaTeX und Markdown:** jede Formel und jede Tabelle hat
drei Knöpfe. *Word* legt eine Formel als MathML in die Zwischenablage -- Word
fügt daraus eine richtige, weiter bearbeitbare Gleichung ein, kein Bild --
und eine Tabelle als echte Tabelle, deren Formelzellen Gleichungen sind. *TeX*
legt den LaTeX-Quelltext ab, für Overleaf oder den Formeleditor von Word 365.
*MD* legt den Block so ab, wie er im Markdown-Bericht steht.

**Überschreiben:** bei jedem gerechneten Kennwert steht ein Haken. Wird er
gesetzt, gilt der eingetippte Wert, und der ganze Zweig dahinter entfällt --
sichtbar daran, dass die zugehörigen Formeln aus der Herleitung verschwinden.

## Die vier tragenden Entscheide

**1. Einheiten werden geprüft, nicht angenommen.**
Eine `Groesse` trägt ihre Dimension mit sich; `mm + MPa` wirft sofort. Intern
wird alles in SI-Basis gehalten, die Anzeige-Einheit ist reine Darstellung.

Dimensionell inhomogene Normformeln – etwa `tau_cd = 0.3·√f_ck / gamma_c` –
laufen über `empirisch()`. Dort muss man angeben, in welcher Einheit jeder Wert
einzusetzen ist und welche Einheit das Resultat trägt. Die stillschweigende
Konvention der Norm steht damit im Code statt in jemandes Kopf. Im Bericht
erscheint sie nicht -- dort sagt die Normreferenz an der Gleichung, woher sie kommt.

**2. Die Formel steht einmal da.**
Von Hand geschrieben wird nur die *analytische* Form mit `@name`-Platzhaltern.
Die Fassung mit Zahlen und Einheiten entsteht daraus automatisch:

```python
Formel(
    id="beton.C30_37.f_cd",
    ausgabe=f_cd_def,
    eingaben={"eta_fc": "...eta_fc", "f_ck": "...f_ck", "gamma_c": "...gamma_c"},
    vorlage=r"\frac{@eta_fc \cdot @f_ck}{@gamma_c}",
    funktion=lambda eta_fc, f_ck, gamma_c: eta_fc * f_ck / gamma_c,
)
```

ergibt

```latex
f_{cd} = \frac{\eta_{fc} \cdot f_{ck}}{\gamma_c}
       = \frac{1 \cdot 30\,\mathrm{N}/\mathrm{mm}^{2}}{1.5}
       = 20\,\mathrm{N}/\mathrm{mm}^{2}
```

**3. Welche Formel gilt, entscheidet sich zur Laufzeit.**
Mehrere Berechnungen dürfen denselben Wert liefern. Der Löser wählt in zwei
Stufen: erst, ob die Eingaben überhaupt beschaffbar sind, dann über
`anwendbar()`, das zusätzlich von den Zahlenwerten abhängen darf. Die Begründung
der Wahl landet im Protokoll.

```python
Formel(..., prioritaet=10, bedingung=lambda e: (
    (True, "f_ck ≤ 50 N/mm², Normalbeton") if e.g("f_ck") <= Groesse(50, MPA)
    else (False, "gilt nur bis C50/60")))
```

**4. Rechnen und Aufschreiben geschehen gemeinsam.**
Eine Berechnung schreibt während des Rechnens ins `Protokoll`. Eine Iteration
liefert damit nicht nur ihr Resultat, sondern auch ihren Ablauf – Ansatz,
Zwischenschritte als Tabelle, Abbruchkriterium.

## Rückverfolgung

```python
loesung = werk.loese("querschnitt.decke.nachweis.mn.Feld.ausnutzung")

loesung.kette(ziel)             # nötige Rechenschritte, in Reihenfolge
loesung.benoetigte_werte(ziel)  # alle eingegangenen Werte
loesung.fehlende                # was der Benutzer noch angeben muss
```

Fehlende Eingaben werden bis zur Wurzel verfolgt: gemeldet wird nicht
„`f_yd` fehlt", sondern „`f_yk` und `gamma_s` fehlen, gebraucht für `f_yd`".

Berechnet wird nur, was das Ziel braucht. Wird ein Wert von Hand gesetzt
(`werk.setze(...)`), gilt er als überschrieben und der ganze Zweig dahinter
entfällt.

## Nachgewiesen wird x

Eine Platte trägt in zwei Richtungen, nachgewiesen wird hier nur eine: **x**.
Die y-Lagen werden trotzdem eingegeben, und zwar aus zwei Gründen. Sie zählen
zum Bewehrungsgehalt, und sie liegen aussen -- ihr Durchmesser bestimmt, wieviel
statische Höhe der x-Bewehrung bleibt. Wer sie weglässt, rechnet x mit einer
Höhe, die es auf der Baustelle nicht gibt.

Vorgegeben tragen darum die **2. und die 3. Lage** in x: die Querrichtung läuft
unten und oben durch, die Tragrichtung liegt dazwischen. Wer anders verlegt,
stellt die Richtung einer Lage um; die andere Lage derselben Seite bekommt
zwingend die Gegenrichtung.

Die Bewehrungssuche bemisst die y-Lagen nicht. In y wird nichts nachgewiesen,
also gäbe es dort kein Mass, an dem sich ein Durchmesser bemessen liesse -- sie
zöge ihn auf null, und genau das wäre falsch. Was in y liegt, sagt der Benutzer,
oder die y-Grundbewehrung folgt der x-Grundbewehrung («y-Grundbew. wie x»).
Dünner als der Mindestdurchmesser bleibt sie aber nicht: die Grundbewehrung
jeder Lage hat ihn mindestens.

Mehr als die **Obergrenze** bekommt keine x-Lage: eingegeben wie eine Lage,
Grund ⌀@s plus Zulage ⌀@s (Vorgabe ⌀30@150 = 4712 mm²/m), und es zählt die
Summe je Lage. Mit dem Schalter «Plattendicke optimieren» sucht sie dazu die
**dünnste Platte**: halbieren oder verdoppeln, dann Bisektion auf den
Zentimeter -- nie unter die Mindestdicke (Vorgabe 150 mm) und nicht über 2 m.

Schnittgrössen gehören damit immer zu x. Eine ältere Datei mit einem Lastfall
in y lässt sich nicht öffnen; sie meldet, was zu tun ist. Ihn stillschweigend
auf x umzudeuten hiesse, eine Zahl an einem anderen Querschnitt anzusetzen als
gemeint war.

## Ein Schalter je Nachweis

Duktilität, sprödes Versagen, Zwängung auf Biegung und Zwängung auf Normalkraft
haben je **einen** Haken. Gerechnet werden beide x-Lagen -- die untere trägt das
Feld-, die obere das Stützmoment --, in der Zusammenfassung steht die
ungünstigere, und die Herleitung zeigt beide samt einem Satz, welche entschieden
hat. Geht die schlechtere auf, gehen beide auf; vier Zeilen für eine Frage waren
drei zuviel.

Ausgeschaltet heisst dabei nicht weg: der Nachweis rechnet weiter mit, er steht
nur nicht in Tabelle und Herleitung. Geht er mit der vorliegenden Bewehrung
nicht auf, steht darüber ein Hinweis unter der Zusammenfassung. Ein Schalter
sagt «interessiert mich gerade nicht» und nicht «gilt nicht».

## Vorzeichen und Einheiten im Querschnitt

* `z` von der Oberkante nach unten, `0 ≤ z ≤ h`
* Dehnung und Spannung: `> 0` = Zug
* `N > 0` = Zug, `M > 0` = Zug an der Unterseite, bezogen auf `h/2`
* `N` und `M` gelten für die betrachtete Breite `b`; mit `b = 1 m` sind es die
  Werte pro Laufmeter

In der Querschnittsanalyse:

* `y` nach rechts, `z` nach oben, Bezugspunkt der Schwerpunkt des
  Bruttoquerschnitts
* `N > 0` = Zug. Ein positives Moment zieht auf der negativen Seite seiner
  Achse: `M_y > 0` unten (wie bei der Platte), `M_z > 0` links
* `V_y`, `V_z` in Achsrichtung, `T > 0` im Gegenuhrzeigersinn

Im Balkensystem:

* `x` nach rechts, `z` nach oben, in m; Verschiebungen und Lagerkräfte
  positiv entlang der Achsen, eine Lagerkraft nach oben also positiv
* Drehungen und Momentlasten im Gegenuhrzeigersinn positiv
* Kraftlasten positiv in Pfeilrichtung: *senkrecht* nach unten, *waagrecht*
  nach rechts, *quer* zur gestrichelten Faser, *längs* vom Anfang zum Ende
* Schnittgrössen nach Baustatik: `N > 0` Zug, `M > 0` zieht an der
  gestrichelten Faser -- rechts der Laufrichtung, bei einem Stab von links
  nach rechts also unten --, `dM/dx = V − m`
* Die gestrichelte Faser ist die Zugseite: eine gezeichnete Linie läuft
  nach rechts, eine senkrechte nach unten, die Zugseite liegt also unten
  bzw. links; im Fenster des Stabs umzuschalten (`r.umkehren`)
* Querschnittsmasse in mm, Lasten in kN, kN/m, kNm, kNm/m; Federn in kN/m und
  kNm/rad, Bettung in kN/m²

Im 3D-Balkensystem:

* `x` und `y` waagrecht, `z` nach oben, in m, als Rechtssystem;
  Verschiebungen und Lagerkräfte positiv entlang der Achsen, Drehungen und
  Momente im Rechtssinn um ihre Achse
* Die Achsen eines Stabs: `x` vom Anfang zum Ende, `z` quer dazu in der
  lotrechten Ebene durch den Stab, nach unten, `y = z × x`; bei einem
  lotrechten Stab ist `y` die Achse `-y` des Systems. Der Drehwinkel `β`
  dreht `y` und `z` im Rechtssinn um `x`
* Kraftlasten positiv: *senkrecht* nach unten, *in x, y, z* entlang der
  Achsen des Systems, *längs* vom Anfang zum Ende, *quer* in `y` oder `z`
  des Stabs; eine Momentlast dreht im Rechtssinn um ihre Richtung, längs ist
  sie ein Torsionsmoment
* Schnittgrössen: `N > 0` Zug, `M_y` zieht an der Seite `+z`, `M_z` an der
  Seite `+y`, also `σ = N/A + M_y·z/I_y + M_z·y/I_z`; `V_z = dM_y/dx`,
  `V_y = dM_z/dx`; `T > 0` dreht im Rechtssinn um `x`. Bei einem
  waagrechten Stab mit `β = 0` zieht `M_y > 0` unten, wie `M` in der Ebene

Im Grundbruch, wie in Bild 9.2.15 des Kapitels:

* `N_Ed` normal zur Sohle, Druck positiv; `T_Ed` in der Sohle, zur Seite, auf
  der das Gelände abfällt -- beide nicht negativ
* `α` positiv, wenn die Sohle in Richtung von T ansteigt; `β` positiv, wenn
  das Gelände auf der Seite von T abfällt; `δ_R = arctan(T/N)`
* `t` und `t_1` ab Oberkante Terrain: bis zur Sohle, bis zum höchsten
  Grundwasserspiegel; Masse in m, Winkel in Grad, Spannungen in kPa

In der Setzung, wie im Kapitel 8:

* `z` ab der Sohle nach unten; die Schichten in dieser Folge, darunter
  unzusammendrückbar
* `q_W` der Teil der Pressung, der den Boden nur wieder belastet (mit `M'_E`),
  `q_E` der Teil darüber (mit `M_E`) -- beide nicht negativ, in kN/m²
* der Punkt K liegt `0.13·L` und `0.13·B` von einer Ecke; Masse in m,
  M_E-Werte in MN/m², Setzungen in mm

## Erfüllungsgrad beim M-N-Nachweis

Ob ein Punkt innerhalb der Resistenzlinie liegt, entscheidet die massgebende
Linie der Rechenwahl -- bei 0.85·x und präzise an ihren genau gesuchten Rändern
bei dieser Normalkraft. Nur *wie weit* er entfernt ist, hängt vom gewählten
Massstab ab:

| `Erfuellungsart` | Messung |
|---|---|
| `NORMALKRAFT_KONSTANT` *(Standard)* | waagrecht bis zur Momentengrenze, `η = \|M_Ed\| / \|M_Rd\|` |
| `MOMENT_KONSTANT` | senkrecht bis zur Normalkraftgrenze, `η = \|N_Ed\| / \|N_Rd\|` |
| `NAECHSTER_PUNKT` | kürzester Abstand im auf die Eckwerte normierten Diagramm |

> Bei `MOMENT_KONSTANT` fällt η klein aus, wenn der Fall vom Moment beherrscht
> wird – die Reserve wird dann in einer Richtung gemessen, in der viel Luft ist.
> Das ist kein Fehler, sondern liegt in der Natur dieses Massstabs.

## Noch offen

* **PDF**: sobald `tectonic`, `latexmk` oder `pdflatex` installiert ist, wird
  automatisch übersetzt. Bis dahin steht das `.tex` bereit (Overleaf-tauglich).
* **Weitere Nachweise**: Rotationskapazität; bei der Platte mit Bügeln die
  Längszugkraft aus der Querkraft.
* **Schiefe Lagen** im Lagenaufbau (die alte Fassung konnte das). Zulagen gibt
  es.
* **Grundbruch**: ein Erdwiderstand vor dem Fundament und die
  Stabilitätsberechnung, die das Kapitel verlangt,
  wenn das Grundwasser im Gleitkörper steht -- gerechnet wird dann mit γ'.
* **Setzung**: Setzungsdifferenzen und Verkippung (Kap. 8.11 bis 8.13), der
  zeitliche Verlauf (Konsolidation) und eine Einflusstiefe als Abbruch --
  gerechnet wird bis zur untersten Schicht. Die Formel für J steht in
  Kapitel 3, das nicht vorliegt; sie trifft die Tabellen 8.4 und 8.5.
* **Balkensysteme**: Umhüllende der Kombinationen, Theorie 2. Ordnung,
  Schubverformung und schiefe Lager fehlen noch; im Raum dazu die
  Wölbkrafttorsion, ein Gelenk, das nur die Biegung löst, und ein Diagramm
  der Verdrehung.
* **Normwerte prüfen**: die Sortentabellen in `material/beton.py` und
  `material/betonstahl.py` sind aus der Vorgängerfassung übernommen und vor dem
  produktiven Einsatz gegen die gedruckte Norm abzugleichen.

## Verhältnis zur Vorgängerfassung

Sie lag bis 2026-11-11 unter `_Old by Gemini/` im Repo; seither steht sie nur
noch in der git-Geschichte, zuletzt im Commit `673dc33`. Neu gegenüber damals:

* Kein Fremdpaket (dort: FastAPI, Uvicorn, Pydantic, SymPy)
* Einheitensystem statt Einheiten als Zierde (dort: `/1e6`-Faktoren von Hand)
* Formel einmal statt bis zu dreimal (dort: `calc_fn`, `sympy_expr`,
  `formula_template` nebeneinander, ungeprüft)
* Rechengraph mit Rückwärtsauflösung (dort: gar nicht vorhanden)
* Prozeduren mit mehreren Ausgaben (dort: eine Formel = ein Skalar)
* Fehler schlagen durch (dort: `except` mit Warnung und altem Wert zurück)
* Backend ohne Darstellungswissen (dort: Farben und Panel-Angaben in der Engine)
