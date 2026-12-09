from kit import *


class Lot8(Lot):
    num, titre = 8, "Back-office"

    def log(self, s):
        """Chaque action laisse un cube dans le journal, en bas."""
        c = box(.34, .34, INK, INK, 0, .06).move_to(P(-2.6 + .46 * len(self.cubes), self.ly))
        self.cubes.append(c)
        return [m.ReplacementTransform(c.copy().move_to(s), c)]

    def wipe(self):
        self.clear(self.jl, self.jr, *self.cubes)

    def story(self):
        self.cubes, self.ly = [], -2.55
        self.jl = G(cylinder(INK), T("audit_logs", 25, MUTED, mono=True)).arrange(m.RIGHT, buff=.12)
        self.jl.move_to(P(0, self.ly)).align_to(P(-6, 0), m.LEFT)
        self.jr = m.Line(P(-2.9, self.ly - .27), P(6, self.ly - .27), color=LINE, stroke_width=3)
        self.play(m.FadeIn(self.jl), m.FadeIn(self.jr), run_time=.4)
        self.cap("Chaque action laisse une trace", "C")

        # 1. Un bilan à vérifier
        rp = Table("reports", [("bilan", 1.8), ("statut", 2.1)], -6, 2.7)
        rc = Table("report_corrections", [("avant", 1.8), ("après", 2.1)], -6, .2)
        self.show(rp)
        self.play(*self.insert_now(rp, ["120 kg", ("à vérifier", U)]), run_time=.5)
        self.play(*self.insert_now(rp, ["8 kg", ("à vérifier", U)]), run_time=.5)

        def tot(v, c=INK):
            return T(v, 72, c, bold=True).move_to(P(3.2, .9))
        t0 = tot("5 000 kg")
        tl = T("compteur public", 28, MUTED).next_to(t0, m.UP, buff=.25)
        self.play(m.FadeIn(t0), m.FadeIn(tl), m.FadeIn(rc.frame), run_time=.4)
        self.cap("Corriger garde l'ancienne valeur", "U")
        self.play(*self.put(rp, 0, 0, "12 kg"), *self.insert_now(rc, ["120 kg", "12 kg"]), run_time=.9)
        self.cap("Validé : ça compte", "U")
        k = pill("12 kg", C).move_to(rp.slot(0))
        self.play(*self.put(rp, 0, 1, ("validé", C)), *self.log(rp.slot(0)), m.FadeIn(k), run_time=.7)
        self.play(k.animate(path_arc=-.5).move_to(t0), run_time=.8)
        t1 = tot("5 012 kg", C)
        self.play(m.FadeOut(k), m.FadeOut(t0, shift=m.UP * .3), m.FadeIn(t1, shift=m.UP * .3), run_time=.5)
        self.cap("Rejeté : ça ne compte pas", "U")
        self.play(*self.put(rp, 1, 1, ("rejeté", D), D), *self.log(rp.slot(1)), run_time=.8)
        self.wait(.3)
        self.wipe()

        # 2. Un compte désactivé puis réactivé
        us = Table("users", [("membre", 1.8), ("statut", 2.2)], -6, 1.7)
        us.rows.append(us.make(["Sam", ("actif", C)]))
        hub = P(us.x + us.w + .1, us.ry(0))
        ln, bx = [], []
        for s, y in (("sessions", 2.1), ("sorties à venir", .6), ("brigades", -.9)):
            t = T(s, 28)
            b = G(box(t.width + .6, .75, CARD, C, 4, .12), t).move_to(P(2.2, y))
            b.align_to(P(1.4, 0), m.LEFT)
            bx.append(b)
            ln.append(m.Line(hub, b.get_left(), color=C, stroke_width=5))
        self.play(m.FadeIn(us.everything()), *[m.Create(x) for x in ln], *[m.FadeIn(x) for x in bx], run_time=.6)
        self.cap("Compte désactivé : on coupe", "U")
        self.play(*self.put(us, 0, 1, ("désactivé", D), D), *self.log(us.slot(0)),
                  *[x.animate.set_stroke(D, opacity=.25) for x in ln[:2]], *[x.animate.set_opacity(.25) for x in bx[:2]],
                  run_time=.9)
        self.wait(.5)
        self.cap("Réactivé : inscriptions perdues", "U")
        self.play(*self.put(us, 0, 1, ("actif", C)), *self.log(us.slot(0)), m.Indicate(bx[2], color=C),
                  m.FadeIn(cross(D, .22, 9).next_to(bx[1], m.RIGHT, buff=.3)), run_time=.9)
        self.wait(.4)
        self.wipe()

        # 3. Un réglage n'est pas rétroactif
        st = Table("settings", [("réglage", 2.0), ("valeur", 1.6)], -6, 2.0)
        st.rows.append(st.make(["1 sac", "5 kg"]))
        r2 = Table("reports", [("sacs", 1.5), ("poids du sac", 2.2), ("total", 1.6)], .6, 2.0)
        r2.rows.append(r2.make(["2", "5 kg", "10 kg"]))
        self.play(m.FadeIn(st.everything()), m.FadeIn(r2.everything()), run_time=.5)
        self.cap("Un réglage ne réécrit pas le passé", "U")
        self.play(*self.put(st, 0, 1, "6 kg"), *self.log(st.slot(0)), run_time=.9)
        self.play(*self.insert_now(r2, ["2", "6 kg", "12 kg"]), run_time=.7)
        self.wait(.6)
        self.wipe()

        # 4. Annuler un échange : on rembourse par une ligne
        tr = Table("transactions", [("échange", 1.8), ("statut", 2.1)], -6, 2.0)
        tr.rows.append(tr.make(["1 café", ("validé", C)]))
        po = Table("point_operations", [("motif", 2.4), ("points", 1.6)], .9, 2.0)
        po.rows.append(po.make(["achat", T("−30", 26, D, bold=True)]))
        self.play(m.FadeIn(tr.everything()), m.FadeIn(po.everything()), run_time=.5)
        self.cap("Achat annulé : points rendus", "U")
        self.play(*self.put(tr, 0, 1, ("annulé", D), D), *self.log(tr.slot(0)), run_time=.8)
        c = coin("+30", C, .42).move_to(tr.slot(0))
        self.play(m.FadeIn(c), run_time=.2)
        self.play(c.animate(path_arc=-.5).move_to(po.slot(1)), run_time=.7)
        self.play(m.FadeOut(c), *self.insert_now(po, ["correction", T("+30", 26, C, bold=True)]), run_time=.6)
        self.wait(.4)
        self.wipe()

        # 5. Le reçu fiscal : préparé puis signé
        tx = Table("tax_receipts", [("commerce", 2.2), ("statut", 2.0), ("numéro", 2.2)], -.2, 2.2)
        lk = lock(D, 1.6).move_to(P(-3.6, 1.0))
        ll = T("mécénat validé ?", 28, MUTED).next_to(lk, m.DOWN, buff=.25)
        tx.rows.append(tx.make(["Café Rose", ("demandé", GREY), "—"]))
        self.play(m.FadeIn(tx.everything()), m.FadeIn(lk), m.FadeIn(ll), run_time=.5)
        self.cap("Reçu fiscal : préparé, puis signé", "U")
        g = check(C, .4, 12).move_to(lk)
        self.play(m.FadeOut(lk, shift=m.UP * .3), m.FadeIn(g), run_time=.5)
        a = G(person(R, 1.4), T("admin", 24, MUTED)).arrange(m.DOWN, buff=.08).move_to(P(1.4, -.9))
        b = G(person(U, 1.4), T("super admin", 24, MUTED)).arrange(m.DOWN, buff=.08).move_to(P(4.4, -.9))
        self.play(m.FadeIn(a), run_time=.2)
        self.play(*self.put(tx, 0, 1, ("à signer", U)), *self.log(tx.slot(0)), run_time=.9)
        self.play(m.FadeIn(b), run_time=.2)
        self.play(*self.put(tx, 0, 1, ("signé", C)), *self.put(tx, 0, 2, "2026-0001"), *self.log(tx.slot(0)), run_time=.9)
        self.wait(.3)
        self.cap("Tout est dans le journal", "R")
        self.play(m.LaggedStart(*[m.Indicate(x, color=R, scale_factor=1.5) for x in self.cubes], lag_ratio=.15), run_time=1.4)
