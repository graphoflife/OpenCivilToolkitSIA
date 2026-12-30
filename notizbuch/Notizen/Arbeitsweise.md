Wie Claude an diesem Projekt arbeitet. Jede neue Sitzung lädt diese Seite über
`CLAUDE.md` im Repo. Was hier steht, gilt, bis der Benutzer etwas anderes sagt;
eine neue Regel für die Arbeit kommt hierher.

## Sprache

Alles auf Deutsch: Oberfläche, Berichte, Fehlermeldungen, Bezeichner im Code,
Kommentare, Tests und Commit-Meldungen – auch wenn der Benutzer auf Englisch
schreibt. Er hat das zu Beginn ausdrücklich so verlangt; die Sprache seiner
Nachricht sagt nichts über die Sprache der Ausgabe. Fachbegriffe deutsch,
technisches Beiwerk darf englisch bleiben (`Groesse`, `Nachweis` neben
`parse`, `handler`).

### Die Sprachen der Oberfläche (seit 2026-12-12)

Code, Kommentare, Tests, Commits und das Notizbuch bleiben deutsch. Was der
Benutzer im Werkzeug liest – Oberfläche, Meldungen, Herleitung, Bericht,
die Antworten an Claude –, kommt in Deutsch, Englisch, Französisch und
Italienisch:

- **Ein neuer Satz ist eine Vorlage:** im Kern `T("Die Platte {name} ist zu
  dünn.", name=…)`, in der Seite `t('…', {…})`, nie ein f-String und nie
  aus Stücken zusammengesetzt. Auf Deutsch gibt die Vorlage Zeichen für
  Zeichen den Satz. Einen alten Text schreibt
  `python3 werkzeug/sprache_umschreiben.py datei.py:zeile` um.
- **Sätze verbinden, nie kleben:** jede `str`-Methode gibt gewöhnlichen
  Text und verliert die Vorlage – f-String, `join`, `replace`, `+`,
  Slicing, `str(fehler)`. Stattdessen `verbunden(teile, ", ")`,
  `gemeldet(wo, grund)` für «{wo}: {grund}», ein `Ort` mit seinen Stufen,
  `satzanfang`, `eingesetzt`, `meldung_von(fehler)`; die Mehrzahl in der
  Vorlage, `T("{n} {n:Stab|Stäbe}", n=…)`, auch für Verben (`{n:fehlt|
  fehlen}`). `TestKeinSatzImFString` wacht darüber. Eine Wahl kommt nie
  als Wort in einen Satz («Zug {seite}» gäbe «traction unten»): ihre
  `beschriftung`, oder je Stellung ein ganzer Satz. Eine Beschriftung, die
  für sich steht und auch mitten im Satz, ist `beschriftung(T(…))`: dort
  beginnt sie ausser auf Deutsch klein. In der Seite dasselbe:
  ein `t()` mit Werten, nie Stücke; ein fett gesetzter Anfang ist ein
  eigenes `t`.
- **Ein Wort, zwei Bedeutungen:** `T("Feld", zusammenhang="maske")`, in der
  Seite `t('Feld', {}, 'maske')`; in `SAETZE` steht es unter `"Feld|maske"`.
- **Seine Übersetzungen** kommen in `SAETZE` des Teils seines Gebiets,
  `opencivil/core/sprache/{en,fr,it}/saetze/<gebiet>.py`, im selben Commit,
  wo es geht; `python3 werkzeug/sprache_eintragen.py` trägt sie ein.
  Ändert sich ein deutscher Satz, zieht
  `python3 werkzeug/sprache_nachziehen.py` die Übersetzungen mit; sie
  stehen dann unter `ZU_PRUEFEN`, bis jemand sie gelesen hat.
- **Ein Fachbegriff** steht in einer Übersetzung über das Lexikon,
  `[Bewehrung:du]`, nie als Wort. Ein neuer Begriff kommt mit Quelle in
  die `WOERTER` aller vier Sprachen; die Seite [[Lexikon]] zeigt sie.
- **Viele Sätze auf einmal:** `python3 werkzeug/sprache_eintragen.py
  --offen <gebiet>` gibt die offenen als Stapel aus, mit Datei:Zeile; ein
  Helfer füllt `en`, `fr`, `it`, und `sprache_eintragen.py stapel.json`
  trägt nur ein, was die Prüfungen besteht. Weist es ein gewöhnliches Wort
  ab, weil das Lexikon damit einen Begriff meint (moment, angle, volta),
  wird umschrieben. Je Stapel eine Stichprobe aufgelöst lesen
  (`lexikon.aufgeloest`), und was fürs Gegenlesen auffiel, kommt in
  [[Gegenlesen]].
