from abc import ABC, abstractmethod
import random

class Personnage(ABC):
    def __init__(self, nom: str, vie: int, attaque: int, experience: int, degats: int):
        if type(self) is Personnage:
            raise TypeError("La classe Personnage est abstraite")

        self._nom = nom
        self._vie = vie
        self._attaque = attaque
        self._experience = experience
        self._degats = degats

        # self._frappes = {
        #     "Regard qui tue": (self._attaque, 5),
        #     "Ruse Angelique": (self._attaque + 10, 12)
        # }

        self._frappes = []

    @property
    def nom(self):
        return self._nom

            # Ecrire tous les getters et les setters pour chaque propriété avec validation des entrées
            # ?????? le nom ne change pas donc pas de setter
    # @nom.setter
    # def nom(self, value):
    #     if not isinstance(value, str):
    #         raise ValueError("Le nom doit être une str")
    #     self._nom = value

    @property
    def vie(self):
        return self._vie

    # vie = 0 
    @vie.setter
    def vie(self, value):
        if value < 0:
            value = 0
        self._vie = value

    @property
    def attaque(self):
        return self._attaque

    @attaque.setter
    def attaque(self, value):
        if value < 0:
            raise ValueError("L'attaque doit être positive.")
        self._attaque = value

    # expérience = 0
    @property
    def experience(self):
        return self._experience

    @experience.setter
    def experience(self, value):
        if value < 0:
            value = 0
        self._experience = value

    @property
    def degats(self):
        return self._degats

    @degats.setter
    def degats(self, value):
        if value < 0:
            raise ValueError("valeurs positifs.")
        self._degats = value

    # méthodes
    def esquive(self):
        """si le perso esquive."""
        chance = random.randint(1, 100)
        return chance <= 30 # pourcentage

    def attaquer(self, cible):
        """attaque au hasard"""
        # if not self._frappes:
        #     raise ValueError("Aucune attaque définie pour ce personnage.")

        nom_attaque, force, xp_gain = random.choice(self._frappes)

        print(f"{self.nom} utilise {nom_attaque} !")

        if cible.esquive():
            print(f"{cible.nom} esquive l'attaque {nom_attaque} !👾")
        else:
            cible.recoit_degat(self, force)
            self.experience += xp_gain
            print(f" ⬈ XP gagné par {self.nom} : {xp_gain} ⬈ ")


    def recoit_degat(self, adversaire, force):
        """..."""
        self.vie -= force
        print(f"{self._nom} reçoit {force} dégâts de {adversaire.nom}. Elle lui reste {self._vie} PV.")


    @abstractmethod
    def afficher(self):
        """Méthode abstraite"""
        pass
