# Manager des fights 
import time

class Combat:

    def __init__(self, joueur1, joueur2):
        self.j1 = joueur1
        self.j2 = joueur2
        self.tour_actuel = 1

    def tour(self):
        attaquant = self.j1 if self.tour_actuel == 1 else self.j2
        cible = self.j2 if self.tour_actuel == 1 else self.j1

        attaquant.afficher()

        attaquant.attaquer(cible)

        if cible.vie <= 0:
            time.sleep(8)
            texte = f"\n 💀 {cible.nom} est vaincu !💀"
            for lettre in texte:
                print(lettre, end='', flush=True)
                time.sleep(0.07)
            print()

            time.sleep(8)
            texte = f"\n 👑 {attaquant.nom} est la meilleure !👑"
            for lettre in texte:
                print(lettre, end='', flush=True)
                time.sleep(0.07)
            print()

            if attaquant == self.j1:
                print("\n J'ai gagné donc 20/20 aller bye, jvais sur Valorant !!\n")

            return False

        self.tour_actuel = 2 if self.tour_actuel == 1 else 1
        return True

    def lancer(self):
        print("Bagarre Bagarre !")
        time.sleep(3)
        print("C'est qui la plus forte ?")
        time.sleep(3)

        actif = True
        while actif:
            actif = self.tour()
