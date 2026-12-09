"""Lot 1 : comptes (17 cas)."""
from base import *

OUV, FER = ("ouverte", C), ("fermée", GREY)


def pw(color=INK, label=""):
    """Mot de passe masqué."""
    d = G(*[m.Dot(radius=.08, color=color) for _ in range(6)]).arrange(m.RIGHT, buff=.1)
    return G(T(label, 28, color), d).arrange(m.RIGHT, buff=.3) if label else d


def bar(n):
    """Barre des quatre étapes, n remplies."""
    return G(*[box(.5, .16, C if i < n else LINE, LINE, 0, .07) for i in range(4)]).arrange(m.RIGHT, buff=.12)


def case(s, on=True):
    b = box(.32, .32, CARD, C if on else GREY, 4, .05)
    return G(G(b, check(C, .13, 6).move_to(b)) if on else b, T(s, 28)).arrange(m.RIGHT, buff=.18)


def cadenas(s):
    return G(lock(GREY, .8), T(s, 28, GREY)).arrange(m.RIGHT, buff=.2)


def verrou(h=1.6, color=INK):
    """Grand cadenas, anse épaisse."""
    k = h / 1.6
    anse = G(m.Arc(radius=.4 * k, start_angle=0, angle=m.PI, color=color, stroke_width=16 * k),
             *[m.Line(P(x * k, 0), P(x * k, -.35 * k), color=color, stroke_width=16 * k) for x in (-.4, .4)])
    return G(anse, box(1.3 * k, .95 * k, color, color, 0, .12 * k).move_to(P(0, -.65 * k)))


def inter(s, on=True):
    """Libellé et interrupteur."""
    t = T(s, 28, INK if on else GREY)
    sw = G(box(.62, .34, C if on else LINE, LINE, 0, .16), m.Dot(P(.14 if on else -.14, 0), radius=.12, color="#FFFFFF"))
    t.align_to(P(-1.2, 0), m.LEFT)
    sw.align_to(P(1.2, 0), m.RIGHT)
    return G(t, sw)


class UC_CPT_01(Clip):
    uc, titre, api = "UC-CPT-01", "S'inscrire dans l'application en quatre étapes", "POST /users"

    def story(self):
        a = self.actor("Léa", role="visiteuse")
        p = self.device()
        self.cap("Léa s'inscrit et accepte les CGU")
        self.line(p, bar(1))
        self.line(p, "lea@mail.fr")
        self.line(p, pw())
        self.line(p, case("CGU"))
        self.button(p, "Continuer")
        self.tap(p)
        self.slide(p, "L", a)
        self.cap("Léa confirme son adresse par un code", "C")
        t = self.table("verification_tokens", [("e-mail", 2.6), ("code", 2.2)])
        self.blank(p)
        self.add_row(t, ["lea@mail.fr", "15 min"], p, "code")
        self.mail(t, p)
        self.line(p, "482 157", INK, True, 40)
        self.change(t, 0, 1, ("utilisé", U), src=p, label="482 157")
        self.play(m.FadeOut(t.everything()), run_time=.4)
        self.blank(p)
        self.cap("Léa complète les trois étapes suivantes")
        self.line(p, bar(2))
        self.line(p, case("Majeure"))
        self.line(p, case("Consignes"))
        self.rewrite(p, 0, bar(4))
        self.line(p, case("Charte"))
        self.button(p, "Créer")
        self.tap(p)
        self.cap("Le système crée son compte, garde ses accords", "C")
        t = self.table("users", [("prénom", 2.0), ("rôle", 2.6)])
        self.add_row(t, ["Léa", ("bénévole", C)], p, "Léa")
        self.play(m.FadeOut(p.all()), run_time=.3)
        k = self.table("consents", [("texte", 2.4), ("date", 2.0)],
                       [[s, "8 déc."] for s in ("CGU", "Consignes", "Charte")], side="L")
        self.play(*[m.FadeOut(k.flash(i, C)) for i in range(3)], run_time=.8)
        self.wipe()
        a = self.actor("Tom", role="16 ans")
        t = self.table("users", [("prénom", 2.0), ("rôle", 2.6)], [["Léa", ("bénévole", C)]])
        self.cap("Tom est mineur, il ne s'inscrit pas", "X")
        self.refuse(a, t, "Tom")


