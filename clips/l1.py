"""Lot 1 : comptes (17 cas)."""
from rec import *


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


# ---- données d'exemple : colonnes réelles, valeurs inventées
J = "2026-12-08 "
LEA = {"id_users": "42b0…", "email": "lea@mail.fr", "password_hash": "$scrypt$a91…", "first_name": "Léa",
       "last_name": "Martin", "status": "active", "failed_login_count": "0", "email_verified_at": J + "10:04",
       "is_adult": "true", "xp_total": "0", "created_at": J + "10:08",
       "#id_roles": "3 (volunteer)", "#id_districts": "9c4d… (Endoume)"}
ALEX = {"id_users": "e07a…", "email": "alex@cmc.fr", "password_hash": "$scrypt$7d2…", "first_name": "Alex",
        "status": "active", "failed_login_count": "0", "#id_roles": "2 (admin)"}
TEL = {"id_devices": "7f3a…", "platform": "android", "app_kind": "mobile", "token_hash": "c91e…",
       "push_token": "fcm:a1…", "created_at": "2026-11-02", "last_used_at": "2026-12-08", "#id_users": "42b0… (Léa)"}
TAB = {**TEL, "id_devices": "b81d…", "platform": "ios", "token_hash": "05fd…", "push_token": "apn:e7…",
       "created_at": "2026-11-20"}
WEB = {"id_devices": "d50c…", "platform": "web", "app_kind": "back_office", "token_hash": "3be8…",
       "created_at": J + "09:00", "last_used_at": J + "09:00", "expires_at": "2026-12-09 09:00",
       "#id_users": "e07a… (Alex)"}
WEB2 = {**WEB, "id_devices": "91fb…", "token_hash": "a70d…"}


def sub(d, cols):
    return {k: d[k] for k in cols if k in d}


def log(action, entity, **kw):
    return {"id_audit_logs": "f1a6…", "action": action, "entity_type": entity, "entity_id": "e07a…",
            "created_at": J + "09:00", "#id_users": "e07a… (Alex)", **kw}


class UC_CPT_01(RClip):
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
        self.cap("Le système lui envoie un code", "C")
        t = self.rec("verification_tokens", [None], cw=2.8, size=23)
        self.fill(t, {"id_verification_tokens": "81c2…", "email": "lea@mail.fr", "purpose": "registration",
                      "token_hash": "6ab0…", "created_at": "10:00", "expires_at": "10:15", "attempt_count": "0"}, p,
                  label="code")
        self.blank(p)
        self.mail(P(0, 0), p)
        self.cap("Léa saisit le code", "U")
        self.line(p, "482 157", INK, True, 40)
        self.set(t, "used_at", "10:04", src=p, label="482 157")
        self.gone(t)
        self.blank(p)
        self.cap("Léa complète les trois étapes suivantes")
        self.line(p, bar(2))
        self.line(p, case("Majeure"))
        self.line(p, case("Consignes"))
        self.rewrite(p, 0, bar(4))
        self.line(p, case("Charte"))
        self.button(p, "Créer")
        self.tap(p)
        self.cap("Le système crée son compte", "C")
        cols = ("id_users", "email", "password_hash", "first_name", "last_name", "status", "email_verified_at",
                "is_adult", "#id_roles", "#id_districts")
        t = self.rec("users", [None], cols=cols, cw=3.6)
        self.fill(t, sub(LEA, cols), p, label="Léa")
        self.wipe()
        self.cap("Il garde chaque accord de Léa", "C")
        k = {"id_consents": "a1…", "kind": "terms_of_use", "value_": "true", "channel": "mobile",
             "given_at": J + "10:08", "#id_users": "42b0… (Léa)", "#id_legal_document_versions": "c4… (v3)"}
        t = self.rec("consents", [None, None], "M", cw=3.15, size=21)
        self.fill(t, k)
        self.fill(t, {**k, "id_consents": "b2…", "kind": "safety_guidelines", "#id_legal_document_versions": "d9… (v2)"}, j=1)
        self.wipe()
        self.actor("Tom", role="16 ans")
        t = self.rec("users", [None], cols=("id_users", "email", "first_name", "is_adult", "adult_checked_at"), cw=2.6)
        self.cap("Tom est mineur, il ne s'inscrit pas", "X")
        self.bounce(t, "is_adult", "16 ans")


