"""Base des 146 clips : mise en page aérée, vocabulaire visuel, contrôles automatiques.

Cadre 14.2 x 8. En-tête en haut, légende en bas, contenu entre y=2.35 et y=-2.35, |x| <= 6.1.
Deux blocs côte à côte au maximum : gauche (L) et droite (R), ou un seul au centre (M).
Les contrôles lèvent ClipError au rendu : corriger le clip, ne pas contourner.
"""
import sys, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scenes"))
import kit
from kit import *

kit.ROW, kit.HEAD = .84, .64
_lt = kit.line_text
kit.line_text = lambda s, x, y, size=26, color=INK, bold=False: _lt(s, x, y, size * 1.22, color, bold)
SQL = "#6B4FA0"
X = D                                   # refus : même rouge, badge « refusé »
COL = dict(C=C, R=R, U=U, D=D, X=X, Q=SQL)
NAMES = dict(C="créé", R="lu", U="modifié", D="supprimé", X="refusé", Q="en attente")
MX, YH, YC, TOP, BOT = 6.1, 3.3, -3.1, 2.35, -2.35
SIDE = dict(L=-3.3, M=0.0, R=3.3)
CAST = {"Léa": ("bénévole", C), "Sam": ("référent·e", U), "Rose": ("commerçante", SQL),
        "Alex": ("admin", R), "Alex ★": ("super admin", R)}
MLD = {l.split(" =")[0].strip() for l in (ROOT.parent / "cmc-archi/docs/mcd/V2.txt").read_text("utf8").splitlines()
       if " = (" in l}


class ClipError(Exception):
    pass


def pill(s, color, size=24):
    t = _lt(s, 0, 0, size, "#FFFFFF", True)
    t.shift(P(-t.get_center()[0], 0))
    return G(box(t.width + .6, .56, color, color, 0, .27), t)


kit.pill = pill
_cx = kit.Table.cx
kit.Table.cx = lambda self, j: _cx(self, j) + .1


def bell(color=U, s=1.0):
    dome = m.Sector(radius=.22, angle=m.PI, start_angle=0, fill_color=color, fill_opacity=1, stroke_width=0)
    dome.move_to(P(0, .14))
    return G(dome, box(.44, .2, color, color, 0, .02).move_to(P(0, -.04)),
             box(.6, .09, color, color, 0, .04).move_to(P(0, -.17)), m.Dot(P(0, -.27), radius=.07, color=color)).scale(s)


def lock(color=INK, s=1.0):
    """Cadenas lisible en grand (anse épaisse et haute, trou de serrure)."""
    a = m.AnnularSector(inner_radius=.1, outer_radius=.16, angle=m.PI, start_angle=0, fill_color=color, fill_opacity=1,
                        stroke_width=0).shift(P(0, .3))
    legs = [box(.06, .2, color, color, 0, .01).move_to(P(x, .22)) for x in (-.13, .13)]
    return G(a, *legs, box(.48, .38, color, color, 0, .05), m.Dot(P(0, .03), radius=.05, color="#FFFFFF"),
             box(.04, .13, "#FFFFFF", "#FFFFFF", 0, .01).move_to(P(0, -.05))).scale(s)


def clock(color=MUTED, s=1.0):
    return G(m.Circle(radius=.3, color=color, stroke_width=5), m.Line(P(0, 0), P(0, .2), color=color, stroke_width=5),
             m.Line(P(0, 0), P(.14, 0), color=color, stroke_width=5)).scale(s)


def doc(color=INK, s=1.0):
    return G(box(.62, .8, CARD, color, 4, .05),
             *[m.Line(P(-.18, y), P(.18, y), color=color, stroke_width=3) for y in (.18, 0, -.18)]).scale(s)


class Actor:
    def __init__(self, g, x):
        self.g, self.x = g, x

    @property
    def at(self):
        return self.g[0].get_center()