- **Eine Normstelle** bleibt im Code gewöhnlicher Text; wo sie den Kern
  verlässt, wird sie `normstelle(…)`, und ihre Wörter («Tabelle», «Kap.»,
  «nach Vorgabe») kommen aus `NORMSTELLE` in `<sprache>/woerter.py`. Ein
  neues Wort dort in allen drei Sprachen; `TestNormstellen` wacht darüber.
- **Ein Wort in einer Formel** ist `als_text(T("…"))`, mehrere Stücke
  verbindet `formeltext((…))`, nie ein f-String; der Index eines
  Formelzeichens (`N_{Ed,häufig}`) bleibt in jeder Sprache.
- **Die Schrift:** im Englischen “…”, im Französischen «␣…␣» mit schmalem
  festem Leerzeichen, auch vor «:», «;», «!» und «?», im Italienischen
  «…»; der Apostroph ist ’. `tests/test_sprachen.py` prüft es.
- **Die Sperrklinken** (`tests/sprachprobe.json`): wie viel noch deutsch
  ausserhalb einer Vorlage steht, je Modul und je Anfrage am Ausgang, darf
  nur sinken. Gesunken hält man es mit `--uebernehmen` von
  `tests.test_sprachen` und `tests.test_sprachprobe` fest.
- **Unfertige Sprachen** bietet der Schalter nur mit `?sprachen=alle` an
  der Adresse an; fertig (`FERTIG`) ist eine Sprache erst, wenn alles
  übersetzt, nichts mehr zu prüfen und am Ausgang nichts mehr deutsch ist.

## Committen

- Nach **jeder** abgeschlossenen Änderung ein Commit, nicht gesammelt am Ende
  einer Sitzung. Die Commits sind das Rückfallnetz des Benutzers; grosse
  Sammel-Commits nehmen es ihm. Nicht vorher fragen – das ist bewilligt.
- Danach Push nach `origin/main`. Die Seite im Netz kommt aus dem Zweig
  `freigabe` und ändert sich nur mit einer Freigabe (Benutzer, 2026-12-04;
  unten, «Fassung freigeben»); umgestellt hat er am 2026-12-05. Ein Push
  nach `main` veröffentlicht also nichts: was neu ist, sieht man im Netz
  erst mit der nächsten Freigabe, vorher nur auf diesem Rechner.
- Beim Push meldet sich Git mit dem Zugang an, den es in `~/.git-credentials`
  hält (seit 2026-11-22). Das Programm `gh` ist ein Snap und startet in der
  Claude-App nicht, weder in der Shell noch im Terminal der App; die Meldung
  «snap-confine …» beim Push ist darum harmlos. Scheitert der Push an der
  Anmeldung, pusht der Benutzer in einem normalen Terminal: das legt den
  Zugang neu ab.
- Kern und Oberfläche im selben Commit, damit die Seite nie halb steht.
- Commit-Meldungen deutsch, wie die bisherige Geschichte.

Vor jedem Commit:

```bash
python3 -m opencivil.web.bruecke        # Verzeichnis und Versionsmarken der Seite
python3 -m tests.alle                   # alle Tests, verteilt auf die Kerne
python3 -m tests.test_schnappschuss     # Abweichungen lesen – erst dann:
python3 -m tests.test_schnappschuss --uebernehmen
```

Vor jedem Commit alle Tests, nicht nur die der geänderten App (Benutzer,
2026-11-27). `tests.alle` ist dasselbe wie `python3 -m unittest discover
-s tests -t .`, nur auf alle Kerne verteilt: knapp zwei statt sechs
Minuten.

JavaScript hat keinen Bauschritt. Seine Syntax prüft `node --check` über eine
Kopie der Datei mit der Endung `.mjs`.

## Ändert sich, was gespeichert wird

