"""Les vraies tables : les colonnes du MLD, de haut en bas, un enregistrement par colonne de valeurs."""
import base
from base import *

SCHEMA = {}
for _l in (ROOT.parent / "cmc-archi/docs/mcd/V2.txt").read_text("utf8").splitlines():
    _k = re.match(r"(\w+) = \((.*)\);", _l)
    if _k:
        # une colonne par virgule hors parenthèses ; le type et l'étoile (nullable) tombent
        SCHEMA[_k[1]] = [c.split()[0].rstrip("*") for c in re.sub(r"\([^()]*\)", "", _k[2]).split(", ")]


def mono(s, x, y, size, color=INK):
    """Chasse fixe, calé à gauche, ligne de base commune."""
    t = T("H" + s, size, color, mono=True)
    g = G(*t[1:])
    return g.shift(P(x - g.get_left()[0], y - t[0].get_center()[1]))


class Rec:
    """cols : sous-ensemble à montrer (sinon tout) ; les absentes sont comptées sur une dernière ligne."""

    def __init__(self, name, recs, side="R", cols=None, cw=None, size=None):
        full = SCHEMA[name]
        bad = ({c for r in recs for c in (r or {})} | set(cols or ())) - set(full)
        if bad:
            raise ClipError(f"{name} : colonnes absentes du MLD {bad}")
        self.cols = [c for c in full if not cols or c in cols]
        self.more = len(full) - len(self.cols)
        n = len(self.cols) + bool(self.more)
        if n > 11:
            raise ClipError(f"{name} : {n} lignes, 11 max")
        self.h = min(.56, 4.15 / n)
        self.size = size or min(27, self.h * 60)
        ch = T("H" * 20, self.size, mono=True).width / 19.7
        self.w0 = max(len(c) for c in self.cols) * ch + .45
        vals = [(r or {}).get(c, "NULL") for r in recs for c in self.cols]
        self.cw = cw or max(max(len(v) for v in vals) * ch + .5, 2.2)
        self.n, self.w, self.name = len(recs), self.w0 + self.cw * len(recs), name
        self.x = {"L": -MX, "M": -self.w / 2, "R": MX - self.w}[side]
        if self.x < -MX - .01:
            raise ClipError(f"{name} : trop large ({self.w:.1f})")
        x, H = self.x, self.h * n
        self.top = 1.9
        self.title = G(cylinder(INK, 1.1), T(name, 28, INK, mono=True, bold=True)).arrange(m.RIGHT, buff=.15)
        self.title.move_to(P(0, 2.2)).align_to(P(x, 0), m.LEFT)
        if self.title.get_right()[0] > MX:
            self.title.align_to(P(MX, 0), m.RIGHT)
        mid = self.top - H / 2
        self.bg = G(box(self.w, H, CARD, LINE, 2, .06).move_to(P(x + self.w / 2, mid)),
                    box(self.w0, H, "#EFECE6", LINE, 2, .06).move_to(P(x + self.w0 / 2, mid)),
                    *[m.Line(P(x, self.top - self.h * i), P(x + self.w, self.top - self.h * i), color=LINE,
                             stroke_width=1.5) for i in range(1, n)],
                    *[m.Line(P(self.vx(j), self.top), P(self.vx(j), self.top - H), color=LINE, stroke_width=2)
                      for j in range(1, self.n)])
        self.names = [mono(c, x + .2, self.y(i), self.size, U if c.startswith("id_") else R if c[0] == "#" else INK)
                      for i, c in enumerate(self.cols)]
        if self.more:
            s = f"+ {self.more} colonne" + "s" * (self.more > 1)
            self.names.append(mono(s, x + .2, self.y(n - 1), self.size * .9, GREY))
        self.vals = [[self.val(i, j, r.get(c, "NULL")) if r is not None else None for j, r in enumerate(recs)]
                     for i, c in enumerate(self.cols)]
        self.bands = []

    def y(self, i):
        return self.top - self.h * (i + .5)

    def yc(self, c):
        return self.y(self.cols.index(c))

    def vx(self, j):
        return self.x + self.w0 + self.cw * j

    def val(self, i, j, s):
        t = mono(s, self.vx(j) + .2, self.y(i), self.size, GREY if s == "NULL" else INK)
        if t.width > self.cw - .25:
            raise ClipError(f"{self.name}.{self.cols[i]} : {s!r} trop large, il faut cw={t.width + .3:.2f}")
        return t

    def band(self, c, j, color, op=.28):
        """Bande sur le nom de la colonne et sur la cellule j."""
        g = G(box(self.w0, self.h, color, color, 0, .04, op).move_to(P(self.x + self.w0 / 2, self.yc(c))),
              box(self.cw, self.h, color, color, 0, .04, op).move_to(P(self.vx(j) + self.cw / 2, self.yc(c))))
        self.bands.append(g)
        return g

    @property
    def g(self):
        return G(self.bg, *self.names, *[v for r in self.vals for v in r if v is not None], self.title, *self.bands)


def t0(name, recs, kw):
    return Rec(name, recs, "R", **kw).size


