from typing import Callable, Iterable, Type

from .component import Component
from .entity import Entity, entities


def system[T: Entity](
    entity: Type[T],
    with_components: Iterable[Type[Component]] = (),
    without_components: Iterable[Type[Component]] = (),
):
    def inner(func: Callable[..., None]) -> Callable[[], None]:
        query: list[Entity] = []

        for e in entities:
            # If not the type of the entity to query for skip
            if not type(e) == entity:
                continue

            entity_component_types = set([type(c) for c in e.components])

            # Check if entity has all required Components
            if len(set(with_components)) and not set(with_components).issubset(entity_component_types):
                continue

            # Check if entity dose not have the not allowed components
            if len(set(without_components)) and set(without_components).issubset(entity_component_types):
                continue

            query.append(e)

        def wrapper() -> None:
            return func(query)

        return wrapper

    return inner