Jede gespeicherte Datei trägt ihre Datenfassung, die Zahl `DATENFASSUNG` in
`opencivil/projekt/datenfassung.py` (Benutzer, 2026-12-04). Eine Datei
jeder älteren geht auf, und keine Zahl darin wird umgedeutet – ausser einer
ohne Nummer, von vor dem 2026-12-04: sie geht nicht mehr auf, und die
Meldung sagt, dass Fassung 1.2 sie noch öffnet (Benutzer, 2026-12-17). Wird
`tests.test_datenfassungen` rot, weil sich die gespeicherte Form geändert
hat – ein Feld neu, weg oder umbenannt, eine Stellung eines Schalters, eine
Einheit –, dann:

1. Mit dem Code von vorher: `python3 werkzeug/werteabdruck.py --schreiben`.
2. Einen Übergang an `UEBERGAENGE` anhängen; die Datenfassung ist die Zahl
   der Übergänge. Er nimmt eine Datei der alten Form, gibt sie in der neuen
   zurück und sagt je Anpassung einen Satz («statt γ_w = 10 kN/m³ ist jetzt
   das Material «Wasser» gewählt»). Was nicht bleibt, wo es stand, nennt
   sein `verbleib`.
3. `python3 werkzeug/werteabdruck.py --vergleichen`: das Archiv rechnet wie
   vorher, ausser wo ein Übergang es sagt.
4. `python3 -m tests.test_datenfassungen --uebernehmen`: friert die neue
   Form ein, legt die Beispiele ins Archiv und hält fest, wie die alten
   Dateien des Archivs aufgehen und was das Öffnen ihnen sagt. Vorher
   lesen, was der Test als geändert meldet.

Auch eine geänderte Bedeutung bei gleicher Form zählt, etwa ein Feld, das
anders gerechnet wird: der Formtest sieht sie nicht, die Datenfassung
steigt trotzdem. Eine andere Vorgabe für ein Feld, das alten Dateien
fehlt, meldet der Test der hochgebrachten Dateien. Skripte der App
«Python» gehören nicht dazu.

Nur der letzte Übergang darf mit dem Code von heute lesen; ein Test wacht
darüber. Liest einer so und kommt ein neuer dazu, den Benutzer fragen, ob
Dateien seiner Datenfassung weiter aufgehen sollen: dann braucht er eigenen
Code für die Form von damals. Für die ohne Nummer entschied er am
2026-12-17: sie gehen nicht mehr auf.

## Veröffentlichung

- Repo: <https://github.com/graphoflife/OpenCivilToolkitSIA>, öffentlich,
  Branch `main`.
- Seite: <https://graphoflife.github.io/OpenCivilToolkitSIA/>. GitHub Pages
  liefert direkt vom Zweig `freigabe` aus dem Wurzelverzeichnis, ohne
  Actions-Bau; nach dem Push des Zweigs dauert es etwa 20 s.
- Dort rechnet Python in Pyodide: die Seite lädt die `.py`-Dateien aus
  `opencivil/` in einem Stück, `web/kern/quellen.json`, das die Brücke
  schreibt. `.nojekyll` bleibt liegen – ohne die Datei machte GitHub aus jeder
  `.md` eine HTML-Seite.
- Keine Rechenlogik in JavaScript, nie: beide Wege, Server und Pyodide, rufen
  `opencivil/web/dienst.py` auf.
- Pyodide liegt im Repo statt auf einem CDN, Pages baut vom Branch statt über
  Actions. So hat es der Benutzer am 2026-09-11 entschieden, nachdem er die
  Alternativen gesehen hatte. Nicht ohne Rückfrage umstellen.
- GitHub Actions nur für Freigaben (Benutzer, 2026-12-04):
  `.github/workflows/freigabe.yml` läuft bei einer Marke `v…` oder
  `probe-…`, sonst nie, und ohne fremde Bausteine – kein `uses:`, nur
  Befehle und die Werkzeuge im Repo. `tests/test_fassung.py` wacht über
  beides.
- Keine fremden Pakete. Was fehlt, wird selbst geschrieben; ein Download
  braucht die ausdrückliche Erlaubnis des Benutzers, Datei für Datei. Was
  er erlaubt hat, steht mit Adresse und Prüfsumme in
  `werkzeug/laufzeit.py`; eine andere Datei dort braucht eine neue
  Erlaubnis.

## Fassung freigeben

Eine Fassung gibt es nur, wenn der Benutzer sie freigibt («Fassung 1.1
freigeben»); vorschlagen darf Claude sie (Benutzer, 2026-12-04). Die Nummer
steht an einer Stelle, `FASSUNG` in `opencivil/fassung.py`: 1.0, 1.1, 1.1.1
und so fort. Sie nennt die zuletzt freigegebene Fassung und bleibt bis zur
nächsten stehen; die Datenfassung kann dazwischen steigen. Freigegeben wird
immer aus `main`.