class UC_CPT_02(Clip):
    uc, titre, api = "UC-CPT-02", "Se connecter à l'application mobile", "POST /session/login"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa se connecte")
        self.line(p, "lea@mail.fr")
        self.line(p, pw())
        self.button(p, "Connexion")
        self.tap(p)
        self.slide(p, "L", a)
        self.cap("Le système vérifie son compte", "R")
        t = self.table("users", [("e-mail", 2.6), ("statut", 1.8)], [["lea@mail.fr", ("actif", C)]])
        self.read(t, 0, p, "actif")
        self.play(m.FadeOut(t.everything()), run_time=.3)
        self.cap("Il ouvre une session qui dure", "C")
        t = self.table("devices", [("appareil", 2.6), ("session", 2.2)])
        self.add_row(t, ["téléphone", OUV], p, "session")
        self.blank(p)
        self.line(p, "Bonjour Léa", C, True)
        self.wipe()
        a = self.actor("Léa")
        t = self.table("users", [("e-mail", 2.4), ("statut", 3.1)], [["lea@mail.fr", ("actif", C)]])
        dots = G(*[m.Circle(radius=.2, stroke_color=GREY, stroke_width=4, fill_color=BG, fill_opacity=1)
                   for _ in range(5)]).arrange(m.RIGHT, buff=.3).move_to(P(t.x + t.w / 2, -1.4))
        self.play(m.FadeIn(dots), run_time=.3)
        self.cap("Cinq erreurs bloquent le compte", "X")
        tok = pill("faux", X, 26).move_to(P(-1.6, .1))
        self.play(m.FadeIn(tok), run_time=.2)
        for d in dots:
            self.play(tok.animate.move_to(P(t.x - tok.width / 2 - .12, .1)), run_time=.2)
            self.play(tok.animate.move_to(P(-1.6, .1)), d.animate.set_fill(X).set_stroke(X), run_time=.3)
        self.change(t, 0, 1, ("bloqué 15 min", X), X)


class UC_CPT_08(Clip):
    uc, titre, api = "UC-CPT-08", "Réinitialiser son mot de passe (application)", "POST /session/password-resets"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa a oublié son mot de passe")
        self.line(p, "Mot de passe")
        self.line(p, "oublié ?")
        self.line(p, "lea@mail.fr", R)
        self.button(p, "Envoyer")
        self.tap(p)
        self.slide(p, "L", a)
        self.cap("Le système lui envoie un lien", "C")
        t = self.table("verification_tokens", [("e-mail", 2.6), ("lien", 2.2)])
        self.blank(p)
        self.add_row(t, ["lea@mail.fr", "30 min"], p, "lien")
        self.mail(t, p)
        self.play(m.FadeOut(t.everything()), run_time=.3)
        t = self.table("users", [("e-mail", 2.5), ("mot de passe", 2.5)], [["lea@mail.fr", "ancien"]])
        self.cap("Léa choisit un nouveau mot de passe", "U")
        self.line(p, "Nouveau")
        self.line(p, pw(C))
        self.change(t, 0, 1, "nouveau", src=p)
        self.cap("Ses sessions ouvertes se ferment", "U")
        self.play(m.FadeOut(p.all()), run_time=.3)
        s = self.table("devices", [("appareil", 2.5), ("session", 2.1)], [["téléphone", OUV], ["tablette", OUV]], side="L")
        self.change(s, 0, 1, FER)
        self.change(s, 1, 1, FER)
        self.mail(t, P(0, -1.8))
        self.wipe()
        a = self.actor("Léa")
        t = self.table("verification_tokens", [("e-mail", 2.6), ("lien", 2.2)], [["lea@mail.fr", ("utilisé", GREY)]])
        self.cap("Le lien ne sert qu'une fois", "X")
        self.refuse(a, t, "lien")


