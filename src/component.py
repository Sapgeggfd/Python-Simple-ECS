from dataclasses import dataclass
from typing import Any, dataclass_transform


@dataclass_transform()
class Component:
    def __init_subclass__(cls, **kwargs: Any):
        super().__init_subclass__(**kwargs)
        dataclass(cls, unsafe_hash=True)
