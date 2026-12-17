"""
opencivil/nachweis/qa_verbund.py -- die Lastfaelle eines Verbundquerschnitts nach SIA 264:2014.

VERANTWORTUNG:
Die Nachweise je Lastfall, mit ihrer Herleitung -- gerechnet wird in
:mod:`opencivil.verbund.widerstand` und :mod:`opencivil.verbund.duebel`:

* **Biegung und Normalkraft** (:class:`VerbundBiegungQA`): der plastische
  Zustand bei ``N_Ed`` in der Richtung des Moments, mit dem, was grosse
  Querkraft den Blechen nimmt. Er gilt, wo jedes Blech in Klasse 1 oder 2
  liegt und gezogener Betonstahl in der Duktilitaetsklasse B oder C ist
  (5.1.2.3); mit ``β`` fuer S420 und S460 (5.1.2.2). Tragen die
  Kopfbolzenduebel weniger, als der gedrueckte Beton bei voller
  Verduebelung braucht, mit Teilverduebelung (6.1.1.6). Die Herleitung
  zeigt die Probe wie im Stahl (:func:`~opencivil.nachweis.qa_stahl.probe`).
* **Verduebelung**, im selben Nachweis, wo Kopfbolzenduebel gewaehlt sind:
  der Verduebelungsgrad ``η = N/N_f`` gegen (29) -- gegen eins im Bereich
  negativer Momente (:func:`~opencivil.verbund.duebel.negativ`) oder wo das
  Profil nicht doppelsymmetrisch ist. ``P_Rd`` steht in den Kennzahlen.
* **Querkraft** (:class:`VerbundQuerkraftQA`): wie im Stahl, denn der Stahl
  traegt sie allein (4.3.2.2). ``V_Rd`` lesen beide aus den Kennzahlen
  (:mod:`opencivil.nachweis.qa_verbund_kennzahlen`).

WAS FEHLT -- GRAU:
* Wo plastisch nicht gerechnet werden darf
  (:attr:`~opencivil.verbund.widerstand.Fall.grund`): elastisch nach 5.1.2.4
  und 5.1.2.5 rechnet das Werkzeug noch nicht. Die Verduebelung folgt dem
  plastischen Zustand: wo er nicht gilt, steht sie nicht da.
* Einem Lastfall die Zahl seiner Duebel -- Biegung und Normalkraft rechnen
  dann mit voller Verduebelung --, oder ``L_e``, wo (29) es braucht.
* Torsion: ein ``T_Ed`` steht in der Einwirkung, nachgewiesen wird es nicht
  (nach Vorgabe, nicht nachgeschlagen).
* Knicken und Kippen gehoeren dem Traeger, ebenso der Laengsschub in der
  Platte (5.1.4) und die Regeln der Durchbildung (7.1).

VORZEICHEN:
N > 0 Zug; M_y > 0 zieht unten, M_z > 0 links -- um den Schwerpunkt der
Analyse.
"""

from __future__ import annotations

from typing import List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import M, Groesse
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, UNBESCHRAENKT, Ausgang, Fallausgang, NachweisUrteil, Vergleich,
    grade_je_fall,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.nachweis.lastfallnachweis import Lastfallnachweis, ansatz_erfuellungsgrad
from opencivil.nachweis.qa_stahl import (
    JENSEITS, StahlQuerkraftQA, biegung_belastet, einwirkung, minderung, probe, querkraefte,
)
from opencivil.nachweis.qa_stahl_werte import querschnittsklasse
from opencivil.nachweis.qa_verbund_kennzahlen import REFERENZ_14, REFERENZ_ZUG, KennzahlenVerbundQA
from opencivil.nachweis.qa_verbund_werte import (
    MIT_BETA, Verbundwerte, beta, klasse_text, klassen, stoffbezuege,
)
from opencivil.querschnitt.analyse import Lastfall, Querschnittsanalyse
from opencivil.querschnitt.plastisch import Starrplastisch
from opencivil.verbund import duebel as vd
from opencivil.verbund import widerstand as vw

#: Warum Torsion nicht nachgewiesen wird -- siehe Dateikopf.
OHNE_TORSION = (T("Torsion weist das Werkzeug beim Verbundquerschnitt nicht nach (nach Vorgabe, "
                  "nicht nachgeschlagen)."))

