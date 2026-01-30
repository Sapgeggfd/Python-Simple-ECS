from typing import Any, Callable, Type


class Component[T]:
    def __init__(self, base_component: T) -> None:
        self.base_component = base_component
        self.base_component_type = type(base_component)

    def __getattr__(self, name: str):
        return getattr(self.base_component, name)

    def __setattr__(self, name: str, value: Any):
        super().__setattr__(name, value)


def component[C]() -> Callable[[Type[C]], Callable[..., Component[C]]]:
    def decorator(cls: Type[C]) -> Callable[..., Component[C]]:
        def factory(*args: Any, **kwargs: Any) -> Component[C]:
            instance = cls(*args, **kwargs)
            return Component(instance)

        setattr(factory, "base_type", "asdf")
        return factory

    return decorator
