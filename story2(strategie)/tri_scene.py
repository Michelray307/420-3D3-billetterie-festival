from strategie import strategieTri

class triScene(strategieTri):
    def trier(self, spectacles):
        return sorted(spectacles, key=lambda spectacle: spectacle.scene)