class UC_CPT_02(RClip):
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
        cols = ("id_users", "email", "password_hash", "status", "failed_login_count", "locked_until", "#id_roles")
        self.cap("Le système vérifie son compte", "R")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.glow(t, "email", "password_hash", "status", "#id_roles")
        self.gone(t)
        self.cap("Il ouvre une session sans expiration", "C")
        t = self.rec("devices", [None], cw=3.0)
        self.fill(t, {**TEL, "created_at": "2026-12-08"}, p, label="session")
        self.glow(t, "expires_at", color=C)
        self.wipe()
        self.actor("Léa")
        cols = ("id_users", "email", "status", "failed_login_count", "locked_until")
        t = self.rec("users", [sub(LEA, cols)], cols=cols, cw=2.6, size=24)
        self.cap("Cinq erreurs bloquent le compte", "X")
        i = t.cols.index("failed_login_count")
        self.play(m.FadeIn(t.band("failed_login_count", 0, X)), run_time=.3)
        tok = pill("faux", X, 26).move_to(P(t.x - 1.3, t.y(i)))
        self.play(m.FadeIn(tok), run_time=.2)
        for n in range(1, 6):
            old, new = t.vals[i][0], t.val(i, 0, str(n))
            t.vals[i][0] = new
            self.play(tok.animate.move_to(P(t.x - tok.width / 2 - .1, t.y(i))), run_time=.22)
            self.play(tok.animate.move_to(P(t.x - 1.3, t.y(i))), m.FadeOut(old), m.FadeIn(new), run_time=.3)
        self.play(m.FadeOut(tok), run_time=.2)
        self.set(t, "status", "locked", color=X)
        self.set(t, "locked_until", "+ 15 min", color=X)


class UC_CPT_08(RClip):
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
        t = self.rec("verification_tokens", [None], cw=2.8, size=23)
        lien = {"id_verification_tokens": "93d1…", "email": "lea@mail.fr", "purpose": "password_reset",
                "token_hash": "e20f…", "created_at": "14:00", "expires_at": "14:30", "attempt_count": "0",
                "#id_users": "42b0… (Léa)"}
        self.fill(t, lien, p, label="lien")
        self.blank(p)
        self.mail(P(0, 0), p)
        self.gone(t)
        self.cap("Léa choisit un nouveau mot de passe", "U")
        self.line(p, "Nouveau")
        self.line(p, pw(C))
        cols = ("id_users", "email", "password_hash", "status", "failed_login_count", "locked_until")
        t = self.rec("users", [{**sub(LEA, cols), "status": "locked", "failed_login_count": "5",
                                "locked_until": "14:10"}], cols=cols)
        self.set(t, "password_hash", "$scrypt$f48…", src=p, label="nouveau")
        self.cap("Son compte se débloque", "U")
        self.set(t, "status", "active")
        self.set(t, "failed_login_count", "0")
        self.set(t, "locked_until", "NULL")
        self.wipe()
        self.cap("Toutes ses sessions se ferment", "U")
        t = self.rec("devices", [TEL, TAB], "M", cw=3.2)
        self.set(t, "revoked_at", "2026-12-08", 0)
        self.set(t, "revoked_at", "2026-12-08", 1)
        self.wipe()
        self.actor("Léa")
        cols = ("email", "purpose", "expires_at", "used_at")
        t = self.rec("verification_tokens", [{**sub(lien, cols), "used_at": "14:05"}], cols=cols)
        self.cap("Le lien ne sert qu'une fois", "X")
        self.bounce(t, "used_at", "lien")


