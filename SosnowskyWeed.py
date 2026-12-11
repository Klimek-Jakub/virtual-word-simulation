from Plant import Plant


class SosnowskyWeed(Plant):
    def __init__(self, world, x, y):
        super().__init__(world, age = 0, initiative=0, strength=10, x=x, y=y)
    def getSpecies(self):
        return "SosnowskyWeed"

    def cloneOrganism(self, x, y):
        return SosnowskyWeed(self.world, x, y)

    def isPoisonous(self):
        return True

    def action(self):
        super().action()
        next_doors = self.world.list_of_neighborhoods(self.x, self.y)

        for field in next_doors:
            victim = self.world.getOrganism(field)
            if victim is not None and victim.isAnimal() and victim.getSpecies() != "CyberSheep":

                self.world.remove_organism(victim)
                self.world.addMessage(victim.getSpecies() + "has been slain by Hog aura")




