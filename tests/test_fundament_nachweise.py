"""
tests/test_fundament_nachweise.py -- die Nachweise der Fundamente aus Stahlbeton.

Das Beispiel des Plans (ein Streifen 3 m unter einer Wand 0.4 m), je Nachweis
eine Rechnung von Hand, das Durchstanzen gegen die App «Durchstanzen» mit
denselben Zahlen, der Schnitt in der Bodenplatte nach Figur 24c -- und für
jede Form und Spielart, dass jede Formel der Herleitung rechnet, was sie
zeigt.
"""

from __future__ import annotations

import math
import unittest
from itertools import product

from opencivil.core import formelbaum as fb
from opencivil.core.einheiten import (
    EINHEITSLOS, GRAD, KN, KN_PRO_M, KN_PRO_M3, KNM, KNM_PRO_M, M, M2, MM, MN_PRO_M2, Groesse,
)
from opencivil.core.nachweis import Stand
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.fundament import nachweise, schnitte
from opencivil.fundament.bauteil import (
    Einzelfundament, Kombinationsart, Lastkombination, Streifenfundament,
)
from opencivil.fundament.geometrie import Form, Geometrie, Plattenseiten, Seiten, Stuetzenform
from opencivil.fundament.pressung import streifenpressung
from opencivil.material.beton import beton
from opencivil.material.betonstahl import betonstahl
from opencivil.nachweis import oertliche_pressung, ueberdeckung, verankerung
from opencivil.nachweis.verankerung import Endausbildung
from opencivil.projekt import Projekt
from opencivil.querschnitt.platte import Richtung

#: C30/37 und B500B, wie die Bibliothek sie hat.
F_CK = 30.0
F_CD = 20.0
TAU_CD = 0.3 * math.sqrt(F_CK) / 1.5
F_YD = 500.0 / 1.15
E_S = 200000.0
K_G = 1.2
"""(37) für D_max = 32 mm: 48/(16 + 32) = 1.0, also die untere Grenze 1.2."""

TS, GZ = Kombinationsart.TRAGSICHERHEIT, Kombinationsart.GEBRAUCH


def vorgaben(**mehr):
    """Die Zahlen der Proben -- in SI, was der Kern sonst aus der Maske bekäme."""
    v = dict(B_x=Groesse(2.4, M), B_y=Groesse(2.0, M), h=Groesse(0.6, M), h_R=Groesse(0.3, M),
             a_A=Groesse(0.05, M), alpha=Groesse(60, GRAD), h_P=Groesse(0.3, M),
             c_x=Groesse(0.4, M), c_y=Groesse(0.4, M), D=Groesse(0.4, M),
             gamma_A=Groesse(20, KN_PRO_M3), h_A=Groesse(0.5, M),
             c_u=Groesse(50, MM), c_s=Groesse(50, MM), phi_x=Groesse(16, MM), s_x=Groesse(150, MM),
             phi_y=Groesse(16, MM), s_y=Groesse(150, MM), c_o=Groesse(40, MM),
             phi_o=Groesse(12, MM), s_o=Groesse(200, MM), phi_P=Groesse(12, MM),
             A_E=Groesse(25, M2), b_E=Groesse(5, M), M_E=Groesse(30, MN_PRO_M2),
             gamma_G_sup=Groesse(1.35, EINHEITSLOS), gamma_G_inf=Groesse(1.0, EINHEITSLOS),
             gamma_G_kipp=Groesse(0.9, EINHEITSLOS), D_max=Groesse(32, MM))
    v.update(mehr)
    return v


def kombination(name, art, N, M_x=0.0, M_y=0.0, V_x=0.0, V_y=0.0, *, streifen=False):
    kn, knm = (KN_PRO_M, KNM_PRO_M) if streifen else (KN, KNM)
    return Lastkombination(name, art, Groesse(N, kn), Groesse(M_x, knm), Groesse(M_y, knm),
                           Groesse(V_x, kn), Groesse(V_y, kn))


