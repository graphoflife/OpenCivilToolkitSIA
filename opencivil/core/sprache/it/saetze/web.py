# Die Sätze aus opencivil/web/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    " – {urteil}, ": " – {urteil}, ",
    "'{kennung}' ist kein Balkensystem.": "«{kennung}» non è [Balkensystem:un].",
    "'{kennung}' ist kein Fachwerkmodell.": "«{kennung}» non è [Fachwerkmodell:un].",
    "Baustahl – elastisch-plastisch": "[Baustahl:Sg] – elastico-plastico",
    "Bemessungswert {d} oder charakteristischer {k}":
        "[Bemessungswert:Sg] {d} o [charakteristischer Wert:sg] {k}",
    "Beton – Parabel-Rechteck-Beziehung": "[Beton:Sg] – legame parabola-rettangolo",
    "Betonstahl – bilineare Beziehung": "[Betonstahl:Sg] – legame bilineare",
    "Der Anfrage «{name}» {n:fehlt|fehlen} {fehlt}.":
        "Alla richiesta «{name}» {n:manca il campo|mancano i campi} {fehlt}.",
    "Der Einsetzpunkt muss zwei Zahlen haben.": "Il punto di inserimento deve avere due numeri.",
    "Der Wert des Schnitts ist keine Zahl: {wert!r}.":
        "Il valore del sezionamento non è un numero: {wert!r}.",
    "Der äquivalente E-Modul der Platte oder Querschnittsanalyse bei N und M":
        "Il modulo E equivalente [Platte:del] o [Querschnittsanalyse:del] con N e M",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt keine.":
        "La richiesta «{name}» non conosce {fremd} – non ne accetta nessuno.",
    "Die Anfrage «{name}» kennt {fremd} nicht – sie nimmt {namen}.":
        "La richiesta «{name}» non conosce {fremd} – accetta {namen}.",
    "Die Masse einer Vorlage müssen Zahlen sein.":
        "Le dimensioni di [Vorlage:un] devono essere numeri.",
    "Die Stahlfläche der ganzen Linie, von Hand":
        "L’area d’acciaio dell’intera linea, inserita a mano",
    "Drillmoment m_xy": "[Torsionsmoment:Sg] m_xy",
    "E_cm des Betons, den der Querschnitt mitbringt": "E_cm [Beton:del] fornito [Querschnitt:dal]",
    "Ein Balkensystem lässt sich «teilen» oder «umkehren», nicht «{aktion}».":
        (
            "[Balkensystem:Un] può essere «teilen» (diviso) o «umkehren» (invertito), non "
            "«{aktion}»."),
    "Ein Profil dreht sich um {drehungen} Grad.": "[Profil:Un] ruota di {drehungen} gradi.",
    "Ein Punkt zum Teilen hat hier {soll} Zahlen, nicht {ist}.":
        "Qui un punto di suddivisione ha {soll} numeri, non {ist}.",
    "Eine Liste von Einträgen «{liste}» hat ein Projekt nicht.":
        "[Projekt:Un] non ha una lista di [Eintrag:pl] «{liste}».",
    "Einen Fall «{fall}» gibt es in «{teil.eintrag.name}» nicht. Gerechnet sind: {gerechnet}.":
        "In «{teil.eintrag.name}» non c’è nessun caso «{fall}». Casi calcolati: {gerechnet}.",
    "Erforderlicher Biegewiderstand m_xu, unten: m_x + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m_xu, lato inferiore: m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m_yu, unten: m_y + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m_yu, lato inferiore: m_y + |m_xy|",
    "Erforderlicher Biegewiderstand m′_xu, oben: −m_x + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m′_xu, lato superiore: −m_x + |m_xy|",
    "Erforderlicher Biegewiderstand m′_yu, oben: −m_y + |m_xy|":
        "[Biegewiderstand:Sg] richiesta m′_yu, lato superiore: −m_y + |m_xy|",
    "Es halten {wer}.": "Trattengono: {wer}.",
    "Es zählt der Lastfall {lastfall}.": "È determinante [Lastfall:il] {lastfall}.",
    (
        "F = {F} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad F / γ_R = {grad} – "
        "{urteil}."):
        (
            "F = {F} con [Bemessungswert:i] [Widerstand:del], [Erfüllungsgrad:sg] F / γ_R = {grad}"
            " – {urteil}."),
    "Geschnitten wird bei {groessen}, nicht bei '{fest}'.":
        "Il sezionamento si fa a {groessen}, non a «{fest}».",
    (
        "Gezeichnet für Drähte und Stäbe, E_p = {E_p:.0f} N/mm². Litzen steigen mit E_p = "
        "{E_litze:.0f} N/mm² flacher an und fliessen ab ε_pd = {eps_litze:.2f} ‰ statt "
        "{eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."):
        (
            "Tracciato per fili e barre, E_p = {E_p:.0f} N/mm². [Litze:I] hanno una pendenza "
            "minore con E_p = {E_litze:.0f} N/mm² e snervano a partire da ε_pd = {eps_litze:.2f} ‰"
            " invece di {eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4)."),
    "Hauptquerkraft v_0": "[Querkraft:Sg] principale v_0",
    "Holz – linear bis zum Bruch": "[Holz:Sg] – lineare fino [Bruch:al]",
    "In der Anfrage «{name}» muss «{feld.name}» {feld.art.wort} sein, nicht {wert}.":
        "Nella richiesta «{name}», «{feld.name}» deve essere {feld.art.wort}, non {wert}.",
    "Lager längs": "[Auflager:Sg] longitudinale",
    "Lager quer": "[Auflager:Sg] trasversale",
    "Lager quer y": "[Auflager:Sg] trasversale y",
    "Lager quer z": "[Auflager:Sg] trasversale z",
    "Lagerkräfte": "[Auflagerkraft:Pl]",
    "Längs der Linie: fest oder gebettet": "Lungo la linea: fisso o su [Bettung:sg]",
    "Massgebend: {nachweis}, {fall} – {urteil}, ": "Determinante: {nachweis}, {fall} – {urteil}, ",
    "Moment M": "[Moment:Sg] M",
    "Moment M_y": "[Moment:Sg] M_y",
    "Moment M_z": "[Moment:Sg] M_z",
    "Moment m_x": "[Moment:Sg] m_x",
    "Moment m_y": "[Moment:Sg] m_y",
    "Normalkraft N": "[Normalkraft:Sg] N",
    "Ohne Kombination kein Nachweis.": "Senza combinazione, [Nachweis:nessun].",
    "OpenCivilToolkitSIA – Berechnung nach den Normen des SIA":
        "OpenCivilToolkitSIA – [Berechnung:sg] secondo [Norm:i] SIA",
    "Profilblechstahl – elastisch-plastisch": "[Profilblechstahl:Sg] – elastico-plastico",
    (
        "Quer zur Linie, auf der Seite der gestrichelten Faser: fest – der Stab biegt sich nicht "
        "–, oder gebettet"):
        (
            "Trasversalmente alla linea, dal lato della fibra tratteggiata: fisso – [Stab:il] non "
            "si inflette –, o su [Bettung:sg]"),
    "Quer zur Linie, in y des Stabs: fest oder gebettet":
        "Trasversalmente alla linea, in y [Stab:del]: fisso o su [Bettung:sg]",
    "Quer zur Linie, in z des Stabs – zur gestrichelten Faser: fest oder gebettet":
        (
            "Trasversalmente alla linea, in z [Stab:del] – verso la fibra tratteggiata: fisso o su"
            " [Bettung:sg]"),
    "Querkraft V": "[Querkraft:Sg] V",
    "Querkraft V_y": "[Querkraft:Sg] V_y",
    "Querkraft V_z": "[Querkraft:Sg] V_z",
    "Querkraft v_x": "[Querkraft:Sg] v_x",
    "Querkraft v_y": "[Querkraft:Sg] v_y",
    "Spannstahl – bilineare Beziehung": "[Spannstahl:Sg] – legame bilineare",
    "Stäbe ⌀ im Abstand s über die Länge L, verschmiert: L/s · π⌀²/4":
        "Barre ⌀ a distanza s lungo la lunghezza L, distribuite: L/s · π⌀²/4",
    "Torsionsmoment T": "[Torsionsmoment:Sg] T",
    "Um {d}° gegen den Uhrzeigersinn gedreht": "Ruotato di {d}° in senso antiorario",
    "Unbekannte Ziele: {ziele}": "Obiettivi sconosciuti: {ziele}",
    "Verdrehung": "[Verdrehung:Sg]",
    "Verdrehung φ": "[Verdrehung:Sg] φ",
    "Verschiebung": "[Verschiebung:Sg]",
    (
        "Wo das Bauteil plastisch stauchen kann ({referenz}): bei f_c,0,d waagrecht bis ε_cu = "
        "{eps_cu:.2f} ‰."):
        (
            "Dove [Bauteil:il] può accorciarsi plasticamente ({referenz}): orizzontale a f_c,0,d "
            "fino a ε_cu = {eps_cu:.2f} ‰."),
    "Zum Teilen fehlt die Stelle: «stelle», «anteil» oder «punkt».":
        "Per la suddivisione manca la posizione: «stelle», «anteil» o «punkt».",
    "auf Druck elastisch-plastisch": "elastico-plastico a compressione",
    "ein Objekt": "un oggetto",
    "ein Projekt (ein Objekt)": "[Projekt:un] (un oggetto)",
    "ein Text": "un testo",
    "eine Liste, je Eintrag {wort}": "una lista, ogni [Eintrag:sg] {wort}",
    "eine Zahl": "un numero",
    "eine ganze Zahl": "un numero intero",
    "längs": "longitudinale",
    "true oder false": "true o false",
    "vereinfacht (Spannungsblock)": "semplificato ([Spannungsblock:sg])",
    "{grund} → kein Nachweis.": "{grund} → [Nachweis:nessun].",
    "{name} mit ΔR_d = {delta} kN/m": "{name} con ΔR_d = {delta} kN/m",
    "{wer}: {urteil}, {grad}": "{wer}: {urteil}, {grad}",
    "{wo} hat keine Lastfälle.": "{wo} non ha [Lastfall:pl].",
    "«{teil.eintrag.name}» hat keine Bilder je Fall.":
        "«{teil.eintrag.name}» non ha immagini per caso.",
    "η_t = {eta:g}: eine Einwirkung, die nicht stossartig ist":
        "η_t = {eta:g}: [Einwirkung:un] che non è di tipo impulsivo",
    (
        "σ = 0 bis {blockanteil:.2f}·ε_c2d, darüber f_cd. Entspricht der Druckzone {BLOCKANTEIL}·x"
        " der Handrechnung."):
        (
            "σ = 0 fino a {blockanteil:.2f}·ε_c2d, oltre f_cd. Corrisponde [Druckzone:al] "
            "{BLOCKANTEIL}·x [Handrechnung:del]."),
    "⌀ und Teilung": "⌀ e [Teilung:sg]",
    " ({bruch})": " ({bruch})",
    "; in «{name}» ": "; in «{name}» ",
    "Alle Nachweise erfüllt, kleinstes {alpha}.": "Tutte [Nachweis:i] soddisfatte, minimo {alpha}.",
    "Am Schnitt {weg} {V_d}, {V_Rd}.": "[Schnitt:Nel] {weg} {V_d}, {V_Rd}.",
    "An der Stufe von {bereich} kein eigener Schnitt: innerhalb ist kein Platz für ihn.":
        "Al gradino di {bereich} [Schnitt:nessun] propria: all’interno non c’è spazio per essa.",
    "An der Stufe von {bereich} {V_d}, {V_Rd}.": "Al gradino di {bereich} {V_d}, {V_Rd}.",
    "Auf Druck {R_a} und {R_i}, auf Zug {R_a_zug} und {R_i_zug}.":
        "A compressione {R_a} e {R_i}, a trazione {R_a_zug} e {R_i_zug}.",
    "Aus dem Versuch {R_druck} auf Druck und {R_zug} auf Zug.":
        "Dalla prova {R_druck} a compressione e {R_zug} a trazione.",
    "Beton {beton}, Längsbewehrung {stahl}.": "[Beton:Sg] {beton}, [Längsbewehrung:sg] {stahl}.",
    "Blass: Punkte mit anderem N.": "Sbiaditi: punti con un altro N.",
    (
        "Daneben je Richtung die Querkraft V und das Moment M des Kerns, unter jedem Geschoss; der"
        " Kragarm ist unten eingespannt. Angeschrieben ist der Wert am Fuss, M am Fuss ist {M_0}."):
        (
            "Accanto, per ogni direzione, [Querkraft:il] V e [Moment:il] M [Kern:del], sotto ogni "
            "[Geschoss:sg]; [Kragarm:il] è incastrato in basso. È indicato il valore alla base; M "
            "alla base vale {M_0}."),
    (
        "Davon zählen {zaehlen} in (68); die übrigen {nicht}, blass, queren den Schnitt, wo er "
        "nicht zählt (Figur 23a)."):
        (
            "Di questi, {zaehlen} contano in (68); gli altri {nicht}, sbiaditi, attraversano "
            "[Schnitt:il] dove essa non conta (figura 23a)."),
    "Der Zustand der Suche ist nicht lesbar.": "Lo stato della ricerca non è leggibile.",
    (
        "Die Leiste mit den meisten Ankern, längs geschnitten, massstäblich bis auf die Köpfe: "
        "Anker {phi} aus {stahl}, {h_A}."):
        (
            "Il listello con più pioli, tagliato in lunghezza, in scala tranne le teste: pioli "
            "{phi} in {stahl}, {h_A}."),
    (
        "Die Leiste steht in {bereich}, {h} mm dick; rechts seine Stufe, dahinter {h_stufe:.0f} "
        "mm. Von der Stufe bleibt sie c_nom weg."):
        (
            "Il listello si trova in {bereich}, con spessore {h} mm; a destra il suo gradino, "
            "oltre {h_stufe:.0f} mm. Dal gradino resta distante c_nom."),
    (
        "Die Leiste steht in {bereich}, {h} mm dick; seine Stufe liegt weiter draussen. Von der "
        "Stufe bleibt sie c_nom weg."):
        (
            "Il listello si trova in {bereich}, con spessore {h} mm; il suo gradino si trova più "
            "all’esterno. Dal gradino resta distante c_nom."),
    (
        "Die Linie mit den meisten Bügelschenkeln, längs geschnitten, massstäblich bis auf die "
        "Biegungen: Bügelschenkel {phi} aus {stahl}, {h_A}."):
        (
            "La linea con più bracci [Bügel:dei], tagliata in lunghezza, in scala tranne le "
            "piegature: bracci [Bügel:dei] {phi} in {stahl}, {h_A}."),
    (
        "Die Linie steht in {bereich}, {h} mm dick; rechts seine Stufe, dahinter {h_stufe:.0f} mm."
        " Von der Stufe bleibt sie c_nom weg."):
        (
            "La linea si trova in {bereich}, con spessore {h} mm; a destra il suo gradino, oltre "
            "{h_stufe:.0f} mm. Dal gradino resta distante c_nom."),
    (
        "Die Linie steht in {bereich}, {h} mm dick; seine Stufe liegt weiter draussen. Von der "
        "Stufe bleibt sie c_nom weg."):
        (
            "La linea si trova in {bereich}, con spessore {h} mm; il suo gradino si trova più "
            "all’esterno. Dal gradino resta distante c_nom."),
    (
        "Die Linie zeigt {J} über die Tiefe: {formel}. Am Fuss der untersten Schicht noch "
        "{J_fuss}; darunter gilt der Baugrund als unzusammendrückbar."):
        (
            "La linea mostra {J} lungo la profondità: {formel}. Alla base dello strato più "
            "profondo ancora {J_fuss}; al di sotto [Baugrund:il] è considerato incomprimibile."),
    "Die übrigen Nachweise erfüllt, kleinstes {alpha}.":
        "Le altre [Nachweis:pl] soddisfatte, minimo {alpha}.",
    (
        "Durchstanzbewehrung an der Stufe von {bereich}: {name} im Abstand {abstaende} von der "
        "Stufe."):
        (
            "[Durchstanzbewehrung:Sg] al gradino di {bereich}: {name} a distanza {abstaende} dal "
            "gradino."),
    "Durchstanzbewehrung: {name} im Abstand {abstaende} vom Rand der Stütze.":
        "[Durchstanzbewehrung:Sg]: {name} a distanza {abstaende} [Rand:dal] [Stütze:del].",
    "Durchstanzbewehrung: {name} im Abstand {abstaende} vom Rand des Pilzes.":
        "[Durchstanzbewehrung:Sg]: {name} a distanza {abstaende} [Rand:dal] [Stahlpilz:del].",
    (
        "Es trägt nur das Tragglied aus {stahl}, aussen um die Abrostung {dt} verkleinert: "
        "gestrichelt (SIA 267:2013, 9.5.2.4.8)."):
        (
            "Porta solo l’elemento portante in {stahl}, ridotto all’esterno [Abrostung:del] {dt}: "
            "tratteggiato (SIA 267:2013, 9.5.2.4.8)."),
    "Es trägt nur das Tragglied aus {stahl}; ohne Abrostung, {dt}.":
        "Porta solo l’elemento portante in {stahl}; senza [Abrostung:sg], {dt}.",
    (
        "Gestrichelt, so weit sie ins Bild fallen, die Grenzen: neben M und V der Widerstand des "
        "Pfahls mit der Normalkraft in derselben Tiefe, neben p der Erdwiderstand {p_E}."):
        (
            "Tratteggiati, per quanto rientrano nell’immagine, i limiti: accanto a M e V "
            "[Widerstand:il] [Pfahl:del] con [Normalkraft:il] alla stessa profondità, accanto a p "
            "[Erdwiderstand:il] {p_E}."),
    (
        "Gestrichelt, was nicht zählt: weiter als {grenze} von den Ecken grosser Stützen und "
        "entlang von Wänden, und was hinter Aussparungen liegt."):
        (
            "Tratteggiato ciò che non conta: oltre {grenze} [Ecke:dai] di grandi [Stütze:pl] e "
            "lungo [Wand:i], e ciò che si trova dietro [Aussparung:i]."),
    "Getönt die Plattenbereiche mit ihrer Dicke; an der Stütze gilt {d}.":
        "Ombreggiate le zone di [Platte:sg] con il loro spessore; [Stütze:al] vale {d}.",
    "Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr":
        "[Gleitkörper:Sg] secondo Prandtl: {H} sotto [Fundamentsohle:il], {L} accanto ad esso",
    "Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr – gezeichnet für {ohne}":
        (
            "[Gleitkörper:Sg] secondo Prandtl: {H} sotto [Fundamentsohle:il], {L} accanto ad esso "
            "– disegnata per {ohne}"),
    (
        "Hinterlegt, wo sie zählen: von {von} bis {bis} vom Rand der gestützten Fläche – {n} je "
        "Leiste (Gleichung (68))."):
        (
            "Evidenziato dove contano: da {von} a {bis} [Rand:dal] della superficie "
            "d’[Auflager:sg] – {n} per listello (equazione (68))."),
    (
        "Hinterlegt, wo sie zählen: von {von} bis {bis} vom Rand der gestützten Fläche – {n} je "
        "Linie (Gleichung (68))."):
        (
            "Evidenziato dove contano: da {von} a {bis} [Rand:dal] della superficie "
            "d’[Auflager:sg] – {n} per linea (equazione (68))."),
    (
        "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
        "rechts und y nach oben: {wo}. Am Fuss die Nummern seiner getrennten Teile, wo er aus "
        "mehreren besteht."):
        (
            "Per ogni [Geschoss:sg] il suo [Kern:sg] in [Grundriss:sg], ridotto e tutti nella "
            "stessa scala, x verso destra e y verso l’alto: {wo}. Alla base i numeri delle sue "
            "parti separate, dove è composto da più parti."),
    (
        "Je Geschoss sein Kern im Grundriss, verkleinert und alle im selben Massstab, x nach "
        "rechts und y nach oben: «{kern}» in jedem. Am Fuss die Nummern seiner getrennten Teile, "
        "wo er aus mehreren besteht."):
        (
            "Per ogni [Geschoss:sg] il suo [Kern:sg] in [Grundriss:sg], ridotto e tutti nella "
            "stessa scala, x verso destra e y verso l’alto: «{kern}» in ciascuno. Alla base i "
            "numeri delle sue parti separate, dove è composto da più parti."),
    "Leer: die des ersten Falls, «{name}».": "Vuoti: quelli del primo caso, «{name}».",
    "Leer: ohne Fall N = 0.": "Vuoti: senza caso, N = 0.",
    "Links der Stahlpilz {pilz}: an ihm setzen die Bügel an.":
        "A sinistra [Stahlpilz:il] {pilz}: da esso partono [Bügel:i].",
    "Links der Stahlpilz {pilz}: an ihm setzen die Leisten an.":
        "A sinistra [Stahlpilz:il] {pilz}: da esso partono i listelli.",
    "Länge des Fundaments {L}, senkrecht zum Bild.":
        "Lunghezza [Fundament:del] {L}, perpendicolare all’immagine.",
    "Länge des Fundaments {L}, senkrecht zum Schnitt.":
        "Lunghezza [Fundament:del] {L}, perpendicolare [Schnitt:al].",
    (
        "Mantel {R_s} und Fuss {R_b}: {R_a}. Rechts der Achse die Mantelreibung {q_s} je Stück, "
        "unten der Spitzendruck {q_b}."):
        (
            "Fusto {R_s} e piede {R_b}: {R_a}. A destra [Achse:del] [Mantelreibung:il] {q_s} per "
            "tratto, in basso [Spitzendruck:il] {q_b}."),
    "Masse in mm, massstäblich.": "Quote in mm, in scala.",
    "Mit charakteristischen Werten der Festigkeit F = {F}.":
        "Con [charakteristischer Wert:i] [Scherfestigkeit:del] F = {F}.",
    "Nachweisschnitt im Abstand {abstand} um die gestützte Fläche; wirksam {u} mit {k_e}.":
        (
            "[Nachweisschnitt:Sg] a distanza {abstand} attorno alla superficie d’[Auflager:sg]; "
            "efficace {u} con {k_e}."),
    "Nicht alle Nachweise erfüllt, kleinstes {alpha}.":
        "Non tutte [Nachweis:i] soddisfatte, minimo {alpha}.",
    "Nicht gerechnet.": "Non calcolato.",
    "Ohne Bewehrung {vergleich}.": "Senza [Bewehrung:sg] {vergleich}.",
    "Ohne Schicht keine Setzung.": "Senza strato [Setzung:nessun].",
    "Quer, in «{name}» ": "Trasversale, in «{name}» ",
    "Querkraft und Torsion sind nicht nachgewiesen → kein Schubfluss.":
        "[Querkraft:Il] e [Torsion:il] non sono verificate → [Schubfluss:nessun].",
    "Richtung {r}: {vergleich}{urteil}{grad} (39).":
        "Direzione {r}: {vergleich}{urteil}{grad} (39).",
    (
        "Schnitt an der Stufe von {bereich} ({farbe}) im Abstand {abstand} ausserhalb des "
        "Bereichs, mit {d_v} der dünneren Platte."):
        (
            "[Schnitt:Sg] al gradino di {bereich} ({farbe}) a distanza {abstand} all’esterno della"
            " zona, con {d_v} [Platte:del] più sottile."),
    (
        "Schnitt an der Stufe von {bereich} ({farbe}) im Abstand {abstand} innerhalb des Bereichs,"
        " mit {d_v} der dünneren Platte."):
        (
            "[Schnitt:Sg] al gradino di {bereich} ({farbe}) a distanza {abstand} all’interno della"
            " zona, con {d_v} [Platte:del] più sottile."),
    (
        "Schnitt {weg} ({farbe}): der schwächste um die Stütze; jedes Stück zählt mit {k_r_d_v} "
        "seiner Stelle."):
        (
            "[Schnitt:Sg] {weg} ({farbe}): la più debole attorno [Stütze:al]; ogni tratto conta "
            "con {k_r_d_v} della sua posizione."),
    (
        "Stahlpilz: {pilz}. Seine gestützte Fläche reicht bis an die Enden der Stege; der Schnitt "
        "um sie (violett) liegt {abstand} weit aussen. Den Widerstand des Pilzes selbst bestätigt "
        "der Hersteller."):
        (
            "[Stahlpilz:Sg]: {pilz}. La sua superficie d’[Auflager:sg] arriva fino alle estremità "
            "[Steg:dei]; [Schnitt:il] attorno ad essa (viola) si trova {abstand} più all’esterno. "
            "[Widerstand:Il] [Stahlpilz:del] stesso è confermata dal produttore."),
    (
        "Tragsicherheit, mit {E_sd}; der Kopf eingespannt. Die Tiefe z ab Terrain, die Querkraft H"
        " in Richtung von y, das Moment dreht wie H über dem Kopf."):
        (
            "[Tragsicherheit:Sg], con {E_sd}; la testa incastrata. La profondità z sotto la "
            "superficie del terreno, [Querkraft:il] H nella direzione di y, [Moment:il] ruota come"
            " H sopra la testa."),
    (
        "Tragsicherheit, mit {E_sd}; der Kopf frei drehbar. Die Tiefe z ab Terrain, die Querkraft "
        "H in Richtung von y, das Moment dreht wie H über dem Kopf."):
        (
            "[Tragsicherheit:Sg], con {E_sd}; la testa libera di ruotare. La profondità z sotto la"
            " superficie del terreno, [Querkraft:il] H nella direzione di y, [Moment:il] ruota "
            "come H sopra la testa."),
    "Um den Pilz ohne Bewehrung: {V_d}, {V_Rd}.":
        "Attorno [Stahlpilz:al] senza [Bewehrung:sg]: {V_d}, {V_Rd}.",
    "Um die Stütze {V_d}, {V_Rd}.": "Attorno [Stütze:al] {V_d}, {V_Rd}.",
    "Undrainiert: kein Gleitkörper gezeichnet.": "Non drenato: [Gleitkörper:nessun] disegnata.",
    "blau": "blu",
    "braun": "marrone",
    "gehalten": "trattenuto",
    "grün": "verde",
    "keine Einwirkung": "[Einwirkung:nessun]",
    "türkis": "turchese",
    "{S_d}, {F_d}, {M_0} – mit q = 1.0 für Abheben und Kippen (16.5.1.9): {F_d_1}, {M_0_1}.":
        (
            "{S_d}, {F_d}, {M_0} – con q = 1.0 per sollevamento e ribaltamento (16.5.1.9): "
            "{F_d_1}, {M_0_1}."),
    "{geschosse}: {grund}.": "{geschosse}: {grund}.",
    "{gruende} Die Nachweise mit Durchstanzbewehrung sind darum nicht geführt.":
        "{gruende} [Nachweis:I] con [Durchstanzbewehrung:sg] non sono quindi eseguite.",
    (
        "{name}: {N_Ed} · {T_Ed} · {delta_R} – die Kräfte im Verhältnis zueinander, nicht im "
        "Massstab der Längen"):
        (
            "{name}: {N_Ed} · {T_Ed} · {delta_R} – le forze in proporzione tra loro, non nella "
            "scala delle lunghezze"),
    "{raster}; es zählen {zaehlen}.": "{raster}; contano {zaehlen}.",
    "{titel} ({figur})": "{titel} ({figur})",
    "{urteil}: {gruende}.": "{urteil}: {gruende}.",
    "«{kern}» in {geschosse}": "«{kern}» in {geschosse}",
    "Äusserer Schnitt (orange) im Abstand {abstand} um die äussersten Anker: {u}, {V_d}, {V_Rd}.":
        (
            "[Schnitt:Sg] esterna (arancione) a distanza {abstand} attorno ai pioli più esterni: "
            "{u}, {V_d}, {V_Rd}."),
    (
        "Äusserer Schnitt (orange) im Abstand {abstand} um die äussersten Bügelschenkel: {u}, "
        "{V_d}, {V_Rd}."):
        (
            "[Schnitt:Sg] esterna (arancione) a distanza {abstand} attorno ai bracci [Bügel:dei] "
            "più esterni: {u}, {V_d}, {V_Rd}."),
    "normal": "normale",
    "stossartig": "di tipo impulsivo",
    "{erklaerung} η_w = {eta_w:g} ({tabelle}).": "{erklaerung} η_w = {eta_w:g} ({tabelle}).",
    "{erklaerung} – γ_f = {gamma_f:.1f}": "{erklaerung} – γ_f = {gamma_f:.1f}",
    "{stellung}, η_w = {eta_w:g}": "{stellung}, η_w = {eta_w:g}",
    "η_t = {eta:g}: stossartig, {beispiele} ({referenz})":
        "η_t = {eta:g}: di tipo impulsivo, {beispiele} ({referenz})",
    "Schlaff: gerechnet unter der Mitte – dort ist die Setzung am grössten (Kap. 8.10).":
        "Flessibile: calcolato sotto il centro – lì [Setzung:il] è massimo (cap. 8.10).",
    (
        "Starr: gerechnet im Punkt K, {x} längs {L} und {y} längs {B} von einer Ecke – seine "
        "Setzung ist die mittlere des Fundaments (Kap. 8.10, Bild 8.15)."):
        (
            "Rigida: calcolato nel punto K, {x} lungo {L} e {y} lungo {B} da [Ecke:un] – il suo "
            "[Setzung:sg] è [Setzung:il] medio [Fundament:del] (cap. 8.10, figura 8.15)."),
    "Form mit {bezuege}": "Forma con {bezuege}",
    "Verschiebung u_x": "[Verschiebung:Sg] u_x",
    "Verschiebung u_z": "[Verschiebung:Sg] u_z",
    "eine Zahl oder ein Bruch als Text wie «1/3»":
        "un numero o una frazione come testo, ad esempio «1/3»",
    "{wo} hat keine Schichten.": "{wo} non ha strati.",
    "Aussen daran der Wasserdruck.": "All’esterno, la pressione dell’acqua.",
    "Beim Ruhedruck gleitet der Boden nicht – es gibt keinen Gleitkeil.":
        "A riposo [Boden:il] non scivola – non c’è alcun cuneo di [Gleiten:sg].",
    "Bemessungswerte je Meter Wand: {werte}.":
        "[Bemessungswert:I] per metro di [Wand:sg]: {werte}.",
    "Charakteristisch {E_h} und {E_v}, in der Tiefe {z}.":
        "[charakteristischer Wert:I] {E_h} e {E_v}, alla profondità {z}.",
    "Das Wasser {W}, in der Tiefe {z}.": "L’acqua {W}, alla profondità {z}.",
    "Heller der Teil aus der veränderlichen Auflast.":
        "Più chiara: la parte dovuta [Auflast:al] variabile.",
    "Links der Erddruck waagrecht, charakteristisch, in kN/m².":
        "A sinistra, [Erddruck:il] orizzontale, caratteristica, in kN/m².",
    "Links der Erdwiderstand waagrecht, charakteristisch, in kN/m².":
        "A sinistra, [Erdwiderstand:il] orizzontale, caratteristica, in kN/m².",
    "Ausmittig um {e_b} und {e_L}: gerechnet auf {b} und {L}, wo die Last mittig steht.":
        "Eccentrico di {e_b} e {e_L}: calcolato su {b} e {L}, dove [Last:il] è centrato.",
    "Ausmittig um {e_b}: gerechnet auf {b}, wo die Last mittig steht.":
        "Eccentrico di {e_b}: calcolato su {b}, dove [Last:il] è centrato.",
    (
        "Starr: gerechnet im Punkt K, {y} vom Rand des Streifens – seine Setzung ist die mittlere "
        "des Fundaments (Kap. 8.10, Bild 8.15)."):
        (
            "Rigida: calcolato nel punto K, a {y} [Rand:dal] [Fundament:del] nastriforme – il suo "
            "[Setzung:sg] è [Setzung:il] medio [Fundament:del] (cap. 8.10, figura 8.15)."),
    "Streifen, senkrecht zum Bild unendlich lang: Kräfte und Widerstände je Meter.":
        (
            "[Fundament:Sg] nastriforme, infinitamente lunga perpendicolare all’immagine: forze e "
            "[Widerstand:pl] per metro."),
    "Streifen, senkrecht zum Schnitt unendlich lang.":
        "[Fundament:Sg] nastriforme, infinitamente lunga perpendicolare [Schnitt:al].",
    (
        "Auf der Schräge wird weiter geschnitten: im Schnitt kurze Striche an ihr, im Grundriss "
        "zart die weiteren Nachweisschnitte."):
        (
            "Sulla parte inclinata si verificano altre [Schnitt:pl]: [Schnitt:nel] brevi tratti su"
            " di essa, [Grundriss:nel] a tratto sottile le altre [Nachweisschnitt:pl]."),
    (
        "Gestrichelt die Schnitte der Biegung, strichpunktiert die der Querkraft; die Pressung mit"
        " dem Gewicht von Fundament und Auflast."):
        (
            "Tratteggiate [Schnitt:i] per [Biegung:il], a tratto e punto quelle per "
            "[Querkraft:il]; la pressione con il peso [Fundament:del] e [Auflast:del]."),
    "Im Grundriss die Nachweisschnitte des Durchstanzens, der erste d_v/2 um die Stütze.":
        (
            "[Grundriss:Nel] [Nachweisschnitt:i] [Durchstanzen:del], la prima a d_v/2 attorno "
            "[Stütze:al]."),
    "In der Bodenplatte ihr Schnitt, 0.5·d_v innerhalb der Vertiefung, wo die Platte einspringt.":
        (
            "Nella platea la sua [Nachweisschnitt:sg], 0.5·d_v all’interno dell’ispessimento, dove"
            " la platea rientra."),
    "Streifen, senkrecht zum Schnitt unendlich lang: Kräfte und Pressung je Meter.":
        (
            "[Fundament:Sg] continua, infinitamente lunga perpendicolarmente [Schnitt:al]: forze e"
            " pressione per metro."),
    "{name}, {faktor}: {N} – die Resultierende liegt nicht innerhalb der Sohle, keine Pressung.":
        (
            "{name}, {faktor}: {N} – la risultante non sta all’interno [Fundamentsohle:del], "
            "nessuna pressione."),
    "{name}, {faktor}: {N}, {sigma}": "{name}, {faktor}: {N}, {sigma}",
    "Die Stäbe {stab} enden gerade: {l_g} bis vor den Rand fassen {l_bd}.":
        "Le barre {stab} terminano diritte: {l_g} fino [Rand:al] bastano per {l_bd}.",
    "Die Stäbe {stab} sind am Rand aufgebogen und oben weitergeführt, {l_o}; {l_bd}.":
        (
            "Le barre {stab} sono piegate verso l’alto [Rand:al] e proseguite in alto, {l_o}; "
            "{l_bd}."),
    "Die Stäbe {stab} sind am Rand aufgebogen, {l_s}; {l_bd}.":
        "Le barre {stab} sono piegate verso l’alto [Rand:al], {l_s}; {l_bd}.",
    "Charakteristische Schneelasten in kN/m² Grundriss; auf dem Gelände liegen {s_k}.":
        "[Schneelast:Pl] caratteristici in kN/m² in [Grundriss:sg]; sul terreno: {s_k}.",
    "Kragt das Dach aus, kommt an seinem Rand der Überhang dazu: {Q}.":
        "Se [Dach:il] sporge, al suo [Rand:sg] si aggiunge la sporgenza [Schnee:del]: {Q}.",
    (
        "Lastmodell 2: Der Wind hat von einer Seite die Hälfte des Schnees weggetragen. Jedes der "
        "drei Bilder kann massgebend sein."):
        (
            "Schema di [Last:sg] 2: [Wind:il] ha portato via da un lato metà [Schnee:del]. Ognuna "
            "delle tre immagini può essere determinante."),
    "Neben dem höheren Bau liegen {q}, das Dreieck reicht {l_s} weit.":
        "Accanto [Gebäude:al] più alto: {q}, e il triangolo si estende per {l_s}.",
    "Reduktionsbeiwerte {psi_0}, {psi_1} und {psi_2}.":
        "Coefficienti di riduzione {psi_0}, {psi_1} e {psi_2}.",
    "Beiwerte der Tabelle {nummer}: {form}.": "Coefficienti della tabella {nummer}: {form}.",
    "Charakteristische Winddrücke in kN/m², Druck positiv, Sog negativ; der Staudruck ist {q_p}.":
        (
            "Pressioni caratteristiche [Wind:del] in kN/m², pressione positiva, depressione "
            "negativa; [Staudruck:il] è {q_p}."),
    "Kräfte auf das ganze Gebäude: {Q_1} quer, {Q_2} längs, {Q_3} lotrecht.":
        (
            "Forze sull’insieme [Gebäude:del]: {Q_1} trasversale, {Q_2} longitudinale, {Q_3} "
            "verticale."),
    "{fall}: {N}, {T}, {M} – die Resultierende liegt nicht innerhalb der Sohle, keine Pressung.":
        (
            "{fall}: {N}, {T}, {M} – la risultante non si trova entro [Fundamentsohle:il], nessuna"
            " pressione."),
    "{fall}: {N}, {T}, {M}, {e}, {sigma}": "{fall}: {N}, {T}, {M}, {e}, {sigma}",
    (
        "Die Pfeile sind die Gewichte, charakteristisch; unter der Sohle die Pressung mit den "
        "Beiwerten des gewählten Falls und wo ihre Resultierende steht. Alles je Meter Mauer."):
        (
            "I vettori sono i pesi, caratteristici; sotto [Fundamentsohle:il] la pressione con i "
            "coefficienti del caso scelto e il punto in cui agisce la sua risultante. Tutto per "
            "metro di muro."),
    (
        "Gestrichelt die gedachte Ebene am Ende der Fussplatte, rechts daran der Erddruck "
        "waagrecht, charakteristisch, in kN/m²; heller der Teil aus der veränderlichen Auflast."):
        (
            "Tratteggiata, la superficie fittizia all’estremità della soletta di base; alla destra"
            " di essa [Erddruck:il] orizzontale, caratteristica, in kN/m²; più chiara, la parte "
            "dovuta [Auflast:al] variabile."),
    "Kern|sohle": "[Querschnittskern:Sg]",
    "Gewicht ungünstig": "Peso sfavorevole",
    "Gewicht günstig": "Peso favorevole",
    (
        "Bewehrung: Wand hinten {wh}, vorn {wv}; Fussplatte oben {po}, unten {pu}; längs {l} auf "
        "jeder Seite."):
        (
            "[Bewehrung:Sg]: [Wand:sg] dietro {wh}, davanti {wv}; soletta di base in alto {po}, in"
            " basso {pu}; longitudinale {l} su ogni faccia."),
    (
        "An der Rückseite der Erddruck waagrecht, charakteristisch, in kN/m²; heller der Teil aus "
        "der veränderlichen Auflast."):
        (
            "Alla faccia posteriore [Erddruck:il] orizzontale, caratteristica, in kN/m²; più "
            "chiara, la parte dovuta [Auflast:al] variabile."),
    "Unbewehrter Beton, die Betonierfugen: {flaeche}.":
        "[Beton:Sg] non armato, [Betonierfuge:sg] {flaeche}.",
    "γ {gamma:.2f} · ψ₀ {psi_0:.2f} · ψ₁ {psi_1:.2f} · ψ₂ {psi_2:.2f}":
        "γ {gamma:.2f} · ψ₀ {psi_0:.2f} · ψ₁ {psi_1:.2f} · ψ₂ {psi_2:.2f}",
    "γ {sup:.2f} oder {inf:.2f}": "γ {sup:.2f} o {inf:.2f}",
    "Eine Grösse «{groesse}» hat dieses System nicht. Möglich sind: {groessen}.":
        "Questo sistema non ha una grandezza «{groesse}». Sono possibili: {groessen}.",
    "Eine Umhüllende gibt es nur im Balkensystem und im 3D-Balkensystem.":
        "Un inviluppo esiste solo [Balkensystem:nel] e [Balkensystem:nel] 3D.",
    "Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den Schrauben.":
        "[Schraube:Il] più sollecitato lo è in «{name}»: {F}, con {M} nei [Schraube:pl].",
    "Der Hebelarm von der Naht zu den Schrauben ist {z}.":
        "[Hebelarm:Il] tra [Naht:il] e [Schraube:i] è {z}.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben Flansch und Steg reicht sie höchstens {c}"
        " weit."):
        (
            "Evidenziata è l’area che preme: accanto [Flansch:al] e [Steg:al] si estende al "
            "massimo per {c}."),
    "In der Mitte belastet trägt sie {N}.": "Caricata al centro, porta {N}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube trägt das "
        "Knotenblech auf der Breite {b}."):
        (
            "La linea a tratto e punto è [Systemlinie:il]. Presso [Schraube:il] più arretrato, "
            "[Knotenblech:il] porta sulla larghezza {b}."),
    "Am meisten bekommt eine Schraube in «{name}»: {F}.":
        "[Schraube:Un] riceve di più in «{name}»: {F}.",
    "Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.":
        "[Stirnplatte:Il] è larga {b} e sporge di {a} accanto [Steg:al] fino [Schraube:ai].",
    "Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in allen zusammen.":
        (
            "[Steg:Sul] [Träger:del] [Schraube:un] riceve di più in «{name}»: {F}, con {M} in "
            "tutti insieme."),
    (
        "Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in den Schrauben "
        "eines Winkels."):
        (
            "[Bauteil:Sul] portante riceve di più in «{name}»: {F}, con {M} nei [Schraube:pl] di "
            "[Winkelprofil:un]."),
    "Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen zusammen.":
        "Un mezzo di unione riceve di più in «{name}»: {F}, con {M} in tutti insieme.",
    "Der Hebelarm vom Gelenk zu den Stiften ist {z}.":
        "[Hebelarm:Il] tra [Gelenk:il] e i mezzi di unione è {z}.",
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf einer Seite.":
        "[Schraube:Un] è più sollecitato in «{name}»: {F}, con {M} in tutti quelli di un lato.",
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Bolzen "
        "ist {z}."):
        (
            "È rappresentata la metà destra della giunzione. [Hebelarm:Il] dal suo centro "
            "[Schraube:ai] è {z}."),
    "Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.":
        "[Schraube:Un] è più sollecitato in «{name}»: {F}, con {M} in tutti insieme.",
    "Hervorgehoben ist die Fläche, die drückt: {b} breit und {l} lang.":
        "È evidenziata la superficie che preme: larga {b} e lunga {l}.",
    "Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.":
        "È evidenziata la testa che preme. La sporgenza cede per [Schub:sg] su {a}.",
    "Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, {F} je Anker.":
        (
            "[Ankerschraube:I] ricevono la trazione maggiore in «{name}»: {T_Ed} da un lato, {F} "
            "per [Ankerschraube:sg]."),
    "Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.":
        "In evidenza le strisce che premono sotto [Flansch:i]: ciascuna porta {C}.",
    "Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.":
        "Nella striscia attraversano il giunto {A}, tutti gli strati insieme.",
    "Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt.":
        "Il portapilastro non è disegnato: la sua forma è nella scheda tecnica.",
    (
        "Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} weit."
        " Sie trägt {N}."):
        (
            "In evidenza la superficie che preme: accanto [Stütze:al] si estende al massimo per "
            "{c}. Porta {N}."),
    "Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.":
        "Sotto [Schwelle:il], [Mörtel:sg] e [Beton:sg] portano {N} nella striscia.",
    "Die Anker sind nur angedeutet: ihre Form steht im Datenblatt.":
        "[Verankerung:I] sono solo accennati: la loro forma è nella scheda tecnica.",
    (
        "Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
        "wirkt dann {V}."):
        (
            "[Flansch:Un] [Träger:del] riceve di più in «{name}»: {H}. [Schubfeld:Nel] "
            "[Stütze:del] agisce allora {V}."),
    (
        "Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
        "bleiben {V} und {M}."):
        (
            "[Lasche:I] su [Flansch:un] ricevono di più in «{name}»: {F}. [Schraube:Ai] [Steg:sul]"
            " restano {V} e {M}."),
    (
        "In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und "
        "tragen das Moment {M}."):
        (
            "In «{name}» {N} passa per contatto da un pezzo all’altro. [Lasche:I] tengono {V} "
            "trasversalmente e portano [Moment:il] {M}."),
    "Am meisten bekommen die Schrauben in «{name}»: {druck} Druck je Schraube.":
        "Le viti ricevono di più in «{name}»: {druck} di compressione per vite.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug je Schraube.":
        "Le viti ricevono di più in «{name}»: {zug} di trazione per vite.",
    "Am meisten bekommen die Schrauben in «{name}»: {zug} Zug und {druck} Druck je Schraube.":
        (
            "Le viti ricevono di più in «{name}»: {zug} di trazione e {druck} di compressione per "
            "vite."),
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen "
        "zusammen."):
        "I due chiodi di un punto ricevono di più in «{name}»: {F}, con {M} in tutti insieme.",
    "Der Hebelarm vom Gelenk zu den Nägeln ist {z}. Ein Nagel steckt {s} tief im Holz.":
        "[Hebelarm:Il] tra [Gelenk:il] e i chiodi è {z}. Un chiodo penetra {s} [Holz:nel].",
    (
        "Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit {M} in allen auf "
        "einer Seite."):
        (
            "I due chiodi di un punto ricevono di più in «{name}»: {F}, con {M} in tutti quelli di"
            " un lato."),
    (
        "Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den Nägeln "
        "ist {z}. Ein Nagel steckt {s} tief im Stab."):
        (
            "È rappresentata la metà destra della giunzione. [Hebelarm:Il] dal suo centro ai "
            "chiodi è {z}. Un chiodo penetra {s} [Stab:nel]."),
    (
        "Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
        "im Datenblatt."):
        (
            "Il pezzo di [Blech:sg] è solo accennato: lo spessore e la posizione esatta dei chiodi"
            " sono nella scheda tecnica."),
    "Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.":
        "È evidenziata l’area che preme: porta {N}. [Steg:Il] sopra introduce {F}.",
    (
        "In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das "
        "Zugband mit {A}. Die Bügel sind nicht gezeichnet."):
        (
            "Di fianco, la linea mostra come [Last:il] passa nel [Stütze:sg]; in alto lo trattiene"
            " [Zugband:il] con {A}. Le [Bügel:pl] non sono disegnate."),
    (
        "In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese"
        " haben zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet."):
        (
            "Di fianco, la linea mostra come [Auflagerkraft:il] sale alle [Bügel:pl]. Queste hanno"
            " in totale {A}, [Zugband:il] del dente {B}. Le altre [Bügel:pl] non sono disegnate."),
    (
        "Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und "
        "der Beton bricht mit ihnen bis {c} daneben aus."):
        (
            "[Schnitt:Nel] la linea mostra dove agisce [Querkraft:il]. I pioli tengono a {h} di "
            "profondità, e [Beton:il] si stacca con loro fino a {c} di lato."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
        "die zwei Kräfte liegen {z} auseinander."):
        (
            "In alto [Stütze:il] preme contro [Wand:il] su un’altezza di {h}, e lo stesso in basso"
            " dall’altro lato: le due forze distano {z}."),
    (
        "Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
        "Platte: die zwei liegen {z} auseinander."):
        (
            "In alto [Stütze:il] preme contro [Wand:il] su un’altezza di {h}; in basso la forza va"
            " nella platea al piede: le due distano {z}."),
    "Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.":
        "Sotto [Knoten:il] agisce {N} [Stütze:nel]; tra gli attacchi al massimo {V}.",
    (
        "Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech"
        " auf der Breite {b}."):
        (
            "La linea a tratto e punto è [Systemlinie:il]. All’inizio [Rohr:del], [Knotenblech:il]"
            " porta sulla larghezza {b}."),
    "Am meisten geht in «{name}» durch eine Fuge: {F}.":
        "In «{name}» la forza più grande in una giunzione è {F}.",
}