class UC_CPT_09(RClip):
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
        self.wipe()
        t = self.rec("devices", [TEL, TAB], "M", cw=3.2)
        self.cap("Chaque téléphone a son enregistrement", "R")
        self.wait(1)
        self.cap("Le serveur révoque la première session", "U")
        self.set(t, "revoked_at", "2026-12-08")
        self.cap("Le jeton de notification reste")
        self.glow(t, "push_token", color=C)
        self.cap("L'autre téléphone reste connecté")
        self.play(m.FadeIn(box(t.cw, t.h, C, C, 0, .04, .28).move_to(P(t.vx(1) + t.cw / 2, t.yc("revoked_at")))), run_time=.4)
        self.wait(.6)
        self.wipe()
        p = self.device("phone", "M")
        self.line(p, "Bienvenue", GREY)
        self.cap("Ses bilans non envoyés restent dessus")
        d = G(doc(SQL, 1.2), T("bilan", 28, SQL, bold=True)).arrange(m.DOWN, buff=.2).move_to(p.at + P(0, -.5))
        self.play(m.FadeIn(d, scale=.6), run_time=.5)


class UC_CPT_17(RClip):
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
        t = self.rec("devices", [None], cw=3.6)
        self.fill(t, WEB, w, label="session")
        self.glow(t, "created_at", "expires_at", color=C)
        self.gone(t)
        self.cap("Il note chaque connexion au journal", "C")
        t = self.rec("audit_logs", [None], cw=3.6, size=25)
        self.fill(t, log("login", "session", entity_id="d50c…"), w, label="trace")
        self.wipe()
        self.actor("Léa")
        cols = ("id_users", "email", "status", "#id_roles")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.cap("Léa n'est pas de l'équipe", "X")
        self.bounce(t, "#id_roles", "Léa")


class UC_CPT_18(RClip):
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
        t = self.rec("verification_tokens", [None], cw=2.6, size=21)
        self.fill(t, {"id_verification_tokens": "c7e4…", "email": "alex@cmc.fr", "purpose": "password_reset",
                      "token_hash": "58bb…", "created_at": "09:30", "expires_at": "10:00", "attempt_count": "0",
                      "#id_users": "e07a… (Alex)"}, w, label="lien")
        self.blank(w)
        self.mail(P(0, 0), w)
        self.wipe()
        a = self.actor("Alex")
        self.cap("Alex remplace son mot de passe", "U")
        cols = ("id_users", "email", "password_hash", "failed_login_count", "locked_until", "#id_roles")
        t = self.rec("users", [sub(ALEX, cols)], cols=cols)
        self.set(t, "password_hash", "$scrypt$c03…", src=a, label="nouveau")
        self.wipe()
        self.cap("Ses sessions du back-office se ferment", "U")
        t = self.rec("devices", [WEB, WEB2], "M", cw=3.6)
        self.set(t, "revoked_at", J + "09:40", 0)
        self.set(t, "revoked_at", J + "09:40", 1)
        self.wipe()
        a = self.actor("Alex")
        self.cap("Le journal et un e-mail en témoignent", "C")
        t = self.rec("audit_logs", [None], cw=3.6, size=25)
        self.fill(t, log("password_reset", "user", created_at=J + "09:40"), a, label="trace")
        self.mail(P(0, .2), a)
        self.wipe()
        self.actor("Léa")
        cols = ("id_users", "email", "status", "#id_roles")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.cap("Léa, bénévole, ne reçoit aucun e-mail", "X")
        self.bounce(t, "#id_roles", "lien")


