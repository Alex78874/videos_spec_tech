from base import *
class UC_T_1(Clip):
    uc="T"; titre="t"
    def story(self):
        a=self.actor("Léa"); t=self.table("users",[("a",2),("b",2)],[["x","y"]]); self.cap("Oui"); self.change(t,0,1,"z"); self.add_row(t,["q","r"])
        self.wipe(t); self.cap("Non")
