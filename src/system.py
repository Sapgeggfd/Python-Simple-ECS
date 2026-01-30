from typing import Any, Callable, Iterable, Type

from .component import Component
from .entity import Entity, entities


def system(
    entity: Any | None = None,
    with_components: Iterable[Type[Component[Any]]] = (),
    without_components: Iterable[Type[Component[Any]]] = (),
):
    def inner(func: Callable[..., Any]) -> Callable[..., Any]:
        query: list[Entity[Any]] = []
        for e in entities:
            print(entity.__dict__)

            print(e.base_entity_type, "----", entity)
            if not e.base_entity_type == entity:
                print("asd")
                continue
            if bool(set([type(c) for c in e.components]) & set(with_components)):
                continue

            query.append(e)

        def wrapper(*_: Any, **__: Any):
            return func(query)

        return wrapper

    return inner
