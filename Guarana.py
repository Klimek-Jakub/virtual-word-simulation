from Plant import Plant


class Guarana(Plant):
    def __init__(self, world, x, y):
        super().__init__(world, age = 0, initiative=0, strength=0, x=x, y=y)
    def getSpecies(self):
        return "Guarana"

    def cloneOrganism(self, x, y):
        return Guarana(self.world, x, y)

    def givesStrength(self):
        return True

