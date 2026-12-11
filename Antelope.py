import random

from Animal import Animal
from Point import Point


class Antelope(Animal):
    def __init__(self, world, x, y, age=0):
        super().__init__(world, age, initiative=4, strength=4, x=x, y=y)
    def getSpecies(self):
        return "Antelope"

    def cloneOrganism(self, x, y):
        return Antelope(self.world, x, y)

    def move(self):
        if not self.world.isHexagonal:
            while True:
                rand = random.randint(0, 3)
                new_point = Point(self.x, self.y)

                if rand == 0:  # dol
                    new_point.y += 2
                elif rand == 1:  # gora
                    new_point.y -= 2
                elif rand == 2:  # prawo
                    new_point.x += 2
                elif rand == 3:  # lewo
                    new_point.x -= 2

                if self.world.isIn(new_point):
                    break
        else:
            while True:
                rand = random.randint(0, 5)
                new_point = Point(self.x, self.y)

                for _ in range(2):
                    if new_point.y % 2 == 0:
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

    def collision(self, aim):
        if aim.getSpecies() != "Antelope":
            rand = random.randint(0, 1)
            if rand == 0:
                free_space = self.world.isPositionIsEmpty(self.x, self.y)
                if free_space is not None:
                    self.set_position(free_space.x , free_space.y)
                    self.world.addMessage("Antelope runs away")
                    return

            else:
                super().collision(aim)
                return
        super().collision(aim)


    #if she is an attacker

    def repel_the_attack(self, attacker):
        if attacker.getSpecies() != "Antelope":
            rand = random.randint(0, 1)
            if rand == 0:
                free_space = self.world.isPositionIsEmpty(self.x, self.y)
                if free_space is not None:
                    self.set_position(free_space.x, free_space.y)
                    self.world.addMessage("Antelope runs away from the attacker" + attacker.getSpecies())
                    return True
                return False

            else:
                return False
        else:
            return False

