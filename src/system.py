from typing import Any, Callable, Type

from .component import Component
from .entity import Entity, entities

type SystemFunction = Callable[[Query[Any]], None]


class Query[T: Entity = Any]:
    def __init__(self) -> None:
        self.result: set[T] = set()


class _System:
    def __init__(self) -> None:
        self.systems: set[SystemFunction] = set()

    def with_component(self, *components: Type[Component]):
        def inner(func: SystemFunction) -> SystemFunction:
            self.systems.add(func)

            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            x: set[Type[Component]] = getattr(func, "metadata").setdefault("with_components", set())
            [x.add(c) for c in components]

            return func

        return inner

    def without_component(self, *components: Type[Component]):
        def inner(func: SystemFunction) -> SystemFunction:
            self.systems.add(func)

            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            x: set[Type[Component]] = getattr(func, "metadata").setdefault("without_components", set())
            [x.add(c) for c in components]

            return func

        return inner

    def target_entity(self, entity: Type[Entity]):
        def inner(func: SystemFunction) -> SystemFunction:
            self.systems.add(func)

            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            getattr(func, "metadata").setdefault("target_entity", entity)

            return func

        return inner

    def run_systems(self):
        for system in self.systems:
            query = Query()

            metadata: dict[str, Any] = getattr(system, "metadata")

            target_entity: Type[Entity] | None = metadata.get("target_entity", None)
            with_components: set[Type[Component]] = metadata.get("with_components", set())
            without_components: set[Type[Component]] = metadata.get("without_components", set())

            for entity in entities:
                if type(entity) != target_entity:
                    continue
                if not with_components.issubset(set([type(c) for c in entity.components])):
                    continue

                if any(
                    [True if ct in set([type(c) for c in entity.components]) else False for ct in without_components]
                ):
                    continue

                query.result.add(entity)

            system(query)


System = _System()
