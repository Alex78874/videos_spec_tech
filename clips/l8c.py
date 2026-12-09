"""Lot L8, dernier tiers : FAQ, transactions, mécénat, tickets."""
from base import *

DEF = "opération à définir"


def sheet(x, *lines, w=3.8, h=4.3):
    """Grande feuille de papier. lines : textes ou Mobjects, répartis de haut en bas."""
    b = box(w, h, CARD, INK, 3, .06).move_to(P(x, 0))
    ts = [s if isinstance(s, m.Mobject) else T(s, 30, bold=i == 0) for i, s in enumerate(lines)]
    for i, t in enumerate(ts):
        t.move_to(P(x, h / 2 - .55 - .75 * i))
    return G(b, *ts)


def tick(s):
    b = box(.4, .4, CARD, C, 4, .06)
    return G(G(b, check(C, .15).move_to(b)), T(s, 28)).arrange(m.RIGHT, buff=.2)


def bubble(s, color, x, y, left=True):
    """Bulle de message, pointe en bas à gauche ou à droite."""
    t = T(s, 30, "#FFFFFF", bold=True)
    b = box(t.width + .7, .95, color, color, 0, .25)
    k = -1 if left else 1
    e = b.get_corner(m.DL if left else m.DR)
    tail = m.Polygon(e + P(-k * .35, .05), e + P(-k * .8, .05), e + P(-k * .25, -.3),
                     fill_color=color, fill_opacity=1, stroke_width=0)
    return G(tail, b, t).move_to(P(x, y))


def signature(x, y):
    v = m.VMobject(stroke_color=R, stroke_width=7, fill_opacity=0)
    v.set_points_smoothly([P(x + a, y + b) for a, b in
                           ((-1, -.1), (-.5, .4), (-.4, -.3), (.1, .3), (.2, -.2), (.8, .2), (1.1, -.1))])
    return v


class Bko(Clip):
    def into(self, mob, rt=.45):
        self.play(m.FadeIn(mob, shift=m.UP * .12), run_time=rt)
        return mob

    def climb(self, at, vals, fmt, size, color=INK, hot=lambda v: False):
        """Un compteur qui grimpe."""
        t = None
        for v in vals:
            if t is not None:
                self.remove(t)
            t = T(fmt.format(v), size, X if hot(v) else color, bold=True).move_to(at)
            self.add(t)
            self.wait(.12)
        self.wait(.4)

    def dim(self, t, *ii):
        self.play(*[t.rows[i].g.animate.set_opacity(.18) for i in ii], run_time=.5)

    def ticks(self, d, labels):
        for s in labels:
            t = tick(s).move_to(d.line_at(len(d.items))).align_to(P(d.at[0] - 1.9, 0), m.LEFT)
            d.items.append(t)
            self.play(m.FadeIn(t), run_time=.3)
            self.wait(.15)

    def failed_mail(self, a, b):
        """Un e-mail part de a vers b et casse en route."""
        e = envelope(R, 1.8).move_to(a)
        self.play(m.FadeIn(e, scale=.6), run_time=.25)
        mid = (a + b) / 2
        self.play(e.animate.move_to(mid), run_time=.6)
        red = envelope(X, 1.8).move_to(mid)
        cr = cross(X, .28, 11).move_to(mid + P(0, .9))
        self.play(m.FadeOut(e), m.FadeIn(red), m.FadeIn(cr, scale=1.6), run_time=.3)
        self.wait(.6)


class UC_BKO_45(Bko):
    uc, titre, api = "UC-BKO-45", "Dépublier ou republier une FAQ", "PUT /faq-questions/{id}/publication"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.line(w, "Gants fournis ?", bold=True)
        self.line(w, pill("publié", C))
        self.cap("Alex dépublie une question", "U")
        self.button(w, "Dépublier", U)
        self.tap(w)
        self.wipe()
        cols = [("question", 2.6), ("statut", 2.5)]
        f = self.table("faq_questions", cols, [["Gants ?", ("publié", C)]])
        p = self.device("phone", "L")
        self.line(p, "FAQ", bold=True)
        q = self.line(p, "Gants fournis ?", size=26)
        self.cap("La question disparaît de l'application", "U")
        self.change(f, 0, 1, ("dépublié", GREY))
        self.play(m.FadeOut(q, shift=m.LEFT * .3), run_time=.5)
        self.wait(.4)
        self.cap("Alex la republie, elle revient", "U")
        self.change(f, 0, 1, ("publié", C))
        self.play(m.FadeIn(q, shift=m.RIGHT * .3), run_time=.5)
        self.wait(.4)
        self.wipe()
        k = self.table("support_tickets", [("sujet", 2.4), ("statut", 2.5)], [["Gants", ("publié", C)]], "L")
        f = self.table("faq_questions", cols, [["Gants ?", ("publié", C)]])
        self.link(k, 0, f, 0)
        self.cap("Le ticket d'origine suit sa FAQ", "U")
        self.change(f, 0, 1, ("dépublié", GREY))
        self.change(k, 0, 1, ("dépublié", GREY))
        self.audit(f)
        self.wipe()
        a = self.actor("Alex")
        f = self.table("faq_questions", cols, [["Gants ?", ("dépublié", GREY)]])
        self.cap("Alex ne peut pas supprimer une FAQ", "X")
        self.refuse(a, f, "supprimer")


