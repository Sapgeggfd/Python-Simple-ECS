import random
from typing import cast

from src.components import Name

from .components import *
from .entities import *
from .resources import *


@System.with_component(Position, Velocity)
@System.with_resources(Time)
def movement_system(query: Query) -> None:
    time = cast(Time, query.resources.get(Time))
    for entity in query.entities:
        entity_pos = entity.get_component(Position)
        entity_vel = entity.get_component(Velocity)

        entity_pos.pos += entity_vel.vel * time.dt


@System.with_component(Health)
def drain_health(query: Query):
    for entity in query.entities:
        entity_health = entity.get_component(Health)
        entity_health.current_health -= 1
        if entity_health.current_health <= 0:
            if not random.randint(0, 1):
                entity.add_components(Died(random.choice(list(query.app.entities))))
            entity.add_components(Died())


@System.with_component(Died)
def clear_died_entities(query: Query):
    for entity in query.entities:
        entity_died_component = entity.get_component(Died)

        entity_name: str | None = None
        killer_name: str | None = None
        killer: Entity | None = None

        try:
            entity_name = entity.get_component(Name).value
        except ValueError:
            entity_name = str(entity.id)

        if entity_died_component:
            killer = entity_died_component.source
            if killer:
                try:
                    killer_name = killer.get_component(Name).value
                except ValueError:
                    killer_name = str(killer.id)

        print(
            f"{f'{f"{entity_name}"} got killed {f"by {killer_name}!" if killer_name else "!"}' if killer else f'{entity_name} died!'}"
        )

        query.app.entities.remove(entity)