class UC_CPT_19(RClip):
    uc, titre, api = "UC-CPT-19", "Se déconnecter du back-office", "POST /back-office/session/logout"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex quitte le back-office")
        self.line(w, "Tableau de bord")
        self.button(w, "Se déconnecter", D)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.rec("devices", [WEB], cw=3.6)
        self.cap("Le système ferme sa session", "U")
        self.set(t, "revoked_at", J + "17:30", src=w, label="fermer")
        self.gone(t)
        self.blank(w)
        self.line(w, "Connexion", GREY)
        self.cap("Le journal note la déconnexion", "C")
        t = self.rec("audit_logs", [None], cw=3.6, size=25)
        self.fill(t, log("logout", "session", entity_id="d50c…", created_at=J + "17:30"), w, label="trace")
        self.wipe()
        c = P(-3.9, .3)
        f = G(m.Circle(radius=1.3, color=INK, stroke_width=8),
              *[m.Line(P(0, 1.05), P(0, 1.2), color=MUTED, stroke_width=5).rotate(-m.TAU * i / 12, about_point=P(0, 0))
                for i in range(12)]).move_to(c)
        h = m.Line(c, c + P(0, .6), color=INK, stroke_width=9)
        n = m.Line(c, c + P(0, .95), color=R, stroke_width=6)
        lab = T("24 h", 34, INK, bold=True).move_to(P(-3.9, -1.5))
        self.play(*[m.FadeIn(x) for x in (f, h, n, lab)], run_time=.4)
        t = self.rec("devices", [WEB], cw=3.6)
        self.cap("Après 24 h, la session expire seule")
        self.play(m.Rotate(n, -2 * m.TAU, about_point=c), m.Rotate(h, -2 * m.TAU / 12, about_point=c), run_time=1.8,
                  rate_func=m.linear)
        self.glow(t, "expires_at", color=X)


class UC_CPT_20(RClip):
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
        cols = ("id_users", "email", "password_hash", "status", "failed_login_count", "#id_roles")
        t = self.rec("users", [sub(ALEX, cols)], cols=cols)
        self.set(t, "password_hash", "$scrypt$c03…", src=w, label="nouveau")
        self.blank(w)
        self.mail(P(0, 0), w)
        self.gone(t)
        self.cap("Le journal note le changement", "C")
        t = self.rec("audit_logs", [None], cw=3.6, size=25)
        self.fill(t, log("password_changed", "user"), w, label="trace")
        self.wipe()
        self.cap("Alex garde seulement cette session", "U")
        t = self.rec("devices", [WEB, WEB2], "M", cw=3.6)
        self.glow(t, "id_devices", color=C)
        self.set(t, "revoked_at", J + "09:10", 1)
        self.wipe()
        self.actor("Alex")
        cols = ("id_users", "email", "password_hash")
        t = self.rec("users", [sub(ALEX, cols)], cols=cols)
        self.cap("Alex se trompe de mot de passe actuel", "X")
        self.bounce(t, "password_hash", "faux")


class UC_CPT_03(RClip):
    uc, titre, api = "UC-CPT-03", "Accueil du bénévole après inscription", "POST /me/onboarding/completion"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa découvre son accueil")
        self.line(p, "Bienvenue", C, True)
        self.line(p, "1 200 kg", INK, True, 40)
        self.slide(p, "L", a)
        self.cap("Un bilan validé nourrit le compteur", "R")
        r = {"id_reports": "3d7c…", "submitted_at": "2026-12-06", "bag_count": "10", "average_bag_weight_kg": "8.00",
             "status": "validated", "is_entered_by_admin": "false", "reviewed_at": "2026-12-07",
             "#id_cleanups": "71e5…", "#id_users": "08fa… (Sam)"}
        t = self.rec("reports", [r], cols=tuple(r))
        self.glow(t, "bag_count", "average_bag_weight_kg", "status")
        self.rewrite(p, 1, "1 280 kg", C, True, 40)
        self.wait(.5)
        self.gone(t)
        self.cap("Le quartier de Léa suggère une brigade", "R")
        b = {"id_brigades": "5e90…", "type": "green", "name": "Endoume", "status": "active", "founded_on": "2024-03-12",
             "#id_districts": "9c4d… (Endoume)", "#id_users": "e07a… (Alex)"}
        t = self.rec("brigades", [b], cols=tuple(b))
        self.glow(t, "status", "#id_districts")
        self.line(p, "Rejoindre")
        self.line(p, "Endoume", R, True)
        self.gone(t)
        self.cap("Léa a vu l'accueil", "U")
        cols = ("id_users", "email", "first_name", "last_name", "status", "onboarding_seen_at", "xp_total",
                "#id_roles", "#id_districts")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.set(t, "onboarding_seen_at", J + "10:12", src=p, label="vu")