def rechnen(klasse=Einzelfundament, form=Form.QUADER, kombinationen=None, mehr=None, **kw):
    """Fundament, Lösung und Nachweise -- alle gerechnet."""
    streifen = klasse is Streifenfundament
    if kombinationen is None:
        kombinationen = [kombination("LK 1", TS, 1200, 150, 0 if streifen else 80, 30,
                                     streifen=streifen),
                         kombination("Gebrauch", GZ, 850, 60, streifen=streifen)]
    werk = Rechenwerk()
    f = klasse(name="F1", kennung="f1", praefix="fundament.f1", form=form,
               beton=beton("C30/37"), stahl=betonstahl("B500B"), vorgaben=vorgaben(**(mehr or {})),
               kombinationen=kombinationen, **kw)
    f.ins_rechenwerk(werk)
    alle = nachweise.nachweise(f)
    for n in alle:
        werk.registriere(n)
    return f, werk.loese(f.rechnung.id, *(n.id for n in alle)), alle


def urteil(loesung, name):
    return next(u for u in loesung.urteile if u.name == name)


def wert(loesung, teil):
    """Der Wert, dessen Kennung ``teil`` enthält, gross oder klein -- der erste in der Herleitung."""
    return next(b.formelzeile.resultat.groesse.si for b in loesung.protokoll.gleichungen()
                if teil.lower() in getattr(b, "wert_id", "").lower())


def falsch_gerechnet(loesung):
    """Die Formeln, die nicht rechnen, was sie zeigen -- wie im Schnappschuss."""
    falsch = []
    for block in loesung.protokoll.gleichungen():
        zeile = block.formelzeile
        if zeile is None or zeile.vorlage is None or not math.isfinite(zeile.resultat.groesse.si):
            continue
        try:
            ist = fb.rechnen(fb.lesen(zeile))
        except fb.Unlesbar:
            continue
        soll = zeile.resultat.groesse
        moeglich = (soll.si, soll.zahl) if zeile.empirisch else (soll.si,)
        if not any(math.isclose(ist, s, rel_tol=1e-9, abs_tol=1e-12) for s in moeglich):
            falsch.append((block.titel, ist, soll.si))
    return falsch


class TestPlanbeispiel(unittest.TestCase):
    """
    Ein Streifen B = 3 m unter einer Wand 0.4 m, N = 1000 kN/m und
    M = 300 kNm/m: e = 0.3 m im Kern, die Pressung ein Trapez von 533 bis
    133 kN/m². Am Anschnitt, 1.3 m vom Rand, gibt sie
    360·1.3²/2 + 133.3·1.3³/3 = 401.8 kNm/m. Gleichmässig über die wirksame
    Breite b' = B − 2e verteilt wären es 416.7·1.3²/2 = 352.1 kNm/m -- das
    rechnet der Kern nicht: im Beton gilt die lineare Verteilung.
    """

    def test_moment_am_anschnitt(self):
        f, loesung, _ = rechnen(Streifenfundament, mehr=dict(B_x=Groesse(3.0, M),
                                                              h=Groesse(0.8, M)),
                                kombinationen=[kombination("LK", TS, 1000, 300, streifen=True)])
        M_Ed = wert(loesung, "nachweis.biegung.lk.M_Ed")
        soll = 360e3 * 1.3 ** 2 / 2 + (400e3 / 3.0) * 1.3 ** 3 / 3
        self.assertAlmostEqual(M_Ed, soll, delta=1.0)
        self.assertAlmostEqual(M_Ed / 1e3, 401.8, delta=0.05)
        self.assertGreater(M_Ed / 1e3 - 352.1, 40.0)

    def test_dieselbe_zahl_aus_den_schnitten(self):
        g = Geometrie(Form.QUADER, 3.0, 1.0, 0.8, 0.4, 1.0, streifen=True)
        druck = streifenpressung(1000e3, 300e3, 3.0)
        stellen = schnitte.biegung(g, druck, Richtung.X, a_s=1e-3, d_von_h=lambda h: h - 0.06,
                                   f_yd=F_YD * 1e6, f_cd=F_CD * 1e6)
        self.assertAlmostEqual(schnitte.massgebend(stellen).M / 1e3, 401.8, delta=0.05)


