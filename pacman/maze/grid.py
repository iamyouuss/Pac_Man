from ..entities import Direction


class Grid:
    """Tile map of a level, where each tile is either a wall or a floor.

    Positions are (x, y) tuples: x is the column, y is the row, and (0, 0)
    is the top-left tile. Any position outside the grid counts as a wall.

    Attributes:
        width: number of columns, in tiles
        height: number of rows, in tiles

    Args:
        floors_and_walls: rows of tiles, read as floors_and_walls[y][x],
            where True is a wall and False a floor

    Raises:
        ValueError: if the grid is empty or its rows differ in length
    """

    def __init__(self, floors_and_walls: tuple[tuple[bool]]) -> None:
        if not floors_and_walls or not floors_and_walls[0]:
            raise ValueError("Grid must have at least one row and one column")
        width = len(floors_and_walls[0])
        if any(len(row) != width for row in floors_and_walls):
            raise ValueError("All grid rows must have the same length")
        self.width = width
        self.height = len(floors_and_walls)
        self._floors_and_walls: tuple[tuple[bool]] = floors_and_walls

    def in_bounds(self, x: int, y: int) -> bool:
        """Checks whether a given position is in the maze bounds.

        Args:
            x: int for column
            y: int for row

        Returns:
            bool: True if in bounds else False
        """
        return 0 <= x < self.width and 0 <= y < self.height

    def is_wall(self, x: int, y: int) -> bool:
        """Checks whether a given position is a wall or a floor.

        Args:
            x: int for column
            y: int for row

        Returns:
            bool: True for a wall else False
        """
        if not self.in_bounds(x, y):
            return True
        return self._floors_and_walls[y][x]

    def neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        """Returns a list of direct floors for a given position

        Args:
            x: int for column
            y: int for row

        Returns:
            list[tuple(int, int)]: list of neighbors in the following order:
            up, down, left, right if not walls
        """
        neighbors = []
        for d in Direction:
            nx, ny = x + d.dx, y + d.dy
            if not self.is_wall(nx, ny):
                neighbors.append((nx, ny))
        return neighbors

    def floor_positions(self) -> list[tuple[int, int]]:
        ...

    def reachable_from(self, x: int, y: int) -> set[tuple[int, int]]:
        ...

    def closest_floor(self, x: int, y: int) -> tuple[int, int]:
        """Returns the nearest floor for a given position.

        Args:
            x: int for column
            y: int for row

        Returns:
            tuple(x, y): the nearest floor
        """
        ...

    def next_step(self, start: tuple[int, int], target: tuple[int, int]
                  ) -> tuple[int, int] | None:
        ...
