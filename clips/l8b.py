"""Lot 8, deuxième tiers : catalogue, comptes admin, bilans, FAQ (back-office)."""
from base import *

ST = "Alex ★"
VERIF, VALID = ("à vérifier", U), ("validé", C)
CORR, REJ = ("à corriger", U), ("rejeté", D)
REP = [("bilan", 2.2), ("statut", 2.7)]
FAQ = [("question", 2.4), ("statut", 2.5)]
PUB, DEP = ("publié", C), ("dépublié", GREY)


def lock(color=INK, s=1.0):
    """Cadenas lisible en grand (anse épaisse et haute, trou de serrure)."""
    a = m.AnnularSector(inner_radius=.1, outer_radius=.16, angle=m.PI, start_angle=0, fill_color=color, fill_opacity=1,
                        stroke_width=0).shift(P(0, .3))
    legs = [box(.06, .2, color, color, 0, .01).move_to(P(x, .22)) for x in (-.13, .13)]
    return G(a, *legs, box(.48, .38, color, color, 0, .05), m.Dot(P(0, .03), radius=.05, color="#FFFFFF"),
             box(.04, .13, "#FFFFFF", "#FFFFFF", 0, .01).move_to(P(0, -.05))).scale(s)


def sheet(lines, x=3.3):
    """Une feuille de bilan : lignes (texte, couleur)."""
    g = G(box(4.2, 4.2, CARD, INK, 4, .12), T("Bilan Endoume", 32, INK, bold=True).move_to(P(0, 1.5)),
          m.Line(P(-1.6, 1.1), P(1.6, 1.1), color=LINE, stroke_width=4))
    for i, (s, c) in enumerate(lines):
        g.add(T(s, 30, c, bold=c not in (INK, MUTED)).move_to(P(0, .65 - .62 * i)))
    return g.shift(P(x, 0))


def stamp(s, color):
    t = T(s, 46, color, bold=True)
    return G(box(t.width + .9, 1.1, CARD, color, 8, .12), t).rotate(.06)


class Bko(Clip):
    def press(self, sh, s, color):
        """Un tampon frappe le bas de la feuille."""
        k = stamp(s, color).move_to(sh.get_center() + P(0, -1.52))
        self.play(m.FadeIn(k, scale=2.2), run_time=.3)
        self.wait(.6)
        return k

    def paper(self, lines, x=3.3):
        sh = sheet(lines, x)
        self.play(m.FadeIn(sh, shift=m.UP * .12), run_time=.45)
        return sh

    def out(self, *k):
        self.play(*[m.FadeOut(self._g(x)) for x in k], run_time=.35)

    def number(self, a):
        """Le compteur public, à droite."""
        f = lambda v: T(f"{v // 1000} {v % 1000:03d} kg", 60, C, bold=True).move_to(P(3.3, .35))
        n = f(a)
        self.play(m.FadeIn(n), m.FadeIn(T("compteur public", 28, MUTED).move_to(P(3.3, -.5))), run_time=.4)
        return n, f

    def climb(self, n, f, a, b, steps=12):
        for k in range(1, steps + 1):
            self.remove(n)
            n = f(round(a + (b - a) * k / steps))
            self.add(n)
            self.wait(.07)
        self.wait(.4)

    def tell(self, s):
        """Alex prévient Sam."""
        self.wipe()
        a = self.actor("Alex")
        b = self.actor("Sam", "R")
        self.cap(s)
        self.notify(a, b, INK)

    def no(self, s, label, table, who="Alex", role=None):
        """Écran de refus."""
        self.wipe()
        a = self.actor(who, role=role)
        t = self.table(*table)
        self.cap(s, "X")
        self.refuse(a, t, label)


