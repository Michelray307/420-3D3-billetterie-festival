from strategie import strategieTri

class triJour(strategieTri):
    def trier(self, spectacles):
        return sorted(spectacles, key=lambda spectacle: spectacle.heure)