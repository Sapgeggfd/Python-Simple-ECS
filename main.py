from typing import cast

from src import *


class Vec3:
    def __init__(self, x: float = 0, y: float = 0, z: float = 0) -> None:
        self.x: float = x
        self.y: float = y
        self.z: float = z

    def __add__(self, other: Vec3 | int | float) -> Vec3:
        if isinstance(other, Vec3):
            return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)
        if isinstance(other, int) or isinstance(other, float):  # type: ignore
            return Vec3(self.x + other, self.y + other, self.z + other)

    def __mul__(self, other: Vec3 | int | float) -> Vec3:
        if isinstance(other, Vec3):
            return Vec3(self.x * other.x, self.y * other.y, self.z * other.z)
        if isinstance(other, int) or isinstance(other, float):  # type: ignore
            return Vec3(self.x * other, self.y * other, self.z * other)

    def __repr__(self) -> str:
        return f"Vec3{self.x, self.y, self.z}"


class Health(Component):
    max: float = 0
    current: float = 0


class Position(Component):
    pos: Vec3 = Vec3(0, 0, 0)


class Velocity(Component):
    vel: Vec3 = Vec3(0, 0, 0)


class Time(Resource):
    dt: float = 0.8


class Player(Entity):
    __default_components__ = [Health(20, 10), Position()]


class Mob(Entity): ...


Time()

p1 = Player(Velocity(Vec3(1, 2, 3)))
p2 = Player()
p3 = Player()
m1 = Mob(Position(), Velocity(Vec3(0, 1, 0)))


@System.with_component(Position, Velocity)
@System.with_resources(Time)
def movement_system(query: Query) -> None:
    time = cast(Time, query.resources.get(Time))
    for entity in query.result:
        entity_pos = cast(Position, entity.get_component(Position))
        entity_vel = cast(Velocity, entity.get_component(Velocity))

        entity_pos.pos += entity_vel.vel * time.dt


System.run_systems()

for e in entities:
    print(e.components)

System.run_systems()

for e in entities:
    print(e.components)
