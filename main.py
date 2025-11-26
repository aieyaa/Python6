from app.classes.combat import Combat
from app.classes.tour import Joueur


def main():
    j1 = Joueur("Aieya, la renarde", 100, 15, 0, 7, tour=1)
    j2 = Joueur("Sorcière", 100, 11, 0, 4, tour=2)

    combat = Combat(j1, j2)
    combat.lancer()


if __name__ == "__main__":
    main()