class UC_CPT_10(RClip):
    uc, titre, api = "UC-CPT-10", "Découvrir l'application sans compte", "GET /presentation"

    def story(self):
        a = self.actor("Léa", role="visiteuse")
        p = self.device()
        self.cap("Léa ouvre l'application sans compte")
        self.slide(p, "L", a)
        self.cap("Elle lit la présentation de l'association", "R")
        t = self.rec("settings", [{"id_settings": "4", "setting_key": "presentation", "value_": "Nous nettoyons…",
                                   "updated_at": "2026-10-01", "#id_users": "e07a… (Alex)"}])
        self.glow(t, "value_")
        self.line(p, "Qui on est", C, True)
        self.line(p, G(*[box(1.9, .12, LINE, LINE, 0, .05) for _ in range(3)]).arrange(m.DOWN, buff=.1))
        self.gone(t)
        self.cap("Elle voit le total ramassé", "R")
        t = self.rec("historical_counters", [{"id_historical_counters": "1", "waste_kg": "5600.00", "outings_count": "528",
                                              "youth_sensitized": "3000", "effective_date": "2026-09-01",
                                              "#id_users": "e07a…"}], size=24)
        self.glow(t, "waste_kg")
        self.line(p, "5 600 kg", C, True, 36)
        self.wipe()
        a = self.actor("Léa", role="visiteuse")
        p = self.device()
        self.line(p, "Qui on est", C, True)
        self.line(p, cadenas("Sorties"))
        self.line(p, cadenas("Brigades"))
        self.button(p, "S'inscrire")
        self.cap("Sans compte, le reste est fermé", "X")
        self.refuse(a, p, "Sorties")


class UC_CPT_11(RClip):
    uc, titre, api = "UC-CPT-11", "Contrôler l'accès selon le rôle", "toutes les opérations"

    def story(self):
        self.actor("Sam")
        self.cap("Sam ouvre sa brigade", "R")
        t = self.rec("users_brigades_lead_brigade", [{"#id_users": "08fa… (Sam)", "#id_brigades": "5e90… (Endoume)",
                                                      "assigned_at": "2026-01-15"}], size=22)
        self.cap("Le serveur vérifie son rattachement", "R")
        self.glow(t, "#id_users", "#id_brigades", color=C)
        self.gone(t)
        self.cap("La brigade d'Inès lui reste fermée", "X")
        t = self.rec("users_brigades_lead_brigade", [{"#id_users": "d31c… (Inès)", "#id_brigades": "c80b… (Vauban)",
                                                      "assigned_at": "2026-02-03"}], size=22)
        self.play(m.FadeIn(t.band("#id_users", 0, X, .22)), run_time=.3)
        k = G(cross(X, .24, 10), pill("Vauban", X, 26)).arrange(m.RIGHT, buff=.3).move_to(P(t.x + t.w / 2, -2))
        self.play(m.FadeIn(k, scale=1.3), run_time=.4)
        self.wait(.6)
        self.wipe()
        a = self.actor("Sam")
        self.cap("Le journal note le refus", "C")
        t = self.rec("audit_logs", [None], cw=3.8, size=25)
        self.fill(t, {"id_audit_logs": "0c5d…", "action": "access_denied", "entity_type": "brigade",
                      "entity_id": "c80b… (Vauban)", "reason": "hors rattachement", "created_at": J + "11:20",
                      "#id_users": "08fa… (Sam)"}, a, label="trace")
        self.wipe()
        self.actor("Alex")
        cols = ("id_users", "email", "status", "#id_roles")
        t = self.rec("users", [sub(ALEX, cols)], cols=cols)
        self.cap("Alex n'entre pas dans l'application", "X")
        self.bounce(t, "#id_roles", "Alex")