class UC_CPT_09(Clip):
    uc, titre, api = "UC-CPT-09", "Se déconnecter de l'application", "POST /session/logout"

    def story(self):
        p = self.device("phone", "L")
        q = self.device("phone", "R")
        self.cap("Léa est connectée sur deux téléphones")
        self.line(p, "Léa", C, True, 40)
        self.line(q, "Léa", C, True, 40)
        self.cap("Léa se déconnecte du premier")
        self.button(p, "Quitter", D)
        self.tap(p)
        self.blank(p)
        self.line(p, "Bienvenue", GREY)
        self.wipe(p)
        t = self.table("devices", [("appareil", 2.8), ("session", 2.2)], [["téléphone 1", OUV], ["téléphone 2", OUV]])
        self.cap("Seule cette session se ferme", "U")
        self.change(t, 0, 1, FER, src=p)
        self.play(m.Indicate(t.rows[1].cells[1], color=C, scale_factor=1.1), run_time=.5)
        self.slide(p, "M", t)
        self.cap("Ses bilans non envoyés restent dessus")
        d = G(doc(SQL, 1.2), T("bilan", 28, SQL, bold=True)).arrange(m.DOWN, buff=.2).move_to(p.at + P(0, -.5))
        self.play(m.FadeIn(d, scale=.6), run_time=.5)
        self.play(m.Indicate(d, color=SQL, scale_factor=1.1), run_time=.5)


class UC_CPT_17(Clip):
    uc, titre, api = "UC-CPT-17", "Se connecter au back-office", "POST /back-office/session/login"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex se connecte au back-office")
        self.line(w, "alex@cmc.fr")
        self.line(w, pw())
        self.button(w, "Se connecter", R)
        self.tap(w)
        self.slide(w, "L", a)
        self.cap("Le système ouvre 24 h de session", "C")
        t = self.table("devices", [("compte", 2.0), ("expire", 2.4)])
        self.add_row(t, ["Alex", "dans 24 h"], w, "session")
        self.cap("Il note chaque connexion au journal", "C")
        self.audit(t)
        self.wipe()
        a = self.actor("Léa")
        k = self.icon(verrou(1.9), "Back-office", "R")
        self.cap("Léa n'est pas de l'équipe", "X")
        self.refuse(a, k, "Léa")
        self.audit(k)


class UC_CPT_18(Clip):
    uc, titre, api = "UC-CPT-18", "Réinitialiser son mot de passe (back-office)", "POST /back-office/session/password-resets"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex demande un nouveau mot de passe")
        self.line(w, "Mot de passe oublié ?")
        self.line(w, "alex@cmc.fr", R)
        self.button(w, "Envoyer", R)
        self.tap(w)
        self.slide(w, "L", a)
        self.cap("Le système lui envoie un lien", "C")
        t = self.table("verification_tokens", [("e-mail", 2.8), ("lien", 2.0)])
        self.add_row(t, ["alex@cmc.fr", "30 min"], w, "lien")
        self.mail(t, w)
        self.wipe()
        s = self.table("devices", [("navigateur", 2.5), ("session", 2.1)], [["bureau", OUV], ["maison", OUV]], side="L")
        t = self.table("users", [("e-mail", 2.8), ("mot de passe", 2.5)], [["alex@cmc.fr", "ancien"]])
        self.cap("Alex remplace son mot de passe", "U")
        self.change(t, 0, 1, "nouveau")
        self.cap("Ses sessions du back-office se ferment", "U")
        self.change(s, 0, 1, FER, src=t, label="fermer")
        self.change(s, 1, 1, FER)
        self.cap("Le journal et un e-mail en témoignent", "C")
        self.audit(t)
        self.mail(t, P(0, -1.6))
        self.wipe()
        a = self.actor("Léa")
        w = self.device("web")
        self.line(w, "lea@mail.fr", R)
        self.line(w, "Demande envoyée", C)
        self.cap("Léa, bénévole, ne reçoit aucun e-mail", "X")
        e = envelope(GREY, 2).move_to(w.at + P(0, -.7))
        self.play(m.FadeIn(e), run_time=.4)
        self.play(m.FadeIn(cross(X, .4, 12).move_to(e), scale=1.6), run_time=.4)


