# Entscheide

Was der Benutzer zu den grossen Plänen festgelegt hat, aus der alten Liste
[[TODO]] herausgenommen am 2026-12-22. Die Regeln für die Arbeit stehen in
[[Arbeitsweise]]; einzelne Entscheide in [[Entwicklung]], bei ihrer Änderung.

---

## Verbindungen (2026-12-22)

Vom Benutzer am 2026-12-22 als Plan freigegeben. Sein Wunsch: viele
verschiedene Verbindungen Stahl–Stahl, Stahl–Holz, Holz–Holz und alles auch
zu Beton, mit den Details, wie sie in der Praxis gängig sind. Die zehn Teile
stehen in [[TODO]], die Grundlagen in [[Unterlagen Verbindungen]].

- **Eine App, zwei Schritte:** zuerst, was verbunden wird, dann wie, mit
  Bildern nur dieser Paarung.
- **Ohne Quelle kein «erfüllt»:** fehlt eine Norm, steht der Nachweis als
  «nicht geprüft» da, mit Grund, und das Gesamturteil sagt es. Jede
  Verbindung sagt, was sie nicht prüft.
- **Werte von Produkten** kommen aus dem Datenblatt, mit Name und Quelle.
- **Schrauben** 4.6, 8.8 und 10.9, M12 bis M30; sie teilen sich die Kraft
  elastisch.
- **Fahnenblech:** das Gelenk an der Naht, in den Schrauben oder beides;
  Vorgabe ist beides.
- **Stützenfuss:** Mörtel mit 0.6·f_cd, Reibung 0.20 als Vorgabe.
- **Schnittgrössen** von Hand und vom Stabende eines Balkensystems, beides
  nebeneinander. Was eine Verbindung nicht aufnimmt, fällt nie still weg.
- **Winkelprofile (L)** kommen mit Teil 4 in die Profiltabelle.

---

## Lastkombinationen, die sich selbst bilden (2026-12-22)

Vom Benutzer am 2026-12-22 als Plan freigegeben, in drei Teilen mit je
eigenem Commit: Einwirkungen und Kombinationen, Umhüllende,
Querschnittsanalyse. Zum ersten Entwurf sagte er: «man soll aber immer noch
manuellle lastkombinationen machen können, aber ja automatische sind gut.
Und dann auch umhüllende sollen enzeigbar sein. zB umhüllende von GZT oder
GZG».

- **Von Hand bleibt immer möglich,** auch neben den automatischen. Eine
  automatische lässt sich mit einem Klick als eigene übernehmen.
- **Alte Dateien** öffnen mit «aus» und rechnen wie bisher; neue Bauteile
  beginnen mit «ein».
- **Was sich ausschliesst:** von Wind, Schnee und Temperatur wirkt je nur
  ein Lastfall. Nutzlasten wirken in jeder Zusammenstellung; dieselbe
  Kategorie ist eine Einwirkung.
- **Ständige Lasten** alle mit 1.35 oder alle mit 0.80. Eine veränderliche,
  die entlastet, fällt weg.
- **Die Querschnittsanalyse** nimmt aus dem Balkensystem für die Spannung
  die häufigen und für die Rissbreite die quasi-ständigen Kombinationen.
- **Nicht dabei:** Kippen und Abheben mit 1.10/0.90, Erdbeben, Anprall,
  Brand, Strassen- und Bahnlasten, die Abminderung über mehrere Geschosse,
  die Umhüllende in Decke und Mauerwerk. Erd- und Wasserdruck gehen über
  «eigene Beiwerte»; das Balkensystem analytisch bleibt von Hand.

---

## Vier zu günstige Stellen (2026-12-22)

Vom Benutzer am 2026-12-22 freigegeben («ja, korrigiere zuerst die zu
günstigen Stellen, dann der Plan»), je ein eigener Commit:

- **Bemessungswerte** für sprödes Versagen, Querkraft ohne Bügel und
  Schubwände, gleich, wie Biegung und Normalkraft rechnen.
- **Platte mit Bügeln:** die Längszugkraft aus der Querkraft (SIA 262:2025,
  4.3.3.4.11) zählt bei Biegung und Normalkraft mit.
- **Durchbiegung der Platte:** das Grössere aus (103) und (104).
- **Durchbiegung im Balkensystem:** gemessen von Lager zu Lager.

Danach der Plan für Kombinationen, die sich aus den ψ selbst bilden, und
der für die Verbindungen.

---

## Stützmauer (2026-12-22)

Vom Benutzer am 2026-12-22 als Plan freigegeben, in drei Teilen mit je
eigenem Commit: die Winkelstützmauer am Baugrund, ihre Bewehrung, die
Schwergewichtsmauer.

