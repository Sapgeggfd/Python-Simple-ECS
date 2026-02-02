from ECS import *

from .utils import Vec3


class Name(Component):
    value: str = ""


class Health(Component):
    max_health: float
    current_health: float


class Position(Component):
    pos: Vec3 = Vec3(0, 0, 0)


class Velocity(Component):
    vel: Vec3 = Vec3(0, 0, 0)


class Died(Component):
    source: Entity | None = None
