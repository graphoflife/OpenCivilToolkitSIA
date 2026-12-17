# Die Sätze aus opencivil/mauerwerk/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bemessungswerte": "[Bemessungswert:Pl]",
    "Länge eines Steins": "Length of a [Mauerstein:sg]",
    "Längs der Wand": "Along the [Wand:sg]",
    "Masse": "Dimensions",
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung}{verband}, Stossfugen "
        "{w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung}{verband}, [Stossfuge:pl]"
            " {w.stossfugen.beschriftung}"),
    "Mauerwerk «{befund.mauerwerk}»": "[Mauerwerk:Sg] “{befund.mauerwerk}”",
    "Meist so dick, wie die Steine der Sorte sind – eine andere Dicke geht auch.":
        "Usually as thick as the [Mauerstein:pl] of this type – another thickness also works.",
    "Menge": "Quantity",
    "Mindestdicke einer Schubwand": "Minimum thickness of a [Schubwand:sg]",
    "Mindestdicke einer tragenden Wand": "Minimum thickness of a loadbearing [Wand:sg]",
    "Mindestdicke im Brand": "Minimum thickness in [Brand:sg]",
    "Moment in der Wandebene {ende.wo}, Betrag":
        "In-plane [Moment:sg] of the [Wand:sg] {ende.wo}, magnitude",
    (
        "Murinox gibt es für Wände von {murinox_dicken:.0f} bis {murinox_dicken2:.0f} mm "
        "(Ancotech), nicht für t_w = {t:.0f} mm."):
        (
            "Murinox is available for [Wand:pl] from {murinox_dicken:.0f} to {murinox_dicken2:.0f}"
            " mm (Ancotech), not for t_w = {t:.0f} mm."),
    "Noch keine Wand – ihren Umriss mit dem Werkzeug «Wand» zeichnen.":
        "No [Wand:sg] yet – draw its outline with the “[Wand:Sg]” tool.",
    "Normalkraft am Fuss des Pfeilers": "[Normalkraft:Sg] at the base of the [Pfeiler:sg]",
    "Normalkraft {ende.wo} des Pfeilers": "[Normalkraft:Sg] {ende.wo} of the [Pfeiler:sg]",
    "Normalkraft {ende.wo} des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] {ende.wo} of the [Pfeiler:sg], from the [Last:sg] path",
    "Normalkraftniveau": "[Normalkraft:Sg] level",
    "Normalkraftniveau des Pfeilers": "[Normalkraft:Sg] level of the [Pfeiler:sg]",
    "Normalkraftwiderstand des Pfeilers": "[Normalkraftwiderstand:Sg] of the [Pfeiler:sg]",
    "Pfeiler": "[Pfeiler:Sg]",
    "Produkt": "Product",
    "Produkte": "Products",
    "Quelle": "Source",
    "Quer zur Wand": "Across the [Wand:sg]",
    "Quer zur Wand, im Verband": "Across the [Wand:sg], bonded",
    "Querkraft in der Wandebene, Betrag": "In-plane [Querkraft:sg] of the [Wand:sg], magnitude",
    "Querlast der Kombination, Betrag": "[Querlast:Sg] of the combination, magnitude",
    "Querlast der Kombination, {seite}": "[Querlast:Sg] of the combination, {seite}",
    "Querlast der Kombination, {seite} – die massgebende Richtung":
        "[Querlast:Sg] of the combination, {seite} – the governing direction",
    "Rand {seite}": "[Rand:Sg] {seite}",
    "Randdehnung": "[Dehnung:Sg] at the [Rand:sg]",
    "Randzugdehnung {ende.wo}": "Tensile [Dehnung:sg] at the [Rand:sg] {ende.wo}",
    "Rechnerische Rissbreite": "Calculated [Rissbreite:sg]",
    "Rissbreite": "[Rissbreite:Sg]",
    "Ränder": "[Rand:Pl]",
    "Schichthöhe": "Course height",
    "Schubwand": "[Schubwand:Sg]",
    (
        "Steht die Normalkraft quer zur Wand ausmittig, rechnet das Werkzeug den einfachen "
        "Nachweis der Gl. (13) mit der Dicke t_nom nach 4.3.3.1 statt mit Figur 9: der erweiterte "
        "Nachweis nach 4.3.2.3 legt der Strebe nur Druck zu – nach Vorgabe, nicht nachgeschlagen, "
        "auf der sicheren Seite."):
        (
            "If the [Normalkraft:sg] acts eccentrically across the [Wand:sg], the tool uses the "
            "simple [Nachweis:sg] of Eq. (13) with the thickness t_nom according to 4.3.3.1 "
            "instead of Figure 9: the extended [Nachweis:sg] according to 4.3.2.3 only adds "
            "compression to the [Druckstrebe:sg] – by default, not looked up, on the safe side."),
    "Steinlänge": "[Mauerstein:Sg] length",
    "Stockwerksverschiebung": "[Geschoss:Sg] drift",
    "Stockwerksverschiebung, Betrag": "[Geschoss:Sg] drift, magnitude",
    "Sturz": "[Sturz:Sg]",
    "Teilflächenpressung": "Partial area pressure",
    "Teilweise eingebunden": "Partially embedded",
    (
        "Tragend ist eine Wand, die ausser ihrem Eigengewicht Lasten trägt; als Stockwerkshöhe "
        "gilt die Höhe der Wand h_w – nach Vorgabe, nicht nachgeschlagen."):
        (
            "A [Wand:sg] is loadbearing if it carries [Last:pl] besides its [Eigengewicht:sg]; the"
            " height of the [Wand:sg] h_w is taken as the [Geschoss:sg] height – by default, not "
            "looked up."),
    "Tragende Wand": "Loadbearing [Wand:sg]",
    "Tragsicherheit": "[Tragsicherheit:Sg]",
    "Um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind.":
        "How far the [Stossfuge:pl] of two courses are offset along the [Wand:sg].",
    "Verbandmauerwerk": "Bonded [Mauerwerk:sg]",
    "Wandende": "[Wand:Sg] end",
    "Widerstand der Druckstrebe": "[Widerstand:Sg] of the [Druckstrebe:sg]",
    "Widerstand des Auflagers": "[Widerstand:Sg] of the [Auflager:sg]",
    "Widerstand des lotrechten Gewölbes": "[Widerstand:Sg] of the vertical [Gewölbe:sg]",
    "Widerstand gegen Gleiten": "[Widerstand:Sg] to [Gleiten:sg]",
    "Widerstand gegen Querlast": "[Widerstand:Sg] to [Querlast:sg]",
    "Wie lang ein Stein längs der Wand ist.": "How long a [Mauerstein:sg] is along the [Wand:sg].",
    "Wie tief die Decke von innen in die Wand greift.":
        "How deep the [Decke:sg] reaches into the [Wand:sg] from the inside.",
    "Wie weit sich die Steine zweier Lagen quer zur Wand überdecken.":
        "How far the [Mauerstein:pl] of two courses overlap across the [Wand:sg].",
    "Zeichen": "Symbol",
    "am Fuss": "at the base",
    "am Kopf": "at the top",
    "trägt Lasten": "carries [Last:pl]",
    "trägt ausser ihrem Eigengewicht nichts": "carries nothing but its [Eigengewicht:sg]",
    "zur Seite, von der aus man die Ansicht sieht":
        "towards the side from which the [Ansicht:sg] is viewed",
    "zur anderen Seite": "towards the other side",
    "{ANKER_JE_RAND} Stück": "{ANKER_JE_RAND} pieces",
    "{len_formate} Stück": "{len_formate} pieces",
    (
        "{o.name}: Das Sturzbrett liegt je Seite nur a = {o_a:.0f} mm auf; verlangt sind "
        "{auflager:.0f} mm (Handbuch, S. 21)."):
        (
            "{o.name}: The [Sturz:sg] board bears only a = {o_a:.0f} mm on each side; "
            "{auflager:.0f} mm are required (manual, p. 21)."),
    "{o.name}: Kein Sturzbrett ist {erforderlich:.2f} m lang – b + 2·a mit b = {b:.2f} m.":
        (
            "{o.name}: No [Sturz:sg] board is {erforderlich:.2f} m long – b + 2·a with b = {b:.2f}"
            " m."),
    "{o.name}: {L:.2f} m lang gibt es das Sturzbrett nur auf schriftliche Bestellung (AGZ).":
        "{o.name}: A [Sturz:sg] board {L:.2f} m long is only available on written order (AGZ).",
    (
        "{q.name}: in {wo} braucht das Mauerwerk ein erhöhtes Verformungsvermögen "
        "({REFERENZ_VERFORMUNG}) – das prüft das Werkzeug nicht."):
        (
            "{q.name}: in {wo} the [Mauerwerk:sg] needs an increased [Verformungsvermögen:sg] "
            "({REFERENZ_VERFORMUNG}) – the tool does not check this."),
    (
        "{q.name}: mit q = 2.5 muss das erhöhte Verformungsvermögen durch Versuche an Schubwänden "
        "nachgewiesen sein (SIA 266:2015, 4.7.2) – das prüft das Werkzeug nicht."):
        (
            "{q.name}: with q = 2.5 the increased [Verformungsvermögen:sg] must be proven by tests"
            " on [Schubwand:pl] (SIA 266:2015, 4.7.2) – the tool does not check this."),
    "{steine} sind meist {liste} mm dick – eine Wand von {t_mm:g} mm ist unüblich.":
        "{steine} are usually {liste} mm thick – a [Wand:sg] of {t_mm:g} mm is unusual.",
    (
        "Über den Sturzbrettern trägt das Mauerwerk mit: dort auch die Stossfugen voll vermörteln "
        "(SIA 266:2015, 5.3.4; Handbuch, S. 21) und die Bretter, bis die Übermauerung trägt, "
        "höchstens alle {UNTERSTELLEN:.2f} m unterstellen (Handbuch, S. 21)."):
        (
            "Above the [Sturz:sg] boards the [Mauerwerk:sg] contributes to carrying: there, also "
            "fill the [Stossfuge:pl] fully with [Mörtel:sg] (SIA 266:2015, 5.3.4; manual, p. 21) "
            "and prop the boards at most every {UNTERSTELLEN:.2f} m until the [Mauerwerk:sg] above"
            " carries (manual, p. 21)."),
    "Überbindemass": "Overlap",
    "Überbindemass quer": "Overlap across",
    "Überbindemass quer zur Wand": "Overlap across the [Wand:sg]",
    "ü": "ü",
    " und schliesst einen Raum ab": " and is separating",
    "Angaben zur Wand": "[Wand:Sg] data",
    (
        "Anker braucht ein Rand, der an eine schon stehende Wand oder Stütze stösst; ist er mit "
        "ihr im Verband gemauert, braucht es keine. Zulässig sind je Anker: {typen} – Lasten des "
        "Gebrauchs, kein Widerstand der Bemessung; die Anker sind nicht nachgewiesen."):
        (
            "Anchors are needed at [Rand:a] that abuts an existing [Wand:sg] or [Stütze:sg]; if it"
            " is bonded into it, none are needed. Permissible per anchor: {typen} – service "
            "[Last:pl], not [Bemessung:sg] [Widerstand:pl]; the anchors are not verified."),
    "Anschlussanker AM, AB oder AS": "Connection anchor AM, AB or AS",
    "Ausmitte am Fuss": "[Ausmitte:Sg] at the base",
    "Ausmitte der Normalkraft am Fuss": "[Ausmitte:Sg] of the [Normalkraft:sg] at the base",
    (
        "B_yd = E_xd · I_y wie in Gl. (8) und Figur 5, ohne den Faktor √(1 − N_x/(2 · A_x · f_xk))"
        " der Figur 3; die Normalkraft über die ganze Höhe so gross wie am Fuss; ein Gelenk, das "
        "sich bei e_z = 0.375 · t_w weiter drehen könnte, zählt nicht – nach Vorgabe, nicht "
        "nachgeschlagen, die beiden letzten auf der sicheren Seite."):
        (
            "B_yd = E_xd · I_y as in Eq. (8) and Figure 5, without the factor √(1 − N_x/(2 · A_x ·"
            " f_xk)) of Figure 3; the [Normalkraft:sg] over the full height as large as at the "
            "base; [Gelenk:a] that could rotate further at e_z = 0.375 · t_w does not count – by "
            "default, not looked up, the last two on the safe side."),
    "Bemessungswerte, für den Gebrauch die kennzeichnenden Moduln und φ":
        "[Bemessungswert:Pl], for [Gebrauchstauglichkeit:sg] the characteristic moduli and φ",
    "Betonsturz": "[Beton:Sg] [Sturz:sg]",
    "Breite des Pfeilers, Gl. (25)": "Width of the [Pfeiler:sg], Eq. (25)",
    (
        "Das Mauerwerk «{name}» hat {kurz} = {werte_kurz:g} N/mm² – {REFERENZ_MINDESTWERTE} "
        "verlangt mindestens {mindest:g} N/mm²."):
        (
            "The [Mauerwerk:sg] “{name}” has {kurz} = {werte_kurz:g} N/mm² – "
            "{REFERENZ_MINDESTWERTE} requires at least {mindest:g} N/mm²."),
    (
        "Das lotrechte Gewölbe rechnet über die ganze Höhe mit der Normalkraft in halber Höhe, "
        "N_m; ein Pfeiler bekommt die Querlast bis zur Mitte der Öffnungen neben ihm, am Ende der "
        "Wand bis zu diesem; das waagrechte Gewölbe ist ein Bogen mit drei Gelenken, an jedem über"
        " t_w/2 gedrückt, und zählt nur ohne Öffnungen; es gilt das stärkere Gewölbe, nicht beide "
        "zusammen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The vertical [Gewölbe:sg] uses the [Normalkraft:sg] at mid-height, N_m, over the full"
            " height; [Pfeiler:a] receives the [Querlast:sg] up to the middle of the [Öffnung:pl] "
            "beside it, and at the end of the [Wand:sg] up to the end itself; the horizontal "
            "[Gewölbe:sg] is an arch with three [Gelenk:pl], compressed over t_w/2 at each, and "
            "counts only without [Öffnung:pl]; the stronger [Gewölbe:sg] applies, not both "
            "together – by default, not looked up."),
    "Deckeneinbindung": "[Decke:Sg] embedment",
    "Der Rand endet frei.": "The [Rand:sg] is free.",
    (
        "Der Sturz ist so breit wie die Wand, und sein Auflager endet am Rand der Öffnung: die "
        "Fläche A_1 mit demselben Schwerpunkt ist A_0 selbst – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Sturz:sg] is as wide as the [Wand:sg], and its [Auflager:sg] ends at the "
            "[Rand:sg] of the [Öffnung:sg]: the area A_1 with the same [Schwerpunkt:sg] is A_0 "
            "itself – by default, not looked up."),
    "Der Sturz über {o.name} reicht in die Öffnung {x.name}.":
        "The [Sturz:sg] over {o.name} extends into the [Öffnung:sg] {x.name}.",
    "Der Sturz über {o.name} reicht über die Wand hinaus: {_wohin_wand_sturz}.":
        "The [Sturz:sg] over {o.name} extends beyond the [Wand:sg]: {_wohin_wand_sturz}.",
    (
        "Der Verputz zählt nicht, denn die Stossfugen sind nicht vollfugig (4.6.2.4): Tabelle 10 "
        "ohne Verputz."):
        (
            "The [Verputz:sg] does not count, because the [Stossfuge:pl] are not fully filled "
            "(4.6.2.4): Table 10 without [Verputz:sg]."),
    "Dicke der Wand": "Thickness of the [Wand:sg]",
    "Dicke der Wand, Gl. (24)": "Thickness of the [Wand:sg], Eq. (24)",
    (
        "Die Breite des Pfeilers gilt als l_w, seine Höhe bis zum starren Teil über den Öffnungen "
        "als h; die Verschiebung misst sich an der Höhe der Wand h_w – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "The width of the [Pfeiler:sg] is taken as l_w, its height up to the rigid part above "
            "the [Öffnung:pl] as h; the [Verschiebung:sg] is measured against the height of the "
            "[Wand:sg] h_w – by default, not looked up."),
    (
        "Die Breite des Pfeilers gilt als l_w. Gl. (23) nennt nur den Fuss, mit dem Moment M_z1 + "
        "V · h; am Kopf gilt sie mit M_z1 und der Normalkraft dort – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "The width of the [Pfeiler:sg] is taken as l_w. Eq. (23) covers only the base, with "
            "the [Moment:sg] M_z1 + V · h; at the top it is applied with M_z1 and the "
            "[Normalkraft:sg] there – by default, not looked up."),
    "Die Lagerfuge bleibt ganz gedrückt, kein Riss.":
        "The [Lagerfuge:sg] remains fully in compression, no [Riss:sg].",
    (
        "Die Lagerfugenbewehrung liegt in der Lagerfuge unter jeder Brüstung und reicht "
        "{UEBERSTAND:.1f} m beidseitig über die Öffnung hinaus, die Stäbe ohne Übergreifen gezählt"
        " – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Bewehrung:sg] of the [Lagerfuge:pl] lies in the [Lagerfuge:sg] below each "
            "parapet and extends {UEBERSTAND:.1f} m beyond the [Öffnung:sg] on both sides, the "
            "bars counted without lapping – by default, not looked up."),
    "Die Last {last.name} liegt in der Öffnung {o.name}.":
        "The [Last:sg] {last.name} lies in the [Öffnung:sg] {o.name}.",
    "Die Last {last.name} liegt nicht ganz auf der Wand.":
        "The [Last:sg] {last.name} does not lie entirely on the [Wand:sg].",
    (
        "Die Last {last.name} schiebt waagrecht tiefer als der obere Rand der Öffnung "
        "{hoechste.name} – das Werkzeug rechnet waagrechte Lasten nur über den Öffnungen, wo die "
        "Wand zusammenhält, etwa an der Decke."):
        (
            "The [Last:sg] {last.name} pushes horizontally below the top [Rand:sg] of the "
            "[Öffnung:sg] {hoechste.name} – the tool handles horizontal [Last:pl] only above the "
            "[Öffnung:pl], where the [Wand:sg] holds together, for example at the [Decke:sg]."),
    (
        "Die Lasten im Brand sind die einer Kombination des Gebrauchs: quasi-ständig, wie im Brand"
        " nach {REFERENZ_LASTEN}, ohne den Brand selbst. R_d ist der Widerstand bei "
        "Normaltemperatur, gerechnet wie im Nachweis der Normalkraft mit den Ausmitten dieser "
        "Kombination. Ein Pfeiler unter 1 m Breite gilt als Pfeiler nach 4.6.1.3 – Zeile R, auch "
        "in einer raumabschliessenden Wand –, und Gl. (25) und (26) gelten mit dem t_F, das nach "
        "4.6.2.2 gilt; ein verputzter Pfeiler gilt als allseitig verputzt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "The [Last:pl] in [Brand:sg] are those of a service combination: quasi-permanent, as "
            "in [Brand:sg] according to {REFERENZ_LASTEN}, without the [Brand:sg] itself. R_d is "
            "the [Widerstand:sg] at normal temperature, computed as in the [Nachweis:sg] of the "
            "[Normalkraft:sg] with the [Ausmitte:pl] of this combination. [Pfeiler:A] less than 1 "
            "m wide counts as [Pfeiler:a] according to 4.6.1.3 – row R, even in a separating "
            "[Wand:sg] –, and Eq. (25) and (26) apply with the t_F that applies according to "
            "4.6.2.2; a plastered [Pfeiler:sg] is taken as plastered on all sides – by default, "
            "not looked up."),
    (
        "Die Normalkraft in halber Höhe gilt über die ganze Höhe; eine Drehung, die eine Decke der"
        " Wand aufzwingt, zählt nicht (4.4.1.2); über 0.375 · t_w, wo Figur 3 endet, lässt sich "
        "der Nachweis nicht führen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Normalkraft:sg] at mid-height applies over the full height; a [Verdrehung:sg] "
            "imposed on the [Wand:sg] by [Decke:a] does not count (4.4.1.2); beyond 0.375 · t_w, "
            "where Figure 3 ends, the [Nachweis:sg] cannot be carried out – by default, not looked"
            " up."),
    (
        "Die Stossfugen sind nicht ganz mit Mörtel gefüllt, etwa knirsch vermauert – f_yd der "
        "Tabelle 7."):
        (
            "The [Stossfuge:pl] are not completely filled with [Mörtel:sg], for example "
            "butt-jointed – f_yd from Table 7."),
    "Die Sturzbretter decken {gedeckt:.0f} der {t:.0f} mm der Wand.":
        "The [Sturz:sg] planks cover {gedeckt:.0f} of the {t:.0f} mm of the [Wand:sg].",
    "Die Stürze über {a.name} und {b.name} überschneiden sich.":
        "The [Sturz:pl] over {a.name} and {b.name} overlap.",
    "Die Wand ist nicht verputzt, oder der Verputz zählt nicht.":
        "The [Wand:sg] is not plastered, or the [Verputz:sg] does not count.",
    "Die Wand ist so dick, wie ein Stein breit oder lang ist.":
        "The [Wand:sg] is as thick as [Mauerstein:a] is wide or long.",
    (
        "Die Wand ist vor Regen und Frost weitgehend sicher, ein Riss schadet nichts und darf zu "
        "sehen sein"):
        (
            "The [Wand:sg] is largely protected from rain and frost, [Riss:a] does no harm and may"
            " be visible"),
    "Die Wand kann sich hier drehen, etwa unter einer Decke, die nur aufliegt.":
        "The [Wand:sg] can rotate here, for example below [Decke:a] that merely rests on it.",
    "Die Wand kann sich hier nicht drehen.": "The [Wand:sg] cannot rotate here.",
    "Die Wand steht im Gebäude – wie weit eine Decke in sie einbindet, regelt die Norm nicht.":
        (
            "The [Wand:sg] is inside the [Gebäude:sg] – how far [Decke:a] extends into it is not "
            "governed by the [Norm:sg]."),
    (
        "Die Wand steht in rauem Wetter, ein Riss zöge Schäden nach sich, oder er soll fürs Auge "
        "schmal bleiben"):
        (
            "The [Wand:sg] is exposed to harsh weather, [Riss:a] would lead to damage, or it "
            "should remain narrow for appearance"),
    "Die Wand trennt keine Brandabschnitte: im Brand muss sie nur tragen – R.":
        (
            "The [Wand:sg] does not separate [Brand:sg] compartments: in [Brand:sg] it only has to"
            " carry – R."),
    (
        "Die Wand trennt zwei Brandabschnitte: sie hält Flammen und Hitze zurück – EI, und trägt "
        "sie Lasten, REI."):
        (
            "The [Wand:sg] separates two [Brand:sg] compartments: it holds back flames and heat – "
            "EI, and if it carries [Last:pl], REI."),
    "Die Wand widersteht einem Brand {self.value} Minuten lang.":
        "The [Wand:sg] resists [Brand:a] for {self.value} minutes.",
    (
        "Die Wand {erste.name} {KEIN_RECHTECK} – eine schräge Krone, etwa die eines Giebels, "
        "rechnet das Werkzeug noch nicht."):
        (
            "The [Wand:sg] {erste.name} {KEIN_RECHTECK} – the tool cannot yet handle a sloping "
            "top, such as that of a gable."),
    (
        "Die Wand {tragend} und schliesst keinen Raum ab: für sie nennt Tabelle 10 keine Dicke – "
        "kein Nachweis."):
        (
            "The [Wand:sg] {tragend} and is not separating: Table 10 gives no thickness for it – "
            "no [Nachweis:sg]."),
    "Die Wand {tragend}{abschluss}: {b} {minuten} nach Tabelle 10.":
        "The [Wand:sg] {tragend}{abschluss}: {b} {minuten} according to Table 10.",
    (
        "Die gedrückte Länge gilt an Fuss und Kopf, je mit ihrem N_xd und M_z2d; es zählt die "
        "kürzere, mit N_xd am Fuss – nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "The compressed length is determined at the base and the top, each with its N_xd and "
            "M_z2d; the shorter one counts, with N_xd at the base – by default, not looked up, on "
            "the safe side."),
    "Die Öffnung {o.name} reicht über die Wand hinaus.":
        "The [Öffnung:sg] {o.name} extends beyond the [Wand:sg].",
    "Die Öffnung {o.name} {KEIN_RECHTECK}.": "The [Öffnung:sg] {o.name} {KEIN_RECHTECK}.",
    "Die Öffnungen {a.name} und {b.name} überschneiden sich.":
        "The [Öffnung:pl] {a.name} and {b.name} overlap.",
    "Druckstrebe {ende.wo}": "[Druckstrebe:Sg] {ende.wo}",
    (
        "Edelstahl, weil die Wand mit hoher Anforderung im Gebrauch als bewittert gilt – nach "
        "Vorgabe, nicht nachgeschlagen; dort rät SIA 266:2015, 5.2.2.2 zu nicht rostendem Stahl."):
        (
            "Stainless steel, because the [Wand:sg] with high requirements for "
            "[Gebrauchstauglichkeit:sg] is considered exposed to the weather – by default, not "
            "looked up; in that case SIA 266:2015, 5.2.2.2 recommends stainless steel."),
    "Ein Sturz aus Stahlbeton, an Ort gegossen oder versetzt.":
        "[Sturz:A] of [Stahlbeton:sg], cast in place or precast.",
    "Ein vorfabrizierter Sturz, etwa ein Sturzbrett mit Mauerwerk darüber.":
        "A prefabricated [Sturz:sg], for example a [Sturz:sg] plank with [Mauerwerk:sg] above.",
    "Einbindetiefe der Decke": "[Einbindetiefe:Sg] of the [Decke:sg]",
    "Eine Aussenwand: eine Decke liegt über ihre ganze Dicke auf, oder es liegt keine auf ihr.":
        "An external [Wand:sg]: [Decke:a] bears on its full thickness, or none rests on it.",
    (
        "Eine Last quer zur Wand, je m² Ansicht, etwa Wind – positiv zur Seite, von der aus man "
        "die Ansicht sieht."):
        (
            "[Last:A] transverse to the [Wand:sg], per m² of [Ansicht:sg], for example [Wind:sg] –"
            " positive towards the side from which the [Ansicht:sg] is seen."),
    (
        "Eine Querwand oder ein Pfeiler hält den Rand quer zur Wand: er trägt Querlast über ein "
        "waagrechtes Gewölbe ab."):
        (
            "A cross [Wand:sg] or [Pfeiler:a] holds the [Rand:sg] transversely to the [Wand:sg]: "
            "it carries [Querlast:sg] via a horizontal [Gewölbe:sg]."),
    "Eine Wand hat einen Umriss: {u.name} ist einer zu viel.":
        "[Wand:A] has one outline: {u.name} is one too many.",
    "Einheit": "[Einheit:Sg]",
    "Einsteinmauerwerk": "Single-wythe [Mauerwerk:sg]",
    "Endkriechwert": "Final [Kriechzahl:sg]",
    "Erfüllungsgrad {self.LANGNAME}": "[Erfüllungsgrad:Sg] {self.LANGNAME}",
    "Feuerwiderstand": "[Brand:Sg] [Widerstand:sg]",
    "Fläche des Pfeilers, Gl. (26)": "Area of the [Pfeiler:sg], Eq. (26)",
    (
        "Für t_w = {t:.0f} mm gibt es kein Sturzbrett: das schmalste ist {sturzbretter_breite:.0f}"
        " mm breit."):
        (
            "There is no [Sturz:sg] plank for t_w = {t:.0f} mm: the narrowest is "
            "{sturzbretter_breite:.0f} mm wide."),
    (
        "Für t_w = {t:.0f} mm ist Murfor zu breit: neben dem Stab braucht es je Seite "
        "{deckung:.0f} mm Mörtel (SIA 266:2015, 5.2.2.3)."):
        (
            "For t_w = {t:.0f} mm, Murfor is too wide: beside the bar, {deckung:.0f} mm of "
            "[Mörtel:sg] are needed on each side (SIA 266:2015, 5.2.2.3)."),
    "Ganz eingebunden": "Fully embedded",
    "Gebrauch": "[Gebrauchstauglichkeit:Sg]",
    "Gewicht": "Weight",
    "Gleiten": "[Gleiten:Sg]",
    "Gleiten {ende.wo}": "[Gleiten:Sg] {ende.wo}",
    "Grenze des Normalkraftniveaus": "Limit of the [Normalkraft:sg] level",
    "Grösste Randzugdehnung": "Maximum tensile [Dehnung:sg] at the extreme fibre",
    "Grösste Rissbreite": "Maximum [Rissbreite:sg]",
    "Grösste Stockwerksverschiebung": "Maximum [Verschiebung:sg] per [Geschoss:sg]",
    "Höhe des Gebäudes": "Height of the [Gebäude:sg]",
    "Im Allgemeinen.": "In general.",
    "Innenwand": "Internal [Wand:sg]",
    (
        "Je Rand {ANKER_JE_RAND} Anker, {ankerlaenge:.0f} mm lang, weil die Wand als ein Geschoss "
        "gilt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{ANKER_JE_RAND} anchors per [Rand:sg], {ankerlaenge:.0f} mm long, because the "
            "[Wand:sg] counts as one [Geschoss:sg] – by default, not looked up."),
    "Kein Feuerwiderstand gefordert – das Werkzeug prüft keinen.":
        "No [Brand:sg] [Widerstand:sg] required – the tool checks none.",
    "Kleinste Einbindetiefe der Decke": "Minimum [Einbindetiefe:sg] of the [Decke:sg]",
    "Kleinstes Überbindemass": "Minimum overlap",
    "Kleinstes Überbindemass quer zur Wand": "Minimum overlap transverse to the [Wand:sg]",
    "Konstruktion": "Detailing",
    "Kraft des Sturzauflagers": "Force at the [Sturz:sg] [Auflager:sg]",
    "Lager- und Stossfugen sind ganz mit Mörtel gefüllt – das grössere f_yd der Tabelle 7.":
        (
            "[Lagerfuge:Pl] and [Stossfuge:pl] are completely filled with [Mörtel:sg] – the larger"
            " f_yd from Table 7."),
    "Bauwerksklasse {klasse}": "[Bauwerksklasse:sg] {klasse}",
    "Bauwerksklasse {klasse} und Zone {zone}":
        "[Bauwerksklasse:sg] {klasse} and [Erdbebenzone:sg] {zone}",
    (
        "Am Kopf des Pfeilers {pf.name} drücken die Lasten nicht: unbewehrtes Mauerwerk trägt "
        "keinen Zug (SIA 266:2015, 4.1.2) – nicht erfüllt."):
        (
            "At the top of the [Pfeiler:sg] {pf.name} the [Last:pl] do not compress: unreinforced "
            "[Mauerwerk:sg] carries no tension (SIA 266:2015, 4.1.2) – not satisfied."),
    (
        "Auf beiden Seiten mindestens 10 mm mineralischer Verputz – er zählt im Brand nur, wo auch"
        " die Stossfugen vollfugig sind."):
        (
            "At least 10 mm of mineral [Verputz:sg] on both sides – in [Brand:sg] it counts only "
            "where the [Stossfuge:pl] are also fully filled."),
    "Breite, von der der Pfeiler Querlast bekommt":
        "Width from which the [Pfeiler:sg] receives [Querlast:sg]",
    (
        "Das Gebäude ist regelmässig nach SIA 261, und jede Wand erfüllt Gl. (27) – das Werkzeug "
        "prüft Gl. (27) an jedem Pfeiler."):
        (
            "The [Gebäude:sg] is regular according to SIA 261, and every [Wand:sg] satisfies Eq. "
            "(27) – the tool checks Eq. (27) at every [Pfeiler:sg]."),
    (
        "Die Ersatzkraft des Erdbebens quer zur Wand aus ihrem Eigengewicht, nach SIA 261:2020, "
        "Gl. (49) – in beiden Richtungen."):
        (
            "The seismic [Ersatzkraft:sg] transverse to the [Wand:sg] from its [Eigengewicht:sg], "
            "according to SIA 261:2020, Eq. (49) – in both directions."),
    (
        "Eine Aussenwand: die Decke liegt nur auf einem Teil ihrer Dicke, etwa hinter einer "
        "Dämmung am Rand – wie tief, sagt die Einbindetiefe a_D (5.1.3.4)."):
        (
            "An exterior [Wand:sg]: the [Decke:sg] rests on only part of its thickness, e.g. "
            "behind insulation at the [Rand:sg] – how deep is given by the [Einbindetiefe:sg] a_D "
            "(5.1.3.4)."),
    (
        "Mauerwerk mit erhöhtem Verformungsvermögen, durch Versuche nachgewiesen (4.7.2) – das "
        "prüft das Werkzeug nicht."):
        (
            "[Mauerwerk:Sg] with increased [Verformungsvermögen:sg], demonstrated by tests (4.7.2)"
            " – the tool does not check this."),
    (
        "Mit den Bemessungswerten der Lasten, etwa 1.35 · g + 1.5 · q: Normalkraft, Teilflächen, "
        "Schub, Querlast und Erdbeben."):
        (
            "With the [Bemessungswert:pl] of the [Last:pl], e.g. 1.35 · g + 1.5 · q: "
            "[Normalkraft:sg], partial areas, [Schub:sg], [Querlast:sg] and [Erdbeben:sg]."),
    (
        "Quasi-ständig, etwa g + 0.3 · q: Rissbreite, Stockwerksverschiebung und Randdehnung nach "
        "Tabelle 8, dazu die Lasten im Brand."):
        (
            "Quasi-permanent, e.g. g + 0.3 · q: [Rissbreite:sg], [Geschoss:sg] drift and [Rand:sg]"
            " [Dehnung:sg] according to Table 8, plus the [Last:pl] in [Brand:sg]."),
    (
        "Quer zur Wand, positiv zur Seite, von der aus man die Ansicht sieht – etwa wenn die Wand "
        "nicht mittig auf der Decke darunter steht."):
        (
            "Transverse to the [Wand:sg], positive towards the side from which the [Ansicht:sg] is"
            " viewed – e.g. when the [Wand:sg] does not stand centred on the [Decke:sg] below."),
    (
        "Wie hoch eine Lage ist, Stein und Lagerfuge: über sie summiert sich die Dehnung des "
        "gezogenen Randes zur Rissbreite."):
        (
            "How high one course is, [Mauerstein:sg] and [Lagerfuge:sg]: over it, the [Dehnung:sg]"
            " of the tensioned [Rand:sg] adds up to the [Rissbreite:sg]."),
    (
        "Über die Dicke liegen mehrere Steine, die sich quer und längs überlappen – alle "
        "Bemessungswerte der Tabelle 7 mal 0.85."):
        (
            "Several [Mauerstein:pl] lie across the thickness, overlapping transversely and "
            "longitudinally – all [Bemessungswert:pl] of Table 7 times 0.85."),
    "{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.":
        "{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.",
    "an Mauerwerk": "to [Mauerwerk:sg]",
    "an eine Betonwand, gedübelt": "to [Wand:a] of [Beton:sg], fixed with plugs",
    "an eine Betonwand, die Schiene einbetoniert": "to [Wand:a] of [Beton:sg], rail cast in",
    "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN": "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN",
    "Quellen: {quellen}.": "Sources: {quellen}.",
    "Mauerwerk: {name}": "[Mauerwerk:Sg]: {name}",
}