class TestQuerkraftVonHand(unittest.TestCase):
    """
    Ein Streifen 2.4 m unter N = 600 kN/m mittig: σ = 250 kN/m². Der Schnitt
    d_v/2 = 271 mm vor dem Anschnitt, 0.729 m vom Rand: V = 182.3 kN/m,
    m = 66.4 kNm/m. m_Rd aus dem Spannungsblock, ε_v nach (39), k_d (36),
    v_Rd (35).
    """

    def test_widerstand(self):
        f, loesung, _ = rechnen(Streifenfundament,
                                kombinationen=[kombination("LK", TS, 600, streifen=True)])
        d = 600 - 50 - 8                                  # mm
        rest = 1.2 - 0.2 - d / 2e3                        # m, vom Schnitt zum Rand
        V = 250.0 * rest                                  # kN/m
        m = 250.0 * rest ** 2 / 2                         # kNm/m
        a_s = math.pi * 16 ** 2 / 4 / 150                 # mm²/mm
        F_s = a_s * F_YD                                  # N/mm
        a = F_s / F_CD                                    # mm
        m_Rd = F_s * (d - a / 2) / 1e3                    # kNm/m
        eps = F_YD / E_S * m / m_Rd
        k_d = 1 / (1 + eps * d * K_G)
        v_Rd = k_d * TAU_CD * d                           # kN/m
        u = urteil(loesung, "Querkraft – LK")
        self.assertAlmostEqual(u.erfuellungsgrad.si, v_Rd / V, places=6)
        self.assertAlmostEqual(wert(loesung, "nachweis.querkraft.lk.V_Ed") / 1e3, V, places=6)


class TestDurchstanzenWieDieApp(unittest.TestCase):
    """
    Dasselbe Fundament wie in der App «Durchstanzen»: eine Innenstütze
    400 × 400 in einer Bodenplatte h = 600, Ø16/150 in beiden Lagen,
    V_d = 1200 kN, die Pressung 1200/(2.4·2.0) = 250 kN/m² im Schnitt
    abgezogen, Näherungsstufe 1 mit r_s = 0.22·l gleich dem Abstand der
    Achse vom Rand, k_e aus der Exzentrizität null. Beide müssen
    denselben Widerstand und dieselbe Querkraft finden.
    """

    def test_gleicher_erfuellungsgrad(self):
        _, loesung, _ = rechnen(kombinationen=[kombination("LK", TS, 1200)])
        fundament = urteil(loesung, "Durchstanzen – LK")
        p = Projekt(name="Probe")
        b, s = p.beton("C30/37"), p.stahl("B500B")
        p.durchstanzen("S", b.kennung, s.kennung, plattenart="bodenplatte", stufe="1", h=600.0,
                       c=50.0, phi_x=16.0, s_x=150.0, phi_y=16.0, s_y=150.0, b_x=400.0,
                       b_y=400.0, D_max=32.0, V_d=1200.0, q_d=250.0, ke="exzentrizitaet",
                       e_x=0.0, e_y=0.0, l_x=1.2 / 0.22, l_y=1.0 / 0.22)
        aufbau = p.aufbauen()
        app = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        stelle = aufbau.feld("durchstanzen")[p.durchstanzstellen[0].kennung]
        vergleich = next(u for u in app.urteile if u.raum == stelle.id)
        self.assertAlmostEqual(fundament.erfuellungsgrad.si, vergleich.erfuellungsgrad.si,
                               places=6)