Die Nummer steigt in kleinen Schritten (Benutzer, 2026-12-21; ersetzt
«bringt `main` Neues, ist es 1.1» vom 2026-12-04): die dritte Zahl auch,
wenn `main` Verbesserungen bringt. Weniger Nachweise und mehr Gewähltes an
den Fundamenten, dazu drei Korrekturen, waren ihm «einfach» 1.4.1 – Claude
hatte 1.5 vorgeschlagen. Die zweite Zahl bleibt für Grösseres, wie die
neuen Apps in 1.3 und 1.4; im Zweifel die kleinere Nummer vorschlagen.

Die Seite kommt aus dem Zweig `freigabe`, nicht aus `main` (seit
2026-12-05): sonst veröffentlichte schon der Push in Schritt 4 die neue
Nummer, bevor der Ablauf sie geprüft hat. So geht eine Freigabe:

1. «Was ist neu» schreiben, aus [[Entwicklung]] seit der letzten Freigabe,
   in einfacher Sprache: `fassungen/1.1.md`, je Sprache ein Abschnitt
   `## Deutsch`, `## English`, `## Français`, `## Italiano`, darin je Satz
   eine Zeile `- …`. GitHub zeigt die Datei wörtlich, darunter je
   Sprache, wie man installiert (`werkzeug/freigabe.py`); die Seite zeigt
   den Abschnitt ihrer Sprache. Dem Benutzer zeigen; weiter erst nach
   seinem Ja.
2. `FASSUNG = "1.1"` setzen.
3. Wie vor jedem Commit, dazu `python3 werkzeug/freigabe.py pruefen v1.1.0`.
4. Commit «Fassung 1.1», die Marke setzen, beides pushen:
   `git tag -a v1.1.0 -m "Fassung 1.1"`, dann
   `git push --atomic origin main v1.1.0`. Die Marke hat immer drei
   Zahlen. Atomar: nimmt GitHub `main` nicht an, etwa weil dort schon
   Neueres liegt, kommt auch die Marke nicht an – sonst gäbe es eine
   Freigabe aus einem Commit, der nie auf `main` landet.
5. Den Ablauf «Freigabe» auf GitHub abwarten. Er prüft die Marke und legt
   die Freigabe als Entwurf an. Dann nimmt sich je ein Rechner Linux,
   Windows, den Mac mit Apple-Chip und den mit Intel vor: alle Tests, das
   Paket seines Systems packen und ausgepackt starten
   (`werkzeug/paket.py`), es zum Entwurf laden. Sind alle grün, kommen die
   Prüfsummen dazu, und die Freigabe ist veröffentlicht: «Was ist neu»,
   die vier Pakete, das Programm als Zip für Updates und `SHA256SUMS`.
   Ohne `gh` fragt man GitHub mit
   `curl -s "https://api.github.com/repos/graphoflife/OpenCivilToolkitSIA/actions/workflows/freigabe.yml/runs?per_page=3"`;
   die Teile eines Laufs nennt `…/actions/runs/<Lauf>/jobs`. Das
   Protokoll liest nur, wer angemeldet ist; was scheitert, steht darum
   als Anmerkung, die jeder liest: `…/check-runs/<Teil>/annotations`.
6. Ist er grün, die Seite nachziehen:
   `git push origin "v1.1.0^{commit}:refs/heads/freigabe"`. Das tut der
   Ablauf nicht selbst: was ein Workflow mit seinem Schlüssel in einen
   Zweig schiebt, baut GitHub Pages nicht neu. Nach etwa 20 s nennt die
   Seite unter «Über» die neue Fassung, und wer sie schon benutzt hat,
   sieht einmal, was neu ist.
7. Scheitert der Ablauf, ist nichts veröffentlicht – es bleibt ein
   Entwurf, den nur sieht, wer am Repo schreibt, und der nächste Lauf
   derselben Marke ersetzt ihn: beheben, die Marke löschen
   (`git push origin :refs/tags/v1.1.0`, `git tag -d v1.1.0`) und neu
   setzen.
   Fand GitHub nur keinen freien Rechner («The job was not acquired by
   Runner»), ist am Code nichts zu beheben, und die Marke bleibt: der
   Benutzer klickt im Lauf auf «Re-run failed jobs». Das wiederholt nur den
   fehlenden Teil; die grünen gelten weiter (2026-12-22). Ohne Anmeldung
   gibt GitHub 60 Anfragen je Stunde: den Lauf höchstens alle drei Minuten
   abfragen.

