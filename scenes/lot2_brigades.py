from kit import *


class Lot2(Lot):
    num, titre = 2, "Brigades"

    def story(self):
        br = Table("brigades", [("nom", 1.5), ("statut", 2.5)], -1.0, 2.7)
        conv = Table("conversations", [("chat", 1.3), ("écriture", 2.35)], 3.3, 2.7)
        mem = Table("users_brigades_join", [("membre", 1.8), ("arrivée", 1.6), ("départ", 1.6)], -1.0, .6)
        ctr = P(-4.1, .1)
        ring = m.DashedVMobject(m.Circle(radius=1.75, color=GREY, stroke_width=5), num_dashes=36).move_to(ctr)
        self.show(br)

        # 1. Création, avec son chat
        self.cap("L'association crée la brigade", "C")
        win = window(2.6, 1.8).move_to(ctr)
        self.play(m.FadeIn(win), run_time=.4)
        self.insert(br, ["Vallon", ("en création", GREY)], win, "Vallon")
        self.play(m.FadeIn(conv.frame), run_time=.3)
        self.play(*self.insert_now(conv, ["Vallon", ("ouverte", C)]), run_time=.6)
        self.play(m.FadeOut(win), m.Create(ring), run_time=.7)

        # 2. Ouverture dès qu'il y a un·e référent·e
        self.cap("Une référente ? La brigade ouvre", "U")
        lead = G(person(U, 1.5), star(U, .2)).arrange(m.UP, buff=.08).move_to(P(-6.5, .1))
        self.play(m.FadeIn(lead), run_time=.3)
        self.play(lead.animate.move_to(ctr + P(0, .1)), run_time=.7)
        solid = m.Circle(radius=1.75, color=C, stroke_width=6, fill_color=C, fill_opacity=.08).move_to(ctr)
        self.play(*self.put(br, 0, 1, ("active", C)), m.FadeOut(ring), m.FadeIn(solid), run_time=.8)

        # 3. Arrivées
        self.cap("Rejoindre : une ligne de plus", "C")
        self.show(mem)
        pos = [ctr + P(-1.0, .6), ctr + P(1.0, .6), ctr + P(0, -1.1)]
        starts = [P(-6.4, 2.2), P(-1.7, -2.0), P(-6.2, -1.9)]
        names = ["Léa", "Sam", "Noé"]
        ppl = []
        for n, s, q in zip(names, starts, pos):
            p = G(person(R, 1.1), T(n, 22)).arrange(m.DOWN, buff=.06).move_to(s)
            ppl.append(p)
            self.play(m.FadeIn(p), run_time=.2)
            self.play(p.animate.move_to(q), *self.insert_now(mem, [n, "mars", ""]), run_time=.7)

        # 4. Un départ : la ligne reste, datée
        self.cap("Partir : la ligne reste, datée", "U")
        self.play(ppl[1].animate.move_to(P(-1.7, -2.0)), *self.put(mem, 1, 2, "juin"), run_time=.9)
        self.play(m.FadeOut(ppl[1]), run_time=.3)
        self.wait(.4)

        # 5. Fermeture en deux temps
        self.cap("Fermeture annoncée : plus d'entrée", "U")
        self.play(*self.put(br, 0, 1, ("ferme bientôt", U)), solid.animate.set_stroke(U).set_fill(U, .08), run_time=.8)
        new = person(R, 1.1).move_to(P(-6.6, .1))
        self.play(m.FadeIn(new), run_time=.2)
        self.play(new.animate.move_to(ctr + P(-2.0, 0)), run_time=.4)
        self.play(new.animate.move_to(P(-6.6, .1)), m.Flash(ctr + P(-1.8, 0), color=D), run_time=.6)
        self.play(m.FadeOut(new), run_time=.2)
        self.cap("Fermée : tout le monde sort", "U")
        lk = lock(INK, 1.3).move_to(ctr)
        self.play(*self.put(br, 0, 1, ("fermée", D), D), *self.put(conv, 0, 1, ("lecture seule", D), D),
                  *self.put(mem, 0, 2, "sept.", D), *self.put(mem, 2, 2, "sept.", D),
                  ppl[0].animate.move_to(P(-6.3, 2.2)), ppl[2].animate.move_to(P(-6.3, -2)),
                  lead.animate.move_to(P(-1.7, -2.0)),
                  solid.animate.set_stroke(GREY).set_fill(GREY, .08), run_time=1.1)
        self.play(m.FadeOut(ppl[0]), m.FadeOut(ppl[2]), m.FadeOut(lead), m.FadeIn(lk), run_time=.4)
        kg = T("340 kg", 44, C, bold=True).move_to(ctr + P(0, -.9))
        self.cap("Ses kilos comptent toujours")
        self.play(m.FadeIn(kg, scale=.6), run_time=.5)