class UC_CPT_06(RClip):
    uc, titre, api = "UC-CPT-06", "Chartes et CGU", "POST /charters/{version}/acceptance"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa découvre une nouvelle charte", "R")
        self.line(p, "Charte v2", INK, True)
        self.line(p, "Plus tard", GREY)
        self.button(p, "J'accepte")
        self.slide(p, "L", a)
        t = self.rec("legal_document_versions", [{"id_legal_document_versions": "e2…", "type": "ethics_charter",
                     "title": "Charte", "version_number": "2", "is_major": "true", "change_summary": "Sécurité…",
                     "content": "Texte…", "published_at": "2026-12-08", "#id_users": "e07a…"}], size=22)
        self.glow(t, "version_number", "published_at")
        self.gone(t)
        self.cap("« Plus tard » ne bloque rien")
        self.blank(p)
        self.line(p, "Accueil", C, True)
        self.cap("L'écran revient, Léa accepte", "C")
        self.blank(p)
        self.line(p, "Charte v2", INK, True)
        self.button(p, "J'accepte")
        self.tap(p)
        self.wipe()
        self.cap("Le nouvel accord s'ajoute à l'ancien", "C")
        k = {"id_consents": "a1…", "kind": "ethics_charter", "value_": "true", "channel": "mobile",
             "given_at": "2026-03-03", "#id_users": "42b0… (Léa)", "#id_legal_document_versions": "d1… (v1)"}
        t = self.rec("consents", [k, None], "M", cw=3.2, size=23)
        self.fill(t, {**k, "id_consents": "f7…", "given_at": "2026-12-08", "#id_legal_document_versions": "e2… (v2)"}, j=1)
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


class UC_CPT_13(RClip):
    uc, titre, api = "UC-CPT-13", "Exporter mes données personnelles", "POST /me/data-exports"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa demande ses données", "C")
        self.line(p, "Mon compte", INK, True)
        self.button(p, "Exporter")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.rec("data_export_requests", [None], size=23, cw=3.0)
        x = {"id_data_export_requests": "64aa…", "status": "pending", "requested_at": "2026-12-08", "#id_users": "42b0… (Léa)"}
        self.fill(t, x, p, label="export")
        self.wipe()
        d = G(doc(INK, 2.4), T("CSV", 30, C, bold=True)).arrange(m.DOWN, buff=.2).move_to(P(0, .1))
        self.play(m.FadeIn(d), run_time=.4)
        self.cap("Le système rassemble tout", "R")
        ks = [T(s, 28, R, mono=True, bold=True).move_to(P(px, y)) for s, px, y in (
            ("users", -4, 1.4), ("consents", 4, 1.4), ("reports", -4.4, .1), ("point_operations", 4, .1),
            ("transactions", -4, -1.2), ("messages", 4, -1.2))]
        self.play(m.LaggedStart(*[m.FadeIn(k, scale=.6) for k in ks], lag_ratio=.2), run_time=1.2)
        self.wait(.6)
        self.play(m.LaggedStart(*[k.animate(path_arc=.5).move_to(d[0].get_center()).scale(.2).set_opacity(0) for k in ks],
                                lag_ratio=.15), run_time=1.8)
        self.wipe()
        a = self.actor("Léa")
        t = self.rec("data_export_requests", [x], size=22, cw=2.8)
        self.cap("Léa reçoit un lien valable 24 h", "U")
        self.set(t, "status", "ready")
        self.set(t, "file_url", "https://…")
        self.set(t, "download_token_hash", "be19…")
        self.set(t, "expires_at", "2026-12-09")
        self.mail(P(0, 0), a)
        self.cap("Léa télécharge son fichier", "U")
        self.set(t, "downloaded_at", "2026-12-08")
        self.wipe()
        self.actor("Léa")
        cols = ("status", "file_url", "expires_at", "downloaded_at")
        t = self.rec("data_export_requests", [{"status": "ready", "file_url": "https://…", "expires_at": "2026-12-09",
                                               "downloaded_at": "2026-12-08"}], cols=cols)
        self.cap("Le lien ne sert qu'une fois", "X")
        self.bounce(t, "downloaded_at", "lien")


