from typing import Any, Callable, Type

from .component import Component

entities: list[Entity[Any]] = []


class Entity[T]:
    def __init__(self, base_entity: T, *components: Component[Any]) -> None:
        self.components = list(components)
        self.base_entity = base_entity
        self.base_entity_type = type(base_entity)


def entity[C](*components: Component[Any]) -> Callable[[Type[C]], Callable[..., Entity[C]]]:
    def decorator(cls: Type[C]) -> Callable[..., Entity[C]]:
        def factory(*args: Component[Any]) -> Entity[C]:
            instance = cls()
            e = Entity(instance, *components, *args)
            entities.append(e)
            return e

        return factory

    return decorator
