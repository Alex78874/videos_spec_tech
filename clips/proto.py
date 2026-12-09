"""Essai : les vraies colonnes de la base, une fiche par enregistrement."""
from base import *
SCHEMA = {}
for l in (ROOT.parent / "cmc-archi/docs/mcd/V2.txt").read_text("utf8").splitlines():
    k = re.match(r"(\w+) = \((.*)\);", l)
    if k:
        SCHEMA[k[1]] = re.findall(r"(#?\w+)\*?(?:\s[A-Z]+(?:\([^)]*\))?)?(?:,|$)", k[2])


def mono(s, x, y, size, color=INK):
    """Texte à chasse fixe calé à gauche, ligne de base commune."""
    t = T("H" + s, size, color, mono=True)
    g = G(*t[1:])
    g.shift(P(x - g.get_left()[0], y - t[0].get_center()[1]))
    return g


class Rec:
    """Colonnes réelles à la verticale ; un enregistrement par colonne de valeurs."""

    def __init__(self, name, recs, x, cw=2.5, w0=3.0, cols=None):
        self.cols = cols or SCHEMA[name]
        assert set(self.cols) <= set(SCHEMA[name])
        self.x, self.cw, self.w0, self.n = x, cw, w0, len(recs)
        self.h = .405
        self.top = 1.9
        self.w = w0 + cw * self.n
        self.title = G(cylinder(INK, 1.2), T(name, 30, INK, mono=True, bold=True)).arrange(m.RIGHT, buff=.15)
        self.title.move_to(P(0, 2.2)).align_to(P(x, 0), m.LEFT)
        H = self.h * len(self.cols)
        self.bg = G(box(self.w, H, CARD, LINE, 2, .06).move_to(P(x + self.w / 2, self.top - H / 2)),
                    box(w0, H, "#EFECE6", LINE, 2, .06).move_to(P(x + w0 / 2, self.top - H / 2)),
                    *[m.Line(P(x, self.top - self.h * i), P(x + self.w, self.top - self.h * i), color=LINE, stroke_width=1.5)
                      for i in range(1, len(self.cols))],
                    *[m.Line(P(x + w0 + cw * j, self.top), P(x + w0 + cw * j, self.top - H), color=LINE, stroke_width=2) for j in range(1, self.n)])
        self.names, self.vals = [], []
        for i, c in enumerate(self.cols):
            col = U if i == 0 else R if c.startswith("#") else INK
            self.names.append(mono(c, x + .18, self.y(i), 25, col))
            self.vals.append([self.val(i, j, r.get(c, "NULL")) for j, r in enumerate(recs)])

    def y(self, i):
        return self.top - self.h * (i + .5)

    def vx(self, j):
        return self.x + self.w0 + self.cw * j

    def val(self, i, j, s):
        t = mono(s, self.vx(j) + .18, self.y(i), 25, GREY if s == "NULL" else INK)
        assert t.width < self.cw - .25, (s, t.width)
        return t

    def all(self):
        return G(self.bg, *self.names, *[v for r in self.vals for v in r], self.title)

    def cell(self, c, j):
        i = self.cols.index(c)
        return P(self.vx(j) + self.cw / 2, self.y(i))


class UC_CPT_09(Clip):
    uc, titre, api = "UC-CPT-09", "Se déconnecter de l'application", "POST /session/logout"

    def setv(self, t, c, j, v, color=U):
        i = t.cols.index(c)
        old, new = t.vals[i][j], t.val(i, j, v)
        t.vals[i][j] = new
        nm = box(t.w0, t.h, color, color, 0, .04, .3).move_to(P(t.x + t.w0 / 2, t.y(i)))
        fl = box(t.cw, t.h, color, color, 0, .04, .3).move_to(t.cell(c, j))
        self.play(m.FadeIn(nm), m.FadeIn(fl), run_time=.35)
        self.play(m.FadeOut(old), m.FadeIn(new), run_time=.45)
        self.wait(1)

    def story(self):
        p = self.device("phone", "L")
        q = self.device("phone", "R")
        self.cap("Léa est connectée sur deux téléphones")
        self.line(p, "Léa", C, True, 40)
        self.line(q, "Léa", C, True, 40)
        self.cap("Léa se déconnecte du premier")
        self.button(p, "Quitter", D)
        self.wait(.6)
        self.blank(p)
        self.line(p, "Bienvenue", GREY)
        self.wipe()
        a = dict(id_devices="7f3a…", platform="android", app_kind="mobile", token_hash="c91e…", push_token="fcm:a1…",
                 created_at="2026-11-02", last_used_at="2026-12-08")
        a["#id_users"] = "42b0… (Léa)"
        b = dict(a, id_devices="b81d…", platform="ios", token_hash="05fd…", push_token="apn:e7…", created_at="2026-11-20")
        t = Rec("devices", [a, b], -4.8, 3.2, 3.2)
        self.play(m.FadeIn(t.all()), run_time=.6)
        self.cap("Chaque téléphone a sa ligne", "R")
        self.wait(1.5)
        self.cap("Le serveur révoque la première session", "U")
        self.setv(t, "revoked_at", 0, "2026-12-08")
        self.cap("Le jeton de notification reste")
        i = t.cols.index("push_token")
        self.play(m.FadeIn(box(t.w0 + t.cw, t.h, C, C, 0, .04, .2).move_to(P(t.x + (t.w0 + t.cw) / 2, t.y(i)))), run_time=.4)
        self.wait(1)
        self.cap("L'autre téléphone reste connecté")
        self.play(m.FadeIn(box(t.cw, t.h, C, C, 0, .04, .2).move_to(t.cell("revoked_at", 1))), run_time=.4)
        self.wait(1)


