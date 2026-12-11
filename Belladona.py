from Plant import Plant


class Belladonna(Plant):
    def __init__(self, world, x, y):
        super().__init__(world, age = 0, initiative=0, strength=0, x=x, y=y)
    def getSpecies(self):
        return "Belladonna"

    def cloneOrganism(self, x, y):
        return Belladonna(self.world, x, y)

    def isPoisonous(self):
        return True