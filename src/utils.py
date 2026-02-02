class Vec3:
    def __init__(self, x: float = 0, y: float = 0, z: float = 0) -> None:
        self.x: float = x
        self.y: float = y
        self.z: float = z

    def __add__(self, other: Vec3 | int | float) -> Vec3:
        if isinstance(other, Vec3):
            return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)
        if isinstance(other, int) or isinstance(other, float):  # type: ignore
            return Vec3(self.x + other, self.y + other, self.z + other)

    def __mul__(self, other: Vec3 | int | float) -> Vec3:
        if isinstance(other, Vec3):
            return Vec3(self.x * other.x, self.y * other.y, self.z * other.z)
        if isinstance(other, int) or isinstance(other, float):  # type: ignore
            return Vec3(self.x * other, self.y * other, self.z * other)

    def __repr__(self) -> str:
        return f"Vec3{self.x, self.y, self.z}"
