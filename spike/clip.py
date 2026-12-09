"""Essai jetable : base d'un clip « un cas d'utilisation »."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scenes"))
from kit import *


def btn(s, color, w=1.75, size=22):
    return G(box(w, .5, color, color, 0, .12), T(s, size, "#FFFFFF", bold=True))


class Clip(Lot):
    uc, titre = "", ""

    def intro(self):
        a = T(self.uc, 24, INK, bold=True)
        b = T(self.titre, 24, MUTED)
        h = G(a, b).arrange(m.RIGHT, buff=.25).move_to(P(0, 3.6))
        h.align_to(P(-6.7, 0), m.LEFT)
        self.leg, gs = {}, G()
        for k, s in (("C", "créé"), ("R", "lu"), ("U", "modifié"), ("D", "supprimé")):
            g = G(m.Dot(radius=.085, color=OPC[k]), T(s, 22, OPC[k])).arrange(m.RIGHT, buff=.1)
            self.leg[k] = g
            gs.add(g)
        gs.arrange(m.RIGHT, buff=.28).move_to(P(0, 3.6)).align_to(P(6.7, 0), m.RIGHT)
        self.add(h, *self.leg.values())
        self._cap = self._op = None

    def actor(self, name, role, color):
        g = G(person(color, 1.9), T(name, 28, bold=True), T(role, 21, MUTED)).arrange(m.DOWN, buff=.1)
        g.move_to(P(-6.0, .2))
        self.who = g
        self.play(m.FadeIn(g, shift=m.RIGHT * .3), run_time=.4)

    def tap(self, b, extra=()):
        d = m.Circle(radius=.16, fill_color=INK, fill_opacity=.35, stroke_width=0).move_to(self.who[0])
        self.add(d)
        self.play(d.animate.move_to(b.get_center()), run_time=.45)
        self.play(m.FadeOut(d, scale=2.2), b.animate.scale(.94),
                  *extra, run_time=.25)
