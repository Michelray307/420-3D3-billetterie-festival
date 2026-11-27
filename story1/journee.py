class Journee:
    def __init__(self, nom, spectacles=None):
        self.nom = nom
        self.spectacles = spectacles if spectacles is not None else []