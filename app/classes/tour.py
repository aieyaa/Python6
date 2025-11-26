#Herite de la classe presonange 
#tour en public 
from app.classes.personnage import Personnage

class Joueur(Personnage):

    def __init__(self, nom, vie, attaque, experience, degats, tour):
        super().__init__(nom, vie, attaque, experience, degats)
        self.tour = tour  

        # attaque privée spé au personnage
        # aieya
        if tour == 1:
            self._frappes = [
                ("👀 Regard qui tue 👀", self._attaque, 6),
                ("👼 Ruse Angélique 👼", self._attaque + 8, 10)
            ]
        else:
        # jean-christophe
            self._frappes = [
                ("💥 Flash 💥", self._attaque, 4),
                ("💫 Attaque aux émotions 💫", self._attaque + 12, 12)
            ]

    def afficher(self):
        print(f"\n[{self.nom}] PV:{self.vie} | ATK:{self.attaque} | XP:{self.experience} | Tour:{self.tour}")
        print()

