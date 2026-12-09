from kit import *

DARK, LIGHT, YEL, ORA, RED = "#17804F", "#8CC152", "#F2C811", "#EE8A1D", "#C9302C"
SHOP = "#7A4FA3"


class Lot7(Lot):
    num, titre = 7, "Carte"

    def story(self):
        # quartiers schématiques, sur des sommets communs
        o = P(-3.4, .1)
        V = {k: o + P(*v) for k, v in dict(a=(-3, 2.4), b=(-.8, 2.8), c=(2, 2.5), d=(-3.1, .3), e=(-.7, .5),
             g=(3, .6), h=(-2.5, -2.3), i=(-.2, -2.1), j=(2.4, -2.4), f=(1.1, .1)).items()}
        Z = [m.Polygon(*[V[k] for k in p], stroke_color=DARK, stroke_width=5, fill_color=DARK, fill_opacity=.3)
             for p in ("abed", "bcgfe", "deih", "efgji")]
        ct = [z.get_center() for z in Z]
        di = Table("districts", [("quartier", 2.6)], 2.6, 2.7)
        cl = Table("cleanups", [("sortie", 2.6)], 2.6, .75)
        sh = Table("shops", [("commerce", 2.6)], 2.6, -1.2)
        for t, v in ((di, "Vallon"), (cl, "Plage"), (sh, "Café Rose")):
            t.rows.append(t.make([v]))
        ev3 = [t.everything() for t in (di, cl, sh)]
        self.play(*[m.FadeIn(x) for x in ev3], run_time=.5)

        # 1. Trois tables, trois calques
        self.cap("Trois tables dessinent la carte", "R")
        self.play(m.FadeOut(di.flash(0, R)), *[m.FadeIn(z, shift=m.LEFT * .8) for z in Z], run_time=1)
        ev = [pin(R, 1.5).move_to(cl.slot(0)) for _ in range(2)]
        eo = [ct[0] + P(.3, .3), ct[3] + P(.2, -.2)]
        self.play(m.FadeOut(cl.flash(0, R)), *[p.animate(path_arc=.4).move_to(q) for p, q in zip(ev, eo)], run_time=.9)
        co = [pin(SHOP, 1.5).move_to(sh.slot(0)) for _ in range(2)]
        so = [ct[1] + P(.1, .2), ct[2] + P(-.1, 0)]
        self.play(m.FadeOut(sh.flash(0, R)), *[p.animate(path_arc=.4).move_to(q) for p, q in zip(co, so)], run_time=.9)
        self.wait(.3)

        # 2. Filtrer ne touche à rien
        self.cap("Filtrer ne change pas la base", "R")
        self.play(*[m.FadeOut(p) for p in co], run_time=.5)
        self.wait(.5)
        co = [pin(SHOP, 1.5).move_to(q) for q in so]
        self.play(*[m.FadeIn(p) for p in co], run_time=.4)
        self.wait(.2)

        # 3. La couleur se calcule : elle vieillit
        self.play(*[m.FadeOut(x) for x in ev3 + ev + co], run_time=.5)
        self.cap("La couleur se calcule, sans être stockée", "R")
        x0, w = 1.2, 5.2
        steps = [(DARK, "0 %"), (LIGHT, "75 %"), (YEL, "100 %"), (ORA, "125 %"), (RED, "150 %")]
        seg = G(*[m.Rectangle(width=w / 5, height=.55, fill_color=c, fill_opacity=1, stroke_width=0).move_to(
            P(x0 + w / 10 + i * w / 5, .3)) for i, (c, _) in enumerate(steps)])
        lb = G(*[T(s, 24, MUTED).move_to(P(x0 + i * w / 5, -.2)) for i, (_, s) in enumerate(steps)])
        tt = T("temps depuis le dernier ramassage", 26, MUTED).move_to(P(x0 + w / 2, 1.6))

        def at(s):
            return P(x0 + .12 if s == 0 else x0 + w / 10 + s * w / 5, .8)
        cur = m.Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(.2).rotate(m.PI).move_to(at(0))
        self.play(m.FadeIn(seg), m.FadeIn(lb), m.FadeIn(tt), m.FadeIn(cur), run_time=.5)
        offs = [0, -1, -3, -2]
        for s in range(1, 5):
            an = []
            for z, k in zip(Z, offs):
                c = steps[max(s + k, 0)][0]
                an.append(z.animate.set_stroke(c).set_fill(c, .5))
            self.play(cur.animate.move_to(at(s)), *an, run_time=.8)
        self.wait(.4)

        # 4. Un ramassage remet à zéro
        self.cap("Un ramassage terminé : retour au vert", "U")
        p = person(INK, 1.6).move_to(P(-6.8, -2.4))
        self.play(m.FadeIn(p), run_time=.2)
        self.play(p.animate.move_to(ct[0]), run_time=.8)
        self.play(Z[0].animate.set_stroke(DARK).set_fill(DARK, .5), cur.animate.move_to(at(0)),
                  m.Flash(ct[0], color=DARK, flash_radius=.7), run_time=.9)
        self.play(m.FadeOut(p), run_time=.3)

        # 5. La seule écriture
        self.play(*[m.FadeOut(x) for x in (seg, lb, tt, cur)], run_time=.4)
        tr = Table("transactions", [("échange", 1.9), ("statut", 2.3)], 1.9, 1.4)
        s = pin(SHOP, 2).move_to(so[0])
        self.play(m.FadeIn(tr.frame), m.FadeIn(s, shift=m.DOWN * .3), run_time=.4)
        self.cap("Commander : la seule écriture", "C")
        self.insert(tr, ["1 café", ("en attente", GREY)], s, "1 café")
        self.wait(.4)
