# Umbau

Aufräumen im Code. Kein Punkt ändert ein Ergebnis; angefasst wird einer,
wenn an der Stelle ohnehin gearbeitet wird. Erledigtes steht in
[[Entwicklung]].

## Sprachen

- [ ] Eine Normstelle als Wert in einem Satz (`{referenz}`) braucht
      `normstelle(…)`; die Probe findet sie in 8.5

- [ ] Der Werteabdruck weicht schon vor Schritt 8 in den Legenden
      der Zeichnungen ab (Pfahl, Geschosse; `voll.json` 33 Stellen),
      nicht in Zahlen: nachsehen, ob ein Übergang oder ein neuer
      Abdruck fehlt

- [ ] Noch deutsch ausserhalb der Herleitung, von den Helfern gefunden:
      f-Strings in Meldungen von `projekt/aufbau/querschnittsanalyse.py`
      (403–436, 501), `aufbau/kern.py` (618, 636, 637), `aufbau/faelle.py:45`,
      `staebe.py` (307, 314), `grundbruch.py:188`. `nachweis/querkraft.py`
      mit `Zugseite.value`: behoben in 8.8, ein Satz je Seite

- [ ] `werkzeug/sprache_umschreiben.py` setzt T(…) auch um
  Typverweise, assert-Meldungen und Schlüssel, verdoppelt Klammern in
  Texten, die später `.format` füllt, und übersieht eine lokale
  Variable `T` – nachbessern

- [ ] Das PDF selbst je Sprache bauen: auf diesem Rechner ist keine
      TeX-Maschine; babel je Sprache steht bereit

- [ ] Die Probe erkennt ein einzelnes kleingeschriebenes deutsches Wort
      ohne Umlaut noch immer nicht («gerechnet»): mit Leerzeichen nur über
      `KURZE_WOERTER`. Ein Wörterbuch oder eine Liste der Schlüssel der
      Schalter, die die Probe auslässt, wäre der nächste Schritt

- [ ] Französisch: im Markdown des Berichts und in der Konsole steht
      «**Hypothèse:**» ohne schmales Leerzeichen vor «:» (`_hinweis` in
      `bericht/markdown.py` und `bericht/konsole.py` setzen den
      Doppelpunkt selbst, ohne die Sprache zu kennen); im PDF setzt babel
      es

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

- [ ] `starter.sprache_merken`: die Meldung zu einer unbekannten Sprache
      ist ein f-String (sieht nur, wer die Schnittstelle falsch ruft)

- [ ] Einzelne Wörter, die der Zähler nicht als Ort meldete und die darum
      noch deutsch eingesetzt werden: «schlaff» (Spannglied),
      «charakteristisch» (`gesetzwahl.py`), «T-Balken», «Doppel-T»
      (`querschnitt/vorlagen.py`), «links»/«rechts», «verschieben und
      drehen», «{verband}» im Mauerwerk, «{mit}» im Fachwerkmodell,
      «Bauwerksklasse II und Zone 3a» im Erdbeben; «{n}. Lage
      {art.beschriftung}» gibt en «layer 1 Basic reinforcement» mit
      grossem Wort mitten im Satz

