from strategie import strategieTri

class TriCategorieMusicale(strategieTri):
    def trier(self, spectacles):
        return sorted(spectacles, key=lambda spectacle: spectacle.categorie_musicale)