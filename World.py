import random
from Point import Point
import pickle


class World:
    def __init__(self, height, width, isHexagonal):
        self.height = height
        self.width = width
        self.isHexagonal = isHexagonal
        self.organisms = []
        self.logs = []

    def add_organism(self, organism):
        self.organisms.append(organism)

    def addOrganism(self, organism):
        self.add_organism(organism)

    def remove_organism(self, organism):
        if organism in self.organisms:
            self.organisms.remove(organism)

    def list_of_neighborhoods(self, x, y):
        neighborhoods = []
        if not self.isHexagonal:
            coordinates = [
                (0, -1), (1, 0), (0, 1), (-1, 0),  # gora prawo dol lewo
                (1, -1), (1, 1), (-1, 1), (-1, -1)
            ]
            for dx, dy in coordinates:
                neighborhoods.append(Point(x + dx, y + dy))
        else:
            if y % 2 == 0:
                neighborhoods.append(Point(x - 1, y - 1))
                neighborhoods.append(Point(x, y - 1))
                neighborhoods.append(Point(x + 1, y))
                neighborhoods.append(Point(x, y + 1))
                neighborhoods.append(Point(x - 1, y + 1))
                neighborhoods.append(Point(x - 1, y))
            else:
                neighborhoods.append(Point(x, y - 1))
                neighborhoods.append(Point(x + 1, y - 1))
                neighborhoods.append(Point(x + 1, y))
                neighborhoods.append(Point(x + 1, y + 1))
                neighborhoods.append(Point(x, y + 1))
                neighborhoods.append(Point(x - 1, y))
        return neighborhoods

    def isPositionIsEmpty(self, x, y):
        potential_free_neighborhoods = self.list_of_neighborhoods(x, y)
        size = len(potential_free_neighborhoods)
        if size == 0:
            return None
        start_index = random.randint(0, size - 1)
        for i in range(size):
            curr_index = (start_index + i) % size
            p = potential_free_neighborhoods[curr_index]
            if self.isIn(p) and self.getOrganism(p) is None:
                return p
        return None

    # Elastyczna metoda obsługująca pobieranie organizmu zarówno przez obiekt Point, jak i x, y
    def getOrganism(self, *args):
        if len(args) == 1:
            p = args[0]
            x, y = p.x, p.y
        else:
            x, y = args[0], args[1]

        for org in self.organisms:
            if org is not None and org.x == x and org.y == y:
                return org
        return None

    def getOrganisms(self, point=None):
        if point is not None:
            return self.getOrganism(point)
        return self.organisms

    def isIn(self, point):
        if 0 <= point.x < self.width and 0 <= point.y < self.height:
            return True
        return False

    def is_in(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def addMessage(self, message):
        self.logs.append(message)

    def clearLogs(self):
        self.logs = []

    def clearMessage(self):
        self.clearLogs()

    def getLogs(self):
        return self.logs

    def isHex(self):
        return self.isHexagonal

    def getHuman(self):
        for org in self.organisms:
            if org.getSpecies() == "Human":
                return org
        return None

    def makeTurn(self):
        self.clearLogs()
        self.organisms.sort(key=lambda org: (org.initiative, org.age), reverse=True)

        for organism in self.organisms.copy():
            if organism in self.organisms:
                organism.action()

        for organism in self.organisms:
            organism.increment_age()

    def save_game(self, filename):
        try:
            with open(filename, 'wb') as f:
                pickle.dump(self, f)
        except IOError as e:
            print(e)

    def saveGame(self, filename):
        self.save_game(filename)

    @staticmethod
    def load_game(filename):
        try:
            with open(filename, 'rb') as f:
                return pickle.load(f)
        except IOError as e:
            print(e)
            return None

    @staticmethod
    def loadGame(filename):
        return World.load_game(filename)