class UC_BKO_50(Bko):
    uc, titre, api = "UC-BKO-50", "Archiver une transaction", "POST /shops/{id}/redemption"

    def story(self):
        l = self.device("phone", "L")
        self.line(l, "Léa", C, True, 32)
        r = self.device("phone")
        self.line(r, "Rose", SQL, True, 32)
        q = qr(1.9).move_to(l.at + P(0, -.25))
        self.play(m.FadeIn(q), run_time=.4)
        self.cap("Rose scanne le QR code de Léa", "R")
        ray = m.Line(q.get_corner(m.UL), q.get_corner(m.UR), color=R, stroke_width=8)
        self.play(m.FadeIn(ray), run_time=.15)
        self.play(ray.animate.shift(P(0, -1.9)), run_time=.6)
        self.play(m.FadeOut(ray), run_time=.15)
        self.line(r, "1 café")
        self.line(r, "50 points", U)
        self.button(r, "Valider")
        self.tap(r)
        self.wipe()
        po = self.table("point_operations", [("bénévole", 2.1), ("points", 1.6), ("solde", 1.5)], side="L")
        pk = self.table("perks", [("produit", 2.3), ("stock", 2.0)], [["Café", "20"]])
        self.cap("Points et stock baissent ensemble", "U")
        self.play(*self.insert_now(po, ["Léa", "−50", "120"]), *self.put(pk, 0, 1, "19"), run_time=1)
        self.wait(.6)
        self.wipe()
        t = self.table("transactions", [("n°", 1.6), ("bénévole", 1.9), ("statut", 2.0)], side="L")
        c = self.table("contains", [("n°", 1.6), ("produit", 1.8), ("nombre", 1.7)])
        self.cap("Le système archive l'échange", "C")
        self.add_row(t, ["T-481", "Léa", ("validée", C)], P(0, -1.2))
        self.add_row(c, ["T-481", "Café", "1"], t)
        self.link(t, 0, c, 0)
        self.cap("L'archive ne se modifie plus")
        self.icon(lock(), size=2, y=-1.4)
        self.wipe()
        l, r = self.device("phone", "L"), self.device("phone")
        self.line(l, "Léa", C, True, 32)
        self.line(r, "Rose", SQL, True, 32)
        self.cap("Chacune reçoit le numéro d'échange", "R")
        for d in (l, r):
            self.play(m.FadeIn(check(C, .5, 14).move_to(d.at + P(0, .1)), scale=.6),
                      m.FadeIn(T("T-481", 36, bold=True).move_to(d.at + P(0, -1.1))), run_time=.5)
        self.wait(.4)
        self.wipe()
        a = self.actor("Rose")
        t = self.table("transactions", [("n°", 1.9), ("statut", 2.5)])
        self.cap("Un QR code expiré n'archive rien", "X")
        self.refuse(a, t, "QR expiré")


class UC_BKO_51(Bko):
    uc, titre, api = "UC-BKO-51", "Consulter le journal des transactions", "GET /transactions"

    def story(self):
        t = self.table("transactions", [("n°", 2.2), ("membre", 3.0), ("statut", 2.8)],
                       [["T-483", "Léa", ("validée", C)], ["T-482", "Noé", ("validée", C)],
                        ["T-481", "Léa", ("annulée", D)]], "M")
        self.cap("Alex filtre les transactions archivées", "R")
        self.into(pill("membre : Léa", R).move_to(P(.9, 1.9)))
        self.dim(t, 1)
        self.wait(.4)
        self.into(pill("validée", R).move_to(P(3.2, 1.9)))
        self.dim(t, 2)
        self.wait(.3)
        self.read(t, 0)
        self.wipe()
        w = self.device("web", "L")
        self.cap("Alex ouvre une transaction", "R")
        self.line(w, "T-483", bold=True)
        self.line(w, "Léa, chez Rose")
        self.line(w, "1 café, QR code")
        self.line(w, pill("validée", C))
        self.cap("Le total par membre s'affiche", "R")
        self.into(G(T("Léa", 34, C, bold=True), T("5", 96, bold=True), T("produits", 30, MUTED))
                  .arrange(m.DOWN, buff=.2).move_to(P(3.3, .5)))
        self.cap("Le système trace la consultation", "C")
        self.audit(w)


