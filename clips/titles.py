"""Les neuf cartons de titre."""
from base import *
LOTS = {1: "Comptes", 2: "Brigades", 3: "Ramassages", 4: "Messagerie", 5: "Gamification", 6: "Commerçants", 7: "Carte",
        8: "Back-office", 9: "FAQ"}


class Titre(m.Scene):
    num = 0

    def construct(self):
        g = G(T(f"Lot {self.num}", 32, MUTED), T(LOTS[self.num], 76, INK, bold=True)).arrange(m.DOWN, buff=.3)
        self.play(m.FadeIn(g, shift=m.UP * .2), run_time=.6)
        self.wait(1.4)
        self.play(m.FadeOut(g), run_time=.4)


class Lot1(Titre):
    num = 1


class Lot2(Titre):
    num = 2


class Lot3(Titre):
    num = 3


class Lot4(Titre):
    num = 4


class Lot5(Titre):
    num = 5


class Lot6(Titre):
    num = 6


class Lot7(Titre):
    num = 7


class Lot8(Titre):
    num = 8


class Lot9(Titre):
    num = 9