class UC_CPT_14(RClip):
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
        cols = ("id_users", "email", "password_hash", "first_name", "last_name", "photo_url", "anonymized_at",
                "#id_roles", "#id_districts")
        t = self.rec("users", [{**sub(LEA, cols), "photo_url": "https://…"}], cols=cols)
        self.cap("Le système vide ses données personnelles", "D")
        out, new = [], []
        for c in ("email", "password_hash", "first_name", "last_name", "photo_url", "#id_districts"):
            i = t.cols.index(c)
            out += [m.FadeIn(t.band(c, 0, D)), m.FadeOut(t.vals[i][0], shift=m.RIGHT * .3)]
            t.vals[i][0] = t.val(i, 0, "NULL")
            new.append(t.vals[i][0])
        self.play(*out, run_time=.7)
        self.play(*[m.FadeIn(x) for x in new], run_time=.4)
        self.wait(.8)
        self.cap("Il date l'effacement", "U")
        self.set(t, "anonymized_at", J + "16:00")
        self.blank(p)
        self.line(p, "Bienvenue", GREY)
        self.gone(t)
        self.cap("Ses sessions se ferment", "U")
        t = self.rec("devices", [TEL], cw=3.0)
        self.set(t, "revoked_at", "2026-12-08")
        self.wipe()
        self.cap("Ses bilans restent, sans son nom", "R")
        r = {"id_reports": "aa41…", "bag_count": "10", "average_bag_weight_kg": "8.00", "status": "validated",
             "#id_users": "42b0…"}
        t = self.rec("reports", [r], "L", cols=tuple(r), size=22)
        cols = ("id_users", "email", "first_name", "last_name", "anonymized_at")
        u = self.rec("users", [{"id_users": "42b0…", "anonymized_at": "2026-12-08"}], "R", cols=cols, size=22)
        self.play(m.Create(m.Line(P(t.x + t.w + .05, t.yc("#id_users")), P(u.x - .05, u.yc("id_users")), color=R,
                                  stroke_width=5)), run_time=.5)
        self.glow(u, "email", "first_name", "last_name", color=D)
        self.wipe()
        self.icon(clock(INK), "3 ans sans connexion", "L", 3).shift(P(-.6, 0))
        cols = ("id_users", "email", "last_login_at", "inactivity_warning_sent_at", "anonymized_at")
        t = self.rec("users", [{"id_users": "c19e…", "email": "tom@mail.fr", "last_login_at": "2023-12-01"}], cols=cols, size=22)
        self.cap("Tom est prévenu 30 jours avant", "U")
        self.set(t, "inactivity_warning_sent_at", "2026-11-01")
        self.cap("Son compte inactif se vide", "D")
        self.set(t, "email", "NULL", color=D)
        self.set(t, "anonymized_at", "2026-12-01", color=D)
        self.wipe()
        self.actor("Léa")
        cols = ("id_users", "email", "password_hash")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.cap("Léa se trompe de mot de passe", "X")
        self.bounce(t, "password_hash", "faux")


class UC_CPT_15(RClip):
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
        cols = ("id_users", "email", "first_name", "last_name", "photo_url", "status", "email_verified_at", "#id_roles",
                "#id_districts")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.set(t, "#id_districts", "1b7f… (Vauban)", src=p, label="Vauban")
        self.gone(t)
        self.cap("Léa demande une nouvelle adresse", "C")
        self.rewrite(p, 2, "lea@neuf.fr", U, True)
        v = self.rec("verification_tokens", [None], cw=2.8, size=23)
        self.fill(v, {"id_verification_tokens": "27b8…", "email": "lea@neuf.fr", "purpose": "email_change",
                      "token_hash": "d4c1…", "created_at": "18:00", "expires_at": "18:15", "attempt_count": "0",
                      "#id_users": "42b0… (Léa)"}, p, label="code")
        self.cap("Léa saisit le code reçu", "U")
        self.gone(p.btn)
        p.btn = None
        self.line(p, "731 204", R, True)
        self.set(v, "used_at", "18:03", src=p, label="731 204")
        self.gone(v)
        self.cap("Le système remplace son adresse", "U")
        t = self.rec("users", [{**sub(LEA, cols), "#id_districts": "1b7f… (Vauban)"}], cols=cols, cw=3.6)
        self.set(t, "email", "lea@neuf.fr")
        self.set(t, "email_verified_at", J + "18:03")
        self.gone(p)
        self.cap("L'ancienne adresse est prévenue")
        o = self.icon(envelope(GREY), "lea@mail.fr", "L", 2.2)
        self.mail(P(0, 0), o[0])
        self.wipe()
        self.actor("Léa")
        cols = ("id_users", "email", "first_name")
        t = self.rec("users", [{"id_users": "08fa…", "email": "sam@mail.fr", "first_name": "Sam"}], cols=cols)
        self.cap("L'adresse de Sam est déjà prise", "X")
        self.bounce(t, "email", "sam@mail.fr")


