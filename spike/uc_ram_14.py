from airy import *


class UCRAM14(Airy):
    uc, titre = "UC-RAM-14", "Saisir le bilan"

    def story(self):
        # ---- Écran 1 : Sam et son téléphone, rien d'autre
        sam = self.person("Sam", "référent", U, -3.2)
        ph = phone(4.8).stretch(1.28, 0).move_to(P(1.6, .35))
        c = ph.get_center()
        self.play(m.FadeIn(sam), m.FadeIn(ph), run_time=.5)
        no = G(cross(D, .22, 9), T("pas de réseau", 28, D)).arrange(m.RIGHT, buff=.25).move_to(P(4.9, 1.9))
        self.play(m.FadeIn(no), run_time=.4)
        self.cap("Sam pèse les déchets", "C")
        l = [T("verre  7 kg", 28).move_to(c + P(0, 1.5)), T("plastique  5 kg", 28).move_to(c + P(0, .9))]
        for x in l:
            self.play(m.FadeIn(x, shift=m.UP * .15), run_time=.35)
        tot = T("12 kg", 48, C, bold=True).move_to(c + P(0, 0))
        self.play(m.FadeIn(tot, scale=.6), run_time=.4)
        self.wait(.5)
        self.cap("Sam saisit le matériel", "C")
        ma = T("4 pinces sur 5", 28).move_to(c + P(0, -.85))
        self.play(m.FadeIn(ma), run_time=.35)
        self.wait(.4)
        b = G(box(1.9, .62, C, C, 0, .14), T("Envoyer", 28, "#FFFFFF", bold=True)).move_to(c + P(0, -1.75))
        self.play(m.FadeIn(b), run_time=.25)
        self.cap("Sam envoie le bilan", "C")
        d = m.Circle(radius=.2, fill_color=INK, fill_opacity=.35, stroke_width=0).move_to(sam[0])
        self.play(d.animate.move_to(b), run_time=.5)
        self.play(m.FadeOut(d, scale=2), b.animate.scale(.93), run_time=.3)
        self.clear(rt=.5)

        # ---- Écran 2 : le téléphone à gauche, le serveur à droite
        za = tag("téléphone (SQLite)", SQL).move_to(P(0, 2.3)).align_to(P(-MX, 0), m.LEFT)
        zb = tag("serveur").move_to(P(0, 2.3)).align_to(P(1.5, 0), m.LEFT)
        q = Table("file d'attente", [("action", 2.5), ("statut", 2.6)], -MX, 1.55)
        eq = Table("equipment", [("matériel", 2.5), ("stock", 1.9)], 1.5, 1.55)
        eq.rows.append(eq.make(["pinces", "20"]))
        wall = m.DashedLine(P(.25, 2.5), P(.25, -2.2), color=GREY, stroke_width=4)
        cut = cross(D, .28, 11).move_to(P(.25, 2.0))
        e = eq.everything()
        self.play(*[m.FadeIn(x) for x in (za, zb, wall, cut, q.frame, e)], run_time=.6)
        self.cap("Le téléphone garde tout", "C", .4)
        for s in ("−5 pinces", "+4 pinces", "bilan"):
            self.play(*self.insert_now(q, [s, ("en attente", GREY)]), run_time=.6)
        self.wait(.4)
        self.cap("Sam éteint son téléphone : rien ne se perd")
        self.play(za.animate.set_opacity(.35), run_time=.4)
        self.wait(.4)
        self.play(za.animate.set_opacity(1), run_time=.4)

        self.cap("Le réseau revient", "U", .4)
        self.play(m.FadeOut(cut), wall.animate.set_stroke(C, opacity=.4), run_time=.5)

        def send(i, t, lab, col):
            k = pill(lab, col, 26).move_to(P(-.75, q.ry(i)))
            self.play(m.FadeIn(k), run_time=.2)
            self.play(k.animate.move_to(t.slot(0)), run_time=.9)
            return k
        self.cap("Le téléphone envoie, dans l'ordre", "U", .3)
        for i, (lab, v) in enumerate((("−5", "15"), ("+4", "19"))):
            k = send(i, eq, lab, U)
            self.play(m.FadeOut(k), *self.put(eq, 0, 1, v), *self.put(q, i, 1, ("envoyé", C), C), run_time=.8)
        self.wait(.3)
        rp = Table("reports", [("total", 1.8), ("statut", 2.6)], 1.5, 1.55)
        self.play(m.FadeOut(eq.everything()), run_time=.35)
        self.play(m.FadeIn(rp.frame), run_time=.35)
        k = send(2, rp, "bilan", C)
        self.play(m.FadeOut(k), *self.insert_now(rp, ["12 kg", ("à vérifier", U)]),
                  *self.put(q, 2, 1, ("envoyé", C), C), run_time=.8)
        self.wait(.4)
        self.cap("L'association reçoit le bilan", "R", .3)
        self.play(m.FadeOut(rp.flash(0, R)), run_time=.9)
