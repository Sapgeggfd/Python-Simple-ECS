from ECS import Entity

from .components import *


class Player(Entity):
    __default_components__ = [Health(20, 20), Position()]


class Mob(Entity):
    __default_components__ = [Health(20, 10), Position()]