class UC_CPT_19(Clip):
    uc, titre, api = "UC-CPT-19", "Se déconnecter du back-office", "POST /back-office/session/logout"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex quitte le back-office")
        self.line(w, "Tableau de bord")
        self.button(w, "Se déconnecter", D)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("devices", [("compte", 2.0), ("session", 2.4)], [["Alex", OUV]])
        self.cap("Le système ferme sa session", "U")
        self.change(t, 0, 1, FER, src=w)
        self.blank(w)
        self.line(w, "Connexion", GREY)
        self.audit(t)
        self.wipe()
        f = G(m.Circle(radius=1.3, color=INK, stroke_width=8),
              *[m.Line(P(0, 1.05), P(0, 1.2), color=MUTED, stroke_width=5).rotate(-m.TAU * i / 12, about_point=P(0, 0))
                for i in range(12)]).move_to(P(-3.3, .3))
        c = P(-3.3, .3)
        h = m.Line(c, c + P(0, .6), color=INK, stroke_width=9)
        n = m.Line(c, c + P(0, .95), color=R, stroke_width=6)
        lab = T("24 h", 34, INK, bold=True).move_to(P(-3.3, -1.5))
        self.play(*[m.FadeIn(x) for x in (f, h, n, lab)], run_time=.4)
        t = self.table("devices", [("compte", 2.0), ("session", 2.4)], [["Alex", OUV]])
        self.cap("Après 24 h, la session se ferme seule", "U")
        self.play(m.Rotate(n, -2 * m.TAU, about_point=c), m.Rotate(h, -2 * m.TAU / 12, about_point=c), run_time=1.8,
                  rate_func=m.linear)
        self.change(t, 0, 1, FER)


class UC_CPT_20(Clip):
    uc, titre, api = "UC-CPT-20", "Changer son mot de passe du back-office", "POST /me/password-changes"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex change son mot de passe")
        self.line(w, pw(INK, "Actuel"))
        self.line(w, pw(C, "Nouveau"))
        self.line(w, pw(C, "Confirmation"))
        self.button(w, "Valider", R)
        self.tap(w)
        self.slide(w, "L", a)
        self.cap("Le système enregistre le nouveau", "U")
        t = self.table("users", [("compte", 2.0), ("mot de passe", 2.6)], [["Alex", "ancien"]])
        self.change(t, 0, 1, "nouveau", src=w)
        self.audit(t)
        self.blank(w)
        self.mail(t, w)
        self.wipe()
        t = self.table("devices", [("navigateur", 3.0), ("session", 2.4)],
                       [["celui-ci", OUV], ["bureau", OUV], ["maison", OUV]], side="M")
        self.cap("Ses autres sessions se ferment", "U")
        self.change(t, 1, 1, FER)
        self.change(t, 2, 1, FER)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("users", [("compte", 2.0), ("mot de passe", 2.6)], [["Alex", pw()]])
        self.cap("Alex se trompe de mot de passe actuel", "X")
        self.refuse(a, t, "faux")


class UC_CPT_03(Clip):
    uc, titre, api = "UC-CPT-03", "Accueil du bénévole après inscription", "POST /me/onboarding/completion"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa découvre son accueil")
        self.line(p, "Bienvenue", C, True)
        self.line(p, "1 200 kg", INK, True, 40)
        self.slide(p, "L", a)
        self.cap("Les bilans validés nourrissent le compteur", "R")
        t = self.table("reports", [("bilan", 1.9), ("statut", 2.6)],
                       [["80 kg", ("validé", C)], ["40 kg", ("validé", C)], ["30 kg", ("en attente", GREY)]])
        self.read(t, 0, p, "80 kg")
        self.rewrite(p, 1, "1 280 kg", C, True, 40)
        self.read(t, 1, p, "40 kg")
        self.rewrite(p, 1, "1 320 kg", C, True, 40)
        self.play(m.FadeOut(t.everything()), run_time=.3)
        self.cap("Le quartier de Léa suggère une brigade", "R")
        t = self.table("brigades", [("nom", 2.2), ("statut", 2.0)], [["Endoume", ("active", C)]])
        self.read(t, 0, p, "Endoume")
        self.line(p, "Rejoindre")
        self.line(p, "Endoume", R, True)
        self.play(m.FadeOut(t.everything()), run_time=.3)
        t = self.table("users", [("prénom", 1.8), ("accueil", 2.2)], [["Léa", "à voir"]])
        self.cap("Léa a vu l'accueil", "U")
        self.change(t, 0, 1, ("vu", U), src=p)


