from dataclasses import dataclass

from src import *


@component()
@dataclass
class Health:
    max: float
    current: float


@component()
@dataclass
class Position:
    x: float = 0
    y: float = 0
    z: float = 0


@component()
@dataclass
class Velocity:
    x: float = 0
    y: float = 0
    z: float = 0


@entity(Health(5, 10), Position())
class Player:
    name: str


Player(Velocity())
Player("asdf")
Player("asdf")
Player("asdf")

print(entities)


@system(Player, (Health))
def sys_1(query: list[Entity]) -> None:
    print(query)


sys_1()
