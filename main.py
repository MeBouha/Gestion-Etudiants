from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue")


if __name__ == "__main__":
    etudiant = Etudiant("Dupont", "Jean", 1)
    note = Note("Mathématiques", 15.5)

    print(etudiant)
    print(note)
    afficher_message()
