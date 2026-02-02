from ECS import Entity

from .components import *


class Player(Entity):
    __default_components__ = [Health(20, 20), Position()]


class Mob(Entity):
    __default_components__ = [Health(20, 10), Position()]


p1 = Player(Velocity(Vec3(1, 2, 3)), Name("Player 1"))
p2 = Player(Name("Player 2"))
p3 = Player(Name("Player 3"))
m1 = Mob(Position(), Velocity(Vec3(0, 1, 0)), Name("Zombie 1"))
