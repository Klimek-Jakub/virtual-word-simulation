from abc import abstractmethod, ABC

class Organism(ABC):
    def __init__(self, world, age, initiative, strength, x, y):
        self.world = world
        self.age = age
        self.initiative = initiative
        self.strength = strength
        self.x = x
        self.y = y

    def set_position(self, x, y):
        self.x = x
        self.y = y

    def set_strength(self, strength):
        self.strength = strength

    def increment_age(self):
        self.age += 1

    def isPoisonous(self):
        return False

    def isAnimal(self):
        return False

    def is_animal(self):
        return self.isAnimal()

    def repel_the_attack(self, attacker):
        return False

    def givesStrength(self):
        return False

    @abstractmethod
    def getSpecies(self):
        pass

    def get_species(self):
        return self.getSpecies()

    @abstractmethod
    def action(self):
        pass

    @abstractmethod
    def collision(self, victim):
        pass

    @abstractmethod
    def cloneOrganism(self, x, y):
        pass

    def clone_organism(self, child_x, child_y):
        return self.cloneOrganism(child_x, child_y)

    def resistant_to_poison(self):
        return False

    def resistant_to_hogweed(self):
        return False

    def resistant_to_animal(self):
        return False