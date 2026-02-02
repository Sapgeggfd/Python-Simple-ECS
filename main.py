from ECS.app import APP
from src.components import *
from src.entities import Mob, Player
from src.resources import *
from src.systems import *

p1 = Player(Velocity(Vec3(1, 2, 3)), Name("Player 1"), Health(20, 20))
p2 = Player(Name("Player 2"), Health(20, 19))
p3 = Player(Name("Player 3"), Health(20, 18))
m1 = Mob(Position(), Velocity(Vec3(0, 1, 0)), Name("Zombie 1"))


app = APP()
app.register_entities(p1, p2, p3, m1)
app.register_resources(Time())
app.register_systems(movement_system, drain_health, clear_died_entities)

app.run()