class UC_BKO_26(Bko):
    uc, titre, api = "UC-BKO-26", "Gérer le catalogue de badges", "POST /badges"

    def story(self):
        cols = [("nom", 2.2), ("origine", 2.9)]
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex crée un badge d'événement", "C")
        self.line(w, star(U, .4))
        self.line(w, "Carnaval", INK, True)
        self.line(w, "Catégorie : événement")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("badges", cols, [["Niveau 12", ("niveau", R)]])
        self.add_row(t, ["Carnaval", ("événement", U)], w, "Carnaval")
        self.cap("Alex renomme un badge de niveau", "U")
        self.change(t, 0, 0, "Dauphin", U, w, "Dauphin")
        self.wipe()
        g = G()
        for i, c in enumerate([U, R, C, SQL, U, LINE]):
            g.add(G(m.Circle(radius=.75, fill_color=c, fill_opacity=1, stroke_width=0),
                    star("#FFFFFF", .42) if i < 5 else lock(MUTED, 1.3)).move_to(P(-2.6 + 2.6 * (i % 3), .95 - 1.9 * (i // 3))))
        self.play(m.FadeIn(g[:5]), run_time=.5)
        self.cap("Léa le découvre, grisé et verrouillé", "R")
        self.play(m.FadeIn(g[5], scale=.4), run_time=.6)
        self.wait(.5)
        self.no("Les 50 badges de niveau sont fixes", "Niveau 51",
                ("badges", cols, [["Niveau 49", ("niveau", R)], ["Niveau 50", ("niveau", R)]]))


class UC_BKO_27(Bko):
    uc, titre, api = "UC-BKO-27", "Publier une version de charte", "POST /charter-versions"

    def story(self):
        cols = [("texte", 1.7), ("version", 1.6), ("date", 1.9)]
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex publie une nouvelle charte", "C")
        self.line(w, doc(INK, .7))
        self.line(w, "Charte v4", INK, True)
        self.line(w, "version mineure", MUTED)
        self.button(w, "Publier")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("legal_document_versions", cols, [["Charte", "v3", "3 mars"]])
        self.add_row(t, ["Charte", "v4", "8 déc."], w, "v4")
        self.out(w)
        self.cap("La version publiée est figée")
        self.icon(lock(INK), "v4", "L", 4)
        self.wipe()
        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa la voit en ouvrant l'application", "R")
        self.line(p, doc(INK, .7))
        self.line(p, "Charte v4", INK, True)
        self.cap("Elle peut la lire plus tard")
        self.button(p, "Plus tard", GREY)
        self.tap(p)
        self.no("Une version majeure exige un résumé", "v5",
                ("legal_document_versions", cols, [["Charte", "v4", "8 déc."]]))


class UC_BKO_28(Bko):
    uc, titre, api = "UC-BKO-28", "Exporter les consentements", ""

    def story(self):
        self.play(m.FadeIn(T("Prévu en V2", 84, GREY, bold=True)), run_time=.4)
        self.wait(1.1)


class UC_BKO_29(Bko):
    uc, titre, api = "UC-BKO-29", "Créer un compte admin", "POST /admin-accounts"

    def story(self):
        a = self.actor(ST)
        w = self.device("web")
        self.cap("Alex crée un compte admin", "C")
        self.line(w, "Nora Petit", INK, True)
        self.line(w, "nora@cmc.fr")
        self.button(w, "Valider")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("users", [("nom", 1.4), ("rôle", 1.9), ("accès", 2.1)])
        self.add_row(t, ["Nora", ("admin", R), ("inactif", GREY)], w, "Nora")
        self.audit(t)
        self.out(w)
        n = self.actor("Nora", role="future admin")
        self.cap("Nora reçoit un lien par mail")
        self.mail(t, n)
        self.cap("Nora choisit son mot de passe", "U")
        self.change(t, 0, 2, ("actif", C), U, n, "mot de passe")
        self.no("Cette adresse a déjà un compte", "e-mail",
                ("users", [("nom", 1.6), ("e-mail", 3.2)], [["Nora", "nora@cmc.fr"]]), ST)


class UC_BKO_30(Bko):
    uc, titre, api = "UC-BKO-30", "Consulter les comptes admin", "GET /users"

    def story(self):
        a = self.actor(ST)
        w = self.device("web")
        self.cap("Alex consulte les comptes admin", "R")
        self.slide(w, "L", a)
        t = self.table("users", [("nom", 1.6), ("statut", 2.1), ("vu", 1.5)],
                       [["Nora", ("actif", C), "hier"], ["Malik", ("inactif", GREY), "mars"]])
        for i, (n, s) in enumerate((("Nora", "hier"), ("Malik", "mars"))):
            self.read(t, i, w, n)
            self.line(w, f"{n}, {s}")
        self.cap("Alex ouvre la fiche de Nora", "R")
        self.out(t)
        self.blank(w)
        self.line(w, person(R, 1.0))
        self.line(w, "Nora Petit", INK, True)
        t = self.table("audit_logs", [("quand", 1.8), ("changement", 3.2)], [["3 mars", "compte créé"], ["9 mai", "nom modifié"]])
        self.read(t, 0)
        self.read(t, 1, w, "historique")
        self.line(w, "2 changements", R)
        self.wipe()
        n = self.actor("Nora", role="admin")
        k = self.icon(lock(INK), "comptes admin", "R", 4)
        self.cap("Nora, simple admin, n'y accède pas", "X")
        self.refuse(n, k, "Nora")


class UC_BKO_31(Bko):
    uc, titre, api = "UC-BKO-31", "Modifier un compte admin", "PATCH /users/{id}"

    def story(self):
        cols = [("nom", 1.6), ("e-mail", 3.4)]
        a = self.actor(ST)
        w = self.device("web")
        self.cap("Alex change l'e-mail de Nora", "U")
        self.line(w, "Nora Petit", INK, True)
        self.line(w, "nora@cmc.fr")
        self.rewrite(w, 1, "petit@cmc.fr", U, True)
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("users", cols, [["Nora", "nora@cmc.fr"]])
        self.change(t, 0, 1, "petit@cmc.fr", U, w)
        self.out(w)
        n = self.actor("Nora", role="admin")
        self.cap("Nora confirme sa nouvelle adresse")
        self.mail(t, n)
        ok = check(C, .4, 12).move_to(n.at + P(1.4, 0))
        self.play(m.Create(ok), run_time=.4)
        self.wipe()
        g = self.table("audit_logs", [("qui", 1.6), ("avant", 3.2), ("après", 3.2)], side="M")
        self.cap("Le journal garde l'avant et l'après", "C")
        self.add_row(g, ["Alex", "nora@cmc.fr", "petit@cmc.fr"])
        self.no("Malik utilise déjà cet e-mail", "e-mail", ("users", cols, [["Malik", "malik@cmc.fr"]]), ST)


class UC_BKO_32(Bko):
    uc, titre, api = "UC-BKO-32", "Supprimer un compte admin", "DELETE /admin-accounts/{id}"

    def story(self):
        cols = [("nom", 1.8), ("statut", 2.8)]
        a = self.actor(ST)
        w = self.device("web")
        self.cap("Alex supprime le compte de Nora", "U")
        self.line(w, "Nora Petit", INK, True)
        self.button(w, "Supprimer", D)
        self.tap(w)
        self.blank(w)
        self.line(w, "Supprimer Nora ?", D, True)
        self.button(w, "Confirmer", D)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("users", cols, [["Nora", ("actif", C)]])
        self.change(t, 0, 1, ("supprimé", D), D, w)
        self.audit(t)
        self.wipe()
        n = self.actor("Nora", role="ex-admin")
        t = self.table("devices", [("appareil", 2.4), ("session", 2.7)],
                       [["ordinateur", ("ouverte", C)], ["portable", ("ouverte", C)]])
        self.cap("Toutes ses sessions se ferment", "U")
        self.change(t, 0, 1, ("révoquée", D), D)
        self.change(t, 1, 1, ("révoquée", D), D)
        self.play(n.g.animate.set_opacity(.25), run_time=.5)
        self.no("Alex ne peut pas supprimer son compte", "supprimer", ("users", cols, [["Alex", ("actif", C)]]), ST)


class UC_BKO_33(Bko):
    uc, titre, api = "UC-BKO-33", "Consulter le tableau de bord", "GET /dashboard"

    def story(self):
        data = [("Verre", 40, C), ("Plastique", 65, R), ("Mégots", 25, U)]
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ouvre le tableau de bord", "R")
        for i, h in enumerate((.8, 1.8, 1.2)):
            self.play(m.GrowFromEdge(box(.7, h, R, R, 0, .06).move_to(w.at + P(-1.1 + 1.1 * i, -1.3 + h / 2)), m.DOWN), run_time=.25)
        self.wipe()
        t = self.table("reports_waste_categories", [("déchet", 2.5), ("poids", 1.9)],
                       [[n, f"{v} kg"] for n, v, _ in data], side="L")
        base = m.Line(P(1.0, -1.5), P(5.6, -1.5), color=GREY, stroke_width=4)
        tot = T("130 kg", 48, INK, bold=True).move_to(P(3.3, 1.95))
        self.cap("Les bilans deviennent des graphiques", "R")
        self.play(m.Create(base), run_time=.3)
        bars, labs = [], []
        for i, (n, v, c) in enumerate(data):
            h, x = v / 65 * 2.6, 1.8 + 1.5 * i
            b = box(.95, h, c, c, 0, .06).move_to(P(x, -1.5 + h / 2))
            lb = T(n, 26, MUTED).move_to(P(x, -1.85))
            self.play(m.FadeOut(t.flash(i, R)), m.GrowFromEdge(b, m.DOWN), m.FadeIn(lb), run_time=.7)
            bars.append(b)
            labs.append(lb)
        self.play(m.FadeIn(tot), run_time=.3)
        self.cap("Alex filtre par catégorie", "R")
        new = T("65 kg", 48, R, bold=True).move_to(tot)
        self.play(*[m.FadeOut(x) for i in (0, 2) for x in (bars[i], labs[i], t.rows[i].g)],
                  m.FadeOut(tot), m.FadeIn(new), run_time=.6)
        self.wait(.5)
        self.wipe()
        self.actor("Alex")
        self.cap("Alex exporte en CSV ou PDF", "R")
        f = self.icon(G(doc(C), doc(D)).arrange(m.RIGHT, buff=.35), "CSV ou PDF", "R", 2)
        self.audit(f)


class UC_BKO_34(Bko):
    uc, titre, api = "UC-BKO-34", "Consulter les bilans à vérifier", "GET /reports"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ouvre les bilans à vérifier", "R")
        self.line(w, "Bilans à vérifier", U, True)
        self.slide(w, "L", a)
        t = self.table("reports", REP, [["Endoume", VERIF], ["Prado", VALID], ["Sugiton", VERIF]])
        for i, n in ((0, "Endoume, 3 mai"), (2, "Sugiton, 9 mai")):
            self.read(t, i)
            k = pill(n.split(",")[0], R, 26).move_to(t.slot(i))
            self.play(k.animate.move_to(w.line_at(len(w.items))), run_time=.6)
            self.play(m.FadeOut(k), run_time=.15)
            self.line(w, n)
        self.cap("Alex filtre par brigade", "R")
        self.play(m.FadeOut(w.items.pop()), run_time=.5)
        self.wait(.4)
        self.wipe()
        self.actor("Alex")
        sh = self.paper([("12 personnes", INK), ("Plastique 40 kg", INK), ("Mégots 900 kg", INK), ("2 heures", INK)])
        self.cap("Alex repère la valeur hors seuil", "R")
        hot = T("Mégots 900 kg", 30, U, bold=True).move_to(sh[5])
        rg = box(hot.width + .4, .56, CARD, U, 5, .14, 0).move_to(hot)
        self.play(m.FadeOut(sh[5]), m.FadeIn(hot), m.FadeIn(rg, scale=1.3), run_time=.5)


class UC_BKO_35(Bko):
    uc, titre, api = "UC-BKO-35", "Valider un bilan tel quel", "POST /reports/{id}/validation"

    def story(self):
        self.actor("Alex")
        sh = self.paper([("Plastique 40 kg", INK), ("Mégots 90 kg", U), ("seuil : 50 kg", MUTED)])
        self.cap("Alex contrôle un bilan hors seuil", "R")
        self.cap("Alex le valide tel quel", "U")
        k = self.press(sh, "VALIDÉ", C)
        s = G(sh, k)
        self.wipe(s)
        self.play(s.animate.shift(P(-6.6, 0)), run_time=.6)
        t = self.table("reports", REP, [["Endoume", VERIF]])
        self.cap("Le bilan passe à « Validé »", "U")
        self.change(t, 0, 1, VALID, C)
        self.audit(t)
        self.wipe(s)
        n, f = self.number(48200)
        self.cap("Le compteur public monte dans l'heure", "U")
        tok = pill("+ 130 kg", C, 26).move_to(P(-.2, .35))
        self.play(m.FadeIn(tok), run_time=.2)
        self.play(m.FadeOut(tok, shift=m.RIGHT * 1.2), run_time=.5)
        self.climb(n, f, 48200, 48330)
        self.tell("Sam reçoit une notification")
        self.no("Ce bilan est déjà traité", "valider", ("reports", REP, [["Endoume", VALID]]), "Nora", "autre admin")


class UC_BKO_36(Bko):
    uc, titre, api = "UC-BKO-36", "Corriger puis valider un bilan", "POST /reports/{id}/validation"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex corrige un bilan", "U")
        self.line(w, "Plastique 40 kg")
        self.line(w, "Mégots 900 kg", U, True)
        self.line(w, "Total 940 kg", MUTED)
        self.rewrite(w, 1, "Mégots 9 kg", C, True)
        self.rewrite(w, 2, "Total 49 kg", MUTED)
        self.cap("Alex donne le motif", "U")
        self.line(w, "« Deux zéros de trop »")
        self.button(w, "Valider")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("report_corrections", [("champ", 1.9), ("avant", 1.7), ("après", 1.7)])
        self.cap("La base garde l'ancienne valeur", "C")
        self.add_row(t, ["Mégots", "900 kg", "9 kg"], w, "900 → 9")
        self.out(t)
        r = self.table("reports", REP, [["Endoume", VERIF]])
        self.cap("Le bilan est validé et compté", "U")
        self.change(r, 0, 1, VALID, C, w)
        self.audit(r)
        self.tell("Sam apprend le motif")
        self.no("Sans motif, Alex ne valide pas", "correction", ("reports", REP, [["Sugiton", VERIF]]))


class UC_BKO_37(Bko):
    uc, titre, api = "UC-BKO-37", "Saisir un bilan à sa place", "POST /cleanups/{id}/report-substitution"

    def story(self):
        self.actor("Sam")
        self.icon(doc(GREY), "bilan absent", "R", 3, color=GREY)
        self.cap("Sam n'a pas rendu son bilan")
        self.wipe()
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex le saisit à sa place", "C")
        self.line(w, "Plastique 40 kg")
        self.line(w, "Verre 25 kg")
        self.line(w, "Total 65 kg", C, True)
        self.line(w, "Motif : Sam malade", MUTED)
        self.button(w, "Valider")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("reports", [("bilan", 2.05), ("statut", 1.85), ("saisi", 1.6)])
        self.add_row(t, ["Endoume", VALID, "admin"], w, "65 kg")
        self.audit(t)
        self.wipe()
        self.actor("Alex")
        n, f = self.number(48330)
        self.cap("Le bilan s'ajoute au compteur public", "U")
        self.climb(n, f, 48330, 48395)
        self.tell("Sam apprend la saisie d'Alex")
        self.no("Cette sortie a déjà un bilan", "Sugiton", ("reports", REP, [["Sugiton", VERIF]]))


class UC_BKO_38(Bko):
    uc, titre, api = "UC-BKO-38", "Relancer les bilans en retard", ""

    def story(self):
        ax = m.Line(P(-5, -.6), P(5, -.6), color=GREY, stroke_width=6)
        f = flag(C, 2.2).move_to(P(-4, 0))
        fl = T("sortie", 28, MUTED).move_to(P(-4, -1.1))
        lim = m.DashedLine(P(1.5, -.6), P(1.5, 1.5), color=D, stroke_width=5)
        ll = T("délai de saisie", 28, D, bold=True).move_to(P(1.5, -1.1))
        c = clock(INK, 1.5).move_to(P(-2.8, .1))
        self.play(m.Create(ax), *[m.FadeIn(x) for x in (f, fl, lim, ll, c)], run_time=.6)
        self.cap("Le délai passe, aucun bilan n'arrive")
        self.play(c.animate.move_to(P(3.8, .1)), run_time=2, rate_func=m.linear)
        self.play(c.animate.set_color(D), run_time=.3)
        self.wipe()
        t = self.table("cleanups", [("sortie", 2.2), ("bilan", 2.4)], [["Endoume", ("absent", D)], ["Prado", ("saisi", C)]], side="L")
        s = self.actor("Sam", "R")
        self.cap("Le système relance Sam")
        self.read(t, 0)
        self.notify(t.slot(0), s, INK)
        self.audit(t.slot(0))
        self.cap("Un bilan déjà saisi évite la relance")
        ok = check(C, .3, 10).move_to(P(t.x + t.w + .6, t.ry(1)))
        self.play(m.Create(ok), run_time=.4)
        self.wipe()
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex suit les bilans en retard", "R")
        self.line(w, "Bilans en retard", D, True)
        self.line(w, "Endoume, Sam")


class UC_BKO_39(Bko):
    uc, titre, api = "UC-BKO-39", "Paramétrer les seuils", "PATCH /data-settings"

    def story(self):
        cols = [("réglage", 2.9), ("valeur", 2.0)]
        self.actor("Alex")
        ln = m.Line(P(1.2, 0), P(5.4, 0), color=LINE, stroke_width=12)
        h = m.Dot(P(5.2, 0), radius=.26, color=U)
        lab = T("poids maximum", 30, MUTED).move_to(P(3.3, 1.5))
        val = T("100 kg", 44, INK, bold=True).move_to(P(3.3, .8))
        self.play(*[m.FadeIn(q) for q in (ln, h, lab, val)], run_time=.4)
        self.cap("Alex abaisse un seuil", "U")
        new = T("50 kg", 44, U, bold=True).move_to(val)
        self.play(h.animate.move_to(P(3.3, 0)), m.FadeOut(val), m.FadeIn(new), run_time=.9)
        self.wait(.4)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("settings", cols, [["poids max.", "100 kg"], ["délai de saisie", "3 jours"]])
        self.cap("Alex enregistre le nouveau seuil", "U")
        self.change(t, 0, 1, "50 kg", U, a)
        self.audit(t)
        self.wipe()
        base = m.Line(P(-4.5, -1.5), P(5, -1.5), color=GREY, stroke_width=4)
        th = m.DashedLine(P(-.2, .2), P(5, .2), color=D, stroke_width=5)
        tl = T("seuil 50 kg", 28, D, bold=True).move_to(P(.75, .55))
        b1 = box(1.3, 2.4, C, C, 0, .06).move_to(P(-2.6, -.3))
        l1 = T("70 kg, hier", 28, MUTED).move_to(P(-2.6, -1.9))
        p1 = pill("validé", C).move_to(P(-2.6, 1.4))
        b2 = box(1.3, 2.4, U, U, 0, .06).move_to(P(3.2, -.3))
        l2 = T("70 kg, demain", 28, MUTED).move_to(P(3.2, -1.9))
        p2 = pill("à vérifier", U).move_to(P(3.2, 1.4))
        self.play(m.Create(base), *[m.FadeIn(q) for q in (b1, l1, p1)], run_time=.5)
        self.cap("Le seuil vise les prochains bilans")
        self.play(m.Create(th), m.FadeIn(tl), run_time=.4)
        self.play(m.GrowFromEdge(b2, m.DOWN), m.FadeIn(l2), run_time=.8)
        self.play(m.FadeIn(p2, scale=1.5), run_time=.4)
        self.no("Un pourcentage ne dépasse pas 100 %", "120 %", ("settings", cols, [["écart max.", "30 %"]]))


class UC_BKO_40(Bko):
    uc, titre, api = "UC-BKO-40", "Consulter les corrections", "GET /report-corrections"

    def story(self):
        self.actor("Alex")
        self.icon(clock(R), "historique", "R", 3)
        self.cap("Alex ouvre l'historique des corrections", "R")
        self.wipe()
        t = self.table("report_corrections", [("bilan", 2.2), ("date", 2.0), ("motif", 3.6)],
                       [["Endoume", "9 mai", "zéros de trop"], ["Sugiton", "3 mai", "déchet oublié"]], side="M")
        self.cap("Les plus récentes viennent d'abord", "R")
        self.read(t, 0)
        self.read(t, 1)
        self.wipe()
        b = G(T("avant", 30, MUTED), T("900 kg", 64, D, bold=True)).arrange(m.DOWN, buff=.35).move_to(P(-3.3, 0))
        c = G(T("après", 30, MUTED), T("9 kg", 64, C, bold=True)).arrange(m.DOWN, buff=.35).move_to(P(3.3, 0))
        ar = m.Arrow(P(-1.1, -.3), P(1.3, -.3), color=GREY, stroke_width=8, buff=0)
        mo = T("« zéros de trop »", 30, MUTED).move_to(P(0, -1.7))
        self.play(m.FadeIn(b), run_time=.4)
        self.cap("Alex compare avant et après", "R")
        self.play(m.GrowArrow(ar), run_time=.4)
        self.play(m.FadeIn(c, shift=m.RIGHT * .3), m.FadeIn(mo), run_time=.5)
        self.cap("Personne ne modifie l'historique")
        self.play(m.FadeIn(lock(INK, 2).move_to(P(.1, 1.1)), scale=1.6), run_time=.4)


class UC_BKO_68(Bko):
    uc, titre, api = "UC-BKO-68", "Demander une correction", "POST /reports/{id}/correction-request"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex demande une correction", "U")
        self.line(w, "Mégots 900 kg", U, True)
        self.line(w, "« Vérifie les mégots »")
        self.button(w, "Envoyer", U)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("reports", REP, [["Endoume", VERIF]])
        self.change(t, 0, 1, CORR, U, w)
        self.audit(t)
        self.tell("Sam reçoit le commentaire")
        self.wipe()
        s = self.actor("Sam")
        p = self.device("phone")
        self.cap("Sam corrige et renvoie", "U")
        self.line(p, "Mon bilan", INK, True)
        self.line(p, "900 kg", U)
        self.rewrite(p, 1, "9 kg", C, True)
        self.button(p, "Renvoyer")
        self.tap(p)
        self.slide(p, "L", s)
        t = self.table("reports", REP, [["Endoume", CORR]])
        self.cap("Le bilan repasse « À vérifier »", "U")
        self.change(t, 0, 1, VERIF, U, p)
        self.no("Alex doit écrire un commentaire", "demande", ("reports", REP, [["Sugiton", VERIF]]))


class UC_BKO_69(Bko):
    uc, titre, api = "UC-BKO-69", "Rejeter un bilan", "POST /reports/{id}/rejection"

    def story(self):
        self.actor("Alex")
        sh = self.paper([("Plastique 40 kg", INK), ("« Fausse sortie »", MUTED)])
        self.cap("Alex rejette le bilan avec un motif", "U")
        k = self.press(sh, "REJETÉ", D)
        s = G(sh, k)
        self.wipe(s)
        self.play(s.animate.shift(P(-6.6, 0)), run_time=.6)
        t = self.table("reports", REP, [["Endoume", VERIF]])
        self.cap("Le bilan passe à « Rejeté »", "U")
        self.change(t, 0, 1, REJ, D)
        self.audit(t)
        self.wipe(s)
        self.number(48200)
        self.cap("Le compteur public l'ignore")
        tok = pill("40 kg", GREY, 26).move_to(P(-.4, .35))
        self.play(m.FadeIn(tok), run_time=.2)
        self.play(tok.animate.shift(P(.7, 0)), run_time=.35)
        self.play(m.FadeOut(tok, shift=P(-.7, -1.5)), run_time=.5)
        self.wait(.4)
        self.tell("Sam reçoit le motif")
        self.no("Sam ne peut plus le modifier", "corriger", ("reports", REP, [["Endoume", REJ]]), "Sam")


class UC_BKO_42(Bko):
    uc, titre, api = "UC-BKO-42", "Consulter les FAQ", "GET /faq-questions"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex consulte les FAQ", "R")
        self.slide(w, "L", a)
        t = self.table("faq_questions", FAQ, [["Gants ?", PUB], ["Horaires ?", DEP]])
        self.read(t, 0, w, "Gants ?")
        self.line(w, "#12  Gants ?")
        self.read(t, 1, w, "Horaires ?")
        self.line(w, "#9  Horaires ?", MUTED)
        self.cap("Alex filtre par statut", "R")
        self.play(m.FadeOut(w.items.pop()), run_time=.5)
        self.wait(.4)
        self.wipe(w)
        self.blank(w)
        self.cap("Alex ouvre une FAQ", "R")
        self.line(w, "#12  Gants ?", INK, True)
        self.line(w, "« Oui, on les prête »")
        self.line(w, "Question de Léa", R)
        self.line(w, "Réponse d'Alex", R)
        self.cap("L'application, elle, cache les noms")
        p = self.device("phone")
        self.line(p, "Gants ?", INK, True)
        self.line(p, "Oui, prêtés")


class UC_BKO_43(Bko):
    uc, titre, api = "UC-BKO-43", "Créer une FAQ sans ticket", "POST /faq-questions"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex crée une FAQ", "C")
        self.line(w, "Sujet : matériel", MUTED)
        self.line(w, "Faut-il des gants ?", INK, True)
        self.line(w, "« Oui, on les prête »")
        self.button(w, "Publier")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("faq_questions", FAQ)
        self.add_row(t, ["Gants ?", PUB], w, "Gants ?")
        self.audit(t)
        self.wipe()
        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa la lit aussitôt", "R")
        self.line(p, "FAQ", MUTED)
        self.line(p, "Gants ?", INK, True)
        self.line(p, "Oui, prêtés")
        self.wipe()
        e = self.icon(envelope(GREY), "", "M", 4)
        self.cap("Aucun mail ne part")
        self.play(m.FadeIn(cross(D, .7, 14).move_to(e), scale=1.4), run_time=.4)
        self.no("La réponse dépasse 1000 caractères", "trop long", ("faq_questions", FAQ, [["Gants ?", PUB]]))


class UC_BKO_44(Bko):
    uc, titre, api = "UC-BKO-44", "Modifier une FAQ dépubliée", "PATCH /faq-questions/{id}"

    def story(self):
        cols = [("réponse", 2.5), ("statut", 2.6)]
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex modifie une FAQ dépubliée", "U")
        self.line(w, "Horaires ?", INK, True)
        self.line(w, "« Dès 10 h »")
        self.rewrite(w, 1, "« Dès 9 h »", U, True)
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("faq_questions", cols, [["Dès 10 h", DEP]])
        self.change(t, 0, 0, "Dès 9 h", U, w, "Dès 9 h")
        self.audit(t)
        self.wipe()
        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa ne la voit toujours pas")
        self.line(p, "FAQ", MUTED)
        self.line(p, "Gants ?")
        self.wipe()
        self.icon(envelope(R), "Dès 10 h", "M", 4)
        self.cap("Le mail déjà envoyé ne change pas")
        self.no("Alex doit d'abord dépublier la FAQ", "modifier", ("faq_questions", cols, [["Dès 9 h", PUB]]))
