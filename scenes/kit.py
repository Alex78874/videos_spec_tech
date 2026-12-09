"""Vocabulaire visuel commun aux neuf vidéos : tables, appareils, personnes, opérations."""
import manimgx as m
import numpy as np

BG, CARD, LINE, INK, MUTED = "#FBFAF8", "#FFFFFF", "#D9D5CD", "#1C1A17", "#76706A"
C, R, U, D = "#1F8A62", "#2E6FB5", "#D08A12", "#B4332A"   # créé, lu, modifié, supprimé
GREY = "#A39D95"
OPC = dict(C=C, R=R, U=U, D=D)
m.config.background_color = BG
ROW, HEAD = 0.62, 0.48


def P(x, y):
    return np.array([x, y, 0.0])


def T(s, size=22, color=INK, mono=False, bold=False):
    kw = dict(font_size=size, color=color)
    kw["font"] = "Consolas" if mono else "Segoe UI"
    if bold:
        kw["weight"] = "BOLD"
    return m.Text(s, **kw)


def line_text(s, x, y, size=26, color=INK, bold=False):
    """Texte calé à gauche en x, aligné sur une ligne de base commune en y."""
    t = T("H" + s.replace(" ", " "), size, color, bold=bold)
    h, rest = t[0], G(*t[1:])
    rest.shift(P(x - rest.get_left()[0], y - h.get_center()[1]))
    return rest


def G(*a):
    return m.VGroup(*a)


def box(w, h, fill=CARD, stroke=LINE, sw=2, r=0.08, op=1):
    return m.RoundedRectangle(corner_radius=min(r, h / 2.01, w / 2.01), width=w, height=h, fill_color=fill,
                              fill_opacity=op, stroke_color=stroke, stroke_width=sw)


def pill(s, color, size=22):
    t = T(s, size, "#FFFFFF", bold=True)
    b = box(t.width + 0.3, 0.42, color, color, 0, 0.2)
    b.move_to(t)
    ref = line_text(s, 0, 0, size, "#FFFFFF", bold=True)
    ref.shift(P(-ref.get_center()[0], 0))
    return G(b.move_to(P(0, 0)), ref)


def check(color=C, s=0.16, sw=6):
    v = m.VMobject(stroke_color=color, stroke_width=sw, fill_opacity=0)
    v.set_points_as_corners([P(-s, 0), P(-s * .3, -s * .7), P(s, s * .8)])
    return v


def cross(color=D, s=0.14, sw=6):
    return G(m.Line(P(-s, -s), P(s, s), color=color, stroke_width=sw),
             m.Line(P(-s, s), P(s, -s), color=color, stroke_width=sw))


def person(color=C, s=1.0):
    head = m.Circle(radius=0.15, fill_color=color, fill_opacity=1, stroke_width=0).move_to(P(0, .25))
    body = m.Sector(radius=0.27, angle=m.PI, start_angle=0, fill_color=color, fill_opacity=1,
                    stroke_width=0).move_to(P(0, -.05))
    return G(head, body).scale(s)


def phone(h=3.6, color=INK):
    w = h * .52
    return G(box(w, h, color, color, 0, .24), box(w - .18, h - .3, CARD, CARD, 0, .14))


def window(w=3.4, h=2.5):
    f = box(w, h, CARD, INK, 3, .12)
    ln = m.Line(f.get_corner(m.UL) + P(0, -.32), f.get_corner(m.UR) + P(0, -.32), color=INK, stroke_width=3)
    ds = G(*[m.Dot(f.get_corner(m.UL) + P(.2 + .18 * i, -.16), radius=.045, color=MUTED) for i in range(3)])
    return G(f, ln, ds)


def envelope(color=R, s=1.0):
    b = box(.7, .46, CARD, color, 3, .05)
    v = m.VMobject(stroke_color=color, stroke_width=3, fill_opacity=0)
    v.set_points_as_corners([b.get_corner(m.UL), P(0, -.05), b.get_corner(m.UR)])
    return G(b, v).scale(s)


def lock(color=INK, s=1.0):
    a = m.Arc(radius=.15, start_angle=0, angle=m.PI, color=color, stroke_width=6).move_to(P(0, .24))
    return G(a, box(.48, .36, color, color, 0, .05)).scale(s)


def flag(color=D, s=1.0):
    return G(m.Line(P(0, -.25), P(0, .25), color=color, stroke_width=5),
             m.Polygon(P(0, .25), P(.32, .12), P(0, 0), fill_color=color, fill_opacity=1, stroke_width=0)).scale(s)


def coin(s, color=U, r=.36):
    c = m.Circle(radius=r, fill_color=color, fill_opacity=1, stroke_width=0)
    return G(c, T(s, 22, "#FFFFFF", bold=True).move_to(c))


