from typing import List, Optional, Tuple

RAW_MAP = [
    "####################",
    "#........##........#",
    "#.##.###.##.###.##.#",
    "#P#..............#G#",
    "#.##.#.######.#.##.#",
    "#....#....##....#..#",
    "####################",
]

WALL = "#"
PELLET = "."
EMPTY = " "


def load_map() -> Tuple[List[List[str]], Tuple[int, int], Tuple[int, int], int]:
    width = len(RAW_MAP[0])
    grid: List[List[str]] = []
    pacman_start: Optional[Tuple[int, int]] = None
    ghost_start: Optional[Tuple[int, int]] = None
    pellets = 0

    for row_index, line in enumerate(RAW_MAP):
        if len(line) != width:
            raise ValueError("Map rows must have equal width")
        row: list[str] = []
        for col_index, ch in enumerate(line):
            if ch == "P":
                pacman_start = (row_index, col_index)
                row.append(EMPTY)
            elif ch == "G":
                ghost_start = (row_index, col_index)
                row.append(EMPTY)
            else:
                row.append(ch)
                if ch == PELLET:
                    pellets += 1
        grid.append(row)

    if pacman_start is None or ghost_start is None:
        raise ValueError("Map must include both Pacman (P) and Ghost (G) start positions")

    return grid, pacman_start, ghost_start, pellets
