from Animal import Animal
from Point import Point

class Human(Animal):
    def __init__(self, world, age, x, y):
        super().__init__(world, age, 4, 5, x, y)
        self.direction = -1
        self.cooldown = 0
        self.is_ability = False

    def getSpecies(self):
        return "Human"

    def cloneOrganism(self, child_x, child_y):
        return None

    def setDirection(self, direction):
        self.direction = direction

    def set_direction(self, direction):
        self.setDirection(direction)

    def getDirection(self):
        return self.direction

    def get_direction(self):
        return self.getDirection()

    def move(self):
        if self.direction == -1:
            return Point(self.x, self.y)

        new_x, new_y = self.x, self.y

        if not self.world.isHexagonal:
            if self.direction == 0: new_y -= 1
            elif self.direction == 1: new_x += 1
            elif self.direction == 2: new_y += 1
            elif self.direction == 3: new_x -= 1
        else:
            if self.y % 2 == 0:
                if self.direction == 0: new_x, new_y = self.x - 1, self.y - 1
                elif self.direction == 1: new_x, new_y = self.x, self.y - 1
                elif self.direction == 2: new_x, new_y = self.x + 1, self.y
                elif self.direction == 3: new_x, new_y = self.x, self.y + 1
                elif self.direction == 4: new_x, new_y = self.x - 1, self.y + 1
                elif self.direction == 5: new_x, new_y = self.x - 1, self.y
            else:
                if self.direction == 0: new_x, new_y = self.x, self.y - 1
                elif self.direction == 1: new_x, new_y = self.x + 1, self.y - 1
                elif self.direction == 2: new_x, new_y = self.x + 1, self.y
                elif self.direction == 3: new_x, new_y = self.x + 1, self.y + 1
                elif self.direction == 4: new_x, new_y = self.x, self.y + 1
                elif self.direction == 5: new_x, new_y = self.x - 1, self.y

        self.direction = -1

        if self.world.is_in(new_x, new_y):
            return Point(new_x, new_y)
        return Point(self.x, self.y)

    def isActive(self):
        if self.cooldown == 0 and not self.is_ability:
            self.is_ability = True

    def getCooldown(self):
        return self.cooldown

    def action(self):
        if self.is_ability:
            self.purification()
            self.world.addMessage("Special ability has been used")
            self.cooldown = 5
            self.is_ability = False
        elif self.cooldown > 0:
            self.cooldown -= 1
        super().action()

    def purification(self):
        neigh = self.world.list_of_neighborhoods(self.x, self.y)
        for p in neigh:
            cel = self.world.getOrganism(p)
            if cel is not None and cel.isAnimal():
                self.world.remove_organism(cel)
                self.world.addMessage(f"Has been slain by aura of PURIFICATION {cel.getSpecies()}")