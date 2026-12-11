import random
from abc import ABC
from Point import Point
from Organism import Organism

class Plant(Organism , ABC):
    def __init__(self,world , age , initiative , strength , x , y):
        super().__init__(world, age, initiative, strength, x, y)
    def isAnimal(self):
        return False
    def action(self):
        rand = random.random()
        if rand < 0.05:
            free_place = self.world.isPositionIsEmpty(self.x, self.y)
            if free_place is not None:
                new_plant = self.cloneOrganism(free_place.x , free_place.y)
                self.world.addOrganism(new_plant)
                self.world.addMessage(new_plant.getSpecies() + " has appeared on the grid")
    def collision(self, victim):
        pass
