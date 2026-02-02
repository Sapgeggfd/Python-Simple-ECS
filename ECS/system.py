from typing import Any, Callable, Protocol, Type

from .component import Component
from .entity import Entity
from .resource import Resource

type SystemFunction = Callable[[Query[Any]], None]


class APP_Proto(Protocol):
    entities: set[Entity]
    resources: set[Resource]
    systems: set[SystemFunction]


class Query[T: Entity = Entity]:
    def __init__(self, app: APP_Proto) -> None:
        self.entities: set[T] = set()
        self.resources: dict[Type[Resource], Resource] = {}
        self.app: APP_Proto = app


class System:
    @staticmethod
    def with_component(*components: Type[Component]):
        def inner(func: SystemFunction) -> SystemFunction:
            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            x: set[Type[Component]] = getattr(func, "metadata").setdefault("with_components", set())
            [x.add(c) for c in components]

            return func

        return inner

    @staticmethod
    def without_component(*components: Type[Component]):
        def inner(func: SystemFunction) -> SystemFunction:
            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            x: set[Type[Component]] = getattr(func, "metadata").setdefault("without_components", set())
            [x.add(c) for c in components]

            return func

        return inner

    @staticmethod
    def target_entity(entity: Type[Entity]):
        def inner(func: SystemFunction) -> SystemFunction:
            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            getattr(func, "metadata").setdefault("target_entity", entity)

            return func

        return inner

    @staticmethod
    def with_resources(*resources: Type[Resource]):
        def inner(func: SystemFunction) -> SystemFunction:
            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            getattr(func, "metadata").setdefault("with_resources", set(resources))

            return func

        return inner

    def run_systems(self, app: APP_Proto):
        for system in app.systems:
            query = Query(app=app)

            metadata: dict[str, Any] = getattr(system, "metadata")

            target_entity: Type[Entity] | None = metadata.get("target_entity", None)
            with_components: set[Type[Component]] = metadata.get("with_components", set())
            without_components: set[Type[Component]] = metadata.get("without_components", set())
            with_resources: set[Type[Resource]] | None = metadata.get("with_resources", None)

            for entity in app.entities:
                if target_entity:
                    if type(entity) != target_entity:
                        continue

                if not with_components.issubset(set([type(c) for c in entity.components])):
                    continue

                if any(
                    [True if ct in set([type(c) for c in entity.components]) else False for ct in without_components]
                ):
                    continue

                if with_resources:
                    [
                        query.resources.setdefault(type(x), x)
                        for x in [r for r in app.resources if type(r) in with_resources]
                    ]

                query.entities.add(entity)

            system(query)
