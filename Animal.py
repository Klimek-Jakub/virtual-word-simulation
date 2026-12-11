import random
from abc import ABC
from Point import Point
from Organism import Organism

class Animal(Organism, ABC):
    def __init__(self, world, age, initiative, strength, x, y):
        super().__init__(world, age, initiative, strength, x, y)

    def isAnimal(self):
        return True

    def move(self):
        if not self.world.isHexagonal:
            while True:
                rand = random.randint(0, 3)
                new_point = Point(self.x, self.y)
                if rand == 0:  # dol
                    new_point.y += 1
                if rand == 1:  # gora
                    new_point.y += -1
                if rand == 2:  # prawo
                    new_point.x += 1
                if rand == 3:  # lewo
                    new_point.x += -1
                if self.world.isIn(new_point):
                    break
        else:
            while True:
                rand = random.randint(0, 5)
                new_point = Point(self.x, self.y)

                if self.y % 2 == 0:
                    if rand == 0:
                        new_point.x -= 1
                        new_point.y -= 1
                    elif rand == 1:
                        new_point.y -= 1
                    elif rand == 2:
                        new_point.x += 1
                    elif rand == 3:
                        new_point.y += 1
                    elif rand == 4:
                        new_point.x -= 1
                        new_point.y += 1
                    else:
                        new_point.x -= 1
                else:
                    if rand == 0:
                        new_point.y -= 1
                    elif rand == 1:
                        new_point.x += 1
                        new_point.y -= 1
                    elif rand == 2:
                        new_point.x += 1
                    elif rand == 3:
                        new_point.x += 1
                        new_point.y += 1
                    elif rand == 4:
                        new_point.y += 1
                    else:
                        new_point.x -= 1

                if self.world.isIn(new_point):
                    break

        return new_point

    def action(self):
        next_pos = self.move()
        if next_pos.x == self.x and next_pos.y == self.y:
            return
        aim = self.world.getOrganism(next_pos)
        if aim is not None:
            self.collision(aim)
        else:
            self.set_position(next_pos.x, next_pos.y)

    def collision(self, aim):
        minor_age = 0
        if self.getSpecies() == aim.getSpecies():
            if self.age > minor_age and aim.age > minor_age:
                place_to_born = self.world.isPositionIsEmpty(self.x, self.y)
                if place_to_born is None:
                    place_to_born = self.world.isPositionIsEmpty(aim.x, aim.y)
                if place_to_born is not None:
                    child = self.cloneOrganism(place_to_born.x, place_to_born.y)
                    self.world.addOrganism(child)
                    self.world.addMessage(child.getSpecies() + " has been born")
        else:
            if aim.repel_the_attack(self):
                self.world.addMessage(aim.getSpecies() + " has repelled attack")
                return
            if aim.isPoisonous():
                if not self.resistant_to_poison():
                    self.world.remove_organism(aim)
                    self.world.remove_organism(self)
                    self.world.addMessage(aim.getSpecies() + " has been removed due to " + self.getSpecies())
                else:
                    self.world.remove_organism(aim)
                    self.world.addMessage("CYBERRRRR")
                    self.set_position(aim.x, aim.y)
            else:
                if self.strength >= aim.strength:
                    if aim.givesStrength():
                        newS = self.strength + 3
                        self.set_strength(newS)
                        self.world.remove_organism(aim)
                        self.set_position(aim.x, aim.y)
                        self.world.addMessage(self.getSpecies() + " has got 3 more power")
                    else:
                        self.world.remove_organism(aim)
                        self.set_position(aim.x, aim.y)
                        self.world.addMessage(aim.getSpecies() + " has been slain")
                else:
                    self.world.remove_organism(self)
                    self.world.addMessage(self.getSpecies() + " has been slain")