Den Ablauf ausprobieren, ohne etwas freizugeben: eine Marke `probe-…`,
etwa `probe-2026-12-04`, lässt ihn alles tun ausser der Freigabe. Danach
die Marke wieder löschen.

## Grundsätze des Codes

- Jede Rechnung schreibt ihre Herleitung in LaTeX selbst.
- Jede Regel steht an genau einer Stelle.
- Die Oberfläche rechnet nichts, was in eine Rechnung eingeht.
- Die Zahlen des Benutzers werden nie still umgedeutet.
- Eine Zahl, die dasteht, rundet `fest`, auch über `T("{x:.1f}", …)`; wer das
  Massgebende aus fast gleichen Werten wählt, vergleicht mit `glatt`. Sonst
  entscheidet die letzte Stelle des Rechners, und unter Windows steht etwas
  anderes da als unter Linux (2026-12-26).
- Ein Bruchfeld (Balkensystem analytisch) legt seine Zahl gekürzt ab:
  «0.25» steht danach als «1/4» da, «inf» als «∞» – derselbe Wert, anders
  geschrieben, kein Umdeuten (2026-12-17).
- Alte Speicherstände gehen auf, über die Übergänge ihrer Datenfassung
  (Benutzer, 2026-12-04; ersetzt «Prototyp: alte Speicherstände müssen
  nicht weiter funktionieren» vom 2026-10-11).
- Eine Kennung wird nie wieder vergeben; wer auf eine gelöschte zeigt, sagt
  es am Ort (Benutzer, 2026-11-19).

## Grundsätze der Oberfläche

- Keine Auswahllisten (Dropdowns) – ausser für die Wahl eines Materials
  und eines Eintrags aus dem Projekt, etwa eines Lastfalls oder
  Querschnitts: deren Zahl wächst mit dem Projekt (Benutzer, 2026-10-23).
  Ausdrücklich gewünscht auch für die Vorlage eines Stabquerschnitts im
  Balkensystem, mit ihrem Bild daneben (Benutzer, 2026-10-24).
  Eine feste Wahl ist ein Schalter mit ihren Stellungen (`wahlSchalter`,
  `zweiSchalter`, `wahlBlock` in `bausteine.js`), eine Zahl ein Zahlenfeld.
  Ein Schalter steht nie in einem `label`: ein Klick auf dessen Text löste
  seine erste Stellung aus.
- **Die Bedienung erklärt sich selbst** (Benutzer, 2026-11-19). Wer ein
  Fenster öffnet, soll ohne Hilfe sehen, was eine Wahl bewirkt und was noch
  fehlt:
  - eine Wahl mit Bild, wo Wörter nicht reichen – etwa die Rechenart als
    Spannung über Dehnung;
  - ein unfertiger Zustand ist kein Fehler des Projekts: er sagt am Ort,
    was fehlt («noch keine Querschnittsanalyse gewählt»), und der Rest
    rechnet weiter;
  - nie alte Werte stehen lassen, wenn sich die Wahl geändert hat;
  - eine leere Liste sagt, dass es noch nichts zum Wählen gibt;
  - was 2D und 3D gemeinsam haben, sieht in beiden gleich aus;
  - was nur fehlt, steht grau, auch wo die Rechnung ohne es anhält; rot ist,
    was falsch ist, etwa ein Stahl, wo ein Beton hingehört (Benutzer,
    2026-11-19). Die Grenze: falsch, wo man ändern muss, was dasteht; es
    fehlt, wo man ergänzt. Jede Regel sagt es selbst, `falsch=True` an
    ihrem `ProjektFehler` (Benutzer: «Rot für alle Widersprüche»,
    2026-12-03);
  - eine Meldung nennt Namen, nie interne Kennungen wie 'b9';
  - ohne Einwirkung steht «Keine Einwirkung → kein Nachweis.», nicht
    «erfüllt, ∞».
- Schalter in normaler Schrift, ohne Grossbuchstaben. Auch eine Wahl ja/nein
  ist ein Schalter, kein Häkchen (Benutzer, 2026-11-19).
