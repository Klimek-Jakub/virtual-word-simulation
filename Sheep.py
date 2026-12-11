from Animal import Animal


class Sheep(Animal):
    def __init__(self, world, x, y, age=0):
        super().__init__(world, age, initiative=4, strength=4, x=x, y=y)
    def getSpecies(self):
        return "Sheep"
    def cloneOrganism(self, x, y):
        return Sheep(self.world, x, y)