class UC_BKO_52(Bko):
    uc, titre, api = "UC-BKO-52", "Annuler une transaction archivée", "POST /transactions/{id}/cancellation"

    def story(self):
        cols = [("n°", 1.9), ("statut", 2.6)]
        a = self.actor("Alex")
        w = self.device("web")
        self.line(w, "T-481", bold=True)
        self.line(w, "Léa, 1 café")
        self.cap("Alex annule une transaction", "U")
        self.line(w, "Motif : erreur de saisie", D)
        self.button(w, "Annuler la transaction", D)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("transactions", cols, [["T-481", ("validée", C)]])
        self.change(t, 0, 1, ("annulée", D), src=w)
        self.audit(t)
        self.wipe()
        po = self.table("point_operations", [("bénévole", 2.1), ("points", 1.6), ("solde", 1.5)],
                        [["Léa", "−50", "120"]], "L")
        pk = self.table("perks", [("produit", 2.3), ("stock", 2.0)], [["Café", "19"]])
        self.cap("Léa retrouve ses points, Rose son stock", "U")
        self.play(*self.insert_now(po, ["Léa", "+50", "170"]), *self.put(pk, 0, 1, "20"), run_time=1)
        self.wait(.6)
        self.wipe()
        self.actor("Léa")
        self.actor("Rose", "R")
        self.cap("Le système prévient Léa et Rose")
        bs = [bell(U, 1.8).move_to(P(x, .6)) for x in (-.5, .5)]
        self.play(*[m.FadeIn(b) for b in bs], run_time=.2)
        self.play(bs[0].animate.move_to(P(-1.7, .6)), bs[1].animate.move_to(P(1.7, .6)), run_time=.7)
        self.play(*[m.Indicate(b, color=U) for b in bs], run_time=.5)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("transactions", cols, [["T-482", ("validée", C)]])
        self.cap("Sans motif, Alex ne peut pas annuler", "X")
        self.refuse(a, t, "annuler")


class UC_BKO_53(Bko):
    uc, titre, api = "UC-BKO-53", "Exporter le journal des transactions", "POST /transactions/exports"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.line(w, "Transactions", bold=True)
        self.line(w, pill("mai, chez Rose", R))
        self.cap("Alex exporte la liste filtrée", "C")
        self.button(w, "Exporter (CSV)", R)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("data_export_requests", [("fichier", 2.4), ("statut", 2.5)])
        self.add_row(t, ["CSV", ("demandé", U)], w, "CSV")
        self.change(t, 0, 1, ("prêt", C))
        self.wipe()
        xs = (-2.4, .3, 2.6)
        head = [T(s, 28, MUTED).move_to(P(x, 1.5)) for x, s in zip(xs, ("membre", "produit", "nombre"))]
        rows = [[T(s, 32).move_to(P(x, y)) for x, s in zip(xs, r)] for y, r in
                zip((.6, -.3, -1.2), (("Léa", "Café", "1"), ("Noé", "Thé", "2"), ("Inès", "Café", "1")))]
        self.play(*[m.FadeIn(x) for x in (box(7.4, 4.3, CARD, INK, 3, .06), *head, *sum(rows, []))], run_time=.5)
        self.cap("Le fichier cache les noms des membres", "R")
        ids = [T(s, 30, R, mono=True, bold=True).move_to(r[0]) for s, r in zip(("user-7f3", "user-2c9", "user-b41"), rows)]
        self.play(*[m.FadeOut(r[0], shift=m.UP * .2) for r in rows], *[m.FadeIn(i, shift=m.UP * .2) for i in ids], run_time=.8)
        self.wait(.5)
        self.wipe()
        a = self.actor("Alex")
        f = self.icon(doc(C), "transactions.csv", "R", 2.2, y=.6)
        self.cap("Alex télécharge, l'export est tracé", "C")
        self.play(f.animate.move_to(P(0, .6)), run_time=.7)
        self.audit(a)
        self.wipe()
        self.actor("Alex")
        w = self.device("web")
        self.line(w, "Aucune transaction", GREY)
        self.button(w, "Exporter (CSV)", GREY)
        self.cap("Sans transaction, Alex ne peut pas exporter", "X")
        self.into(cross(X, .28, 11).move_to(w.btn.get_top() + P(0, .55)))