#: Wie die Verduebelung in die Lastfaelle eingeht -- ohne Duebel und mit.
VOLL_ANGENOMMEN = (T("Verdübelung voll angenommen, wie 5.1.2.1 es tut: Stahl und Beton tragen "
                     "zusammen, ohne Schlupf. Die Dübel prüft das Werkzeug, wo in der Kachel "
                     "«Verdübelung» Kopfbolzendübel gewählt sind."))
MIT_DUEBELN = (T("Bis zum Momentennullpunkt tragen die N Dübel eines Lastfalls N · P_Rd. Ist das "
                 "weniger als die Kraft, die Beton und Betonstahl ausserhalb der Profile bei "
                 "voller Verdübelung zusammen haben, rechnet der Fall mit Teilverdübelung "
                 "(6.1.1.6): sie tragen dann nur N · P_Rd, und Stahl und Beton haben je ihre "
                 "eigene Nulllinie. Am Momentennullpunkt trägt der Beton nichts (nach Vorgabe, "
                 "nicht nachgeschlagen)."))

#: Was einem Lastfall fuer die Verduebelung fehlen kann -- grau.
OHNE_ANZAHL = (T("Für diesen Lastfall fehlt noch die Zahl der Dübel bis zum Momentennullpunkt – "
                 "Biegung und Normalkraft rechnen mit voller Verdübelung."))
OHNE_L_E = T("Für (29) fehlt diesem Lastfall noch L_e, der Abstand der Momentennullpunkte.")
OHNE_MOMENT = (T("Ohne Moment prüft das Werkzeug die Dübel nicht: (29) gilt dem Längsschub aus "
                 "Biegung bis zum Momentennullpunkt (nach Vorgabe, nicht nachgeschlagen)."))

#: Warum volle Verduebelung verlangt ist, wo (29) nicht gilt.
NEGATIV = (T("Im Bereich negativer Momente lässt 6.1.1.6 keine Teilverdübelung zu: verlangt ist "
             "volle Verdübelung. Das Werkzeug sieht ihn, wo Beton und Betonstahl ausserhalb der "
             "Profile zusammen gezogen sind oder das Moment die Seite des Betons zieht (nach "
             "Vorgabe, nicht nachgeschlagen)."))
KAMMER = (T("Kammerbeton zählt zum Stahl: er ist mit dem Steg verbunden (5.2.1.2), nicht über die"
            " Dübel in der Fuge (nach Vorgabe, nicht nachgeschlagen)."))
UNSYMMETRISCH = (T("(29) gilt für doppelsymmetrische Stahlprofile; für diesen Baustahl nennt die "
                   "Norm keine Grenze. Verlangt ist darum volle Verdübelung (nach Vorgabe, nicht "
                   "nachgeschlagen)."))

REFERENZ_TEIL = "SIA 264:2014, 6.1.1.6; 5.1.2.1"


def _bezuege(analyse: Querschnittsanalyse,
             kennzahlen: KennzahlenVerbundQA) -> List[Eingabebezug]:
    """Schwerpunkt, Kennwerte der Materialien und was die Kennzahlen fuer die Faelle haben."""
    lesen = [f"V_{r}_Rd" for r in kennzahlen.richtungen]
    if kennzahlen.duebel is not None:
        lesen.append("P_Rd")
    return ([Eingabebezug("y_S", analyse.id_von("y_S")), Eingabebezug("z_S", analyse.id_von("z_S"))]
            + stoffbezuege(kennzahlen.verbund)
            + [Eingabebezug(k, kennzahlen.d[k].id) for k in lesen])