- **Keine Kombinationen von Hand:** die App bildet sie selbst.
- **Der Erddruck auf eine gedachte lotrechte Ebene** am hinteren Ende der
  Fussplatte, parallel zum Gelände; der Boden davor ist Gewicht. Das Buch
  (Kap. 9.3.17) nimmt eine schräge Ebene.
- **Zwei Erddrücke:** aktiv für die Standsicherheit, erhöht aktiv für den
  Gebrauch und die Bewehrung (SIA 267, 12.4.3.2 und 12.4.3.3); beide
  umstellbar.
- **Beiwerte** nach SIA 260, Tabelle 1, und SIA 267, 12.5.2.4: Erddruck
  1.35, Gewicht 1.35 oder 1.0, beim Kippen 0.9. Die veränderliche Auflast
  über der Fussplatte zählt nur, wo sie schadet.
- **Der Erdwiderstand vor dem Fuss** zählt nur auf Wunsch, durch 1.4.
- **Grundbruch und Setzung** gebunden wie beim Streifenfundament.
- **Schwergewichtsmauer:** unbewehrt, Rückseite geneigt möglich, der
  Erddruck direkt auf der Rückseite; in der Mauer Pressung, Klaffen der
  Fuge und Abscheren, wo die Norm schweigt «nach Vorgabe».
- **Nicht dabei:** Geländebruch, Anker, Zahn, Erdbeben, abgestufte
  Bewehrung, Ausbildung der Ecke ([[TODO]]).

---

## Schnee und Wind (2026-12-22)

Vom Benutzer am 2026-12-22 als Plan freigegeben, in drei Teilen mit je
eigenem Commit: Schnee, Wind, Verbindung mit Balkensystem und Decke.

- **Die Karten** der Anhänge D und E kommen nicht ins Werkzeug; der
  Benutzer liest den Zuschlag und den Staudruck dort ab.
- **Kein Nachweis:** die App liefert charakteristische Lasten und die ψ.
- **Wind, Gebäudeform:** die nächste Tabelle des Anhangs C nach h : b : d
  ist ein Vorschlag, beide Verhältnisse stehen da, eine andere ist
  wählbar; zwischen Tabellen wird nicht umgerechnet.
- **Zuerst nur geschlossene Gebäude,** Tabellen 31 bis 41 – ohne Sheddach,
  offene Hallen, Vordächer, Hochhäuser, Brücken und Fachwerke.
- **c_red** ist aus Figur 9 abgelesen, und die Herleitung sagt es;
  **c_d = 1.0,** wo 6.3.5 es erlaubt, sonst eine Eingabe.
- **Verbindung:** die Last wählt Eintrag, Fläche und im Balkensystem die
  Einflussbreite; der Kern rechnet die Zahl, und sie zieht nach. Schnee
  lotrecht je Meter Grundriss, Wind senkrecht zum Stab. Nur gleichmässige
  Lasten; das Dreieck am Höhensprung gibt man von Hand als Trapez ein.
  Lastfälle und Kombinationen bleiben von Hand.
- **Nutzlasten nach Kategorie** gehören nicht dazu ([[TODO]]).

---

## Balkensystem analytisch (2026-12-17)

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

---

## Herleitung und Bericht in vier Sprachen (2026-12-17)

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

---

## Oberfläche in vier Sprachen (2026-12-12)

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

---

## Gerüst der Sprachen und Lexikon (2026-12-12)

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

---

## Umbau (2026-12-10)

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

---

## Eine App, Datenfassungen, erlaubte Downloads (2026-12-04)

Vom Benutzer am 2026-12-04 freigegeben, mit den Empfehlungen: die Seite im
Netz nur bei einer Freigabe (Zweig `freigabe`), GitHub Actions nur für
Freigaben, auf Englisch nur Startseite, «KI-Agenten» und Übersicht der
Bibliothek, und zuerst Datenfassungen, Freigabe und App, danach die
Sprachen. Ausserdem gilt, was der Plan «selbst festgelegt» nennt, unter
anderem: Dezimalpunkt in jeder Sprache, die deutsche Fassung ist
massgebend, Schlüssel in der Datei bleiben deutsch, Updates zu Beginn
«nur melden», vorerst ohne Signatur, der Haftungsausschluss sagt weiter
«Prototyp».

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

---

## Wünsche vom 2026-11-20

Sechzehn Wünsche des Benutzers, geplant am 2026-11-20: kleines Sichtbares
zuerst, ein Commit je Punkt. Seine Entscheidungen: Sandbox in jedem Projekt
und in jeder App ausser Materialien; «Öffnen» ersetzt alles oder fügt hinzu;
offline nach dem ersten Besuch; MCP mit Projektdateien; Erdbeben mit
Kräften je Geschoss und Wand, ohne Verbindung ins Balkensystem.