class UC_BKO_54(Bko):
    uc, titre, api = "UC-BKO-54", "Établir et envoyer le relevé", "POST /statements/{id}/issuance"

    def story(self):
        cols = [("commerce", 2.4), ("statut", 2.6)]
        t = self.table("transactions", [("échange", 2.2), ("statut", 2.3)],
                       [["3 cafés", ("validée", C)], ["1 thé", ("annulée", D)], ["2 cafés", ("validée", C)]], "L")
        self.into(sheet(3.3, "Relevé d'utilisation", "Café Rose, mai", w=4.4))
        self.cap("Alex ouvre le relevé demandé par Rose", "R")
        self.cap("Seuls les échanges validés comptent", "R")
        self.dim(t, 1)
        for i, n in ((0, "3 cafés"), (2, "2 cafés")):
            k = pill(n, R, 26).move_to(t.slot(i))
            self.play(m.FadeIn(k), run_time=.2)
            self.play(k.animate(path_arc=-.3).move_to(P(3.3, -.4)), run_time=.7)
            self.play(m.FadeOut(k), run_time=.2)
        self.into(T("5 cafés", 48, C, bold=True).move_to(P(3.3, -.4)))
        self.cap("Le relevé ne montre aucun prix")
        self.wipe()
        self.actor("Alex")
        w = self.device("web")
        self.line(w, "Relevé de mai", bold=True)
        self.line(w, "5 cafés")
        self.cap("Alex valide et envoie", "U")
        self.button(w, "Envoyer")
        self.tap(w)
        self.wipe()
        t = self.table("statements", cols, [["Café Rose", ("demandée", U)]], "L")
        r = self.actor("Rose", "R")
        self.cap("Rose reçoit le PDF par e-mail", "U")
        self.mail(t, r)
        self.change(t, 0, 1, ("envoyée", C))
        self.audit(t)
        self.wipe()
        t = self.table("statements", cols, [["Café Rose", ("à envoyer", U)]], "L")
        self.actor("Rose", "R")
        self.cap("L'e-mail échoue, le relevé attend", "X")
        self.failed_mail(P(-.2, -.4), P(2, -.4))


class UC_BKO_55(Bko):
    uc, titre, api = "UC-BKO-55", "Enregistrer une convention-cadre de don", "POST /framework-agreements"

    def story(self):
        a = self.actor("Alex")
        self.cap("Alex saisit la convention signée", "C")
        self.into(sheet(3.3, "Convention", "Ciné Prado", "janvier à décembre", "10 lots par mois", w=4.6))
        self.play(m.Create(signature(3.3, -1.6)), run_time=.8)
        self.wipe()
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex coche les quatre engagements", "C")
        self.ticks(w, ("Dons gratuits", "Cédés avant tirage", "Tirage indépendant", "Pas de publicité"))
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("framework_agreements", [("donateur", 2.7), ("statut", 2.2)])
        self.cap("La convention devient active", "C")
        self.add_row(t, ["Ciné Prado", ("active", C)], w, "convention")
        self.audit(t)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("framework_agreements", [("donateur", 2.7), ("statut", 2.2)])
        self.cap("Il manque un engagement", "X")
        self.refuse(a, t, "3 sur 4")


class UC_BKO_56(Bko):
    uc, titre, api = "UC-BKO-56", "Définir les lots et leurs coûts", "POST /prize-cases/{id}/cost-prices"

    def story(self):
        self.actor("Alex")
        root = pill("Cinéma", R, 30).move_to(P(.6, 0))
        self.cap("Alex ouvre les catégories de lots", "R")
        self.into(root)
        kids = [pill(s, MUTED, 26).move_to(P(4.4, y)) for s, y in
                (("tarif réduit", 1.2), ("séance calme", 0), ("plein tarif", -1.2))]
        self.play(*[m.Create(m.Line(root.get_right() + P(.1, 0), k.get_left() - P(.1, 0), color=GREY, stroke_width=4))
                    for k in kids], *[m.FadeIn(k) for k in kids], run_time=.6)
        self.wait(.4)
        self.wipe()
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex saisit le coût déclaré", "C")
        self.line(w, "Cinéma, tarif réduit", bold=True)
        self.line(w, "Coût de revient : 5 €", C)
        self.line(w, "À partir du 1er juin")
        self.line(w, tick("Déclaration signée"))
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("cost_prices", [("coût", 1.2), ("dès le", 1.8), ("statut", 2.3)],
                       [["4 €", "1er janv.", ("justifié", C)]])
        self.add_row(t, ["5 €", "1er juin", ("justifié", C)], w)
        self.cap("L'ancien coût reste en mémoire", "R")
        self.read(t, 0)
        self.audit(t)
        self.wipe()
        t = self.table("cost_prices", [("coût", 1.2), ("statut", 2.7)], [["6 €", ("à justifier", U)]], "L")
        s = sheet(4.2, "Reçu fiscal", w=3.2)
        self.into(s)
        self.cap("Sans déclaration signée, pas de reçu fiscal", "X")
        self.refuse(P(-3, -1.2), P(2.6, -1.2), "6 €")