class VerbundBiegungQA(Lastfallnachweis):
    """Biegung und Normalkraft eines Verbundquerschnitts, je Lastfall -- siehe Dateikopf."""

    THEMA = T("Verbundquerschnitt")
    LANGNAME = T("Biegung und Normalkraft")
    ART = "M-N"
    KURZ = "verbund"

    def __init__(self, analyse: Querschnittsanalyse, lastfaelle: Sequence[Lastfall],
                 kennzahlen: KennzahlenVerbundQA,
                 abschnitte: Optional[Mapping[str, vd.Abschnitt]] = None) -> None:
        lastfaelle = list(lastfaelle)
        self.kennzahlen = kennzahlen
        self.verbund = kennzahlen.verbund
        self.duebel = kennzahlen.duebel
        self.abschnitte = dict(abschnitte or {})
        """Je Lastfall, was er ueber die Duebel weiss -- mit seinem Namen."""

        self.d_duebel = {} if self.duebel is None else grade_je_fall(
            self.kennung(analyse), lastfaelle, r"eff,\eta", T("Erfüllungsgrad Verdübelung"),
            vd.REFERENZ_GRAD, endung="verduebelung")
        super().__init__(analyse, lastfaelle, bezuege=_bezuege(analyse, kennzahlen),
                         referenz="SIA 264:2014, 5.1.2; 6.1.1",
                         gradreferenz=vw.REFERENZ_PLASTISCH, weitere=self.d_duebel.values())

    def _abschnitt(self, fall: Lastfall) -> vd.Abschnitt:
        return self.abschnitte.get(fall.name, vd.Abschnitt())

    def belastet(self, fall: Lastfall) -> bool:
        return biegung_belastet(self.analyse.biegung, fall)

    def einwirkung(self, p: Protokoll, fall: Lastfall) -> None:
        einwirkung(p, self.analyse, fall, torsion=OHNE_TORSION)

    # -- Pruefen ----------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        p.titel(self.langname)
        werte = Verbundwerte(self.verbund, e, self.analyse.wahl)
        bezug = (e.g("y_S").si * 1e3, e.g("z_S").si * 1e3)
        self._ansatz(p, werte)
        return self.je_fall(p, lambda fall, zwischen: self._ein_fall(
            p, e, werte, zwischen, bezug, fall))

    def _rechnen(self, e: Eingaben, werte: Verbundwerte, bezug: Tuple[float, float],
                 fall: Lastfall) -> vw.Fall:
        """Ein belasteter Lastfall am Querschnitt."""
        biegung = self.analyse.biegung
        M_y, M_z = biegung.wirkt(fall.M_y, fall.M_z)
        kraefte = querkraefte(e, self.verbund.stahl, self.kennzahlen, self.analyse, fall)
        anzahl = self._abschnitt(fall).anzahl
        duebel = (anzahl * e.g("P_Rd").si if self.duebel is not None and anzahl is not None
                  else None)
        return vw.rechnen(self.verbund, werte.zug, werte.druck, werte.eps, fall.N, M_y * 1e3,
                          M_z * 1e3, kraefte, bezug, biegung, werte.hochfest, duebel)

    def _ansatz(self, p: Protokoll, werte: Verbundwerte) -> None:
        p.erklaerung(
            T("Je Lastfall der plastische Zustand bei N_Ed, dessen Moment in die Richtung der "
              "Einwirkung zeigt: Baustahl und Betonstahl ganz gezogen oder ganz gedrückt, der "
              "Beton nur gedrückt, mit 0.85 f_cd über die ganze Druckzone. Er gilt, wenn jedes "
              "Blech an seiner Nulllinie in Klasse 1 oder 2 liegt und gezogener Betonstahl in der"
              " Duktilitätsklasse B oder C ist. Grosse Querkraft mindert die Bleche, in denen sie"
              " steht, wie im Stahl. Die Normalkraft bleibt, das Moment wächst in seiner "
              "Richtung, bis der Widerstand erreicht ist."))
        p.annahme(VOLL_ANGENOMMEN if self.duebel is None else MIT_DUEBELN)
        if self.duebel is not None and self.verbund.fuge[1]:
            p.annahme(KAMMER)
        p.annahme(T("Die Klasse an der plastischen Nulllinie des Lastfalls – nach Vorgabe, nicht "
                    "nachgeschlagen: die Norm sagt nicht, bei welcher Laststufe α gilt."))
        p.text(werte.kurz())
        ansatz_erfuellungsgrad(p)

    def _ein_fall(self, p: Protokoll, e: Eingaben, werte: Verbundwerte, zwischen: Zwischenwerte,
                  bezug: Tuple[float, float], fall: Lastfall) -> Fallausgang:
        x = self._rechnen(e, werte, bezug, fall)
        minderung(p, zwischen, x.querkraefte, x.abgemindert, self.verbund.stahl,
                  referenz=vw.REFERENZ_QUERKRAFT)
        N_Ed = zwischen.kraft("N_Ed", "N_{Ed}", fall.N)
        if x.alpha_N is not None:
            p.text(JENSEITS)
            return self._normalkraft(p, zwischen, x, N_Ed, T("N_Ed jenseits der reinen "
                                                             "Normalkraft."))
        _, wer = klassen(p, x.zustaende, x.freie, T("Bleche im Lastfall, mit Teilverdübelung")
                         if x.teil is not None else T("Bleche im Lastfall"))
        if x.grund:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=x.grund)
        querschnittsklasse(p, zwischen.zahl("klasse", r"\mathrm{QK}", float(x.klasse), stellen=0),
                           wer, vw.REFERENZ_KLASSE)
        if x.ohne_moment:
            if self.duebel is not None:
                p.text(OHNE_MOMENT)
            return self._normalkraft(p, zwischen, x, N_Ed, T("Reine Normalkraft."))
        return self._plastisch(p, e, werte, zwischen, x, bezug, fall)

    def _normalkraft(self, p: Protokoll, zwischen: Zwischenwerte, x: vw.Fall, N_Ed: Wert,
                     text: str) -> Fallausgang:
        """Ohne Moment, oder wo die Normalkraft allein nicht traegt: ``N_Ed`` gegen ``N_pl,Rd``."""
        zug = x.N > 0.0
        N_Rd = zwischen.kraft("N_Rd", "N_{pl,Rd}^{+}" if zug else "N_{pl,Rd}^{-}",
                              x.starr.zugkraft if zug else -x.starr.druckkraft)
        p.wert(N_Rd, titel=T("Zugwiderstand, Σ f A je Werkstoff") if zug
               else T("Druckwiderstand, Σ f A je Werkstoff"),
               referenz=REFERENZ_ZUG if zug else REFERENZ_14)
        return Fallausgang(ausgang=Vergleich(N_Ed, N_Rd), begruendung=text)

    def _plastisch(self, p: Protokoll, e: Eingaben, werte: Verbundwerte,
                   zwischen: Zwischenwerte, x: vw.Fall, bezug: Tuple[float, float],
                   fall: Lastfall) -> Fallausgang:
        M_Ed = zwischen.moment("M_Ed", "M_{Ed}", x.moment / 1e3)
        pl = x.plastisch
        # Mit Duebeln je Seite der Fuge: was in der Kammer liegt, steht fuer sich.
        teile = (None if self.duebel is None
                 else self.verbund.getrennt(werte.zug, werte.druck, x.abgemindert.stahl))
        bloecke = (x.starr.bloecke(pl.linie) if teile is None
                   else [*teile[1].bloecke(pl.linie), *teile[0].bloecke(pl.linie)])
        M_Rd = probe(p, zwischen, bloecke, self.verbund.namen, bezug,
                     self.analyse.biegung, pl,
                     titel=T("Kräfte im plastischen Zustand – je Teil und Zone, volle Verdübelung")
                     if self.duebel is not None
                     else T("Kräfte im plastischen Zustand – je Teil und Zone"),
                     referenz=vw.REFERENZ_PLASTISCH, symbol=r"M_{pl,Rd}")
        weitere: Tuple[NachweisUrteil, ...] = ()
        if teile is not None:
            urteil, M_teil = self._verduebelung(p, e, werte, zwischen, x, bezug, fall, teile)
            weitere = (urteil,)
            if M_teil is not None:
                M_Rd = M_teil
        b = beta(p, zwischen, x.beta) if x.beta is not None else None
        if b is not None:
            M_pl = M_Rd
            M_Rd = zwischen.moment("M_Rd_beta", r"M_{Rd}", b.groesse.si * M_pl.groesse.si)
            p.formel(M_Rd, r"@beta \cdot @M", {"beta": b, "M": M_pl},
                     titel=T("Plastischer Momentenwiderstand, mit β gemindert"),
                     referenz=vw.REFERENZ_BETA, name=MIT_BETA)
        wie = T("Teilverdübelt") if x.teil is not None else T("Plastisch")
        return Fallausgang(ausgang=Vergleich(M_Ed, M_Rd),
                           begruendung=T("{wie}, Klasse {klasse_text_x_klasse}, bei N_Ed = "
                                         "{x_n:.1f} kN.",
                                         wie=wie, klasse_text_x_klasse=klasse_text(x.klasse),
                                         x_n=x.N / 1000.0),
                           weitere=weitere)

    # -- Verduebelung -------------------------------------------------------------

    def _verduebelung(self, p: Protokoll, e: Eingaben, werte: Verbundwerte,
                      zwischen: Zwischenwerte, x: vw.Fall, bezug: Tuple[float, float],
                      fall: Lastfall, teile: Tuple[Starrplastisch, Starrplastisch],
                      ) -> Tuple[NachweisUrteil, Optional[Wert]]:
        """
        ``η`` gegen (29) oder eins -- und mit Teilverduebelung ihr
        Momentenwiderstand (siehe Dateikopf). ``teile``: Beton und Stahl je
        auf ihrer Seite der Fuge.
        """
        d_grad = self.d_duebel[fall.name]
        anzahl = self._abschnitt(fall).anzahl

        def urteil(ausgang: Ausgang, text: str) -> NachweisUrteil:
            """Die letzte Zeile der Verduebelung in die Herleitung -- und ihr Urteil."""
            Fallausgang(ausgang=ausgang, begruendung=text).schluss(p, d_grad)
            return self.urteil(d_grad, fall.name, ausgang, text, art=T("Dübel"),
                               langname=T("Verdübelung"))

        p.titel(T("Verdübelung"), ebene=4)
        gedrueckt = x.N_c < 0.0
        N_c = zwischen.kraft("N_c_f", "N_{c,f}", abs(x.N_c),
                             T("Kraft in Beton und Betonstahl ausserhalb der Profile, bei voller "
                               "Verdübelung"))
        p.formel(N_c, r"\left|\sum F_{i}\right|_{\mathrm{Beton,\ Betonstahl}}", {},
                 titel=T("Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, "
                         "zusammen gedrückt") if gedrueckt else
                 T("Beton und Betonstahl ausserhalb der Profile bei voller Verdübelung, "
                   "zusammen gezogen"),
                 name="Kraft im Beton bei voller Verdübelung")
        if anzahl is None:
            return urteil(NICHT_FUEHRBAR, OHNE_ANZAHL), None
        if x.N_c == 0.0:
            return urteil(UNBESCHRAENKT, T("Ausserhalb der Profile tragen Beton und Betonstahl "
                                           "nichts: die Dübel bleiben ohne Längsschub.")), None
        P_Rd = e["P_Rd"]
        N = zwischen.zahl("N", "N", float(anzahl),
                          T("Dübel zwischen dem Schnitt und dem Momentennullpunkt"), stellen=0)
        p.wert(N, titel=T("Dübel bis zum Momentennullpunkt, wie angegeben"))
        N_f = zwischen.zahl("N_f", "N_f", abs(x.N_c) / P_Rd.groesse.si,
                            T("Dübel für volle Verdübelung"), stellen=2)
        p.formel(N_f, r"\frac{@N_c}{@P}", {"N_c": N_c, "P": P_Rd},
                 titel=T("Dübel für volle Verdübelung"), referenz=vd.REFERENZ_GRAD,
                 name="Dübel für volle Verdübelung")
        eta = zwischen.zahl("eta", r"\eta", anzahl / N_f.groesse.si, T("Verdübelungsgrad"))
        p.formel(eta, r"\frac{@N}{@N_f}", {"N": N, "N_f": N_f}, titel=T("Verdübelungsgrad"),
                 referenz=vd.REFERENZ_GRAD, name="Verdübelungsgrad")
        verlangt = self._verlangt(p, werte, zwischen, x, self._abschnitt(fall))
        u = (urteil(NICHT_FUEHRBAR, OHNE_L_E) if verlangt is None else
             urteil(Vergleich(verlangt, eta),
                    T("η = {eta:.2f}, verlangt {verlangt:.2f}.", eta=eta.groesse.si,
                      verlangt=verlangt.groesse.si)))
        if x.teil is None:
            return u, None
        return u, self._teilverduebelt(p, x, bezug, fall, N, P_Rd, teile)

    def _verlangt(self, p: Protokoll, werte: Verbundwerte, zwischen: Zwischenwerte,
                  x: vw.Fall, abschnitt: vd.Abschnitt) -> Optional[Wert]:
        """Der kleinste Verduebelungsgrad: nach (29) oder eins -- ``None``, wo ``L_e`` fehlt."""
        negativ = vd.negativ(x.plastisch.linie.n, self.verbund.zum_beton, x.N_c)
        if negativ or not self.verbund.doppelsymmetrisch:
            p.text(NEGATIV if negativ else UNSYMMETRISCH)
            eins = zwischen.zahl("eta_min", r"\eta_{min}", 1.0, T("Verlangter Verdübelungsgrad"))
            p.wert(eins, titel=T("Volle Verdübelung verlangt"), referenz=vd.REFERENZ_VOLL)
            return eins
        if abschnitt.L_e is None:
            return None
        L_e = zwischen.wert("L_e", "L_e", Groesse(abschnitt.L_e, M), 1,
                            T("Abstand der Momentennullpunkte"))
        f_y_zahl = werte.stahl.zahl(self.verbund.stahl.teile[0].gruppe, "f_y")
        f_y = zwischen.spannung("f_y", "f_y", f_y_zahl * 1e6, T("Fliessgrenze des Profils"))
        eta_min = zwischen.zahl("eta_min", r"\eta_{min}", vd.eta_min(f_y_zahl, abschnitt.L_e),
                                T("Kleinster Verdübelungsgrad"))
        if abschnitt.L_e > vd.L_E_BIS:
            p.wert(eta_min, titel=T("L_e über {vd.L_E_BIS:g} m: volle Verdübelung verlangt", vd=vd),
                   referenz=vd.REFERENZ_GRAD)
        else:
            p.formel(eta_min, r"\max\left(1 - \frac{355\ \mathrm{N}/\mathrm{mm}^{2}}{@f_y} \cdot "
                              r"\left(0.75 - 0.03 \cdot @L_e\right);\ 0.4\right)",
                     {"f_y": f_y, "L_e": L_e}, titel=T("Kleinster Verdübelungsgrad, Profil "
                                                       "doppelsymmetrisch"),
                     referenz=vd.REFERENZ_GRAD, empirisch={"L_e": M},
                     name="Kleinster Verdübelungsgrad")
        return eta_min

    def _teilverduebelt(self, p: Protokoll, x: vw.Fall, bezug: Tuple[float, float],
                        fall: Lastfall, N: Wert, P_Rd: Wert,
                        teile: Tuple[Starrplastisch, Starrplastisch]) -> Wert:
        """Der Momentenwiderstand mit Teilverduebelung, mit seiner Probe."""
        p.titel(T("Teilverdübelung"), ebene=4)
        teil = Zwischenwerte(f"{self.id}.{fall.kennung}.teil")
        F = teil.kraft("F_D", "F_D", x.duebel,
                       T("Was die Dübel bis zum Momentennullpunkt tragen"))
        p.formel(F, r"@N \cdot @P", {"N": N, "P": P_Rd},
                 titel=T("Was die Dübel tragen – weniger als N_c,f"), referenz=REFERENZ_TEIL,
                 name="Was die Dübel tragen")
        stahl = T("der Stahl mit dem Kammerbeton") if self.verbund.fuge[1] else T("der Baustahl")
        p.text(T("Beton und Betonstahl ausserhalb der Profile tragen zusammen nur diese Kraft, "
                 "{stahl} den Rest von N_Ed; jeder Teil hat seine eigene Nulllinie, beide mit "
                 "derselben Zugrichtung.", stahl=stahl))
        beton, baustahl = teile
        bloecke = [*baustahl.bloecke(x.teil.stahl), *beton.bloecke(x.teil.beton)]
        return probe(p, teil, bloecke, self.verbund.namen, bezug, self.analyse.biegung, x.teil,
                     titel=T("Kräfte mit Teilverdübelung – je Teil und Zone"),
                     referenz=REFERENZ_TEIL, symbol=r"M_{Rd}")


class VerbundQuerkraftQA(StahlQuerkraftQA):
    """Die Querkraft eines Verbundquerschnitts, je Lastfall: wie im Stahl -- siehe Dateikopf."""

    THEMA = T("Verbundquerschnitt")
    REFERENZ = vw.REFERENZ_SCHUB
