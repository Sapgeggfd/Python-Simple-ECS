# from typing import Any, Callable, Type
from copy import deepcopy
from typing import Iterable, Type

from .component import Component

entities: set[Entity] = set()


class Entity:
    __default_components__: Iterable[Component] = []

    def __init__(self, *components: Component) -> None:
        entities.add(self)
        self.id: int = len(entities)

        self.components: set[Component] = set()

        # Add Default Components to the entity
        for default_component in self.__default_components__:
            self.add_components(deepcopy(default_component))

        # Add set components
        self.add_components(*components)

    def add_components(self, *components: Component) -> None:
        for component in components:
            self.components.add(component)

    def remove_components(self, *components: Component) -> None:
        for component in components:
            if component in self.components:
                self.components.remove(component)

    def get_component[T: Component](self, component_type: Type[T]) -> T:
        for component in self.components:
            if type(component) == component_type:
                return component
        raise ValueError(f"Entity is missing Component of type {component_type}")

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}[id={self.id}, {', '.join([c.__class__.__name__ for c in self.components])}]"


# def entity[C](*components: Component[Any]) -> Callable[[Type[C]], Callable[..., Entity[C]]]:
#     def decorator(cls: Type[C]) -> Callable[..., Entity[C]]:
#         def factory(*args: Component[Any]) -> Entity[C]:
#             instance = cls()
#             e = Entity(instance, *components, *args)
#             entities.append(e)
#             return e

#         return factory

#     return decorator
