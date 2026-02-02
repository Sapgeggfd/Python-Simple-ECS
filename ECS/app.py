from .entity import Entity
from .resource import Resource
from .system import System, SystemFunction


class APP:
    def __init__(self) -> None:
        self.entities: set[Entity] = set()
        self.resources: set[Resource] = set()
        self.system: System = System()
        self.systems: set[SystemFunction] = set()

    def register_entities(self, *entities: Entity) -> None:
        [self.entities.add(e) for e in entities]

    def register_resources(self, *resources: Resource) -> None:
        [self.resources.add(r) for r in resources]

    def register_systems(self, *resources: SystemFunction) -> None:
        [self.systems.add(r) for r in resources]

    def run(self):
        # while True:
        #     self.system.run_systems(app=self)
        for _ in range(25):
            self.system.run_systems(app=self)