class UC_CPT_10(Clip):
    uc, titre, api = "UC-CPT-10", "Découvrir l'application sans compte", "GET /presentation"

    def story(self):
        a = self.actor("Léa", role="visiteuse")
        p = self.device()
        self.cap("Léa ouvre l'application sans compte")
        self.slide(p, "L", a)
        t = self.table("settings", [("contenu", 4.6)], [["Présentation de l'asso"]])
        self.cap("Elle lit la présentation de l'association", "R")
        self.read(t, 0, p, "texte")
        self.line(p, "Qui on est", C, True)
        self.line(p, G(*[box(1.9, .12, LINE, LINE, 0, .05) for _ in range(3)]).arrange(m.DOWN, buff=.1))
        self.wipe()
        a = self.actor("Léa", role="visiteuse")
        p = self.device()
        self.line(p, "Qui on est", C, True)
        self.line(p, cadenas("Sorties"))
        self.line(p, cadenas("Brigades"))
        self.button(p, "S'inscrire")
        self.cap("Sans compte, le reste est fermé", "X")
        self.refuse(a, p, "Sorties")


class UC_CPT_11(Clip):
    uc, titre, api = "UC-CPT-11", "Contrôler l'accès selon le rôle", "toutes les opérations"

    def story(self):
        a = self.actor("Sam")
        t = self.table("brigades", [("nom", 2.2), ("référent·e", 2.2)], [["Endoume", "Sam"], ["Vauban", "Inès"]])
        g = box(.2, 3.6, INK, INK, 0, .08).move_to(P(.75, 0))
        self.play(m.GrowFromCenter(g), run_time=.4)
        self.cap("Le serveur contrôle chaque demande")
        self.cap("Sam ouvre sa brigade", "R")
        k = pill("Endoume", R, 26).move_to(a.at)
        self.play(m.FadeIn(k, scale=.6), run_time=.25)
        self.play(k.animate.move_to(P(-.5, t.ry(0))), run_time=.6)
        self.play(g.animate.set_fill(C, opacity=.25), run_time=.3)
        self.play(k.animate.move_to(t.slot(0)), run_time=.6)
        self.play(m.FadeOut(k), m.FadeOut(t.flash(0, R)), g.animate.set_fill(INK, opacity=1), run_time=.5)
        self.cap("La brigade d'Inès lui reste fermée", "X")
        self.refuse(a, P(.65, t.ry(1)), "Vauban")
        self.cap("Le système note le refus au journal", "C")
        self.audit(P(-.8, t.ry(1)))
        self.wipe()
        a = self.actor("Alex")
        p = self.device()
        self.line(p, "Application", C, True)
        self.cap("Alex n'entre pas dans l'application", "X")
        self.refuse(a, p, "Alex")


class UC_CPT_06(Clip):
    uc, titre, api = "UC-CPT-06", "Chartes et CGU", "POST /charters/{version}/acceptance"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa découvre une nouvelle charte", "R")
        self.line(p, "Charte v2", INK, True)
        self.line(p, "Plus tard", GREY)
        self.button(p, "J'accepte")
        self.cap("« Plus tard » ne bloque rien")
        d = p.items[1]
        self.play(m.Indicate(d, color=INK, scale_factor=1.15), run_time=.5)
        self.blank(p)
        self.line(p, "Accueil", C, True)
        self.cap("L'écran revient, Léa accepte", "C")
        self.blank(p)
        self.line(p, "Charte v2", INK, True)
        self.line(p, "Plus tard", GREY)
        self.button(p, "J'accepte")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("consents", [("charte", 2.0), ("acceptée", 2.4)], [["v1", "3 mars"]])
        self.add_row(t, ["v2", "8 déc."], p, "v2")
        self.cap("Son ancien accord reste conservé", "R")
        self.read(t, 0)
        self.wipe()
        a = self.actor("Tom", role="sans charte")
        p = self.device()
        self.line(p, "Vitrine", C, True)
        self.line(p, cadenas("Sorties"))
        self.line(p, cadenas("Brigades"))
        self.cap("Tom n'a jamais accepté de charte", "X")
        self.refuse(a, p, "Sorties")
        self.wipe(a, p)
        self.cap("Tom l'accepte, tout s'ouvre", "C")
        self.rewrite(p, 1, case("Sorties"))
        self.rewrite(p, 2, case("Brigades"))


