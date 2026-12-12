import math
from itertools import groupby
from collections import defaultdict


# Note, y, x coordinate system is used
ANCHORS = {
    "1": (30, 47),
    "2": (59, 29),
    "3": (35, 56),
}
TARGET_ID = "2026"


class Grid:
    """A 2D grid implementation with fast reverse lookup for IDs placed in the grid."""

    class Row(list):
            """Helper class for a single row in the grid."""

            def __init__(self, grid: "Grid", y: int, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self._grid = grid
                self._y = y

            def __getitem__(self, x: int) -> str:
                return super().__getitem__(x)

            def __setitem__(self, x: int, id_: str) -> None:
                super().__setitem__(x, id_)
                self._grid._placed[id_] = (self._y, x)

    def __init__(self, y: int, x: int):
        self._grid: list[list[str]] = []
        for yy in range(y):
            self._grid.append(Grid.Row(self, yy, [None] * x))
        self._placed: dict[str, tuple[int, int]] = dict()

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({repr(self._grid)})"

    def __str__(self) -> str:
        return "\n".join((" ".join((str(x).rjust(4, " ") for x in y)) for y in self._grid))

    def __getitem__(self, y: int) -> Row:
        return self._grid[y]

    def __contains__(self, id_: str) -> bool:
        return id_ in self._placed

    def coordinate_of(self, id_: str) -> tuple[int, int] | None:
        return self._placed.get(id_)


def is_oriented(grid: Grid) -> bool:
    """Is the grid oriented to fullfil given anchors?"""
    for a1, a2 in [("1", "2"), ("2", "3"), ("3", "1")]:
        a1_y, a1_x = grid.coordinate_of(a1)
        a2_y, a2_x = grid.coordinate_of(a2)
        a1_above_a2 = ANCHORS[a1][0] > ANCHORS[a2][0]
        a1_left_of_a2 = ANCHORS[a1][1] < ANCHORS[a2][1]
        if (
            (a1_y <= a2_y if a1_above_a2 else a1_y > a2_y)
            or (a1_x >= a2_x if a1_left_of_a2 else a1_x < a2_x)
        ):
            return False
    return True


def orient_grid(grid: Grid) -> Grid:
    """Orient the grid via a series of flips and rotates until it matches the anchors."""
    grid_size = len(grid[0])
    for _ in range(0, 2):

        if is_oriented(grid):
            return grid

        for _ in range(0, 3):
            # Rotate by 90
            grid_r = Grid(grid_size, grid_size)
            for y in range(0, grid_size):
                for x in range(0, grid_size):
                    grid_r[y][x] = grid[grid_size - x - 1][y]
            grid = grid_r
            if is_oriented(grid):
                return grid

        # Flip grid on x-axis
        grid_f = Grid(grid_size, grid_size)
        for y in range(0, grid_size):
            for x in range(0, grid_size):
                grid_f[y][x] = grid[y][grid_size - x - 1]
        grid = grid_f

    raise AssertionError("Could not orient grid :^(")


def layout_grid(lights: defaultdict[set]) -> Grid:
    """Layout the lights into a grid."""
    grid_size = int(math.sqrt(len(lights)))
    grid = Grid(grid_size, grid_size)

    # Select a corner at random to use as 0,0
    s = sorted(lights.items(), key=lambda l: len(l[1]))
    _, group = next(groupby(s, key=lambda l: len(l[1])))
    prev_light = next((l[0] for l in group))
    grid[0][0] = prev_light

    # Place the first row of lights based on the minimum connections available
    for x in range(1, grid_size):
        candidates = [(l, lights[l]) for l in lights[prev_light] if l not in grid]
        s = sorted(candidates, key=lambda l: len(l[1]))
        _, choices = next(groupby(s, key=lambda l: len(l[1])))
        light, _ = min(choices, key=lambda l: l[0])

        grid[0][x] = light
        prev_light = light

    # Place remaining rows by finding the id connected to the previous light + previous row
    for y in range(1, grid_size):
        prev_light = grid[y - 1][0]
        for x in range(0, grid_size):
            candidates = [(l, lights[l]) for l in lights[prev_light] if l not in grid]
            must_connect = grid[y - 1][x]
            light = next(l for l, connected in candidates if must_connect in connected)

            grid[y][x] = light
            prev_light = light

    return grid


def solve():
    lights = defaultdict(set)
    for line in open("input.txt"):
        src_ids, tgt_ids = (x.split(",") for x in line.strip("\n").split("-"))
        for src_id in src_ids:
            for tgt_id in tgt_ids:
                lights[src_id].add(tgt_id)
                lights[tgt_id].add(src_id)

    grid = layout_grid(lights)
    oriented_grid = orient_grid(grid)

    ay, ax = ANCHORS["1"]
    by, bx = oriented_grid.coordinate_of("1")
    ty, tx = oriented_grid.coordinate_of(TARGET_ID)

    # Convert y, x => x, y for final output
    print(f"part2: {tx + (ax - bx)},{ty + (ay - by)}")


if __name__ == "__main__":
    raise SystemExit(solve())