class UC_BKO_57(Bko):
    uc, titre, api = "UC-BKO-57", "Enregistrer une cession de lots", "POST /framework-agreements/{id}/donations"

    def story(self):
        self.actor("Ciné Prado", role="donateur")
        cs = G(*[G(box(2.3, .8, "#FFF3DC", U, 3, .08), T(f"CIN-0{i}", 30, U, mono=True, bold=True)) for i in (1, 2, 3)])
        cs.arrange(m.DOWN, buff=.25).move_to(P(0, .1))
        self.actor("Alex", "R")
        self.cap("Alex reçoit trois places de cinéma")
        for c in cs:
            self.play(m.FadeIn(c, shift=m.RIGHT * .8), run_time=.4)
        self.wipe()
        d = self.table("donations", [("cédés le", 2.0), ("valables", 2.9)], side="L")
        z = self.table("prizes", [("code", 1.7), ("coût", 1.2), ("statut", 2.5)])
        self.cap("Alex enregistre la cession", "C")
        self.add_row(d, ["3 juin", "jusqu'en déc."], P(-3.5, -1.8), "bordereau")
        for i in (1, 2, 3):
            self.add_row(z, [f"CIN-0{i}", "5 €", ("disponible", C)], d, f"CIN-0{i}")
        self.cap("Chaque lot fige son coût du jour")
        fl = box(1.1, 3 * kit.ROW, U, U, 5, .08, 0).move_to(P(z.x + 2.3, z.ry(1)))
        self.play(m.Create(fl), m.FadeIn(lock(U, 1.2).move_to(P(z.x + 2.3, 1.75))), run_time=.6)
        self.wipe()
        self.actor("Alex")
        self.actor("Ciné Prado", "R", role="donateur")
        self.cap("Le donateur reçoit l'accusé de réception")
        self.mail(P(-1.6, .4), P(1.2, .4))
        self.wipe()
        a = self.actor("Alex")
        t = self.table("framework_agreements", [("donateur", 2.7), ("statut", 2.2)], [["Ciné Prado", ("expirée", D)]])
        self.cap("La convention expirée bloque la cession", "X")
        self.refuse(a, t, "cession")


class UC_BKO_63(Bko):
    uc, titre, api = "UC-BKO-63", "Consulter le procès-verbal d'un tirage", "GET /draws/{id}/minutes"

    def story(self):
        t = self.table("draws", [("tirage", 2.6), ("statut", 2.0)], [["Été 2026", ("clos", INK)]], "L")
        self.cap("Alex ouvre un tirage clos", "R")
        self.read(t, 0)
        s = sheet(3.3, "Procès-verbal", "3 juillet, 18 h", "84 tickets", "21 participant·es", w=4.4)
        s.add(T("empreinte a3f9…", 28, MUTED, mono=True).move_to(P(3.3, -1.5)))
        self.into(s)
        self.wait(.8)
        self.wipe()
        z = self.table("prizes", [("ordre", 1.6), ("lot", 2.2), ("statut", 4.0)],
                       [["1", "CIN-01", ("utilisé", C)], ["2", "CIN-02", ("attribué", R)],
                        ["3", "CIN-03", ("remis à disposition", U)]], "M")
        self.cap("Alex suit le sort des lots", "R")
        for i in range(3):
            self.read(z, i)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("data_export_requests", [("fichier", 2.4), ("statut", 2.2)])
        self.cap("Alex exporte le procès-verbal", "C")
        self.add_row(t, ["PV en PDF", ("prêt", C)], a, "PDF")
        self.audit(t)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("draws", [("tirage", 2.6), ("statut", 2.2)], [["Automne", ("ouvert", C)]])
        self.cap("Avant la clôture, pas de procès-verbal", "X")
        self.refuse(a, t, "PV")


class UC_BKO_64(Bko):
    uc, titre, api = "UC-BKO-64", "Préparer le reçu fiscal", "POST /tax-receipts/{id}/preparation"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.line(w, "Don de Ciné Prado", bold=True)
        self.cap("Alex ouvre une demande de reçu", "R")
        self.cap("Le système vérifie trois conditions", "R")
        self.ticks(w, ("Mécénat validé", "Convention active", "Coûts justifiés"))
        self.wipe()
        self.cap("Le système calcule la valeur du don")
        big = [T(s, 80, bold=True).move_to(P(x, .5)) for s, x in (("30", -4.2), ("5 €", 0))]
        sm = [T(s, 30, MUTED).move_to(P(x, -.6)) for s, x in (("lots cédés", -4.2), ("coût de revient", 0), ("valeur", 4.2))]
        op = [T(s, 60, MUTED).move_to(P(x, .5)) for s, x in (("×", -2.2), ("=", 2))]
        self.play(*[m.FadeIn(x) for x in (*big, *sm, *op)], run_time=.5)
        self.climb(P(4.2, .5), range(0, 151, 25), "{} €", 80, C)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("tax_receipts", [("montant", 2.0), ("statut", 2.8)], [["", ("demandée", GREY)]])
        self.cap("Alex soumet le reçu à la signature", "U")
        self.change(t, 0, 0, "150 €")
        self.change(t, 0, 1, ("à signer", U), src=a)
        self.wipe()
        self.actor("Alex")
        self.icon(person(R, 2.6), "signataire", "R")
        self.cap("Le ou la signataire est notifié·e")
        self.notify(P(-1.6, .5), P(1.6, .5))
        self.wipe()
        a = self.actor("Alex")
        e = self.table("patronage_eligibility", [("éligibilité", 4.6)], [[("non validée", D)]])
        self.cap("Mécénat non validé, reçu impossible", "X")
        self.refuse(a, e, "reçu")


