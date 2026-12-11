
from Animal import Animal

class Fox(Animal):
    def __init__(self, world, x, y, age=0):
        super().__init__(world, age, initiative=7, strength=3, x=x, y=y)
    def getSpecies(self):
        return "Fox"
    def cloneOrganism(self, x, y):
        return Fox(self.world, x, y)

    def action(self):

        next_move = super().move()
        aim = self.world.getOrganisms(next_move)
        if aim is not None:
            if aim.strength <= self.strength:
                super().collision(aim)
            else:
                self.world.addMessage("Fox sniffs danger and stay in position")
                return
        else:
            self.set_position(next_move.x, next_move.y)