class RClip(Clip):
    def device(self, *a, **k):
        d = super().device(*a, **k)
        self._devs = getattr(self, "_devs", []) + [d]
        return d

    def _g(self, k):
        return k.g if isinstance(k, Rec) else super()._g(k)

    def tap(self, d, who=None):
        p = d.btn.get_corner(m.DR) + P(.1, -.08)
        dot = m.Circle(radius=.18, fill_color=INK, fill_opacity=.4, stroke_width=0).move_to(p + P(.4, -.1))
        self.play(dot.animate.move_to(p), run_time=.35)
        self.play(m.FadeOut(dot, scale=2), run_time=.35)

    def rec(self, name, recs, side="R", **kw):
        """Montre une table réelle. recs : dict colonne → valeur (NULL si absente) ; None = pas encore créé."""
        t = Rec(name, recs, side, **kw)
        # la table ne mord jamais sur l'appareil de gauche : elle rétrécit
        left = [d.body.get_right()[0] + .2 for d in getattr(self, "_devs", []) if any(d.body is x for x in self.mobjects)
                and d.at[0] < 0] if side == "R" else []
        while left and t.x < max(left):
            z = t.size - .5
            if z < 20:
                raise ClipError(f"{name} : ne tient pas à côté de l'appareil")
            t = Rec(name, recs, side, cols=kw.get("cols"), size=z, cw=kw["cw"] * z / kw.get("size", t0(name, recs, kw)) if "cw" in kw else None)
        self.play(m.FadeIn(t.g, shift=m.UP * .12), run_time=.5)
        self.wait(.7)
        return t

    def _tok(self, label, color, src):
        """Le jeton naît à côté de l'appareil, pas sur son texte."""
        if isinstance(src, Device):
            src = src.body.get_right() + P(pill(label, color, 26).width / 2 + .08, -1.95)
        elif isinstance(src, Actor):
            src = P(src.g.get_right()[0] + pill(label, color, 26).width / 2 + .1, src.at[1])
        return super()._tok(label, color, src)

    def mail(self, src, dst, color=R):
        """L'e-mail arrive chez son destinataire sans survoler la table."""
        if isinstance(dst, Actor):
            at, d = P(dst.g.get_left()[0] - .8, dst.at[1]), P(0, .8)
        elif isinstance(src, np.ndarray) and abs(src[0]) < .1:
            at, d = self._at(dst) if isinstance(dst, Device) else dst.get_center(), P(0, .8)
        else:
            return super().mail(src, dst, color)
        e = envelope(color, 1.5).move_to(at)
        self.play(m.FadeIn(e, shift=-d), run_time=.6)
        self.wait(.8)
        self.play(m.FadeOut(e), run_time=.3)

    def actor(self, *a, **k):
        self._who = super().actor(*a, **k)
        return self._who

    def _fly(self, src, label, color, to):
        tok = self._tok(label, color, src)
        self.play(tok.animate(path_arc=-.3).move_to(to), run_time=.8)
        self.play(m.FadeOut(tok), run_time=.2)

    def fill(self, t, vals, src=None, j=0, label="", color=C):
        """CRÉER l'enregistrement j : un jeton arrive de src, les valeurs se remplissent de haut en bas."""
        if set(vals) - set(t.cols):
            raise ClipError(f"{t.name} : colonnes non montrées {set(vals) - set(t.cols)}")
        if src is not None:
            self._fly(src, label, color, P(t.vx(j) + t.cw / 2, t.y(0)))
        new = []
        for i, c in enumerate(t.cols):
            t.vals[i][j] = t.val(i, j, vals.get(c, "NULL"))
            new.append(t.vals[i][j])
        H = t.h * len(t.cols)
        fl = box(t.cw, H, color, color, 0, .05, .22).move_to(P(t.vx(j) + t.cw / 2, t.top - H / 2))
        self.play(m.FadeIn(fl), run_time=.25)
        self.play(m.LaggedStart(*[m.FadeIn(x, shift=m.RIGHT * .15) for x in new], lag_ratio=.35), run_time=1.5)
        self.play(m.FadeOut(fl), run_time=.5)
        self.wait(.9)

    def set(self, t, c, v, j=0, color=U, src=None, label=""):
        """MODIFIER la colonne c de l'enregistrement j. La bande reste : on voit ce qui a changé."""
        if src is not None:
            self._fly(src, label, color, P(t.vx(j) + t.cw / 2, t.yc(c)))
        i = t.cols.index(c)
        old, new = t.vals[i][j], t.val(i, j, v)
        t.vals[i][j] = new
        self.play(m.FadeIn(t.band(c, j, color)), run_time=.3)
        self.play(m.FadeOut(old, shift=m.UP * .1), m.FadeIn(new, shift=m.UP * .1), run_time=.45)
        self.wait(.7)

    def glow(self, t, *cs, j=0, color=R):
        """LIRE : éclaire des colonnes."""
        self.play(*[m.FadeIn(t.band(c, j, color)) for c in cs], run_time=.35)
        self.wait(.9)

    def gone(self, *ks):
        """Efface seulement ces éléments."""
        self.play(*[m.FadeOut(self._g(k)) for k in ks], run_time=.35)

    def bounce(self, t, c, label):
        """Refus : le jeton rebondit sur la colonne c, qui s'éclaire en rouge."""
        self.play(m.FadeIn(t.band(c, 0, X, .22)), run_time=.3)
        w = pill(label, X, 26).width
        # la personne s'écarte pour que le jeton rouge ne la touche pas
        over = self._who.g.get_right()[0] - (t.x - w - .75)
        if over > 0:
            self.play(self._who.g.animate.shift(P(-over, 0)), run_time=.35)
        self.refuse(P(t.x - w / 2 - 1.1, t.yc(c)), P(t.x, t.yc(c)), label)
