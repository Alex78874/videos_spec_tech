p='clips/l1.py'; s=open(p,encoding='utf8').read()
s=s.replace('[None, None], "M", cw=3.4, size=23)','[None, None], "M", cw=3.2, size=22)')
s=s.replace('self.rec("audit_logs", [None], cw=3.6)','self.rec("audit_logs", [None], cw=3.6, size=25)').replace('self.rec("audit_logs", [None], cw=3.9)','self.rec("audit_logs", [None], cw=3.8, size=25)')
s=s.replace('cols = ("id_verification_tokens", "purpose", "expires_at", "used_at")','cols = ("email", "purpose", "expires_at", "used_at")').replace('"used_at": "14:05"}], cols=cols, size=22)','"used_at": "14:05"}], cols=cols)')
a='''        self.cap("Le lien ne sert qu'une fois", "X")
        self.bounce(t, "downloaded_at", "lien")'''
assert a in s
s=s.replace(a,'''        self.wipe()
        self.actor("Léa")
        cols = ("status", "file_url", "expires_at", "downloaded_at")
        t = self.rec("data_export_requests", [{"status": "ready", "file_url": "https://…", "expires_at": "2026-12-09",
                                               "downloaded_at": "2026-12-08"}], cols=cols)
        self.cap("Le lien ne sert qu'une fois", "X")
        self.bounce(t, "downloaded_at", "lien")''')
open(p,'w',encoding='utf8',newline='\n').write(s)
p='clips/rec.py'; s=open(p,encoding='utf8').read()
s=s.replace('''    def _fly(self''','''    def _tok(self, label, color, src):
        """Le jeton naît à côté de l'appareil, pas sur son texte."""
        if isinstance(src, Device):
            src = src.body.get_right() + P(pill(label, color, 26).width / 2 + .08, -1.95)
        return super()._tok(label, color, src)

    def _fly(self''')
open(p,'w',encoding='utf8',newline='\n').write(s)
