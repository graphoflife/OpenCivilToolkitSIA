"""
opencivil/pfahl/hilfe.py -- was hinter dem Fragezeichen eines Pfahls steht.

VERANTWORTUNG:
Die Hilfe je Kapitel der Maske eines Pfahls -- Pfahl, Querschnitt,
Grundwasser, äusserer Widerstand, Fuss, Querlast, Schichten,
Einwirkungen --, je mit ihren Zeilen und, wo es eine gibt, der Formel. Die
Seite zeigt sie nur (web/js/pfahl.js, ``katalog.pfahl.hilfe``).

EINE STELLE:
Jede Zahl darin ist die Konstante, mit der der Kern rechnet, jeder Verweis
auf das Buch der aus :mod:`opencivil.pfahl.buch`. Bis 2026-12-11 stand die
Hilfe in der Seite und schrieb sie ab (TODO vom 2026-11-15, Punkt 5).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict

from opencivil.core.einheiten import KN_PRO_M3, knapp
from opencivil.core.sprache import T
from opencivil.material.basis import ERDBESCHLEUNIGUNG
from opencivil.material.fluessigkeit import FLUESSIGKEIT_VORLAGEN, FLUESSIGKEITSSORTEN
from opencivil.pfahl import buch
from opencivil.pfahl.aussen import GAMMA_M
from opencivil.pfahl.innen_quer import HEBELARM, WENDEL
from opencivil.pfahl.pfahl import ADHAESION, ETA_I_HOECHSTENS, ETA_I_REGEL, Grundlage
from opencivil.pfahl.quer import GAMMA_M_QUER, GAMMA_M_QUER_REFERENZ
from opencivil.pfahl.steifigkeit import GAMMA_E, GAMMA_E_REFERENZ
from opencivil.querschnitt.fachwerk import ALPHA_MAX, ALPHA_MIN, ALPHA_ZUG


def _wasser() -> str:
    """Was das Wasser wiegt, ρ·g -- so, wie die Flüssigkeit es rechnet."""
    raumlast = next(v for v in FLUESSIGKEIT_VORLAGEN if v.kurzname == "gamma_fl")
    gamma = raumlast.funktion(FLUESSIGKEITSSORTEN["Wasser"].werte()["rho_fl"], ERDBESCHLEUNIGUNG)
    return f"{knapp(gamma.in_einheit(KN_PRO_M3), 1)} {KN_PRO_M3.beschriftung}"


def _eta(grundlage: Grundlage) -> str:
    return f"{grundlage.eta_grenze:.1f}"


#: Der Teil von φ'_k und c'_k beim örtlichen Abscheren, als Bruch: «2/3».
_ABSCHEREN = Fraction(buch.ABSCHEREN).limit_denominator(12)

#: Was ein Kapitel zeigt: ``zeilen`` je Zeichen und Satz, dazu ``formel``.
HILFE: Dict[str, dict] = {
    "pfahl": {
        "zeilen": [
            [T("Tiefen"),
             T("ab Oberkante Terrain nach unten: der Kopf in t_K, der Fuss in t_K + L, "
                         "das Grundwasser in t_w")],
            ["D", T("beim Bohrpfahl verrohrt aussen an der Verrohrung, unverrohrt der des "
                    "Bohrwerkzeugs (SIA 267:2013, 9.5.2.4.7); beim Mikropfahl der des "
                    "Verpresskörpers")],
        ],
    },
    "querschnitt": {
        "zeilen": [
            ["η_i", T("Umrechnungsfaktor des inneren Widerstands, in der Regel höchstens "
                       "{ETA_I_REGEL:.1f}, mit verlässlicher Prüfung der Integrität bis "
                       "{ETA_I_HOECHSTENS:.1f} (SIA 267:2013, 9.5.2.4.4, 9.5.2.4.9)",
                       ETA_I_REGEL=ETA_I_REGEL, ETA_I_HOECHSTENS=ETA_I_HOECHSTENS)],
            [T("Mikropfahl"), T("es trägt nur das Tragglied aus Stahl, aussen um die Abrostung Δt "
                             "verkleinert")],
            [T("M im Pfahl"),
             T("in jeder Tiefe |M| ≤ η_i·M_Rd(N/η_i), mit der Normalkraft dort; im "
                             "Bohrpfahl um die Längszugkraft aus der Querkraft vermindert, F_tVd "
                             "= |V|·cot α (SIA 262:2025, 4.3.3.4.11)")],
            [T("V im Pfahl"), T("Bohrpfahl: Fachwerk mit z = {HEBELARM:.1f}·d, die Wendel zu "
                             "{round_wendel} % von Bügeln (SIA 262:2025, 4.3.3.4.4), α "
                             "{ALPHA_MIN}° bis {ALPHA_MAX}°, unter Zug ab {ALPHA_ZUG}°; "
                             "Mikropfahl: A_v·f_yd/√3 mit A_v = 2·A/π (SIA 263:2013, 5.1.4.1) – "
                             "beides mal η_i",
                             HEBELARM=HEBELARM, round_wendel=round(WENDEL * 100),
                             ALPHA_MIN=ALPHA_MIN, ALPHA_MAX=ALPHA_MAX,
                             ALPHA_ZUG=ALPHA_ZUG)],
        ],
        "formel": "R_i,d = η_i·R_mat,d",
    },
    "grundwasser": {
        "zeilen": [
            ["t_w", T("ab Oberkante Terrain bis zum höchsten Grundwasserspiegel; darunter zählt "
                      "in den Schichten γ_g − γ_w")],
            [T("Wasser"), T("eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, beim "
                         "Wasser {_wasser}", _wasser=_wasser())],
        ],
    },
    "aussen": {
        "zeilen": [
            ["η_a", T("Umrechnungsfaktor des äusseren Widerstands, höchstens "
                       "{berechnung} aus einer Berechnung, {erfahrung} aus Erfahrung oder einem "
                       "dynamischen Versuch, {statisch} aus einem statischen Versuch (SIA "
                       "267:2013, 9.5.2.2.5); kleiner, wo die Zuverlässigkeit nicht hoch ist "
                       "(9.5.2.2.6)",
                       berechnung=_eta(Grundlage.BERECHNUNG), erfahrung=_eta(Grundlage.ERFAHRUNG),
                       statisch=_eta(Grundlage.STATISCH))],
            ["γ_M,a", T("{druck:.1f} auf Druck, {zug:.1f} auf Zug (SIA 267:2013, 9.5.2.2.4) – "
                        "fest, keine Eingabe", druck=GAMMA_M[True][0], zug=GAMMA_M[False][0])],
        ],
        "formel": "R_a,d = η_a·(R_b,k + R_s,k)/γ_M,a",
    },
    "fuss": {
        "zeilen": [
            [T("Fuss"), T("drainiert (c·N_c + σ'_v·N_q)·X ({buch.KAP_SPITZE}), undrainiert s_u·N_c "
                       "mit N_c ≤ {knapp_max_buch_nc_werte} ({buch.KAP_SPITZE_UNDRAINIERT}); "
                       "örtliches Abscheren mit {_ABSCHEREN} von φ'_k und c'_k "
                       "({buch.KAP_ABSCHEREN})",
                       buch=buch, knapp_max_buch_nc_werte=knapp(max(buch.NC_WERTE), 2),
                       _ABSCHEREN=_ABSCHEREN)],
        ],
    },
    "querlast": {
        "zeilen": [
            [T("Kopf"), T("frei drehbar: ein Moment am Kopf ist Einwirkung; eingespannt, etwa in "
                       "einer steifen Pfahlkopfplatte: der Kopf dreht sich nicht, das Moment dort"
                       " ist Reaktion")],
            ["t_red", T("bis in diese Tiefe unter Terrain wächst die Bettung quer linear von null"
                        " an – die Norm verlangt nur, sie nahe der Oberfläche abzumindern (SIA "
                        "267:2013, 9.5.4.5)")],
            ["R_tr,k", T("Widerstand quer: der kleinste Bruch – der ganze Pfahl gedreht oder "
                         "verschoben, oder ein Gelenk, wo das Moment den Biegewiderstand erreicht"
                         " (SIA 267:2013, 9.4.4.2.2); der Biegewiderstand mit f_ck und f_yk, mal "
                         "η_i")],
            ["η_a,tr", T("Umrechnungsfaktor quer: R_tr,k wird immer gerechnet, also höchstens "
                          "{_eta_grundlage_berechnung} (SIA 267:2013, 9.5.2.3.2, 9.5.2.2.5)",
                          _eta_grundlage_berechnung=_eta(Grundlage.BERECHNUNG))],
            [T("γ_M,a quer"), T("{GAMMA_M_QUER:.1f}, der kleinste Wert der Norm "
                              "({GAMMA_M_QUER_REFERENZ}) – fest, keine Eingabe",
                              GAMMA_M_QUER=GAMMA_M_QUER,
                             GAMMA_M_QUER_REFERENZ=GAMMA_M_QUER_REFERENZ)],
            [T("Bettung"),
             T("in keiner Tiefe darf die Bettungskraft der Verläufe den Erdwiderstand "
                          "p_E,d = η_a,tr·p_E,k/{GAMMA_M_QUER:.1f} übersteigen (SIA 267:2013, "
                          "9.5.4.5)", GAMMA_M_QUER=GAMMA_M_QUER)],
        ],
        "formel": "R_tr,d = η_a,tr·R_tr,k/γ_M,a",
    },
    "schichten": {
        "zeilen": [
            [T("Folge"), T("vom Terrain an nach unten; unter dem Fuss muss noch Boden sein")],
            [T("Boden"), T("je Schicht ein Boden aus den Materialien: seine Raumlasten, seine "
                           "Festigkeit und sein Steifemodul gelten für die Schicht")],
            ["γ, γ_g", T("die Raumlasten des Bodens über und unter dem Wasser; darunter zählt "
                         "γ_g − γ_w")],
            ["drainiert", T("q_s,k = K·σ'_v·tan δ, mit δ = k_δ·φ'_k; rau δ ≈ φ'_k, K an einem "
                            "Bohrpfahl höchstens etwa K₀ = 1 − sin φ'_k ({buch.KAP_MANTEL})",
                            buch=buch)],
            ["undrainiert", T("q_s,k = α·s_u,k; {adhaesion} ({kapitel})", adhaesion=ADHAESION,
                              kapitel=buch.KAP_MANTEL)],
            ["eingegeben", T("q_s,k, etwa aus dem geotechnischen Bericht; eine Schicht, die nicht"
                             " trägt, mit null – sie hat dann auch längs keine Feder")],
            ["E_s,k", T("Steifemodul: am Mantel die Feder {knapp_buch_cassan_mantel}·E_s,k, "
                        "am Fuss {knapp_buch_cassan_fuss}·E_s,k (Cassan, {buch.KAP_FEDERN}), quer"
                        " k_s = E_s,k/D (SIA 267:2013, 9.5.4.5, (53)); in der Tragsicherheit "
                        "E_s,k/{GAMMA_E:.1f} ({GAMMA_E_REFERENZ})",
                        knapp_buch_cassan_mantel=knapp(buch.CASSAN_MANTEL, 3),
                        knapp_buch_cassan_fuss=knapp(buch.CASSAN_FUSS, 3),
                        buch=buch, GAMMA_E=GAMMA_E,
                        GAMMA_E_REFERENZ=GAMMA_E_REFERENZ)],
            ["quer", T("Erdwiderstand p_E,k: vorne passiv, hinten aktiv, nach Rankine ohne "
                       "Reibung am Pfahl – drainiert mit φ'_k und c'_k ({buch.KAP_ERDDRUCK}), "
                       "undrainiert mit s_u,k ({buch.KAP_ERDDRUCK_UNDRAINIERT}) –, beides auf der"
                       " Breite {knapp_buch_breite_schmal}·D ({buch.KAP_SCHMAL})",
                       buch=buch, knapp_buch_breite_schmal=knapp(buch.BREITE_SCHMAL, 2))],
        ],
        "formel": "R_s,k = π·D·Σ h·q_s,k",
    },
    "einwirkungen": {
        "zeilen": [
            ["N_Ed", T("Normalkraft am Pfahlkopf, Druck positiv, Zug negativ")],
            ["H_Ed", T("Querkraft am Pfahlkopf")],
            ["M_Ed", T("Moment am frei drehbaren Kopf, positiv, wenn es dreht wie H_Ed über dem "
                       "Kopf; am eingespannten Kopf ist das Moment Reaktion")],
            [T("Druck"), T("N_Ed ≤ R_a,d und N_Ed ≤ R_i,d")],
            [T("Zug"), T("Z_Ed = −N_Ed ≤ R_a,d,Z (nur der Mantel) und ≤ R_i,d,Z (nur der Stahl)")],
            [T("Quer"), T("|H_Ed| ≤ R_tr,d, dazu in jeder Tiefe die Bettungskraft ≤ p_E,d; ein "
                       "Moment ohne Querkraft prüft nur die Bettungskraft")],
        ],
        "formel": "E_d ≤ R_d (SIA 267:2013, 9.5.3.1, (52))",
    },
}
