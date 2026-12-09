from kit import *


class Lot3(Lot):
    num, titre = 3, "Ramassages"

    def story(self):
        # 1. Deux chemins vers la publication
        cl = Table("cleanups", [("sortie", 2.2), ("statut", 2.1)], 1.6, 2.6)
        self.show(cl)
        ref = G(person(U, 1.6), T("référente", 24, MUTED)).arrange(m.DOWN, buff=.1).move_to(P(-5, 1.7))
        ben = G(person(R, 1.6), T("bénévole", 24, MUTED)).arrange(m.DOWN, buff=.1).move_to(P(-5, -.9))
        self.play(m.FadeIn(ref), m.FadeIn(ben), run_time=.4)
        self.cap("La référente publie, le bénévole propose", "C")
        self.insert(cl, ["Plage", ("à venir", C)], ref, "Plage")
        self.insert(cl, ["Colline", ("proposé", GREY)], ben, "Colline")
        self.cap("La référente valide", "U")
        ok = check(U, .3, 10).move_to(ref)
        self.play(m.FadeIn(ok), run_time=.2)
        self.play(ok.animate(path_arc=-.4).move_to(cl.slot(1)), run_time=.7)
        self.play(m.FadeOut(ok), *self.put(cl, 1, 1, ("à venir", C)), run_time=.8)
        self.wait(.3)
        self.clear()

        # 2. Inscription et matériel : réservé, sorti, rendu
        reg = Table("users_cleanups_register", [("inscrit·e", 1.8), ("présence", 1.9)], 1.4, 2.6)
        self.show(reg)
        sk = G(*[box(.42, .42, C, C, 0, .08) for _ in range(10)]).arrange(m.RIGHT, buff=.14).move_to(P(-3.2, -1.3))
        sl = T("gants en stock", 26, MUTED).next_to(sk, m.UP, buff=.25).align_to(sk, m.LEFT)
        num = T("10", 40, C, bold=True).next_to(sk, m.RIGHT, buff=.35)
        self.play(m.FadeIn(sk), m.FadeIn(sl), m.FadeIn(num), run_time=.4)
        self.cap("S'inscrire réserve le matériel manquant", "C")
        ppl = []
        for k, n in enumerate(["Léa", "Sam", "Noé"]):
            p = G(person(R, 1.5), T(n, 24)).arrange(m.DOWN, buff=.08).move_to(P(-5.2 + 1.9 * k, 1.2))
            ppl.append(p)
            self.play(m.FadeIn(p), run_time=.2)
            self.play(*self.insert_now(reg, [n, "—"]), sk[7 + k].animate.set_fill(U, 1), run_time=.6)
        self.cap("Le jour J, le stock bouge", "U")
        n7 = T("7", 40, D, bold=True).move_to(num).align_to(num, m.LEFT)
        home = [sk[7 + k].get_center() for k in range(3)]
        self.play(*[sk[7 + k].animate.move_to(ppl[k].get_center() + P(.6, -.1)) for k in range(3)],
                  m.FadeOut(num), m.FadeIn(n7), run_time=.9)
        self.wait(.3)
        n9 = T("9", 40, U, bold=True).move_to(num).align_to(num, m.LEFT)
        lost = cross(D, .2, 8).move_to(sk[9].get_center())
        self.play(*[sk[7 + k].animate.move_to(home[k]).set_fill(C, 1) for k in range(2)],
                  m.FadeOut(n7), m.FadeIn(n9), m.FadeIn(lost), run_time=.9)
        self.cap("2 rendus, 1 perdu", "U", .5)

        # 3. Présences
        self.cap("Présence cochée = points gagnés", "U")
        coins = [coin("+10").move_to(reg.slot(i)) for i in range(3)]
        self.play(*self.put(reg, 0, 1, check()), *self.put(reg, 1, 1, check()), *self.put(reg, 2, 1, check()),
                  run_time=.8)
        self.play(*[m.FadeIn(c, scale=.4) for c in coins], run_time=.2)
        self.play(*[c.animate(path_arc=.6).move_to(ppl[i].get_center() + P(0, 1.05)) for i, c in enumerate(coins)],
                  run_time=.8)
        self.wait(.4)
        self.clear()

        # 4. Le bilan hors ligne : rejoué, jamais doublé
        ph = phone(4.4).move_to(P(-4.8, 0))
        rp = Table("reports", [("bilan", 1.8), ("statut", 2.2)], 2.2, 1.9)
        wire = m.Line(P(-3.5, 0), P(1.9, 0), color=GREY, stroke_width=5)
        cut = cross(D, .3, 11).move_to(P(-.8, 0))
        self.play(m.FadeIn(ph), m.FadeIn(rp.frame), m.Create(wire), run_time=.6)
        self.cap("Pas de réseau : le téléphone garde", "C")
        self.play(m.FadeIn(cut, scale=.4), wire.animate.set_stroke(opacity=.3), run_time=.4)
        q = pill("12 kg", C, 30).move_to(ph)
        self.play(m.FadeIn(q, shift=m.UP * .3), run_time=.4)
        self.play(q.animate.move_to(P(-1.5, 0)), run_time=.5)
        self.play(q.animate.move_to(ph), m.Flash(cut, color=D), run_time=.6)
        self.wait(.3)
        self.cap("Le réseau revient, le bilan part", "C")
        self.play(m.FadeOut(cut), wire.animate.set_stroke(C, opacity=1), run_time=.4)
        twin = q.copy()
        self.play(q.animate.move_to(P(1.9, 0)), run_time=.8)
        self.play(q.animate.move_to(rp.slot(0)), run_time=.4)
        self.play(m.FadeOut(q), *self.insert_now(rp, ["12 kg", ("à vérifier", U)]), run_time=.6)
        self.cap("Envoyé deux fois, compté une fois")
        self.play(m.FadeIn(twin), run_time=.2)
        self.play(twin.animate.move_to(P(1.9, 0)), run_time=.7)
        self.play(twin.animate.move_to(rp.slot(0)), run_time=.4)
        self.play(twin.animate.scale(.2).set_opacity(0), m.FadeOut(rp.flash(0, R)), run_time=.6)
        self.wait(.4)