class UC_BKO_65(Bko):
    uc, titre, api = "UC-BKO-65", "Valider et signer le reçu fiscal", "POST /tax-receipts/{id}/signature"

    def story(self):
        self.actor("Alex ★", role="signataire")
        self.cap("Alex confirme la valeur du don", "R")
        self.into(sheet(3.3, "Reçu fiscal", "Ciné Prado", w=4.4))
        self.into(T("150 €", 52, bold=True).move_to(P(3.1, -.2)))
        self.into(check(C, .25, 10).move_to(P(4.7, -.2)))
        self.cap("Alex signe le reçu", "U")
        self.play(m.Create(signature(3.3, -1.4)), run_time=1)
        self.wipe()
        t = self.table("tax_receipts", [("numéro", 3.0), ("montant", 2.2), ("statut", 2.5)],
                       [["2026-0001", "90 €", ("émis", C)], ["", "150 €", ("à signer", U)]], "M")
        self.cap("Le reçu prend le numéro suivant", "U")
        self.change(t, 1, 0, "2026-0002")
        self.change(t, 1, 2, ("signé", R))
        self.wipe()
        t = self.table("tax_receipts", [("numéro", 2.5), ("statut", 2.0)], [["2026-0002", ("signé", R)]], "L")
        g = self.actor("Ciné Prado", "R", role="donateur")
        self.cap("Le donateur reçoit le reçu signé", "U")
        self.mail(t, g)
        self.change(t, 0, 1, ("émis", C))
        self.wipe()
        a = self.actor("Alex ★", role="signataire")
        t = self.table("tax_receipts", [("numéro", 2.5), ("statut", 1.9)], [["2026-0002", ("émis", C)]])
        self.cap("Un reçu émis ne se modifie plus", "X")
        self.refuse(a, t, "200 €")


class UC_BKO_66(Bko):
    uc, titre, api = "UC-BKO-66", "Consulter le registre des reçus", "GET /tax-receipts"

    def story(self):
        t = self.table("tax_receipts", [("numéro", 3.0), ("montant", 2.2), ("statut", 2.5)],
                       [["2026-0001", "90 €", ("émis", C)], ["2026-0002", "150 €", ("émis", C)],
                        ["2026-0003", "60 €", ("annulé", D)]], "M")
        self.cap("Alex ouvre le registre des reçus", "R")
        self.cap("Les reçus annulés ne comptent pas", "R")
        self.dim(t, 2)
        self.wipe()
        self.cap("Alex choisit l'année 2026", "R")
        self.into(G(T("2", 96, bold=True).move_to(P(-3.3, .5)), T("reçus émis", 30, MUTED).move_to(P(-3.3, -.7)),
                    T("au total", 30, MUTED).move_to(P(3.3, -.7))))
        self.climb(P(3.3, .5), range(0, 241, 40), "{} €", 96, C)
        self.wipe()
        a = self.actor("Alex")
        x = self.table("data_export_requests", [("synthèse", 2.6), ("statut", 2.0)])
        self.cap("Alex exporte la synthèse annuelle", "C")
        self.add_row(x, ["2026 CSV", ("prêt", C)], a, "CSV")
        self.add_row(x, ["2026 PDF", ("prêt", C)], a, "PDF")
        self.audit(x)