- In allem, was der Benutzer in der Software liest, steht der Gedankenstrich
  «–», nie «--»; in Kommentaren darf «--» bleiben (Benutzer, 2026-11-19).
- Was ein Feld gegen ein anderes begrenzt, weist schon das Feld ab: α_min
  über α_max, ein schon vergebener Name (Benutzer, 2026-11-19).
- Felder, Gruppen und Zeichen einer Maske kommen aus dem Kern (Benutzer,
  2026-11-19; ersetzt «Das Zeichen bleibt in der Maske» vom 2026-10-16).

## Normstellen

- Die Quellen liegen vollständig vor (Benutzer, 2026-11-14), in
  `/home/stefan/Documents/SIA Normen/`: SIA 262:2025, SIA 267:2013 und das
  Buch von Lang, Huder, Amann und Puzrin, «Bodenmechanik und Grundbau»,
  8. Auflage 2007 – das Buch hinter den Verweisen «Kap. 8.x», «Kap. 9.2.x».
  Eine Normstelle dort nachschlagen, nie eine erfinden. Die beiden SIA-PDFs
  sind Scans: Seiten als Bild lesen, die gedruckte Seitenzahl ist die des
  PDF. Das Buch hat eine Textschicht (`pdftotext`).
- Dazu das Skript «Stahlbeton II, 7.4 Platten» (Kaufmann, ETH Zürich,
  FS 2026), `stahlbeton_ii_7_4_platten_fs2026_autographie.pdf`, mit
  Textschicht: die Gegenprobe für das Durchstanzen (Benutzer, 2026-11-25).
  Wo es von der Norm 2025 abweicht, gilt die Norm. Auch aus ihm kein Satz
  wörtlich.
- Für den Stahlbau SIA 263:2013, `SIA 263_2013 Stahlbau.pdf`, im selben
  Ordner (seit 2026-11-26 im Gebrauch). Ein Scan mit einer Textschicht aus
  der Zeichenerkennung: `pdftotext` findet die Stelle, aber Zahlen und
  Zeichen stimmen dort nicht immer («suIe < 15» statt ε_u/ε_y ≥ 15) –
  jede Zahl am Seitenbild prüfen. Die gedruckte Seitenzahl ist die des PDF.
- Für den Betonstahl alter Bauwerke SIA 269/2:2011, `SIA 269-2_2011
  Erhaltung von Tragwerken Betonbau.pdf`, im selben Ordner (seit 2026-11-27
  im Gebrauch): ein Scan ohne Textschicht, Seiten als Bild lesen. Tabelle 8
  steht auf S. 38; die gedruckte Seitenzahl ist die des PDF. Im Ordner
  liegen auch die übrigen Teile der SIA 269, SIA 260, 261, 264, 265, 266 und
  272.
- **Keine Normtexte in der Software** (Benutzer, 2026-11-13 und 2026-11-14):
  kein Satz aus einer Norm oder dem Buch wörtlich in Code, Oberfläche,
  Bericht, Tests oder Notizbuch, auch nicht als Zitat. Den Inhalt in eigenen
  Worten, dazu Ziffer, Gleichungsnummer, Formel und Zahlen.
- Kein Verifikationsblatt der Normverweise bauen (entschieden am 2026-09-25):
  der Benutzer gleicht lieber mit den Originaltexten ab, als eine Liste
  nachzuschlagen.
- Neue Regeln direkt gegen die Norm prüfen – Konstanten, Formeln,
  `referenz=` – und die Annahmen dazu in [[Annahmen]] herausnehmen
  oder korrigieren.
- Was die Norm nicht regelt und nach Vorgabe eingebaut ist, heisst im Code
  «nach Vorgabe, nicht nachgeschlagen» und steht in [[Annahmen]].

## Entschieden – nicht wieder ansprechen

- **k_σ = E/(400·f) bleibt** (2026-10-11), auch wenn der Anstieg der Parabel
  bei null damit 1.25·E_c,eff ist. Ändern nur, wenn der Benutzer eine
  Normstelle dazu liefert.
- **M und N der Platte gelten je Streifen b**, in kNm und kN; V je Meter
  (2026-10-15 bestätigt). Bei b = 500 mm heisst M_Ed = 50 kNm also
  100 kNm/m. Nicht auf kNm/m umstellen.
