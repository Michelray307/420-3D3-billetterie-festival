class Spectacle:
    def __init__(self, nom, scene, heure, categorie, places, prix_base, statut="disponible"):
        self.nom = nom
        self.scene = scene
        self.heure = heure
        self.categorie = categorie
        self.places = places
        self.prix_base = prix_base
        self.statut = statut
        self.journee = None  # Référence optionnelle à la journée associée

    def __repr__(self):
        journee_nom = self.journee.nom if self.journee is not None else "Sans journée"
        return f"{self.nom} ({journee_nom} - {self.heure})"

    def __eq__(self, other):
        return isinstance(other, Spectacle) and self.nom == other.nom and self.heure == other.heure