class UC_CPT_13(Clip):
    uc, titre, api = "UC-CPT-13", "Exporter mes données personnelles", "POST /me/data-exports"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa demande ses données", "C")
        self.line(p, "Mon compte", INK, True)
        self.button(p, "Exporter")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("data_export_requests", [("compte", 2.0), ("export", 2.4)])
        self.add_row(t, ["Léa", ("en cours", U)], p, "Léa")
        self.wipe()
        d = G(doc(INK, 2.4), T("CSV", 30, C, bold=True)).arrange(m.DOWN, buff=.2).move_to(P(0, .1))
        self.play(m.FadeIn(d), run_time=.4)
        self.cap("Le système rassemble tout", "R")
        ks = [pill(s, R, 28).move_to(P(x, y)) for s, x, y in (
            ("profil", -4, 1.4), ("chartes", 4, 1.4), ("sorties", -4.4, .1), ("points", 4.4, .1),
            ("échanges", -4, -1.2), ("messages", 4, -1.2))]
        self.play(m.LaggedStart(*[m.FadeIn(k, scale=.6) for k in ks], lag_ratio=.2), run_time=1.2)
        self.wait(.4)
        self.play(m.LaggedStart(*[k.animate(path_arc=.5).move_to(d[0].get_center()).scale(.2).set_opacity(0) for k in ks], lag_ratio=.15),
                  run_time=1.8)
        self.play(m.Indicate(d, color=C, scale_factor=1.1), run_time=.5)
        self.wipe()
        a = self.actor("Léa")
        t = self.table("data_export_requests", [("compte", 2.0), ("lien", 2.6)], [["Léa", ("en cours", U)]])
        self.cap("Léa reçoit un lien valable 24 h", "U")
        self.change(t, 0, 1, ("24 h", C))
        self.mail(t, a)
        self.cap("Le lien ne sert qu'une fois", "X")
        self.change(t, 0, 1, ("utilisé", GREY))
        self.refuse(a, t, "lien")


class UC_CPT_14(Clip):
    uc, titre, api = "UC-CPT-14", "Supprimer mon compte", "POST /me/deletion"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa supprime son compte", "D")
        self.line(p, case("Je confirme"))
        self.line(p, pw())
        self.button(p, "Supprimer", D)
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("users", [("prénom", 1.8), ("e-mail", 2.6)], [["Léa", "lea@mail.fr"]])
        self.cap("Le système efface ses données personnelles", "D")
        self.play(*self.put(t, 0, 0, "—", D), *self.put(t, 0, 1, "—", D), run_time=.8)
        self.wait(.35)
        self.blank(p)
        self.line(p, "Bienvenue", GREY)
        self.cap("Ses bilans restent, sans son nom", "U")
        self.play(m.FadeOut(p.all()), run_time=.3)
        s = self.table("reports", [("bilan", 1.9), ("auteur·ice", 2.6)], [["80 kg", "Léa"]], side="L")
        self.change(s, 0, 1, ("anonyme", GREY), U)
        self.wipe()
        self.icon(clock(INK), "3 ans sans connexion", "L", 3)
        a = self.actor("Tom", "R", role="bénévole")
        self.cap("Tom est prévenu 30 jours avant")
        self.mail(P(-3.3, .5), a)
        self.cap("Son compte inactif s'efface", "D")
        self.play(m.FadeOut(a.g, scale=.5), run_time=.8)
        self.wipe()
        a = self.actor("Léa")
        t = self.table("users", [("prénom", 2.0), ("mot de passe", 2.6)], [["Léa", pw()]])
        self.cap("Léa se trompe de mot de passe", "X")
        self.refuse(a, t, "faux")


