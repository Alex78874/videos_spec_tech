from kit import *


class Lot4(Lot):
    num, titre = 4, "Messagerie"

    def badge(self, ph, n):
        c = m.Circle(radius=.24, fill_color=D, fill_opacity=1, stroke_width=0).move_to(ph.get_corner(m.UR))
        return G(c, T(str(n), 24, "#FFFFFF", bold=True).move_to(c))

    def story(self):
        phs = [phone(3.0).move_to(P(-5.6 + 2.1 * i, -.6)) for i in range(3)]
        names = [T(n, 24, MUTED).next_to(p, m.UP, buff=.35) for n, p in zip(["Léa", "Sam", "Noé"], phs)]
        msg = Table("messages", [("texte", 2.7), ("état", 2.2)], 1.6, 2.6)
        self.play(*[m.FadeIn(x) for x in phs + names], run_time=.5)
        self.show(msg)

        # 1. Envoyer : une ligne, trois écrans
        self.cap("Un message : une ligne, trois écrans", "C")
        self.insert(msg, ["RDV à 9 h", ("publié", C)], phs[0], "RDV à 9 h")
        toks = self.fan(msg, 0, [p.get_center() + P(0, .5) for p in phs], "9 h")
        bs = [self.badge(phs[i], 1) for i in (1, 2)]
        self.play(*[m.FadeIn(b, scale=.3) for b in bs], run_time=.3)

        # 2. Lu : un marqueur par personne
        uc = Table("users_conversations", [("membre", 2.0), ("lu jusqu'à", 2.9)], 1.6, .35)
        self.play(m.FadeIn(uc.frame), run_time=.3)
        self.play(*self.insert_now(uc, ["Sam", "—"]), run_time=.4)
        self.cap("Lire avance un marqueur", "U")
        mk = pill("vu", U).move_to(phs[1])
        self.play(m.FadeIn(mk), run_time=.2)
        self.play(mk.animate(path_arc=-.4).move_to(uc.slot(0)), run_time=.7)
        self.play(m.FadeOut(mk), *self.put(uc, 0, 1, "RDV à 9 h"), m.FadeOut(bs[0]), run_time=.7)
        self.wait(.3)

        # 3. Corriger puis supprimer
        self.cap("Modifiable pendant 15 minutes", "U")
        new = [pill("10 h", R).move_to(t) for t in toks]
        clk = m.Circle(radius=.4, color=U, stroke_width=7).move_to(P(.9, msg.ry(0)))
        self.play(m.FadeIn(clk), *self.put(msg, 0, 0, "RDV à 10 h"), *self.put(msg, 0, 1, ("modifié", U)),
                  *[m.FadeOut(a) for a in toks], *[m.FadeIn(b) for b in new], run_time=.8)
        self.play(m.Uncreate(clk), run_time=1)
        self.cap("Supprimé : la bulle reste, vide", "D")
        gone = [pill("supprimé", GREY, 19).move_to(t) for t in new]
        self.play(*self.put(msg, 0, 0, "—", D), *self.put(msg, 0, 1, ("supprimé", D), D),
                  *[m.FadeOut(a) for a in new], *[m.FadeIn(b) for b in gone], run_time=.9)
        self.wait(.4)
        self.play(*[m.FadeOut(x) for x in gone + [bs[1]]], m.FadeOut(uc.everything()), run_time=.4)

        # 4. Trois signalements
        self.cap("3 signalements : masqué pour tous", "U")
        self.play(*self.insert_now(msg, ["insulte", ("publié", C)]), run_time=.5)
        bad = [pill("insulte", D, 20).move_to(p.get_center() + P(0, .4)) for p in phs]
        self.play(*[m.FadeIn(b) for b in bad], run_time=.3)
        sig = Table("users_messages", [("signalé par", 2.3), ("copie", 2.6)], 1.6, -.2)
        self.play(m.FadeIn(sig.frame), run_time=.3)
        for i, n in enumerate(["Léa", "Sam", "Noé"]):
            f = flag(D, 1.3).move_to(phs[i].get_center() + P(.15, -.5))
            self.play(m.FadeIn(f), m.FadeOut(bad[i]), run_time=.25)
            self.play(f.animate(path_arc=-.4).move_to(sig.slot(i)), run_time=.45)
            self.play(m.FadeOut(f), *self.insert_now(sig, [n, "insulte"]), run_time=.35)
        self.play(*self.put(msg, 1, 1, ("masqué", D), D), run_time=.7)
        self.wait(.4)

        # 5. Chat de sortie : 48 h
        self.cap("Chat de sortie : effacé après 48 h", "D")
        ring = m.Circle(radius=.8, color=D, stroke_width=10).move_to(P(-3.5, -.6))
        lab = T("48 h", 34, D, bold=True).move_to(ring)
        self.play(*[m.FadeOut(x) for x in phs + names], m.FadeIn(ring), m.FadeIn(lab), run_time=.5)
        self.play(m.Uncreate(ring), run_time=1.3)
        self.play(*[m.FadeOut(r.g, shift=m.RIGHT * .6) for r in msg.rows], m.FadeOut(lab), run_time=.6)
        s = m.SurroundingRectangle(G(*[r.bg for r in sig.rows]), color=R, buff=.08, stroke_width=5)
        self.cap("Le signalement garde sa copie", "R")
        self.play(m.Create(s), run_time=.6)