class TestBodenplatte(unittest.TestCase):
    """
    Figur 24c: der Schnitt in der Platte 0.5·d_v innerhalb der einspringenden
    Ecke, d_v der Platte. Die Vertiefung ist oben 2.4 + 2·0.3/tan 60°
    breit; der Schnitt umschliesst ein Rechteck, dessen Seiten länger als
    3·d_v sind: es zählen nur die Ecken, 4 · 2 · 1.5·d_v (Figur 23a).
    """

    def test_schnitt(self):
        _, loesung, _ = rechnen(form=Form.VERTIEFUNG,
                                kombinationen=[kombination("LK", TS, 1200)])
        d_P = 0.300 - 0.050 - 0.012
        zu = 2 * 0.3 / math.tan(math.radians(60))
        A_u = (2.4 + zu - d_P) * (2.0 + zu - d_P)
        self.assertAlmostEqual(wert(loesung, "durchstanzen_platte.lk.A_u"), A_u, places=9)
        self.assertAlmostEqual(wert(loesung, "durchstanzen_platte.lk.u"), 12 * d_P, places=9)
        self.assertAlmostEqual(wert(loesung, "durchstanzen_platte.lk.V_red"),
                               1200e3 / 25.0 * (25.0 - A_u), places=6)

    def test_streifen_mit_platte(self):
        """Die Last über b_E = 5 m; der Schnitt 0.5·d_v vor der Ecke, gezählt bis zur Mitte von b_E."""
        _, loesung, _ = rechnen(Streifenfundament, form=Form.VERTIEFUNG,
                                kombinationen=[kombination("LK", TS, 500, streifen=True)])
        d_P = 0.300 - 0.050 - 0.012
        zu = 0.3 / math.tan(math.radians(60))
        x_V = 1.2 + zu - d_P / 2
        self.assertAlmostEqual(wert(loesung, "querkraft_platte.lk.V_Ed"),
                               500e3 / 5.0 * (2.5 - x_V), places=6)


class TestVonHand(unittest.TestCase):
    """Die übrigen Nachweise am Quader 2.4 × 2.0 × 0.6 m, je eine Zahl von Hand."""

    @classmethod
    def setUpClass(cls):
        cls.fundament, cls.loesung, _ = rechnen(oben=True, endausbildung=Endausbildung.AUFGEBOGEN)

    def grad(self, name):
        return urteil(self.loesung, name).erfuellungsgrad.si

    def kennwert(self, name):
        """Ein Kennwert des Betons, wie das Rechenwerk ihn gerechnet hat."""
        return self.loesung.werte[self.fundament.beton.id_von(name)].groesse.si

    def test_oertliche_pressung(self):
        """a_1 = min(2.0; 0.6) = 0.6 = b_1: k_c = √(0.36/0.16) = 1.5; σ = 1200/0.16 = 7.5 N/mm²."""
        self.assertAlmostEqual(self.grad("Örtliche Pressung – LK 1"), 1.5 * F_CD / 7.5)

    def test_sproedes_versagen(self):
        """M_r = k_t·f_ctm·B_y·h²/6, k_t = 1/(1 + 0.5·0.2); M_Rd aus dem Block über B_y."""
        f_ctm = self.kennwert("f_ctm")
        M_r = 1 / (1 + 0.5 * 0.2) * f_ctm * 2.0 * 0.36 / 6
        F_s = math.pi * 16 ** 2 / 4 / 150 * 2.0 * F_YD * 1e3      # N
        a = F_s / (2.0 * F_CD * 1e6)
        M_Rd = F_s * (0.542 - a / 2)
        self.assertAlmostEqual(self.grad("Sprödes Versagen – x-Richtung"), M_Rd / M_r, places=9)

    def test_mindestbewehrung(self):
        """h_eff = 0.5 m, k_t = 0.8: N = 0.25·0.8·f_ctm je Meter gegen a_s·f_yk."""
        f_ctm = self.kennwert("f_ctm")
        a_s = math.pi * 16 ** 2 / 4 / 0.150 * 1e-6
        self.assertAlmostEqual(self.grad("Mindestbewehrung gegen Risse – unten, x-Richtung"),
                               a_s * 500e6 / (0.25 * 0.8 * f_ctm), places=9)

    def test_verankerung_aufgebogen(self):
        """
        Die Verankerung beginnt am Rand: 0.2 + 3·0.534 > 1.2. Es bleibt der
        lotrechte Schenkel 600 − 50 − 40 = 510 mm gegen (108) mit c_d = 50 mm.
        """
        l_bd = (50 * 16 * (F_YD / 435) ** 1.5 * (25 / F_CK) ** 0.5 * (16 / 20) ** (1 / 3)
                * (1.5 * 16 / 50) ** 0.5)
        self.assertAlmostEqual(self.grad("Verankerung – x-Richtung"), 510 / l_bd, places=9)

    def test_stababstand_und_querbewehrung(self):
        self.assertAlmostEqual(self.grad("Stababstand – unten, x-Richtung"), 300 / 150)
        self.assertAlmostEqual(self.grad("Querbewehrung – x-Richtung"), 5.0)

    def test_ueberdeckung(self):
        """Auf der Sauberkeitsschicht nach Tabelle 18, XC2: 35 mm gegen c_u = 50 mm."""
        self.assertAlmostEqual(self.grad("Überdeckung – unten"), 50 / 35)

    def test_steifigkeit(self):
        """K = E_cm/(12·M_E)·(h/B)³."""
        E_cm = self.kennwert("E_cm")
        K = E_cm / 30e6 / 12 * (0.6 / 2.4) ** 3
        self.assertAlmostEqual(self.grad("Steifigkeit gegenüber dem Boden – x-Richtung"), K / 0.1)


