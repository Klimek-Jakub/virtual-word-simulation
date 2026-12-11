from Plant import Plant


class SowThistle(Plant):
    def __init__(self, world, x, y):
        super().__init__(world, age = 0, initiative=0, strength=0, x=x, y=y)
    def getSpecies(self):
        return "SowThistle"

    def cloneOrganism(self, x, y):
        return SowThistle(self.world, x, y)

    def action(self):
        attempts_to_sow = 3
        for i in range (attempts_to_sow):
            super().action()