- [ ] Nachlese (gefunden beim Rundgang auf Französisch, 2026-12-14): am
      Ausgang stehen noch rund 3400 Texte der Oberfläche deutsch –
      `katalog` 700, `rechnen jeder nachweis` 2300 (`tests/sprachprobe.json`).
      Ohne Vorlage blieben etwa die Erklärungen der Schalter in
      `mauerwerk/modell.py` und `decke/modell.py`, die Hilfetafeln in
      `pfahl/hilfe.py`, die Hinweise der Felder in `erdbeben/ersatzkraft.py`
      und `geotechnik/setzung.py` («Dicke der #» als gewöhnlicher Text),
      `spannungsanalyse/art.py` («Aus N und M»), `querschnitt/bauweise.py`
      und `stabwerk/system.py` («Kein Stab – …»). Ziel: «oberflaeche» null

- [ ] Funde der Helfer: «Knoten» als Werkzeug braucht einen Zusammenhang
      `werkzeug` (heute übersetzt Mehrzahl); die Lagerarten und Zugseiten
      haben im Katalog keine übersetzte Beschriftung – die Seite hält
      eigene Tafeln (`LAGERARTEN`, `SEITEN` in `bs_eigenschaften.js`,
      `RAND` in `plattenkapitel.js`), die besser aus dem Kern kämen;
      `_{Riss}` in `spannungsbild.js`; «Die Suche brach ab: {fehler}»
      setzt `fehler.message` aus `fw_suche.js` ein, deutsch; «{art}
      hinzufügen» gibt en «Add Concrete» mit grossem Wort

- [ ] Gespeichert und darum in der Sprache von damals: der letzte
      Fehler beim Fragen von GitHub (`Gemerkt.fehler`) und der Grund,
      warum eine Fassung ein neues Paket braucht (`unpassend.grund`) –
      beide als Text, also deutsch. Statt Text Schlüssel und Werte
      speichern, wenn es stört

- [ ] Deutsch bleiben die Namen im Inneren der Beispiele, die Einträge
      und Lastfälle, die ein Beispiel anlegt («Decke über EG», «Feld»,
      «Wand 230», «P1 – GZT»): sie stehen danach im Projekt wie
      eigene Namen. Übersetzen hiesse je Beispiel `name=T(…)` und ein
      `auf` beim Laden – rund 400 Namen. Den Benutzer fragen

- [ ] Die Produktnamen von ZEUS («Kreuz», «Doppelkreuz», «H-Kreuz»)
      sind jetzt übersetzt, «ZEUS Croix 470 × 470 mm» – prüfen, ob der
      Hersteller sie in Französisch und Italienisch so nennt; sonst
      als Eigennamen deutsch lassen

- [ ] Beim Prüfen gesehen: die Querdehnungszahl ν_c eines eigenen Betons
      nimmt 0.7; unter 0.5 verlangt sie die Mechanik, keine Norm. Nicht
      geändert: eine neue Grenze ist eine neue Regel. (`k_c` geht seit
      2026-12-22 bis 1.)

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

---

## Phase 7 – Programm je System

- [ ] **Das Zip für Updates wächst mit dem Code:** 6.6 MB am 2026-12-04, gut
  10 MB am 2026-12-18; die Grenze in `tests/test_paket.py` steht seither auf
  15 MB (Pyodide allein hätte gut 13). Ein Viertel davon ist
  `web/kern/quellen.json` (2.8 MB gepackt): es trägt die Quellen unter
  `opencivil/` ein zweites Mal, für das Pyodide der App «Python». Der Server
  des Programms könnte die Datei aus `opencivil/` selbst liefern, mit
  derselben Funktion der Brücke und derselben Marke – dann käme sie nicht
  mehr ins Zip.

---

## Einzelnes

- [ ] Kurzform hinter dem Auge: weitere Nachweise kennzeichnen. Heute die
      Platte – Biegung bei N = 0, Querkraft mit und ohne Bügel – und seit
      2026-11-18 die Querkraft im Bohrpfahl (Wendel, Druckdiagonalen, das
      Minimum im Erfüllungsgrad). Der Mikropfahl bleibt ohne: sein
      Widerstand ist schon zwei kurze Zeilen. Welche weiter, entscheidet der
      Benutzer.

- [ ] **Kriechzahl bei hoher Spannung.** Über 0.4·f_cm kriecht der Beton
      stärker, und die Norm erhöht φ (SIA 262:2025, 3.1.2.6.3, (14)). φ ist
      eine Eingabe; das Werkzeug prüft das nicht. Zur Kenntnis.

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

---

## Umbau: Befunde der Strukturdurchsicht vom 2026-11-19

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

---

## Umbau: Befunde der Strukturdurchsicht vom 2026-11-15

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

---

## Umbau: Befunde der Strukturdurchsicht vom 2026-10-25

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

---

## Umbau: liegen geblieben bei der Durchsicht vom 2026-10-18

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

---

## Umbau: Befunde der Durchsicht vom 2026-10-16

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

---

## Umbau: Befunde der Strukturdurchsicht (2026-10-12)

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

---

## Offene Normfragen — deine Fragen, unbeantwortet

- [ ] **Die Handrechnung als Rechenart im Löser.** Bei der Stahlspannung
      rechnet «Handrechnung» wie die Resistenzlinie aus Handrechnung
      (Knicken und Analysen bieten sie seit 2026-10-12 nicht mehr an):
      Spannungsblock, gedrückter Stahl weggelassen, je Seite eine Lage im
      Schwerpunkt, der Beton auch dort gezählt, wo der Stahl liegt. Nach
      Vorgabe: den Block lässt SIA 262:2025, 4.2.1.5 für den Bruch zu,
      Spannungen rechnet 4.1.4.1.4 ungerissen linear elastisch und gerissen
      ohne Zug im Beton – dort ist er ein Modell, keine Normregel. Das Druckplateau `f_y,druck` des Stahls
      im Löser deckt 4.2.2.2: Figur 16 gilt für Zug und Druck.

- [ ] Die Querschnittsanalyse nennt ihre Widerstände in vier Dateien fest
      «Rd», auch wenn sie charakteristisch oder gemischt rechnet:
      `schiefe_biegung.py`, `richtungsnachweise.py`, `qa_kennzahlen.py`,
      `schubwandnachweis.py`. Die Platte nennt sie nach der Wahl.

---

## Noch nicht gebaut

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