class TestObereBewehrung(unittest.TestCase):
    """
    Ein Streifen 2.4 m unter N = 100 kN/m, M = 120 kNm/m: mit dem Gewicht
    unter γ_G,inf klafft die Fuge. Das Gewicht über dem abgehobenen Teil
    jenseits des Anschnitts hängt mit γ_G,sup an der oberen Bewehrung.
    """

    def test_ohne_obere_bewehrung_verfehlt(self):
        loesung = rechnen(Streifenfundament, kombinationen=[
            kombination("LK", TS, 100, 120, streifen=True)])[1]
        u = urteil(loesung, "Biegung oben – LK")
        self.assertIs(u.stand, Stand.VERFEHLT)
        self.assertIn("ohne obere Bewehrung", u.begruendung)

    def test_moment_von_hand(self):
        """
        Mit γ_G,inf = 1.0: N = 100 + G, e = 120/N; die Sohle drückt auf
        3·(B/2 − e) von der Seite +x her. Jenseits des Anschnitts auf der
        Seite −x ist L abgehoben: M = γ_G,sup·G/B·L·(a − L/2), a = 1.0 m die
        Ausladung.
        """
        f, loesung, _ = rechnen(Streifenfundament, oben=True, kombinationen=[
            kombination("LK", TS, 100, 120, streifen=True)])
        G = loesung.befund(f.rechnung.id).G
        e = 120e3 / (100e3 + 1.0 * G)
        x_0 = -1.2 + (2.4 - 3 * (1.2 - e))          # bis hier ist die Sohle abgehoben
        L = min(x_0, -0.2) + 1.2
        self.assertGreater(L, 0.0)
        M = 1.35 * G / 2.4 * L * (1.0 - L / 2)
        self.assertAlmostEqual(wert(loesung, "nachweis.oben.lk.M_Ed"), M, places=6)


class TestJedeFormelRechnet(unittest.TestCase):
    """Für jede Form und Spielart: jede Formel der Herleitung rechnet, was sie zeigt."""

    def test_alle_formen(self):
        for klasse, form, seiten, oben, ende in product(
                (Einzelfundament, Streifenfundament), Form, Seiten, (False, True),
                (Endausbildung.GERADE, Endausbildung.AUFGEBOGEN)):
            streifen = klasse is Streifenfundament
            kombinationen = [kombination("LK 1", TS, 1200, 150, 0 if streifen else 80, 30,
                                         streifen=streifen),
                             kombination("klafft", TS, 800, 500, 0 if streifen else 200, 20,
                                         streifen=streifen),
                             kombination("Gebrauch", GZ, 850, 60, streifen=streifen)]
            with self.subTest(klasse=klasse.__name__, form=form.value, seiten=seiten.value,
                              oben=oben, ende=ende.value):
                loesung = rechnen(klasse, form, kombinationen, seiten=seiten, oben=oben,
                                  endausbildung=ende)[1]
                self.assertEqual(falsch_gerechnet(loesung), [])

    def test_rund_und_einseitig(self):
        for kw in (dict(stuetzenform=Stuetzenform.RUND),
                   dict(stuetzenform=Stuetzenform.RUND, endausbildung=Endausbildung.HAKEN)):
            for form in Form:
                with self.subTest(form=form.value, **{k: v.value for k, v in kw.items()}):
                    self.assertEqual(falsch_gerechnet(rechnen(form=form, **kw)[1]), [])
        loesung = rechnen(Streifenfundament, Form.VERTIEFUNG,
                          plattenseiten=Plattenseiten.EINE)[1]
        self.assertEqual(falsch_gerechnet(loesung), [])