class UC_BKO_67(Bko):
    uc, titre, api = "UC-BKO-67", "Activer l'éligibilité au mécénat", "PUT /patronage-eligibility"

    def story(self):
        a = self.actor("Alex ★")
        w = self.device("web")
        self.line(w, "Mécénat", bold=True, size=32)
        tr = box(1.5, .76, GREY, GREY, 0, .37).move_to(w.at + P(0, .3))
        kn = m.Circle(radius=.3, fill_color="#FFFFFF", fill_opacity=1, stroke_width=0).move_to(tr.get_center() + P(-.37, 0))
        self.play(m.FadeIn(tr), m.FadeIn(kn), run_time=.3)
        self.cap("Alex joint l'avis juridique", "U")
        av = doc(R, 1.3).move_to(a.at)
        self.play(m.FadeIn(av), run_time=.2)
        self.play(av.animate(path_arc=-.4).move_to(w.at + P(0, -1.2)), run_time=.8)
        self.cap("Alex active le mécénat", "U")
        self.play(kn.animate.shift(P(.74, 0)), tr.animate.set_fill(C), run_time=.5)
        self.wait(.4)
        self.wipe()
        t = self.table("patronage_eligibility", [("éligibilité", 2.9), ("pièce", 2.2)], [[("non validée", D), ""]], "L")
        lk = lock(D, 2.4).move_to(P(3.6, -.35))
        self.play(m.FadeIn(sheet(3.6, "Reçus fiscaux", w=3.4, h=2.8)), m.FadeIn(lk), run_time=.4)
        self.cap("Les reçus fiscaux se débloquent", "U")
        self.change(t, 0, 1, "avis")
        self.change(t, 0, 0, ("validée", C))
        self.play(m.FadeOut(lk, shift=m.UP * .4), m.FadeIn(check(C, .5, 14).move_to(P(3.6, -.35))), run_time=.5)
        self.audit(t)
        self.wipe()
        a = self.actor("Alex ★")
        t = self.table("patronage_eligibility", [("éligibilité", 4.6)], [[("non validée", D)]])
        self.cap("Sans pièce jointe, pas d'activation", "X")
        self.refuse(a, t, "activer")


class UC_BKO_70(Bko):
    uc, titre, api = "UC-BKO-70", "Consulter et filtrer les tickets", DEF

    def story(self):
        t = self.table("support_tickets", [("sujet", 2.8), ("date", 2.5), ("statut", 3.0)],
                       [["Points", "8 juin", ("traité", C)], ["Horaires", "5 juin", ("non traité", U)],
                        ["Gants", "20 avril", ("non traité", U)]], "M")
        self.cap("Alex voit les tickets oubliés en premier", "R")
        self.play(m.FadeOut(t.flash(2, R)), run_time=.5)
        self.play(t.rows[2].g.animate.shift(P(0, 2 * kit.ROW)),
                  *[t.rows[i].g.animate.shift(P(0, -kit.ROW)) for i in (0, 1)], run_time=.9)
        t.rows = [t.rows[2], t.rows[0], t.rows[1]]
        self.wait(.4)
        self.cap("Alex filtre par statut", "R")
        self.into(pill("non traité", R).move_to(P(2.9, 1.9)))
        self.dim(t, 1)
        self.wipe()
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex voit toutes les demandes de Léa", "R")
        self.line(w, "Léa", C, True, 32)
        self.line(w, "Gants, 20 avril")
        self.line(w, "Horaires, 5 juin")
        self._hold()
        self.blank(w)
        self.cap("Alex ouvre un ticket", "R")
        self.line(w, "Gants", bold=True, size=32)
        self.line(w, "Gants fournis ?")
        self.line(w, "Léa, 20 avril", MUTED)
        self.line(w, pill("non traité", U))


class UC_BKO_73(Bko):
    uc, titre, api = "UC-BKO-73", "Traiter un ticket sans publier", DEF

    def story(self):
        cols = [("sujet", 2.2), ("statut", 2.7)]
        self.actor("Léa")
        self.actor("Alex", "R")
        self.into(bubble("Où voir mes points ?", C, 0, 1.2))
        self.cap("Alex répond à la question de Léa", "C")
        self.into(bubble("Dans ton profil.", R, 0, -.4, False))
        self.wait(.4)
        self.wipe()
        l = self.actor("Léa")
        t = self.table("support_tickets", cols, [["Points", ("non traité", U)]])
        self.cap("Léa reçoit la réponse par e-mail")
        self.mail(t, l)
        self.cap("Le ticket devient traité", "U")
        self.change(t, 0, 1, ("traité", C))
        self.audit(t)
        self.wipe()
        self.table("support_tickets", cols, [["Points", ("non traité", U)]], "L")
        self.actor("Léa", "R")
        self.cap("L'e-mail échoue, le ticket ne change pas", "X")
        self.failed_mail(P(-.2, -.4), P(2, -.4))