- **g = 10 m/s² beim Eigengewicht** (Benutzer, 2026-10-23): Stahlbeton wiegt
  damit 25 kN/m³. Nicht auf 9.81 umstellen.
- **Die Koordinaten des Balkensystems sind Meter** (2026-10-23): neben den
  Feldern im Zeichenfenster steht «m», im Querschnitt «mm».
- **Steifigkeit im Raum** (Benutzer, 2026-11-19): ein E_eq gilt für EA,
  EI_y und EI_z, GI_T behält G_cm; I_T gilt ungerissen. y und z gelten als
  Hauptachsen – ist |I_yz| grösser als 5 % von min(I_y; I_z), sagt es ein
  Hinweis; der Querschnitt wird nicht von selbst auf seine Hauptachsen
  gedreht. Die 5 % bleiben.
- **Die Markierung «aus dem Internet»** (Benutzer, 2026-12-05): unter
  Windows und auf dem Mac nimmt das Programm sie seinem Ordner beim ersten
  Start – erst nachdem der Benutzer die Warnung des Systems bestätigt hat.
  Sonst prüfte das System jede Bibliothek des Python einzeln.

## Berichten und fragen

- In einfacher Sprache, mit einem konkreten Beispiel – wie es vorher aussah,
  wie nachher – und ohne Begriffe aus dem Code vorauszusetzen («Tafel»,
  «Block», «Vorlage», «p.formel»).
- Den eigentlichen Wunsch und das Aufräumen, das eine Durchsicht zusätzlich
  findet, getrennt darstellen und getrennt zur Wahl stellen.
- Abschlussberichte kurz: was sich für den Benutzer ändert, was er entscheiden
  muss (mit Empfehlung) und was er selbst prüfen muss. Einzelheiten nur auf
  Nachfrage oder in den Notizen.
- Warum: Der Benutzer musste bei dichten Fachzusammenfassungen zweimal
  nachfragen.

## Im Browser prüfen

Nach jeder Prüfung im Browser den gespeicherten Projektstand des Benutzers
wiederherstellen. Gesichert wird schon vor einem Neustart des Servers:
`preview_start` öffnet die Seite mit dem Stand des Benutzers, und die legt
ihn mit neuen Feldern gleich wieder ab (2026-11-28, mit `aus_system`).

Ist der Bereich des Browsers neu und hat keine Lasche mehr auf Port 8081,
sichert man über eine leere Seite auf demselben Port: `sicherung-8081` in
`.claude/launch.json` liefert sie, danach erst `pruefen` (2026-12-11).

Ist der Bereich des Browsers verborgen, zeichnet die Seite nicht: ein
geschlossenes Fenster meldet sein «close» erst mit dem nächsten Bild, und
was daran hängt, geschieht nicht. Ein Bildschirmfoto erzwingt ein Bild
(2026-12-04).

Das Programm (`python3 -m opencivil.programm`) nur mit einem leeren
Benutzerordner prüfen: `HOME`, `XDG_STATE_HOME`, `XDG_CONFIG_HOME` und
`XDG_DATA_HOME` im Scratchpad – sonst legte die Seite ihren Arbeitsstand in
die echten Dokumente, und ein Paket trüge sich ins echte Menü und in die
echte Einstellung von Claude ein –, mit `--kein-fenster` und auf Port 8082;
nie mit den Ordnern des Benutzers, nie auf seinem Port 8262 und nie mit
einem Fenster in seinem Chrome. Die Einstellung von Claude für eine Prüfung
erfinden, nie die echte lesen oder kopieren. Es endet von selbst, gut 15 s nachdem die Seite gegangen ist.
Danach den Speicher der Seite auf Port 8082 leeren.

## Wohin welche Notiz gehört

- Was gebaut wurde und warum: [[Entwicklung]], neueste Einträge oben.
- Was zu entscheiden oder zu bauen ist: [[TODO]]. Die Liste bleibt kurz:
  Erledigtes wandert heraus, statt abgehakt stehen zu bleiben (2026-12-22).
- Was nach Vorgabe eingebaut ist: [[Annahmen]]; Aufräumen im Code:
  [[Umbau]]; Fragen zu Übersetzungen: [[Gegenlesen]]; was der Benutzer zu
  einem Plan festlegt: [[Entscheide]].
- Wie Claude arbeitet: hierher.
- Normstellen: in den Code (`referenz=`), nicht ins Notizbuch – der Bericht
  braucht sie auch.