class UC_CPT_16(RClip):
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
        cols = ("id_users", "email", "password_hash", "first_name", "status", "failed_login_count", "locked_until")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.set(t, "password_hash", "$scrypt$f48…", src=p, label="nouveau")
        self.blank(p)
        self.cap("Léa reçoit un e-mail de sécurité")
        self.mail(P(0, 0), p)
        self.wipe()
        ps = [phone(2.8).move_to(P(x, .4)) for x in (-3, 3)]
        ok = [check(C, .4, 12).move_to(x) for x in ps]
        lb = [T(s, 28, MUTED).move_to(P(x, -1.4)) for s, x in (("ce téléphone", -3), ("tablette", 3))]
        self.play(*[m.FadeIn(x) for x in ps + ok + lb], run_time=.5)
        self.cap("Ses autres appareils se déconnectent", "U")
        self.play(m.FadeOut(ok[1]), ps[1][1].animate.set_fill("#CFCAC2"), m.FadeIn(verrou(.8).move_to(ps[1])), run_time=.6)
        self.wait(.5)
        self.wipe()
        self.cap("Le serveur révoque la tablette", "U")
        t = self.rec("devices", [TEL, TAB], "M", cw=3.2)
        self.glow(t, "id_devices", color=C)
        self.set(t, "revoked_at", "2026-12-08", 1)
        self.wipe()
        self.actor("Léa")
        cols = ("id_users", "email", "password_hash")
        t = self.rec("users", [sub(LEA, cols)], cols=cols)
        self.cap("Léa ne peut pas garder le même", "X")
        self.bounce(t, "password_hash", "le même")


class UC_CPT_07(RClip):
    uc, titre, api = "UC-CPT-07", "Gérer mes notifications", "PUT /me/notification-preferences"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa règle ses notifications", "R")
        for s in ("Sorties", "Rappels", "Badges"):
            self.line(p, inter(s))
        self.slide(p, "L", a)
        t = self.rec("notification_types", [{"id_notification_types": "2", "code": "cleanup_reminder", "label": "Rappels"}], size=23)
        self.glow(t, "code", "label")
        self.gone(t)
        self.cap("Léa coupe les rappels", "U")
        self.rewrite(p, 1, inter("Rappels", False))
        t = self.rec("users_notification_types", [{"#id_users": "42b0… (Léa)", "#id_notification_types": "2 (Rappels)",
                                                   "is_enabled": "true"}], size=23)
        self.set(t, "is_enabled", "false", src=p, label="couper")
        self.cap("Les rappels ne partent plus")
        b = bell(GREY, 1.8).move_to(P(t.x + t.w / 2, -1.2))
        self.play(m.FadeIn(b, scale=.6), run_time=.3)
        c = cross(X, .35, 11).move_to(b)
        self.play(m.FadeIn(c, scale=1.6), run_time=.4)
        self.wait(.6)
        self.play(m.FadeOut(b), m.FadeOut(c), run_time=.3)
        self.cap("Les e-mails de sécurité arrivent toujours")
        self.mail(P(2, -1.2), p.at + P(0, -1.1))
