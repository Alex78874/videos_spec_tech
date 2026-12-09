from kit import *


class Lot9(Lot):
    num, titre = 9, "FAQ"

    def story(self):
        ph = phone(4.4).move_to(P(-5.3, 0))
        tk = Table("support_tickets", [("de", 1.1), ("question", 2.2), ("statut", 2.2)], .9, 2.6)
        fq = Table("faq_questions", [("question", 2.8), ("statut", 2.6)], .9, -.2)
        self.play(m.FadeIn(ph), run_time=.4)
        self.show(tk)

        # 1. La question
        self.cap("Léa pose une question", "C")
        self.insert(tk, ["Léa", "Des gants ?", ("non traité", D)], ph, "Des gants ?")
        e = envelope(R, 1.3).move_to(tk.slot(0))
        self.play(m.FadeIn(e, scale=.4), run_time=.2)
        self.play(e.animate(path_arc=.5).move_to(ph), run_time=.8)
        self.wait(.3)
        self.play(m.FadeOut(e), run_time=.2)

        # 2. La réponse
        self.cap("L'association répond par mail", "U")
        adm = window(2.4, 1.6).move_to(P(-2.0, -1.4))
        self.play(m.FadeIn(adm), run_time=.3)
        a = pill("Oui, prêtés", U).move_to(adm)
        self.play(m.FadeIn(a), run_time=.2)
        self.play(a.animate(path_arc=-.5).move_to(tk.slot(0)), run_time=.8)
        e2 = envelope(U, 1.3).move_to(tk.slot(0))
        self.play(m.FadeOut(a), m.FadeIn(e2, scale=.4), run_time=.3)
        self.play(e2.animate(path_arc=.5).move_to(ph), run_time=.8)
        self.play(*self.put(tk, 0, 2, ("traité", U)), m.FadeOut(e2), run_time=.7)

        # 3. Publier sans le nom
        self.cap("Publier : le nom tombe", "C")
        self.play(m.FadeOut(adm), m.FadeIn(fq.frame), run_time=.4)
        who = T("Léa", 32, D, bold=True).move_to(P(-2.2, 1.0))
        cp = pill("Des gants ?", C, 26).next_to(who, m.RIGHT, buff=.25)
        self.play(m.FadeIn(who), m.FadeIn(cp), run_time=.3)
        self.wait(.3)
        self.play(m.FadeOut(who, shift=m.DOWN * 2.4), cp.animate(path_arc=.3).move_to(fq.slot(0)), run_time=1)
        self.play(m.FadeOut(cp), *self.insert_now(fq, ["Des gants ?", ("publié", C)]),
                  *self.put(tk, 0, 2, ("publié", C)), run_time=.7)
        self.wait(.3)

        # 4. Tout le monde la lit, et la cherche
        self.play(m.FadeOut(tk.everything()), m.FadeOut(ph), run_time=.4)
        phs = [phone(2.6).move_to(P(-6.0 + 1.7 * i, .4)) for i in range(4)]
        self.cap("Tous les comptes peuvent la lire", "R")
        self.play(*[m.FadeIn(p) for p in phs], run_time=.4)
        ls = self.fan(fq, 0, [p.get_center() for p in phs], "Gants", R)
        self.wait(.3)
        self.cap("Chercher « gants »", "R")
        for v in (["Enfants ?", ("publié", C)], ["Horaires ?", ("publié", C)]):
            self.play(*self.insert_now(fq, v, GREY), run_time=.35)
        ext = [r.g for r in fq.rows[1:]]
        self.play(*[x.animate.set_opacity(.2) for x in ext], m.FadeOut(fq.flash(0, R)), run_time=.9)
        self.wait(.5)
        self.play(*[m.FadeOut(x) for x in ext], run_time=.4)
        fq.rows = fq.rows[:1]

        # 5. Dépublier : absente des téléphones, présente en base
        self.cap("Dépubliée : elle quitte les téléphones", "U")
        self.play(*self.put(fq, 0, 1, ("dépublié", GREY)), *[m.FadeOut(x, shift=m.DOWN * .4) for x in ls], run_time=1)
        s = m.SurroundingRectangle(fq.rows[0].bg, color=R, buff=.08, stroke_width=5)
        self.cap("Mais elle reste en base")
        self.play(m.Create(s), run_time=.5)
        self.wait(.2)
        self.play(m.FadeOut(s), run_time=.2)
        self.cap("Republiable à tout moment", "U")
        self.play(*self.put(fq, 0, 1, ("publié", C)),
                  *[m.FadeIn(pill("Gants", R).move_to(p), shift=m.UP * .4) for p in phs], run_time=.9)
