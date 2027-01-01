from enum import Enum


class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, +1)
    LEFT = (-1, 0)
    RIGHT = (+1, 0)

    @property
    def dx(self) -> int:
        """Horizontal offset: -1 left, 1 right, 0 otherwise."""
        return self.value[0]

    @property
    def dy(self) -> int:
        """Horizontal offset: -1 left, 1 right, 0 otherwise."""
        return self.value[1]
