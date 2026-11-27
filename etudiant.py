class Etudiant:
    def __init__(self, nom, prenom, id):
        self.nom = nom
        self.prenom = prenom
        self.id = id

    def __str__(self):
        return f"{self.prenom} {self.nom} (id: {self.id})"
