class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

    def __str__(self):
        return f"{self.matiere}: {self.valeur}"


notes = []


def ajouter_note(note):
    notes.append(note)


def afficher_notes():
    for note in notes:
        print(note)
