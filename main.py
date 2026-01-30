from typing import cast

from src import *


class Vec3:
    def __init__(self, x: float = 0, y: float = 0, z: float = 0) -> None:
        self.x: float = x
        self.y: float = y
        self.z: float = z

    def __add__(self, other: Vec3) -> Vec3:
        if not isinstance(other, Vec3):  # type: ignore
            raise TypeError()

        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __repr__(self) -> str:
        return f"Vec3{self.x, self.y, self.z}"


class Health(Component):
    max: float = 0
    current: float = 0


class Position(Component):
    pos: Vec3 = Vec3(0, 0, 0)


class Velocity(Component):
    vel: Vec3 = Vec3(0, 0, 0)


class Player(Entity):
    __default_components__ = [Health(20, 10), Position()]


p1 = Player(Velocity(Vec3(1, 2, 3)))
p2 = Player()
p3 = Player()


for comp in p1.components:
    if isinstance(comp, Health):
        comp.current = 20


class Test:
    @staticmethod
    def test():
        def inner(func: Callable[..., Any]):
            return func()

        return inner

    def with_components(self, *a: str):
        return self


t = Test()


@t.test()
@t.with_components()
def asdf(): ...


@system(Player, (Velocity, Position))
def movement_system(players: list[Player]) -> None:
    for player in players:
        player_pos = cast(Position, player.get_component(Position))
        player_vel = cast(Velocity, player.get_component(Velocity))

        player_pos.pos += player_vel.vel


movement_system()

for e in entities:
    print(e.components)
