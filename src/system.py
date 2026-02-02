from typing import Any, Callable, Type

from .component import Component
from .entity import Entity

type gen_func = Callable[..., Any]
systems: set[gen_func] = set()


class System:
    @staticmethod
    def with_component(*components: Type[Component]):
        def inner(func: gen_func) -> gen_func:
            systems.add(func)

            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            x: set[Type[Component]] = getattr(func, "metadata").setdefault("with_components", set())
            [x.add(c) for c in components]

            return func

        return inner

    @staticmethod
    def without_component(*components: Type[Component]):
        def inner(func: gen_func) -> gen_func:
            systems.add(func)

            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            x: set[Type[Component]] = getattr(func, "metadata").setdefault("without_components", set())
            [x.add(c) for c in components]

            return func

        return inner

    @staticmethod
    def target_entity(entity: Type[Entity]):
        def inner(func: gen_func) -> gen_func:
            systems.add(func)

            if not hasattr(func, "metadata"):
                setattr(func, "metadata", dict())

            getattr(func, "metadata").setdefault("target_entity", Entity)

            return func

        return inner
