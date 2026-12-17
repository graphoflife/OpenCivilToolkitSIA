# Die Sätze aus opencivil/erdbeben/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Richtung": "Direzione",
    "0.5 nach Vorgabe – verlangt ist eine mittlere Steifigkeit bis zum Fliessbeginn":
        (
            "0.5 per impostazione – è richiesta [Steifigkeit:un] media fino all’inizio dello "
            "snervamento"),
    "5 bis 20 m Lockergestein wie C oder D über steiferem Grund":
        "da 5 a 20 m di terreno sciolto come C o D su un substrato più rigido",
    "Angaben zum Gebäude": "Dati [Gebäude:del]",
    "Anteil der ungerissenen Biegesteifigkeit": "Quota [Biegesteifigkeit:del] non fessurata",
    "Aufriss regelmässig": "Regolare in altezza",
    "Auslenkung des Dachs, die Gewichte waagrecht in {r} auf den Kern":
        "[Verschiebung:Sg] della copertura, i pesi agenti orizzontalmente in {r} [Kern:sul]",
    "Beiwert der Nutzlast, quasi-ständig": "Coefficiente [Nutzlast:del], quasi permanente",
    "Erfüllungsgrad Ersatzkraftverfahren in {r}":
        "[Erfüllungsgrad:Sg] [Ersatzkraftverfahren:del] in {r}",
    "Erfüllungsgrad Regelmässigkeit": "[Erfüllungsgrad:Sg] della regolarità",
    "Ersatzkraft in {r}": "[Ersatzkraft:Sg] in {r}",
    "Ersatzkraft in {r} mit q = 1.0": "[Ersatzkraft:Sg] in {r} con q = 1.0",
    "Ersatzkraftverfahren": "[Ersatzkraftverfahren:Sg]",
    "Ersatzkraftverfahren – {gebaeude.name}": "[Ersatzkraftverfahren:Sg] – {gebaeude.name}",
    "Ersatzkräfte": "[Ersatzkraft:Pl]",
    "Fels, darüber höchstens 5 m Lockergestein":
        "Roccia, con al massimo 5 m di terreno sciolto sopra",
    "Gewichte der Geschosse": "Pesi [Geschoss:dei]",
    "Grenze der Grundschwingzeit": "Limite [Grundschwingzeit:del]",
    "Grundriss regelmässig": "Regolare in [Grundriss:sg]",
    "Grundschwingzeit": "[Grundschwingzeit:Sg]",
    "Grundschwingzeit in {r}": "[Grundschwingzeit:Sg] in {r}",
    "Grundschwingzeit in {r}, von Hand": "[Grundschwingzeit:Sg] in {r}, a mano",
    "Höhe des Geschosses": "Altezza [Geschoss:del]",
    (
        "In {richtungen} ist q grösser als {q}, das Tragwerk also duktil bemessen (SIA 262:2025, "
        "4.3.9.3, Tabelle 15). Für schlanke Tragwände (h_w/l_w > 2) gilt dann 4.3.9.4: das Moment "
        "linear zwischen Fuss und Kopf, die Querkraft vergrössert für Überfestigkeit und höhere "
        "Eigenformen (95) – hier nicht gerechnet."):
        (
            "In {richtungen} q è maggiore di {q}, [Tragwerk:il] è quindi dimensionata in modo "
            "duttile (SIA 262:2025, 4.3.9.3, tabella 15). Per [Wand:pl] portanti snelle (h_w/l_w >"
            " 2) vale allora 4.3.9.4: [Moment:il] lineare tra piede e testa, [Querkraft:il] "
            "aumentata per la sovraresistenza e i modi propri superiori (95) – qui non calcolato."),
    "Kern": "[Kern:Sg]",
    "Kippmoment am Fuss in {r} mit q = 1.0": "[Moment:Sg] ribaltante al piede in {r} con q = 1.0",
    (
        "Nicht gerechnet: die Torsion (16.5.2.7), die vertikale Komponente (16.5.4) und sekundäre "
        "Bauteile (16.7)."):
        (
            "Non calcolati: [Torsion:il] (16.5.2.7), la componente verticale (16.5.4) e "
            "[Bauteil:i] secondari (16.7)."),
    "Nutzlast des Geschosses": "[Nutzlast:Sg] [Geschoss:del]",
    "Polygone": "Poligoni",
    "Querschnittsanalyse «{self_gebaeude_kerne_g}»":
        "[Querschnittsanalyse:Sg] «{self_gebaeude_kerne_g}»",
    "Regelmässigkeit": "Regolarità",
    "Richtung {r}": "Direzione {r}",
    "Steifigkeit und Masse sind in zwei rechtwinkligen Richtungen etwa symmetrisch verteilt":
        (
            "[Steifigkeit:Il] e la massa sono distribuite in modo circa simmetrico in due "
            "direzioni ortogonali"),
    "Ständige Last des Geschosses": "[Last:Sg] permanente [Geschoss:del]",
    (
        "T₁ = 2·√u: u ist die Auslenkung des Dachs, wenn die Gewichte der Geschosse waagrecht auf "
        "den Kern wirken (40)"):
        (
            "T₁ = 2·√u: u è [Verschiebung:il] della copertura quando i pesi [Geschoss:dei] "
            "agiscono orizzontalmente [Kern:sul] (40)"),
    "T₁ je Richtung selbst angeben, etwa nach Rayleigh (16.5.2.3)":
        "Indicare T₁ per ogni direzione, ad es. secondo Rayleigh (16.5.2.3)",
    "Verhaltensbeiwert": "[Verhaltensbeiwert:Sg]",
    "Verhaltensbeiwert in {r}": "[Verhaltensbeiwert:Sg] in {r}",
    "Wohn- und Büroflächen 0.3; Versammlung und Verkauf 0.6; Lager 0.8; Dächer 0":
        "Superfici residenziali e uffici 0.3; riunione e vendita 0.6; depositi 0.8; tetti 0",
    "Wohn-, Büro- und Gewerbebauten, Industrie, Parkhäuser – alle übrigen Bauwerke":
        (
            "[Gebäude:Pl] residenziali, per uffici e commerciali, industria, autosilo – tutte le "
            "altre [Bauwerk:pl]"),
    "Zone {s.zone.value}, Baugrund {s.baugrund.value}, BWK {s.bauwerksklasse.value}":
        (
            "Zona {s.zone.value}, [Baugrundklasse:sg] {s.baugrund.value}, [Bauwerksklasse:sg] "
            "{s.bauwerksklasse.value}"),
    "Zone {self.value}: a_gd = {self.a_gd:.1f} m/s²":
        "Zona {self.value}: a_gd = {self.a_gd:.1f} m/s²",
    "aus dem Kern": "[Kern:dal]",
    "das Gewicht nimmt nach oben zu, in {namen} (16.5.1.4)":
        "il peso aumenta verso l’alto, in {namen} (16.5.1.4)",
    "den Kern": "[Kern:il]",
    "der Grundriss ist nicht regelmässig (16.5.1.3)": "[Grundriss:il] non è regolare (16.5.1.3)",
    "des Kerns «{daten.analyse}»": "[Kern:del] «{daten.analyse}»",
    "dichter bis mitteldichter Kies oder Sand, steifer Ton – mächtig":
        "ghiaia o sabbia da densa a mediamente densa, argilla rigida – di forte spessore",
    "die Decken sind in ihrer Ebene viel steifer als Wände und Stützen waagrecht":
        (
            "[Decke:i] sono, nella propria giacitura, molto più rigidi [Wand:dei] e [Stütze:dei] "
            "in orizzontale"),
    "grössere Gebäude, viele Personen, Schulen, Spitäler ohne lebenswichtige Aufgabe":
        "[Gebäude:pl] più grandi, molte persone, scuole, ospedali senza funzione vitale",
    (
        "jede Wand, jeder Kern und Rahmen, der waagrechte Kräfte trägt, läuft ohne Unterbruch vom "
        "Fundament bis oben"):
        (
            "ogni [Wand:sg], [Kern:sg] e [Rahmen:sg] che porta forze orizzontali prosegue senza "
            "interruzione [Fundament:dal] fino in cima"),
    "lebenswichtige Infrastruktur: Akutspitäler, Feuerwehr, Versorgung":
        "infrastrutture vitali: ospedali per cure acute, pompieri, approvvigionamento",
    "lockere bis mitteldichte oder weiche bis steife Ablagerungen":
        "depositi da sciolti a mediamente densi o da teneri a rigidi",
    "nicht zulässig – Antwortspektrenverfahren (16.5.3.1)":
        "non ammesso – [Verfahren:sg] dello spettro di risposta (16.5.3.1)",
    "sehr dichter Kies oder Sand, sehr steifer Ton – einige zehn Meter mächtig":
        "ghiaia o sabbia molto densa, argilla molto rigida – spessore di alcune decine di metri",
    "von Decke zu Decke, das unterste ab der Einspannung":
        "da [Decke:sg] a [Decke:sg], il più basso [Einspannung:dal]",
    "was mit seiner Decke schwingt: Decke, halbe Wände darüber und darunter, Ausbau":
        (
            "ciò che vibra con il proprio [Decke:sg]: [Decke:il], metà [Wand:dei] sopra e sotto, "
            "finiture"),
    "{_was_kurz} von Teil {t.nummer} {wo}": "{_was_kurz} della parte {t.nummer} {wo}",
    (
        "Je Teil des Kerns am Fuss in {r} – nach seinem Anteil an der Biegesteifigkeit; E_cm und "
        "η_EI gelten für alle gleich ({NACH_VORGABE})"):
        (
            "Per ogni parte [Kern:del] alla base in {r} – secondo la sua quota "
            "[Biegesteifigkeit:del]; E_cm e η_EI valgono uguali per tutte ({NACH_VORGABE})"),
    (
        "Kräfte je Geschoss in {r} – V und M: Querkraft und Moment unter dem Geschoss, auf der "
        "Höhe der Decke darunter"):
        (
            "Forze per [Geschoss:sg] in {r} – V e M: [Querkraft:sg] e [Moment:sg] sotto "
            "[Geschoss:il], alla quota [Decke:del] sottostante"),
    (
        "Stahlbeton nicht duktil: 1.5 mit Betonstahl A, 2.0 mit B oder C (SIA 262:2025, Tab. 14); "
        "duktil: 3.0 mit B, 4.0 mit C (Tab. 15). Stahlbau: SIA 263:2013, 4.9.1"):
        (
            "[Stahlbeton:Sg] non duttile: 1.5 con [Betonstahl:sg] A, 2.0 con B o C (SIA 262:2025, "
            "tab. 14); duttile: 3.0 con B, 4.0 con C (tab. 15). Costruzioni in acciaio: SIA "
            "263:2013, 4.9.1"),
    (
        "Steifigkeit, Widerstand und Masse der Geschosse bleiben nach oben gleich oder nehmen "
        "allmählich ab, ohne Sprung – Untergeschosse ausgenommen. Nimmt das Gewicht nach oben zu, "
        "sagt es die Rechnung selbst"):
        (
            "[Steifigkeit:Sg], [Widerstand:sg] e massa [Geschoss:dei] restano costanti verso "
            "l’alto o diminuiscono gradualmente, senza salti – esclusi i [Geschoss:pl] interrati. "
            "Se il peso aumenta verso l’alto, lo segnala [Berechnung:il] stesso"),
    (
        "der Grundriss ist kompakt: Einsprünge und Aussparungen messen zusammen höchstens 25 % der"
        " äusseren Abmessung in ihrer Richtung"):
        (
            "[Grundriss:il] è compatta: rientranze e [Aussparung:pl] misurano insieme al massimo "
            "il 25 % della dimensione esterna nella loro direzione"),
    "in {r} ist T₁ > 4·T_C (39)": "in {r} T₁ > 4·T_C (39)",
    "{was}: {gruende}": "{was}: {gruende}",
    "der Aufriss ist nicht regelmässig (16.5.1.4)": "il prospetto non è regolare (16.5.1.4)",
    "{gruende}.": "{gruende}.",
    "Erdbeben: {name}": "[Erdbeben:Sg]: {name}",
    "Abheben und Kippen in {r}, mit q = 1.0": "Sollevamento e ribaltamento in {r}, con q = 1.0",
    (
        "Auslenkung des Dachs aus einem Geschoss – nach dem Arbeitssatz, M aus den Gewichten, a "
        "aus einer Kraft 1 am Dach"):
        (
            "[Verschiebung:Sg] della copertura dovuto a [Geschoss:un] – secondo il principio dei "
            "lavori virtuali, M dai pesi, a da una forza unitaria alla copertura"),
    "Auslenkung des Dachs in {r}": "[Verschiebung:Sg] della copertura in {r}",
    "Auslenkung je Geschoss in {r}, von unten – u: an der Decke darunter, o: an seiner":
        (
            "[Verschiebung:Sg] per [Geschoss:sg] in {r}, dal basso – u: [Decke:al] sottostante, o:"
            " al proprio"),
    "Baugrundklasse {klasse}": "[Baugrundklasse:Sg] {klasse}",
    "Bedeutungsbeiwert": "Fattore d’importanza",
    "Bemessungsspektrum bei T₁ in {r}": "Spettro di [Bemessung:sg] a T₁ in {r}",
    "Bemessungswert der Bodenbeschleunigung": "[Bemessungswert:Sg] dell’accelerazione del suolo",
    "Biegesteifigkeit des Kerns in einem Geschoss":
        "[Biegesteifigkeit:Sg] [Kern:del] in [Geschoss:un]",
    (
        "Biegesteifigkeit des Kerns in {r}, von unten – eine Kraft in {r} biegt ihn um {i}, mit "
        "{zeichen}"):
        (
            "[Biegesteifigkeit:Sg] [Kern:del] in {r}, dal basso – una forza in {r} lo inflette "
            "attorno a {i}, con {zeichen}"),
    "Bodenparameter": "Parametro del suolo",
    (
        "Das Beben wird durch waagrechte Kräfte ersetzt: je Hauptrichtung eine Ersatzkraft aus dem"
        " Bemessungsspektrum bei der Grundschwingzeit, verteilt auf die Geschosse nach Höhe und "
        "Gewicht. Der Kern trägt sie als Kragarm, eingespannt am Fuss, in jedem Geschoss mit "
        "dessen Biegesteifigkeit; getrennte Teile am Fuss je nach ihrem Anteil daran."):
        (
            "[Erdbeben:Il] è sostituito da forze orizzontali: per ogni direzione principale "
            "[Ersatzkraft:un] dallo spettro di [Bemessung:sg] al [Grundschwingzeit:sg], ripartita "
            "sui [Geschoss:pl] secondo altezza e peso. [Kern:Il] le porta come [Kragarm:un], "
            "incastrato al piede, in ogni [Geschoss:sg] con la sua [Biegesteifigkeit:sg]; al "
            "piede, parti separate secondo la loro quota di essa."),
    "Duktil bemessen": "[Bemessung:Sg] duttile",
    "Eckperiode {k}": "Periodo limite {k}",
    "Ein zusammenhängender Teil: seine Trägheitsmomente sind die des Querschnitts.":
        "Una sola parte continua: i suoi [Trägheitsmoment:pl] sono quelli [Querschnitt:del].",
    "Erdbebenzone {zone}": "[Erdbebenzone:Sg] {zone}",
    "Erdbeschleunigung, wie beim Eigengewicht":
        "Accelerazione di gravità, come per [Eigengewicht:il]",
    "Ersatzkraft für Abheben und Kippen": "[Ersatzkraft:Sg] per sollevamento e ribaltamento",
    "Geschosse, von unten": "[Geschoss:Pl], dal basso",
    (
        "Getrennte Teile des Kerns verbinden nur die Decken: jeder biegt sich um seinen eigenen "
        "Schwerpunkt, und ihre Trägheitsmomente werden addiert, ohne Steiner-Anteil zwischen "
        "ihnen. Innerhalb eines Teils bleibt er – seine Wände sind fest verbunden und biegen sich "
        "gemeinsam."):
        (
            "Parti separate [Kern:del] sono collegate solo dai [Decke:pl]: ciascuna si inflette "
            "attorno al proprio [Schwerpunkt:sg] e i loro [Trägheitsmoment:pl] si sommano, senza "
            "termine di Steiner tra di esse. All’interno di una parte esso rimane – le sue "
            "[Wand:pl] sono collegate rigidamente e si inflettono insieme."),
    "Gewicht des Gebäudes": "Peso [Gebäude:del]",
    "Gewicht und Höhe eines Geschosses": "Peso e altezza di [Geschoss:un]",
    "Gilt das Verfahren?": "[Verfahren:Il] è applicabile?",
    (
        "Grund- und Aufriss sind regelmässig, wie angegeben, und das Gewicht nimmt nach oben nicht"
        " zu (16.5.1.3, 16.5.1.4)."):
        (
            "[Grundriss:Il] e il prospetto sono regolari, come indicato, e il peso non aumenta "
            "verso l’alto (16.5.1.3, 16.5.1.4)."),
    "In {r} trägt kein Kern: die Kräfte bleiben ohne Verteilung.":
        "In {r} non porta [Kern:nessun]: le forze restano senza ripartizione.",
    "In {r} trägt kein Kern: ohne Steifigkeit keine Grundschwingzeit und keine Ersatzkraft.":
        (
            "In {r} non porta [Kern:nessun]: senza [Steifigkeit:sg] né [Grundschwingzeit:sg] né "
            "[Ersatzkraft:sg]."),
    "Kern «{analyse}»": "[Kern:Sg] «{analyse}»",
    "Kippmoment am Fuss in {r}": "[Moment:Sg] ribaltante al piede in {r}",
    "Kippmoment für Abheben und Kippen": "[Moment:Sg] ribaltante per sollevamento e ribaltamento",
    "Ordinate des Bemessungsspektrums": "Ordinata dello spettro di [Bemessung:sg]",
    (
        "Teile des Kerns – Fläche und Schwerpunkt in der Zeichnung, die Trägheitsmomente um den "
        "eigenen Schwerpunkt"):
        (
            "Parti [Kern:del] – area e [Schwerpunkt:sg] [Zeichnung:nel], [Trägheitsmoment:i] "
            "attorno al proprio [Schwerpunkt:sg]"),
    "Trägheitsmomente des Kerns, je Teil um seinen Schwerpunkt":
        "[Trägheitsmoment:Pl] [Kern:del], per parte attorno al proprio [Schwerpunkt:sg]",
    "Verteilung auf die Geschosse": "Ripartizione sui [Geschoss:pl]",
    (
        "{n} getrennte Teile – Polygone, die keine Kante teilen: jeder zählt um seinen eigenen "
        "Schwerpunkt."):
        (
            "{n} parti separate – poligoni che non condividono [Kante:nessun]: ciascuna conta "
            "attorno al proprio [Schwerpunkt:sg]."),
}
