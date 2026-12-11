

from Animal import Animal



class Wolf(Animal):
    def __init__(self, world, x, y, age=0):
        super().__init__(world, age, initiative=5, strength=9, x=x, y=y)
    def getSpecies(self):
        return "Wolf"
    def cloneOrganism(self, x, y):
        return Wolf(self.world, x, y)