class TestBausteine(unittest.TestCase):
    """Die neuen Bausteine in opencivil.nachweis, für sich."""

    def test_verankerungslaenge(self):
        """(108) mit σ_sd = 435, f_ck = 25, Ø = 20, c_d = 30: 50·20 = 1000 mm, mindestens 10·Ø."""
        self.assertAlmostEqual(verankerung.verankerungslaenge(
            durchmesser=0.020, sigma_sd=435e6, f_ck=25e6, c_d=0.030, k_cp=1.0), 1.0, places=9)
        kurz = verankerung.verankerungslaenge(durchmesser=0.020, sigma_sd=50e6, f_ck=25e6,
                                              c_d=0.030, k_cp=1.0)
        self.assertAlmostEqual(kurz, 0.200)
        self.assertAlmostEqual(verankerung.gemindert(0.5, 0.020), 0.5 - 0.3)
        self.assertAlmostEqual(verankerung.gemindert(0.4, 0.020), 0.2)

    def test_rechnerische_ueberdeckung(self):
        """(105): c_d = min(0.5·c_s; c_x; c_y; 3.75·Ø)."""
        self.assertAlmostEqual(verankerung.rechnerische_ueberdeckung(
            c_s=0.134, c_x=0.050, c_y=0.066, durchmesser=0.016), 0.050)
        self.assertAlmostEqual(verankerung.rechnerische_ueberdeckung(
            c_s=0.080, c_x=0.050, c_y=0.066, durchmesser=0.016), 0.040)

    def test_ueberdeckung_gegen_den_boden(self):
        """5.2.2.5: direkt auf den Boden 90 mm, vorbereitet 50 mm, sonst Tabelle 18 -- das Grössere."""
        U, K = ueberdeckung.Untergrund, ueberdeckung.Expositionsklasse
        self.assertAlmostEqual(ueberdeckung.kleinste_ueberdeckung(U.BODEN, K.XC2), 0.090)
        self.assertAlmostEqual(ueberdeckung.kleinste_ueberdeckung(U.VORBEREITET, K.XC2), 0.050)
        self.assertAlmostEqual(ueberdeckung.kleinste_ueberdeckung(U.VORBEREITET, K.XD3), 0.055)
        self.assertAlmostEqual(ueberdeckung.kleinste_ueberdeckung(U.SAUBERKEITSSCHICHT, K.XC4),
                               0.040)

    def test_oertliche_pressung(self):
        """(32): k_c = √(A_c1/A_c0) höchstens 3; a_1 = min(a; h), b_1 = b_0 + a_1 − a_0."""
        fl = oertliche_pressung.rechteck(c_x=0.4, c_y=0.3, B_x=3.0, B_y=2.0, h=0.8)
        self.assertAlmostEqual(fl.a_1, 0.8)
        self.assertAlmostEqual(fl.A_c1 / fl.A_c0, fl.a_1 * fl.b_1 / 0.12)
        dick = oertliche_pressung.rechteck(c_x=0.2, c_y=0.2, B_x=5.0, B_y=5.0, h=5.0)
        self.assertEqual(dick.k_c, 3.0)


if __name__ == "__main__":
    unittest.main()
