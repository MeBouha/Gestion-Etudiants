class Etudiant:
    def __init__(self, nom, prenom, id):
        self.nom = nom
        self.prenom = prenom
        self.id = id

    def __str__(self):
        return f"{self.prenom} {self.nom} (id: {self.id})"


etudiants = []


def ajouter_etudiant(etudiant):
    etudiants.append(etudiant)


def supprimer_etudiant(id):
    for etudiant in etudiants:
        if etudiant.id == id:
            etudiants.remove(etudiant)
            return True
    return False


def afficher_etudiants():
    for etudiant in etudiants:
        print(etudiant)