class Device:
    """Téléphone (kind='phone') ou fenêtre du back-office (kind='web'). Cinq lignes au plus, un bouton."""

    def __init__(self, kind, x):
        self.kind = kind
        if kind == "phone":
            self.body, self.w = phone(4.6).stretch(1.28, 0).move_to(P(x, 0)), 2.75
        else:
            self.body, self.w = window(5.2, 4.2).move_to(P(x, 0)), 4.8
        self.items, self.btn = [], None

    @property
    def at(self):
        return self.body.get_center()

    def all(self):
        return G(self.body, *self.items, *([self.btn] if self.btn is not None else []))

    def line_at(self, i):
        return self.at + P(0, (1.6 if self.kind == "phone" else 1.2) - .62 * i)


class Clip(Lot):
    uc = titre = api = ""

    # ------------------------------------------------ habillage
    def intro(self):
        a = G(T(self.uc, 26, INK, bold=True), T(self.titre, 26, MUTED)).arrange(m.RIGHT, buff=.3)
        a.move_to(P(0, YH)).align_to(P(-MX, 0), m.LEFT)
        if a.get_right()[0] > 3.6:
            raise ClipError(f"titre trop long : {self.titre!r}")
        fx = [a]
        if self.api:
            o = T(self.api, 22, GREY, mono=True).move_to(P(0, YH - .45)).align_to(P(-MX, 0), m.LEFT)
            if o.get_right()[0] > 5.5:
                raise ClipError(f"opération trop longue : {self.api!r}")
            fx.append(o)
        self.add(*fx)
        self._cap = self._tag = None
        self._capt = 0

    def construct(self):
        self.intro()
        self._fixed = list(self.mobjects)
        self.wait(.2)
        self.story()
        self._hold()
        self.wait(.9)
        self.play(*[m.FadeOut(x) for x in self.mobjects], run_time=.4)

    def _hold(self):
        """La légende reste au moins 1,5 s, et le contenu respecte les marges."""
        if self._cap is not None:
            self.wait(max(.5, 1.6 - (self.time - self._capt)))
        for x in self.mobjects:
            if any(x is f for f in self._fixed) or x is self._cap or x is self._tag or not x.width:
                continue
            l, r, t, b = x.get_left()[0], x.get_right()[0], x.get_top()[1], x.get_bottom()[1]
            if l < -MX - .06 or r > MX + .06 or t > TOP + .12 or b < BOT - .12:
                raise ClipError(f"hors marges x[{l:.2f},{r:.2f}] y[{b:.2f},{t:.2f}] : {x!r} après « {self._capw} »")

    def cap(self, s, op=None):
        """Légende (8 mots max). op : C créé, R lu, U modifié, D supprimé, X refusé, Q file SQLite, None."""
        if len([w for w in re.split(r"\s+", s) if re.search(r"\w", w)]) > 8:
            raise ClipError(f"légende de plus de 8 mots : {s!r}")
        self._hold()
        self._capw = s
        new = T(s, 40, COL.get(op, INK), bold=True).move_to(P(0, YC))
        if new.width > 12:
            raise ClipError(f"légende trop large : {s!r}")
        an = [m.FadeOut(x) for x in (self._cap, self._tag) if x is not None]
        self._cap, self._tag = new, None
        if an:
            self.play(*an, run_time=.2)
        inn = [m.FadeIn(new, shift=m.UP * .12)]
        if op:
            self._tag = pill(NAMES[op], COL[op]).move_to(P(0, YH)).align_to(P(MX, 0), m.RIGHT)
            inn.append(m.FadeIn(self._tag))
        self.play(*inn, run_time=.35)
        self._capt = self.time
        self.wait(.45)

    def wipe(self, *keep):
        """Nouvel écran : tout s'efface sauf l'en-tête (et keep : Actor, Device, Table ou Mobject)."""
        self._hold()
        self._tag = None
        ids = {id(x) for k in keep for x in self._g(k).get_family()} | {id(x) for x in self._fixed}
        self._cap = None
        out = [x for x in self.mobjects if not any(id(y) in ids for y in x.get_family())]
        if out:
            self.play(*[m.FadeOut(x) for x in out], run_time=.45)

    def _g(self, k):
        return k.g if isinstance(k, Actor) else k.all() if isinstance(k, Device) else \
            k.everything() if isinstance(k, Table) else k

    def _at(self, k):
        return k.at if isinstance(k, (Actor, Device)) else k.slot(max(0, len(k.rows) - 1)) if isinstance(k, Table) \
            else k if isinstance(k, np.ndarray) else k.get_center()

    def icon(self, mob, label="", side="M", size=1.0, y=.2, color=INK):
        """Une grande image au centre d'un bloc (cadenas, horloge, document…), avec un libellé court."""
        g = G(mob.scale(size), *([T(label, 30, color, bold=True)] if label else [])).arrange(m.DOWN, buff=.35)
        g.move_to(P(SIDE[side], y))
        self.play(m.FadeIn(g, shift=m.UP * .12), run_time=.45)
        return g

    # ------------------------------------------------ qui agit
    def actor(self, name, side="L", role=None):
        r, col = CAST.get(name, ("", GREY))
        g = G(person(col, 2.6), T(name.replace(" ★", ""), 34, bold=True), T(role or r, 26, MUTED)).arrange(m.DOWN, buff=.18)
        g.move_to(P(SIDE[side], .1))
        self.play(m.FadeIn(g, shift=m.UP * .12), run_time=.45)
        return Actor(g, SIDE[side])

    def device(self, kind="phone", side="R"):
        d = Device(kind, SIDE[side])
        self.play(m.FadeIn(d.body), run_time=.35)
        return d

    def line(self, d, s, color=INK, bold=False, size=28):
        """Ajoute une ligne sur l'écran (str, ou Mobject). 5 max, 4 s'il y a un bouton sur une fenêtre."""
        i = len(d.items)
        if i > 4:
            raise ClipError("plus de 5 lignes sur un écran")
        t = s if isinstance(s, m.Mobject) else T(s, size, color, bold=bold)
        if t.width > d.w - .1:
            raise ClipError(f"trop large pour l'écran ({t.width:.1f} > {d.w - .1:.1f}) : {s!r}")
        t.move_to(d.line_at(i))
        d.items.append(t)
        self.play(m.FadeIn(t, shift=m.UP * .12), run_time=.35)
        return t

    def rewrite(self, d, i, s, color=INK, bold=False, size=28):
        """Remplace la ligne i de l'écran."""
        t = s if isinstance(s, m.Mobject) else T(s, size, color, bold=bold)
        if t.width > d.w - .1:
            raise ClipError(f"trop large pour l'écran : {s!r}")
        t.move_to(d.line_at(i))
        old, d.items[i] = d.items[i], t
        self.play(m.FadeOut(old, shift=m.UP * .12), m.FadeIn(t, shift=m.UP * .12), run_time=.45)

    def blank(self, d):
        """Vide l'écran de l'appareil."""
        out = d.items + ([d.btn] if d.btn is not None else [])
        d.items, d.btn = [], None
        if out:
            self.play(*[m.FadeOut(x) for x in out], run_time=.3)

    def button(self, d, s, color=C):
        t = T(s, 26, "#FFFFFF", bold=True)
        if t.width + .5 > d.w:
            raise ClipError(f"bouton trop large : {s!r}")
        b = G(box(t.width + .5, .62, color, color, 0, .14), t)
        b.move_to(d.at + P(0, -1.7 if d.kind == "phone" else -1.5))
        d.btn = b
        self.play(m.FadeIn(b), run_time=.25)
        return b

    def tap(self, d, who=None):
        """Appui sur le bouton."""
        p = d.btn.get_corner(m.DR) + P(.1, -.08)
        dot = m.Circle(radius=.18, fill_color=INK, fill_opacity=.4, stroke_width=0).move_to(self._at(who) if who else p + P(.5, -.1))
        self.play(dot.animate.move_to(p), run_time=.4)
        self.play(m.FadeOut(dot, scale=2), m.Indicate(d.btn, color=d.btn[0].get_fill_color(), scale_factor=.92), run_time=.4)

    def slide(self, d, side="L", *drop):
        """L'appareil glisse vers un côté, drop (ex. l'acteur) s'efface : la place se libère pour une table."""
        g = d.all()
        dx = SIDE[side] - d.at[0]
        self.play(*[m.FadeOut(self._g(k)) for k in drop], *[x.animate.shift(P(dx, 0)) for x in g], run_time=.6)

    # ------------------------------------------------ les données
    def table(self, name, cols, rows=(), side="R", show=True):
        """Une table de la base (nom exact du MLD). cols=[("nom", largeur)], 3 max ; rows 3 max en tout.
        Largeur totale : 5.5 max à gauche ou à droite, 9 au centre (side="M")."""
        base = name.split(" ")[0]
        if base not in MLD and name != "file d'attente":
            raise ClipError(f"table absente du MLD : {name!r}")
        w = sum(c[1] for c in cols)
        if len(cols) > 3 or w > (9 if side == "M" else 5.51):
            raise ClipError(f"table {name} : {len(cols)} colonnes, largeur {w}")
        x = {"L": -MX, "M": -w / 2, "R": MX - w if w > 5 else .75 + (5.35 - w) / 2}[side]
        t = Table(name, cols, x, 1.5)
        for j, (n, cw) in enumerate(cols):
            if t.head[1 + j].width > cw - .2:
                raise ClipError(f"en-tête {n!r} trop large pour {cw}")
        for r in rows:
            t.rows.append(self._make(t, r))
        if len(t.rows) > 3:
            raise ClipError(f"table {name} : plus de 3 lignes")
        if show:
            self.play(m.FadeIn(t.everything(), shift=m.UP * .12), run_time=.45)
        return t

    def _make(self, t, vals):
        if len(t.rows) > 2:
            raise ClipError(f"table {t.name} : plus de 3 lignes")
        if len(vals) != len(t.cols):
            raise ClipError(f"table {t.name} : {len(vals)} valeurs pour {len(t.cols)} colonnes")
        r = t.make(vals)
        for j, c in enumerate(r.cells):
            self._fit(t, j, c)
        return r

    def _fit(self, t, j, c):
        if c.width and c.width > t.cols[j][1] - .28:
            raise ClipError(f"table {t.name}, colonne {t.cols[j][0]!r} : contenu large de {c.width:.2f} pour {t.cols[j][1]} "
                            f"(il faut au moins {c.width + .3:.1f})")

    def _tok(self, label, color, src):
        k = pill(label, color, 26).move_to(src.slot(len(src.rows)) if isinstance(src, Table) else self._at(src))
        self.play(m.FadeIn(k, scale=.6), run_time=.25)
        return k

    def add_row(self, t, vals, src=None, label=None, color=C):
        """CRÉER : un jeton part de src (Device, Actor, Table, point) et devient une ligne de t."""
        row = self._make(t, vals)
        i = len(t.rows)
        k = []
        if src is not None:
            tok = self._tok(label or (vals[0] if isinstance(vals[0], str) else vals[0][0]), color, src)
            self.play(tok.animate(path_arc=-.4).move_to(t.slot(i)), run_time=.85)
            k = [m.FadeOut(tok)]
        fl = t.flash(i, color)
        t.rows.append(row)
        self.play(*k, m.FadeIn(row.g), m.FadeOut(fl), run_time=.7)
        self.wait(.35)
        return i

    def change(self, t, i, j, v, color=U, src=None, label=None):
        """MODIFIER : la cellule (ligne i, colonne j) prend la valeur v ; un jeton peut partir de src."""
        self._fit(t, j, t.cell(i, j, v))
        k = []
        if src is not None:
            tok = self._tok(label or (v if isinstance(v, str) else v[0]), color, src)
            self.play(tok.animate(path_arc=-.4).move_to(P(t.x + t.w / 2, t.ry(i))), run_time=.85)
            k = [m.FadeOut(tok)]
        self.play(*k, *self.put(t, i, j, v, color), run_time=.8)
        self.wait(.35)

    def delete(self, t, i):
        """SUPPRIMER la ligne i (les suivantes remontent)."""
        row = t.rows.pop(i)
        fl = t.flash(i, D)
        self.play(m.FadeIn(fl), run_time=.3)
        self.play(m.FadeOut(row.g, shift=m.RIGHT * .4), m.FadeOut(fl, shift=m.RIGHT * .4),
                  *[r.g.animate.shift(P(0, kit.ROW)) for r in t.rows[i:]], run_time=.6)
        self.wait(.35)

    def read(self, t, i, dst=None, label=None):
        """LIRE : la ligne i s'allume en bleu ; si dst et label, une copie part vers dst. La ligne ne bouge pas."""
        fl = t.flash(i, R)
        self.play(m.FadeOut(fl), run_time=.7)
        if dst is not None and label:
            tok = self._tok(label, R, t.slot(min(2, len(t.rows))))
            self.play(tok.animate(path_arc=.4).move_to(self._at(dst)), run_time=.8)
            self.play(m.FadeOut(tok), run_time=.25)
        self.wait(.25)

    def refuse(self, src, dst, label, why=None):
        """REFUSER : le jeton va de src vers dst, rebondit, revient en rouge. Précéder d'un cap(..., "X").
        Le jeton rouge et la croix restent jusqu'au wipe() suivant. src doit être à gauche de dst.
        why : raison en deux ou trois mots, sous le jeton (facultatif ; sinon la légende la donne)."""
        tok = self._tok(label, GREY, src)
        a = tok.get_center()
        if isinstance(dst, Table):
            left, y = dst.x, dst.ry(max(0, len(dst.rows) - 1))
        elif isinstance(dst, np.ndarray):
            left, y = dst[0], dst[1]
        else:
            g = dst.body if isinstance(dst, Device) else self._g(dst)
            left, y = g.get_left()[0], g.get_center()[1]
        edge = P(left - tok.width / 2 - .15, y)
        self.play(tok.animate.move_to(edge), run_time=.6)
        stop = edge + P(-.45, 0)
        red = pill(label, X, 26).move_to(edge)
        self.play(m.FadeOut(tok), m.FadeIn(red), run_time=.15)
        cr = cross(X, .24, 10).move_to(stop + P(0, .75))
        self.play(red.animate.move_to(stop), m.FadeIn(cr, scale=1.6), run_time=.4)
        if why:
            w = T(why, 26, X, bold=True).move_to(stop + P(0, -.65))
            self.play(m.FadeIn(w), run_time=.3)
        self.wait(.6)

    def put(self, t, i, j, v, color=U):
        row = t.rows[i]
        old, new = row.cells[j], t.cell(i, j, v)
        row.cells[j] = new
        w = t.cols[j][1]
        x0 = t.x + sum(c[1] for c in t.cols[:j])
        fl = box(w - .06, kit.ROW - .05, color, color, 3, .06, .6).move_to(P(x0 + w / 2, t.ry(i)))
        return [m.FadeOut(old, shift=m.UP * .18), m.FadeIn(new, shift=m.UP * .18), m.FadeOut(fl, run_time=1.1)]

    def _send(self, mob, src, dst, color):
        mob.move_to(self._at(src))
        self.play(m.FadeIn(mob, scale=.6), run_time=.25)
        self.play(mob.animate(path_arc=-.4).move_to(self._at(dst) if dst is not None else P(5.2, 1.6)), run_time=.9)
        self.play(mob.animate.scale(1.2), run_time=.2)
        self.play(mob.animate.scale(1 / 1.2), run_time=.2)
        self.wait(.25)
        self.play(m.FadeOut(mob), run_time=.25)

    def mail(self, src, dst, color=R):
        """Un e-mail part de src vers dst."""
        self._send(envelope(color, 1.5), src, dst, color)

    def notify(self, src, dst, color=INK):
        """Une notification (cloche) part de src vers dst."""
        self._send(bell(color, 1.5), src, dst, color)

    def audit(self, src):
        """Trace : un cube part de src et se range dans audit_logs, en bas à droite du contenu. Rien d'autre à y=-2."""
        lab = G(cylinder(INK), T("audit_logs", 26, MUTED, mono=True)).arrange(m.RIGHT, buff=.15)
        cube = box(.36, .36, INK, INK, 0, .06)
        lab.move_to(P(0, -2.05)).align_to(P(MX - .6, 0), m.RIGHT)
        self.play(m.FadeIn(lab), run_time=.3)
        cube.move_to(self._at(src))
        self.play(cube.animate(path_arc=.4).move_to(P(MX - .25, -2.05)), run_time=.7)
        self.wait(.3)

    def link(self, t1, i, t2, j, color=GREY):
        """Un lien entre la ligne i de t1 (à gauche) et la ligne j de t2 (à droite)."""
        ln = m.Line(P(t1.x + t1.w + .05, t1.ry(i)), P(t2.x - .05, t2.ry(j)), color=color, stroke_width=5)
        self.play(m.Create(ln), run_time=.4)
        return ln

    # ------------------------------------------------ hors ligne
    def offline(self, action, server, server_rows, apply, refused=None, keep="Le téléphone garde l'action"):
        """Écran « sans réseau » : file SQLite à gauche, table du serveur à droite. Appeler après wipe().
        action : texte court de la file ; server=(nom, cols) ; server_rows : lignes de départ ;
        apply(t) : ce qui arrive au serveur une fois l'envoi reçu ; refused : légende si le serveur refuse."""
        za = T("téléphone (SQLite)", 28, SQL, bold=True).move_to(P(0, 2.15)).align_to(P(-MX, 0), m.LEFT)
        q = self.table("file d'attente", [("action", 2.5), ("statut", 2.5)], side="L", show=False)
        t = self.table(*server, rows=server_rows, side="R", show=False)
        zb = T("serveur", 28, MUTED, bold=True).move_to(P(0, 2.15)).align_to(P(t.x, 0), m.LEFT)
        wall = m.DashedLine(P(-.35, 2.2), P(-.35, -2.1), color=GREY, stroke_width=4)
        cut = cross(X, .28, 11).move_to(P(-.35, 1.9))
        e = t.everything()
        self.play(*[m.FadeIn(x) for x in (za, zb, wall, cut, q.frame, e)], run_time=.6)
        self.cap(keep, "Q")
        self.add_row(q, [action, ("en attente", GREY)], color=SQL)
        self.cap("Le réseau revient, le téléphone envoie", "U")
        self.play(m.FadeOut(cut), wall.animate.set_stroke(C, opacity=.4), run_time=.4)
        if refused:
            self.cap(refused, "X")
            self.refuse(P(-2.0, q.ry(1)), t, action)
            self.change(q, 0, 1, ("refusé", X), X)
        else:
            tok = pill(action, SQL, 26).move_to(P(-2.0, q.ry(1)))
            self.play(m.FadeIn(tok), run_time=.2)
            self.play(tok.animate.move_to(P(t.x + t.w / 2, t.ry(len(t.rows)) if len(t.rows) < 3 else t.ry(2))), run_time=.9)
            self.play(m.FadeOut(tok), *self.put(q, 0, 1, ("envoyé", C), C), run_time=.5)
            apply(t)
        return q, t
