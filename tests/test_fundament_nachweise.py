"""
tests/test_fundament_nachweise.py -- die Nachweise der Fundamente aus Stahlbeton.

Das Beispiel des Plans (ein Streifen 3 m unter einer Wand 0.4 m), je Nachweis
eine Rechnung von Hand, das Durchstanzen gegen die App «Durchstanzen» mit
denselben Zahlen, der Schnitt in der Bodenplatte nach Figur 24c, was gewählt
ist statt nachgewiesen -- Stabenden, Steifigkeit, Hinweise zur Bewehrung --
und für jede Form und Spielart, dass jede Formel der Herleitung rechnet, was
sie zeigt.
"""

from __future__ import annotations

import math
import unittest
from itertools import product

from opencivil.core import formelbaum as fb
from opencivil.core.einheiten import (
    EINHEITSLOS, GRAD, KN, KNM, KNM_PRO_M, KN_PRO_M, KN_PRO_M3, M, MM, MN_PRO_M2, Groesse,
    kleinstes,
)
from opencivil.core.nachweis import Stand
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.fundament import nachweise, schnitte
from opencivil.fundament.bauteil import (
    Einzelfundament, Kombinationsart, Lastkombination, Streifenfundament,
)
from opencivil.fundament.geometrie import Form, Geometrie, Plattenseiten, Seiten, Stuetzenform
from opencivil.fundament.pressung import sohlpressung
from opencivil.material.beton import beton
from opencivil.material.betonstahl import betonstahl
from opencivil.nachweis import oertliche_pressung, ueberdeckung, verankerung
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
             c_u=Groesse(50, MM), c_R=Groesse(50, MM), phi_x=Groesse(16, MM), s_x=Groesse(150, MM),
             phi_y=Groesse(16, MM), s_y=Groesse(150, MM), c_o=Groesse(40, MM),
             phi_o=Groesse(12, MM), s_o=Groesse(200, MM), phi_P=Groesse(12, MM),
             M_E=Groesse(30, MN_PRO_M2),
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
        druck = sohlpressung(1000e3, 300e3, 0.0, 3.0, 1.0)
        stellen = schnitte.biegung(g, druck, Richtung.X, a_s=1e-3, d_von_h=lambda h: h - 0.06,
                                   f_yd=F_YD * 1e6, f_cd=F_CD * 1e6)
        self.assertAlmostEqual(kleinstes(stellen, lambda s: s.grad).M / 1e3, 401.8, delta=0.05)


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
    Ecke, d_v der Platte. Die ganze Last steht auf der Sohle der Vertiefung;
    durch den Schnitt geht, was die Pressung unter der Sohle ausserhalb von
    ihm trägt. Mit senkrechten Seiten liegt er 0.5·d_v innerhalb der Sohle
    und umschliesst ein Rechteck, dessen Seiten länger als 3·d_v sind: es
    zählen nur die Ecken, 4 · 2 · 1.5·d_v (Figur 23a). Geneigt reicht die
    Vertiefung oben 0.3/tan 60° = 173 mm über die Sohle hinaus, mehr als
    0.5·d_v = 119 mm: der Schnitt umschliesst die Sohle, und durch ihn geht
    nichts.
    """

    D_P = 0.300 - 0.050 - 0.012

    def test_schnitt(self):
        _, loesung, _ = rechnen(form=Form.VERTIEFUNG, seiten=Seiten.SENKRECHT,
                                kombinationen=[kombination("LK", TS, 1200)])
        A_u = (2.4 - self.D_P) * (2.0 - self.D_P)
        self.assertAlmostEqual(wert(loesung, "durchstanzen_platte.lk.A_u"), A_u, places=9)
        self.assertAlmostEqual(wert(loesung, "durchstanzen_platte.lk.u"), 12 * self.D_P, places=9)
        self.assertAlmostEqual(wert(loesung, "durchstanzen_platte.lk.V_red"),
                               1200e3 * (1.0 - A_u / (2.4 * 2.0)), places=6)

    def test_streifen_mit_platte(self):
        """Der Schnitt 0.5·d_v vor der Ecke; jenseits die gleichmässige Pressung N/B."""
        _, loesung, _ = rechnen(Streifenfundament, form=Form.VERTIEFUNG, seiten=Seiten.SENKRECHT,
                                kombinationen=[kombination("LK", TS, 500, streifen=True)])
        x_V = 1.2 - self.D_P / 2
        self.assertAlmostEqual(wert(loesung, "querkraft_platte.lk.V_Ed"),
                               500e3 / 2.4 * (1.2 - x_V), places=6)

    def test_geneigt_ohne_nachweis(self):
        """Umschliesst der Schnitt die Sohle, stellt sich die Frage nicht: keine Zeile."""
        for klasse, thema in ((Einzelfundament, "Durchstanzen der Bodenplatte"),
                              (Streifenfundament, "Querkraft der Bodenplatte")):
            with self.subTest(thema=thema):
                streifen = klasse is Streifenfundament
                loesung = rechnen(klasse, Form.VERTIEFUNG, seiten=Seiten.GENEIGT,
                                  kombinationen=[kombination("LK", TS, 800,
                                                             streifen=streifen)])[1]
                self.assertEqual([u.name for u in loesung.urteile if u.name.startswith(thema)],
                                 [])


class TestVonHand(unittest.TestCase):
    """Die übrigen Nachweise am Quader 2.4 × 2.0 × 0.6 m, je eine Zahl von Hand."""

    @classmethod
    def setUpClass(cls):
        cls.fundament, cls.loesung, _ = rechnen(oben=True)
        cls.befund = cls.loesung.befund(cls.fundament.rechnung.id)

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

    def test_stabenden_aufgebogen(self):
        """
        Die Verankerung beginnt am Rand: 0.2 + 3·0.534 > 1.2, gerade bleibt
        nichts. l_bd nach (108) mit σ_sd = f_yd und c_d = 50 mm; der Schenkel
        am Rand bringt sie ganz, Platz hätte er für 600 − 50 − 40 = 510 mm.
        """
        l_bd = (50 * 16 * (F_YD / 435) ** 1.5 * (25 / F_CK) ** 0.5 * (16 / 20) ** (1 / 3)
                * (1.5 * 16 / 50) ** 0.5) / 1e3
        ende = self.befund.stabenden[Richtung.X]
        self.assertAlmostEqual(ende.l_bd, l_bd, places=9)
        self.assertEqual((ende.gerade, ende.oben, ende.reicht), (0.0, 0.0, True))
        self.assertAlmostEqual(ende.schenkel, l_bd, places=9)

    def test_steifigkeit(self):
        """K = E_cm/(12·M_E)·(h/B)³ je Richtung -- über 0.1: starr, ohne Hinweis."""
        E_cm = self.kennwert("E_cm")
        self.assertAlmostEqual(self.befund.K[Richtung.X], E_cm / 30e6 / 12 * (0.6 / 2.4) ** 3)
        self.assertTrue(self.befund.starr)

    def test_kein_hinweis(self):
        """s = 150 mm unter s_max = 300 mm, in beiden Richtungen gleich viel: nichts zu sagen."""
        self.assertEqual(self.befund.hinweise, [])

    def test_gewaehlt_statt_nachgewiesen(self):
        """Stababstand, Querbewehrung, Überdeckung, Verankerung und Steifigkeit sind kein Nachweis."""
        themen = {u.name.split(" – ")[0] for u in self.loesung.urteile}
        for thema in ("Stababstand", "Querbewehrung", "Überdeckung", "Verankerung",
                      "Steifigkeit gegenüber dem Boden"):
            self.assertNotIn(thema, themen)


class TestHinweise(unittest.TestCase):
    """
    Was eine Regel nicht einhält, sagt ein Hinweis: s_x = 350 mm über
    300 mm, ⌀6 @ 300 in y weniger als 20 % von ⌀16 @ 350 in x, und auf
    einem Boden mit M_E = 3000 MN/m² ist das Fundament nicht starr.
    """

    def test_drei_hinweise(self):
        f, loesung, _ = rechnen(mehr=dict(s_x=Groesse(350, MM), phi_y=Groesse(6, MM),
                                          s_y=Groesse(300, MM), M_E=Groesse(3000, MN_PRO_M2)))
        befund = loesung.befund(f.rechnung.id)
        self.assertFalse(befund.starr)
        self.assertEqual(len(befund.hinweise), 3, befund.hinweise)

    def test_streifen_reicht_nicht(self):
        """⌀25 in 0.3 m Höhe auf 0.6 m Breite: auch oben weitergeführt reicht es nicht."""
        f, loesung, _ = rechnen(Streifenfundament, mehr=dict(
            B_x=Groesse(0.6, M), h=Groesse(0.3, M), c_x=Groesse(0.3, M), phi_x=Groesse(25, MM)),
            kombinationen=[kombination("LK", TS, 100, streifen=True)])
        befund = loesung.befund(f.rechnung.id)
        ende = befund.stabenden[Richtung.X]
        self.assertFalse(ende.reicht)
        self.assertAlmostEqual(ende.oben, 0.6 - 2 * 0.05)
        self.assertEqual(len(befund.hinweise), 1, befund.hinweise)


class TestObereBewehrung(unittest.TestCase):
    """
    Ein Streifen 2.4 m unter N = 100 kN/m, M = 120 kNm/m: mit dem Gewicht
    unter γ_G,inf klafft die Fuge. Das Gewicht über dem abgehobenen Teil
    jenseits des Anschnitts hängt mit γ_G,sup an der oberen Bewehrung.
    """

    def test_ohne_klaffende_fuge_keine_zeile(self):
        """Klafft die Fuge nicht, stellt sich die Frage nicht."""
        loesung = rechnen(Streifenfundament, oben=True, kombinationen=[
            kombination("LK", TS, 500, streifen=True)])[1]
        self.assertEqual([u.name for u in loesung.urteile if u.name.startswith("Biegung oben")],
                         [])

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
        for klasse, form, seiten, oben in product(
                (Einzelfundament, Streifenfundament), Form, Seiten, (False, True)):
            streifen = klasse is Streifenfundament
            kombinationen = [kombination("LK 1", TS, 1200, 150, 0 if streifen else 80, 30,
                                         streifen=streifen),
                             kombination("klafft", TS, 800, 500, 0 if streifen else 200, 20,
                                         streifen=streifen),
                             kombination("Gebrauch", GZ, 850, 60, streifen=streifen)]
            with self.subTest(klasse=klasse.__name__, form=form.value, seiten=seiten.value,
                              oben=oben):
                loesung = rechnen(klasse, form, kombinationen, seiten=seiten, oben=oben)[1]
                self.assertEqual(falsch_gerechnet(loesung), [])

    def test_rund_und_einseitig(self):
        for form in Form:
            with self.subTest(form=form.value):
                self.assertEqual(falsch_gerechnet(rechnen(
                    form=form, stuetzenform=Stuetzenform.RUND)[1]), [])
        for seiten in Seiten:
            with self.subTest(plattenseiten="eine", seiten=seiten.value):
                loesung = rechnen(Streifenfundament, Form.VERTIEFUNG, seiten=seiten,
                                  plattenseiten=Plattenseiten.EINE)[1]
                self.assertEqual(falsch_gerechnet(loesung), [])

    def test_jedes_stabende(self):
        """Gerade am breiten, dünnen Streifen; oben weitergeführt bei ⌀25 in 0.3 m Höhe."""
        for name, klasse, mehr in (
                ("gerade", Streifenfundament, dict(B_x=Groesse(3.0, M), h=Groesse(0.35, M),
                                                   phi_x=Groesse(12, MM))),
                ("oben", Einzelfundament, dict(h=Groesse(0.3, M), phi_x=Groesse(25, MM),
                                               phi_y=Groesse(25, MM)))):
            with self.subTest(name):
                streifen = klasse is Streifenfundament
                f, loesung, _ = rechnen(klasse, mehr=mehr, kombinationen=[
                    kombination("LK", TS, 300, streifen=streifen)])
                ende = loesung.befund(f.rechnung.id).stabenden[Richtung.X]
                self.assertEqual(ende.schenkel > 0.0, name == "oben")
                self.assertEqual(ende.oben > 0.0, name == "oben")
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

    def test_rechnerische_ueberdeckung(self):
        """(105): c_d = min(0.5·c_s; c_x; c_y; 3.75·Ø)."""
        self.assertAlmostEqual(verankerung.rechnerische_ueberdeckung(
            c_s=0.134, c_x=0.050, c_y=0.066, durchmesser=0.016), 0.050)
        self.assertAlmostEqual(verankerung.rechnerische_ueberdeckung(
            c_s=0.080, c_x=0.050, c_y=0.066, durchmesser=0.016), 0.040)

    def test_hilfe_der_ueberdeckung(self):
        """
        Die Hilfe am Feld nennt, was die Norm verlangt: direkt auf den Boden
        90 mm, auf vorbereiteten Untergrund 50 mm (5.2.2.5), Tabelle 18 nach
        der Umgebung -- ein Fundament im Boden meist XC2, 35 mm.
        """
        text = " ".join(str(teil) for zeile in ueberdeckung.HILFE for teil in zeile)
        for stelle in ("90 mm", "50 mm", "XC2, XC3: 35 mm", "XD2b, XD3: 55 mm", "5.2.2.5",
                       "Tabelle 18"):
            self.assertIn(stelle, text)

    def test_oertliche_pressung(self):
        """(32): k_c = √(A_c1/A_c0) höchstens 3; a_1 = min(a; h), b_1 = b_0 + a_1 − a_0."""
        fl = oertliche_pressung.rechteck(c_x=0.4, c_y=0.3, B_x=3.0, B_y=2.0, h=0.8)
        self.assertAlmostEqual(fl.a_1, 0.8)
        self.assertAlmostEqual(fl.A_c1 / fl.A_c0, fl.a_1 * fl.b_1 / 0.12)
        dick = oertliche_pressung.rechteck(c_x=0.2, c_y=0.2, B_x=5.0, B_y=5.0, h=5.0)
        self.assertEqual(dick.k_c, 3.0)


if __name__ == "__main__":
    unittest.main()
