"""Essai jetable : la mise en page aérée."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scenes"))
import kit
from kit import *

kit.ROW, kit.HEAD = .84, .64
_lt = kit.line_text
kit.line_text = lambda s, x, y, size=26, color=INK, bold=False: _lt(s, x, y, size * 1.22, color, bold)
SQL = "#6B4FA0"
NAMES = dict(C="créé", R="lu", U="modifié", D="supprimé")
MX, YH, YC = 6.1, 3.3, -3.05          # marges latérales, en-tête, légende


class Airy(Lot):
    uc = titre = api = ""

    def intro(self):
        a = G(T(self.uc, 26, INK, bold=True), T(self.titre, 26, MUTED)).arrange(m.RIGHT, buff=.3)
        a.move_to(P(0, YH)).align_to(P(-MX, 0), m.LEFT)
        self.add(a)
        self._cap = self._tag = None

    def cap(self, s, op=None, wait=.7):
        new = T(s, 40, OPC.get(op, INK), bold=True).move_to(P(0, YC))
        an = [m.FadeOut(x) for x in (self._cap, self._tag) if x is not None]
        self._cap, self._tag = new, None
        if an:
            self.play(*an, run_time=.2)
        inn = [m.FadeIn(new, shift=m.UP * .12)]
        if op:
            self._tag = pill(NAMES[op], OPC[op]).move_to(P(0, YH)).align_to(P(MX, 0), m.RIGHT)
            inn.append(m.FadeIn(self._tag))
        self.play(*inn, run_time=.35)
        self.wait(wait)

    def person(self, name, role, color, x):
        g = G(person(color, 2.6), T(name, 34, bold=True), T(role, 26, MUTED)).arrange(m.DOWN, buff=.18)
        return g.move_to(P(x, .2))


def tag(s, color=MUTED):
    return T(s, 28, color, bold=True)


def pill(s, color, size=24):
    t = _lt(s, 0, 0, size, "#FFFFFF", True)
    t.shift(P(-t.get_center()[0], 0))
    return G(box(t.width + .6, .56, color, color, 0, .27), t)


kit.pill = pill
_cx = kit.Table.cx
kit.Table.cx = lambda self, j: _cx(self, j) + .1
