import math

from Animal import Animal
from Point import Point


class CyberSheep(Animal):
    def __init__(self, world, x, y, age=0):
        super().__init__(world, age, initiative=4, strength=11, x=x, y=y)

    def getSpecies(self):
        return "CyberSheep"

    def cloneOrganism(self, x, y):
        return CyberSheep(self.world, x, y)

    def calculate_distance(self, x1, y1, x2, y2):
        return math.sqrt(math.pow(x1 - x2, 2) + math.pow(y1 - y2, 2))

    def action(self):
        isHogExist = False
        hog_data = []
        for o in self.world.organisms:

            if o.getSpecies() == "SosnowskyWeed":
                isHogExist = True
                hogX, hogY = o.x, o.y
                distance = self.calculate_distance(hogX, hogY, self.x, self.y)
                hog_data.append((distance, hogX, hogY))

        if isHogExist:
            best_distance, hogX, hogY = min(hog_data)
            new_x = self.x
            new_y = self.y
            min_to_move_distance = float("inf")
            if self.world.isHexagonal:
                possible_moves = []
                if self.y % 2 == 0:
                    possible_moves = [
                        (self.x - 1, self.y - 1), (self.x, self.y - 1),
                        (self.x + 1, self.y), (self.x, self.y + 1),
                        (self.x - 1, self.y + 1), (self.x - 1, self.y)
                    ]
                else:
                    possible_moves = [
                        (self.x, self.y - 1), (self.x + 1, self.y - 1),
                        (self.x + 1, self.y), (self.x + 1, self.y + 1),
                        (self.x, self.y + 1), (self.x - 1, self.y)
                    ]
                for move_x, move_y in possible_moves:
                    temp_point = Point(move_x, move_y)
                    if self.world.isIn(temp_point):
                        distance = self.calculate_distance(hogX, hogY, move_x, move_y)
                        if distance < min_to_move_distance:
                            min_to_move_distance = distance
                            new_x = move_x
                            new_y = move_y

                # Używamy getOrganism zamiast getOrganisms
                aim = self.world.getOrganism(Point(new_x, new_y))
                if aim is not None:
                    self.collision(aim)
                else:
                    self.set_position(new_x, new_y)

            else:
                dx = abs(self.x - hogX)
                dy = abs(self.y - hogY)

                if dx > dy:
                    if self.x < hogX:
                        new_x += 1
                    elif self.x > hogX:
                        new_x -= 1
                else:
                    if self.y < hogY:
                        new_y += 1
                    elif self.y > hogY:
                        new_y -= 1

                # Używamy getOrganism zamiast getOrganisms
                aim = self.world.getOrganism(Point(new_x, new_y))
                if aim is not None:
                    self.collision(aim)
                else:
                    self.set_position(new_x, new_y)

        else:
            super().action()

    def resistant_to_poison(self):
        return True