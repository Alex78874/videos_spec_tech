from kit import *


class Lot5(Lot):
    num, titre = 5, "Gamification"

    def bal(self, v):
        c = m.Circle(radius=.75, fill_color=U, fill_opacity=1, stroke_width=0).move_to(P(-5.2, 0))
        return G(c, T(str(v), 46, "#FFFFFF", bold=True).move_to(c))

    def setbal(self, v):
        new = self.bal(v)
        old, self.b = self.b, new
        return [m.FadeOut(old), m.FadeIn(new)]

    def story(self):
        led = Table("point_operations", [("motif", 2.6), ("points", 1.5), ("solde", 1.3)], 1.2, 2.6)
        gx, gw, gy = -6.0, 5.0, -2.1
        rail = box(gw, .45, "#E9E5DD", LINE, 0, .22).move_to(P(gx + gw / 2, gy))

        def fill(v):
            w = max(gw * v / 500, .46)
            return box(w, .45, R, R, 0, .22).move_to(P(gx + w / 2, gy))
        bar = fill(400)
        xl = T("XP", 28, R, bold=True).next_to(rail, m.UP, buff=.15).align_to(rail, m.LEFT)
        lv = T("niveau 4", 28, R, bold=True).next_to(rail, m.UP, buff=.15).align_to(rail, m.RIGHT)
        self.b = self.bal(30)
        bl = T("points", 28, U, bold=True).next_to(self.b, m.RIGHT, buff=.25)
        who = person(INK, 2).move_to(P(-3.5, 2.1))
        self.play(*[m.FadeIn(x) for x in (who, rail, bar, xl, lv, self.b, bl)], run_time=.6)
        self.show(led)

        # 1. Une présence, deux compteurs
        self.cap("Une présence nourrit deux compteurs", "C")
        ok = check(C, .4, 12).move_to(P(-2.2, 2.1))
        self.play(m.Create(ok), run_time=.4)
        c1, c2 = coin("+10", U, .42).move_to(ok), coin("+100", R, .48).move_to(ok)
        self.play(m.FadeIn(c1, scale=.3), m.FadeIn(c2, scale=.3), run_time=.3)
        self.play(c1.animate(path_arc=.5).move_to(self.b), c2.animate(path_arc=-.5).move_to(P(gx + gw * .8, gy)),
                  run_time=1)
        self.play(m.FadeOut(c1), m.FadeOut(c2), m.Transform(bar, fill(500)), *self.setbal(40),
                  *self.insert_now(led, ["ramassage", T("+10", 26, C, bold=True), "40"]), run_time=.8)

        # 2. Niveau et badge
        self.cap("500 XP : niveau 5, badge gagné", "C")
        lv2 = T("niveau 5", 28, R, bold=True).move_to(lv)
        st = star(U, .5).move_to(P(gx + gw, gy))
        self.play(m.FadeOut(lv), m.FadeIn(lv2), m.GrowFromCenter(st), run_time=.6)
        ub = Table("users_badges", [("badge", 2.6), ("équipé", 1.5)], 1.2, -.6)
        self.play(st.animate(path_arc=-.5).scale(.5).move_to(P(ub.cx(1) + .2, ub.ry(0))), m.FadeIn(ub.frame), run_time=.8)
        self.play(m.FadeOut(st), *self.insert_now(ub, ["Sardine", check()]), run_time=.6)
        self.wait(.3)

        # 3. Dépenser : débit et ticket ensemble
        self.play(m.FadeOut(ub.everything()), run_time=.3)
        tk = Table("draw_tickets", [("ticket", 2.6), ("tirage", 1.8)], 1.2, -.6)
        self.show(tk)
        self.cap("Acheter un ticket : tout ou rien", "C")
        self.play(*self.setbal(20), *self.insert_now(led, ["ticket", T("−20", 26, D, bold=True), "20"], D),
                  *self.insert_now(tk, ["n° 7", "mai"]), run_time=.9)
        self.cap("Les XP ne se dépensent pas")
        self.play(m.Indicate(bar, color=R, scale_factor=1.06), run_time=.8)

        # 4. Corriger : on ajoute, on n'efface pas
        self.cap("Présence retirée : on ajoute, sans effacer", "C")
        x = cross(D, .35, 12).move_to(ok)
        self.play(m.FadeOut(ok), m.FadeIn(x), m.FadeOut(tk.everything()), run_time=.4)
        self.play(*self.setbal(10), *self.insert_now(led, ["correction", T("−10", 26, D, bold=True), "10"], D), run_time=.8)
        k = lock(R, .9).move_to(P(gx + gw + .5, gy + .05))
        self.play(m.FadeIn(k), m.Indicate(bar, color=R, scale_factor=1.04), run_time=.7)
        self.wait(.4)
        self.clear()

        # 5. Le tirage
        self.cap("Fin du mois : un ticket tiré", "U")
        n, rad = 12, 2.0
        ts = []
        for i in range(n):
            a = m.TAU * i / n + m.PI / 2
            c = m.Circle(radius=.36, fill_color=CARD, fill_opacity=1, stroke_color=LINE, stroke_width=3).move_to(
                P(rad * np.cos(a) - 3, rad * np.sin(a) + .2))
            ts.append(G(c, T(str(i + 1), 24).move_to(c)))
        dr = Table("draws", [("tirage", 1.5), ("statut", 1.7), ("ticket", 1.4)], 1.1, 1.2)
        dr.rows.append(dr.make(["mai", ("ouvert", C), "—"]))
        self.play(*[m.FadeIn(x) for x in ts], m.FadeIn(dr.frame), m.FadeIn(dr.rows[0].g), run_time=.5)
        hl = m.Circle(radius=.46, color=U, stroke_width=10).move_to(ts[0])
        self.add(hl)
        for s in range(1, 19):
            self.play(hl.animate.move_to(ts[s % n].get_center()), run_time=.06 + .012 * s, rate_func=m.linear)
        self.play(m.Flash(ts[6].get_center(), color=U, flash_radius=.6), ts[6][0].animate.set_fill(U, 1), run_time=.6)
        self.play(*self.put(dr, 0, 1, ("clos", INK)), *self.put(dr, 0, 2, "n° 7"), run_time=.8)
        self.cap("Résultat figé")
        self.play(m.FadeIn(lock(INK, 1.2).move_to(P(dr.x + dr.w + .5, dr.ry(0)))), run_time=.4)