class UC_CPT_15(Clip):
    uc, titre, api = "UC-CPT-15", "Modifier son profil", "PATCH /users/{id}"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.line(p, "Léa Martin", INK, True)
        self.line(p, "Endoume")
        self.line(p, "lea@mail.fr")
        self.cap("Léa change de quartier", "U")
        self.rewrite(p, 1, "Vauban", U, True)
        self.button(p, "Enregistrer")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("users", [("quartier", 2.2), ("e-mail", 2.8)], [["Endoume", "lea@mail.fr"]])
        self.change(t, 0, 0, "Vauban", src=p)
        self.cap("Léa confirme sa nouvelle adresse", "U")
        self.rewrite(p, 2, "lea@neuf.fr", U, True)
        self.play(m.FadeOut(p.btn), run_time=.2)
        p.btn = None
        self.mail(t, p.at + P(0, -1.2))
        self.line(p, "Code 731 204", R)
        self.change(t, 0, 1, "lea@neuf.fr", src=p, label="731 204")
        self.cap("L'ancienne adresse est prévenue")
        self.play(m.FadeOut(p.all()), run_time=.3)
        o = self.icon(envelope(GREY), "lea@mail.fr", "L", 2.2)
        self.mail(t, o[0])
        self.wipe()
        a = self.actor("Léa")
        t = self.table("users", [("prénom", 1.8), ("e-mail", 2.8)], [["Sam", "sam@mail.fr"]])
        self.cap("L'adresse de Sam est déjà prise", "X")
        self.refuse(a, t, "sam@mail.fr")


class UC_CPT_16(Clip):
    uc, titre, api = "UC-CPT-16", "Changer son mot de passe dans l'application", "POST /me/password-changes"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa change son mot de passe", "U")
        self.line(p, "Actuel")
        self.line(p, pw())
        self.line(p, "Nouveau", C)
        self.line(p, pw(C))
        self.button(p, "Valider")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("users", [("prénom", 2.0), ("mot de passe", 2.6)], [["Léa", "ancien"]])
        self.change(t, 0, 1, "nouveau", src=p)
        self.blank(p)
        self.cap("Léa reçoit un e-mail de sécurité")
        self.mail(t, p)
        self.wipe()
        ps = [phone(2.8).move_to(P(x, .4)) for x in (-3.8, 0, 3.8)]
        ok = [check(C, .4, 12).move_to(x) for x in ps]
        lb = [T(s, 28, MUTED).move_to(P(x, -1.4)) for s, x in (("ce téléphone", -3.8), ("tablette", 0), ("ancien mobile", 3.8))]
        self.play(*[m.FadeIn(x) for x in ps + ok + lb], run_time=.5)
        self.cap("Ses autres appareils se déconnectent", "U")
        for i in (1, 2):
            self.play(m.FadeOut(ok[i]), ps[i][1].animate.set_fill("#CFCAC2"), m.FadeIn(verrou(.8).move_to(ps[i])), run_time=.6)
            self.wait(.3)
        self.wipe()
        a = self.actor("Léa")
        t = self.table("users", [("prénom", 2.0), ("mot de passe", 2.6)], [["Léa", pw()]])
        self.cap("Léa ne peut pas garder le même", "X")
        self.refuse(a, t, "le même")


class UC_CPT_07(Clip):
    uc, titre, api = "UC-CPT-07", "Gérer mes notifications", "PUT /me/notification-preferences"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa règle ses notifications")
        for s in ("Sorties", "Rappels", "Badges"):
            self.line(p, inter(s))
        self.cap("Léa coupe les badges", "U")
        self.rewrite(p, 2, inter("Badges", False))
        self.slide(p, "L", a)
        t = self.table("users_notification_types", [("type", 2.9), ("envoi", 2.4)],
                       [["Sorties", ("oui", C)], ["Badges", ("oui", C)]])
        self.change(t, 1, 1, ("non", GREY), src=p, label="non")
        self.cap("Les alertes de badges ne partent plus")
        b = bell(GREY, 1.8).move_to(P(-.6, t.ry(1)))
        self.play(m.FadeIn(b, scale=.6), run_time=.3)
        c = cross(X, .35, 11).move_to(b)
        self.play(m.FadeIn(c, scale=1.6), run_time=.4)
        self.wait(.6)
        self.play(m.FadeOut(b), m.FadeOut(c), run_time=.3)
        self.cap("Les e-mails de sécurité arrivent toujours")
        self.mail(t, p.at + P(0, -1.1))
