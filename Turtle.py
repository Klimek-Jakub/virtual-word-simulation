import random

from Animal import Animal
from Point import Point


class Turtle(Animal):
    def __init__(self, world, x, y, age=0):
        super().__init__(world, age, initiative=1, strength=2, x=x, y=y)

    def getSpecies(self):
        return "Turtle"

    def cloneOrganism(self, x, y):
        return Turtle(self.world, x, y)

    def repel_the_attack(self, attacker):
        max_to_repel = 5
        if attacker.strength < max_to_repel:
            return True
        else:
            return False
    def action(self):
        rand = random.randint(0 , 3)
        if rand == 1:
            super().action()
        else:
            return