def star(color=U, s=.3):
    return m.Star(n=5, outer_radius=s, inner_radius=s * .5, fill_color=color, fill_opacity=1, stroke_width=0)


def pin(color=C, s=1.0):
    c = m.Circle(radius=.18, fill_color=color, fill_opacity=1, stroke_width=0)
    t = m.Polygon(P(-.16, -.08), P(.16, -.08), P(0, -.38), fill_color=color, fill_opacity=1, stroke_width=0)
    return G(t, c, m.Dot(radius=.07, color="#FFFFFF")).scale(s)


def cylinder(color=MUTED, s=1.0):
    w, h = .26, .07
    e = lambda y: m.Ellipse(width=w, height=h * 1.4, stroke_color=color, stroke_width=2.5, fill_color=BG,
                            fill_opacity=1).move_to(P(0, y))
    side = G(m.Line(P(-w / 2, -.11), P(-w / 2, .11), color=color, stroke_width=2.5),
             m.Line(P(w / 2, -.11), P(w / 2, .11), color=color, stroke_width=2.5))
    return G(e(-.11), side, e(.11)).scale(s)


def qr(w=1.1, seed=4):
    rng = np.random.default_rng(seed)
    n, k = 9, w / 9
    g = G()
    for i in range(n):
        for j in range(n):
            corner = (i < 3 and j < 3) or (i < 3 and j > 5) or (i > 5 and j < 3)
            on = not (i % 6 == 1 and j % 6 == 1) if corner else rng.random() < .5
            if on:
                g.add(m.Square(k, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(
                    P((i - 4) * k, (j - 4) * k)))
    return g


class Row:
    def __init__(self, bg, cells):
        self.bg, self.cells = bg, cells

    @property
    def g(self):
        return G(self.bg, *self.cells)


class Table:
    """Une table de la base. cols = [(nom, largeur)], (x, y) = coin haut gauche."""

    def __init__(self, name, cols, x, y):
        self.name, self.cols, self.x, self.y = name, cols, x, y
        self.w = sum(c[1] for c in cols)
        self.rows = []
        cy = cylinder()
        nm = T(name, 25, MUTED, mono=True)
        self.title = G(cy, nm).arrange(m.RIGHT, buff=.12)
        self.title.move_to(P(x, y)).align_to(P(x, 0), m.LEFT)
        self.top = y - .32
        hb = box(self.w, HEAD, "#EFECE6", LINE, 1.5, .06).move_to(P(x + self.w / 2, self.top - HEAD / 2))
        self.head = G(hb)
        for j, (n, _) in enumerate(cols):
            self.head.add(line_text(n, self.cx(j), self.top - HEAD / 2, 21, MUTED))

    def cx(self, j):
        return self.x + .14 + sum(c[1] for c in self.cols[:j])

    def ry(self, i):
        return self.top - HEAD - ROW * (i + .5) - .04

    def cell(self, i, j, v):
        if isinstance(v, m.Mobject):
            t = v
        elif isinstance(v, tuple):
            t = pill(v[0], v[1])
        else:
            if v:
                return line_text(v, self.cx(j), self.ry(i))
            return m.VGroup()
        return t.move_to(P(self.cx(j) + t.width / 2, self.ry(i)))

    def make(self, vals, i=None):
        i = len(self.rows) if i is None else i
        bg = box(self.w, ROW - .05, CARD, LINE, 1.5, .06).move_to(P(self.x + self.w / 2, self.ry(i)))
        return Row(bg, [self.cell(i, j, v) for j, v in enumerate(vals)])

    @property
    def frame(self):
        return G(self.title, self.head)

    def everything(self):
        return G(self.title, self.head, *[r.g for r in self.rows])

    def slot(self, i=None):
        return P(self.x + self.w / 2, self.ry(len(self.rows) if i is None else i))

    def flash(self, i, color, op=.55):
        return box(self.w, ROW - .05, color, color, 3, .06, op).move_to(self.slot(i))


class Lot(m.Scene):
    num, titre = 0, ""

    # ---- habillage
    def intro(self):
        n = T(f"Lot {self.num}", 30, MUTED)
        t = T(self.titre, 72, INK, bold=True)
        G(n, t).arrange(m.DOWN, buff=.25)
        self.play(m.FadeIn(n, shift=m.UP * .2), m.FadeIn(t, shift=m.UP * .2), run_time=.6)
        self.wait(.9)
        small = T(f"{self.num}  {self.titre}", 24, MUTED)
        small.move_to(P(0, 3.6)).align_to(P(-6.7, 0), m.LEFT)
        self.leg = {}
        x = 3.0
        for k, s in (("C", "créé"), ("R", "lu"), ("U", "modifié"), ("D", "supprimé")):
            d = m.Dot(radius=.085, color=OPC[k])
            g = G(d, T(s, 22, OPC[k])).arrange(m.RIGHT, buff=.1)
            g.move_to(P(x, 3.6)).align_to(P(x, 0), m.LEFT)
            x += g.width + .28
            self.leg[k] = g
        G(*self.leg.values()).align_to(P(6.7, 0), m.RIGHT)
        self.play(m.FadeOut(n), m.ReplacementTransform(t, small), run_time=.7)
        self.play(*[m.FadeIn(g) for g in self.leg.values()], run_time=.3)
        self._cap = None
        self._op = None

    def legend(self, op):
        """Animations qui allument l'opération en cours."""
        if op == self._op:
            return []
        self._op = op
        return [g.animate.set_opacity(1 if (op is None or k == op) else .25) for k, g in self.leg.items()]

    def cap(self, s, op=None, wait=.6):
        new = T(s, 36, OPC.get(op, INK), bold=True).move_to(P(0, -3.45))
        an = self.legend(op) if op else []
        if self._cap is not None:
            an.append(m.FadeOut(self._cap, shift=m.UP * .15))
        self._cap = new
        self.play(*an, m.FadeIn(new, shift=m.UP * .15), run_time=.5)
        self.wait(wait)

    def show(self, *tables):
        self.play(*[m.FadeIn(t.frame, shift=m.UP * .15) for t in tables], run_time=.5)

    def clear(self, *keep, rt=.6):
        ids = {id(x) for x in self._fixed}
        self._cap = None
        for k in keep:
            ids |= {id(x) for x in k.get_family()}
            ids.add(id(k))
        out = [x for x in self.mobjects if id(x) not in ids]
        if out:
            self.play(*[m.FadeOut(x) for x in out], run_time=rt)

    # ---- données
    def fly(self, mob, to, rt=.8, arc=-.6):
        return mob.animate(run_time=rt, path_arc=arc).move_to(to)

    def insert(self, t, vals, src, label=None, color=C, rt=.8):
        """La donnée part de src et devient une ligne."""
        tok = pill(label or (vals[0] if isinstance(vals[0], str) else vals[0][0]), color).move_to(src)
        row = t.make(vals)
        dst = t.slot()
        self.play(m.FadeIn(tok, scale=.5), run_time=.25)
        self.play(tok.animate(path_arc=-.5).move_to(dst), run_time=rt)
        fl = t.flash(len(t.rows), color)
        t.rows.append(row)
        self.play(m.FadeOut(tok), m.FadeIn(row.g), m.FadeOut(fl), run_time=.6)
        return row

    def insert_now(self, t, vals, color=C):
        """Animations d'insertion, à combiner dans un même play."""
        row = t.make(vals)
        fl = t.flash(len(t.rows), color)
        t.rows.append(row)
        return [m.FadeIn(row.g), m.FadeOut(fl)]

    def put(self, t, i, j, v, color=U):
        """Animations de modification d'une cellule."""
        row = t.rows[i]
        old, new = row.cells[j], t.cell(i, j, v)
        row.cells[j] = new
        w = t.cols[j][1]
        fl = box(w - .06, ROW - .05, color, color, 3, .06, .6).move_to(P(t.cx(j) - .14 + w / 2, t.ry(i)))
        return [m.FadeOut(old, shift=m.UP * .18), m.FadeIn(new, shift=m.UP * .18), m.FadeOut(fl, run_time=1.1)]

    def drop(self, t, i, color=D):
        """Supprime la ligne : flash rouge, puis les suivantes remontent."""
        row = t.rows.pop(i)
        fl = t.flash(i, color)
        self.play(m.FadeIn(fl), run_time=.25)
        self.play(m.FadeOut(row.g, shift=m.RIGHT * .5), m.FadeOut(fl, shift=m.RIGHT * .5),
                  *[r.g.animate.shift(P(0, ROW)) for r in t.rows[i:]], run_time=.6)

    def fan(self, t, i, targets, label, color=R, rt=.8):
        """Lecture : une copie de la ligne part vers chaque cible."""
        fl = t.flash(i, color)
        toks = [pill(label, color).move_to(t.slot(i)) for _ in targets]
        self.play(m.FadeOut(fl), *[m.Succession(m.FadeIn(k, run_time=.15),
                                                k.animate(path_arc=.4, run_time=rt).move_to(p))
                                   for k, p in zip(toks, targets)])
        return toks

    def construct(self):
        self.intro()
        self._fixed = list(self.mobjects)
        self.story()
        self.wait(1.4)