class UC_BKO_74(Bko):
    uc, titre, api = "UC-BKO-74", "Traiter et publier un ticket", DEF

    def story(self):
        cols = [("sujet", 2.2), ("statut", 2.7)]
        self.actor("Alex")
        w = self.device("web")
        self.line(w, "Léa", C, True)
        self.line(w, "g besoin de gants ??")
        self.cap("Alex reformule et répond", "U")
        self.rewrite(w, 1, "Gants fournis ?", U, True)
        self.line(w, "Oui, on en prête.", R)
        self.cap("Alex publie sans citer Léa", "C")
        self.rewrite(w, 0, "Anonyme", GREY)
        self.button(w, "Publier")
        self.tap(w)
        self.wipe()
        l = self.actor("Léa")
        k = self.table("support_tickets", cols, [["Gants", ("non traité", U)]])
        self.cap("Léa reçoit la réponse par e-mail")
        self.mail(k, l)
        self.wipe()
        k = self.table("support_tickets", cols, [["Gants", ("non traité", U)]], "L")
        f = self.table("faq_questions", [("question", 2.4), ("statut", 2.2)])
        self.cap("Le ticket devient une FAQ", "C")
        self.change(k, 0, 1, ("publié", C))
        self.add_row(f, ["Gants ?", ("publié", C)], k, "FAQ")
        self.link(k, 0, f, 0)
        self.audit(f)
        self.wipe()
        b = self.into(box(7, 2.6, CARD, GREY, 4, .2).move_to(P(0, .2)))
        self.cap("La réponse dépasse 1000 caractères", "X")
        self.climb(P(0, .2), (820, 860, 900, 940, 970, 990, 1000, 1001), "{} / 1000", 72, INK, lambda v: v > 1000)
        self.play(b.animate.set_stroke(X, width=8), run_time=.4)
        self.into(cross(X, .28, 11).move_to(P(0, -1.7)))


class UC_BKO_75(Bko):
    uc, titre, api = "UC-BKO-75", "Publier un ticket déjà traité", DEF

    def story(self):
        cols = [("sujet", 2.2), ("statut", 2.2)]
        self.table("support_tickets", cols, [["Gants", ("traité", U)]], "L")
        w = self.device("web")
        self.cap("Alex reformule et publie un ticket traité", "U")
        self.line(w, "g besoin de gants ??")
        self.line(w, G(lock(GREY, .8), T("Oui, on en prête.", 28, GREY)).arrange(m.RIGHT, buff=.25))
        self.rewrite(w, 0, "Gants fournis ?", U, True)
        self.button(w, "Publier")
        self.tap(w)
        self.wipe()
        self.actor("Alex")
        self.actor("Léa", "R")
        self.cap("Léa apprend la publication par e-mail")
        self.mail(P(-1.6, .4), P(1.6, .4))
        self.wipe()
        k = self.table("support_tickets", cols, [["Gants", ("traité", U)]])
        p = self.device("phone", "L")
        self.line(p, "FAQ", bold=True)
        self.cap("La question paraît dans l'application", "U")
        self.change(k, 0, 1, ("publié", C))
        self.line(p, "Gants fournis ?", size=26)
        self.line(p, "Oui, on en prête.", R, size=26)
        self.audit(k)
        self.wipe()
        a = self.actor("Alex")
        s = self.icon(lock(GREY, 1.8), "Oui, on en prête.", "R")
        self.cap("Alex ne peut pas changer la réponse", "X")
        self.refuse(a, s, "modifier")


class UC_BKO_76(Bko):
    uc, titre, api = "UC-BKO-76", "Classer en doublon ou hors sujet", DEF

    def story(self):
        bins = []
        for s, x, c in (("Doublon", -3.4, U), ("Hors sujet", 3.4, MUTED)):
            f = box(4.4, 2.1, BG, c, 5, .12).move_to(P(x, -1.1))
            bins.append(f)
            self.play(m.FadeIn(f), m.FadeIn(T(s, 34, c, bold=True).move_to(P(x, -1.7))), run_time=.3)
        self.cap("Alex classe les tickets", "U")
        for s, b, c in (("Encore les gants ?", bins[0], C), ("Il fait beau ?", bins[1], R)):
            k = self.into(bubble(s, c, 0, 1.6))
            self.play(k.animate(path_arc=.3).scale(.9).move_to(b.get_center() + P(0, .25)), run_time=.9)
            self.wait(.3)
        self.wipe()
        self.actor("Alex")
        w = self.device("web")
        self.line(w, "Encore les gants ?", bold=True)
        self.line(w, pill("doublon", U))
        self.cap("Alex choisit de prévenir Léa, ou non")
        self.line(w, tick("Prévenir par e-mail"))
        self.button(w, "Valider")
        self.tap(w)
        self.wipe()
        cols = [("sujet", 2.2), ("statut", 2.7)]
        l = self.actor("Léa")
        t = self.table("support_tickets", cols, [["Gants", ("non traité", U)], ["Météo", ("hors sujet", GREY)]])
        self.cap("Léa est prévenue, le ticket classé", "U")
        self.mail(t, l)
        self.change(t, 0, 1, ("doublon", U))
        self.audit(t)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("support_tickets", cols, [["Gants", ("doublon", U)], ["Météo", ("hors sujet", GREY)]])
        self.cap("Alex peut supprimer un doublon", "D")
        self.delete(t, 0)
        self.cap("Alex ne peut pas rouvrir un ticket classé", "X")
        self.refuse(a, t, "non traité")
